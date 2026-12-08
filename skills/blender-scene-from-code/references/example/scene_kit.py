"""scene_kit: small helpers for building Blender scenes from code.

Original example code for the blender-scene-from-code skill. MIT licence.
Written for Blender 4.2 and later, tested on Blender 5.3 (headless).

Conventions used by every script in this folder:
  - Units are metres. Z is up. The camera side of the set is -Y.
  - Time is film seconds. frame = round(seconds * fps). Frame 0 is t = 0.
  - Nothing here needs a window: no operators that depend on the 3D viewport.
"""
import json
import math
import os
import sys

import bmesh
import bpy
from mathutils import Vector


# ----------------------------------------------------------------- command line and plan

def script_args():
    """Arguments after the lone "--" on the Blender command line, as a dict.

    "--out a.blend --times 0.5,3" becomes {"out": "a.blend", "times": "0.5,3"}.
    A flag with no value becomes True.
    """
    argv = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
    out, key = {}, None
    for word in argv:
        if word.startswith("--"):
            key = word[2:]
            out[key] = True
        elif key:
            out[key] = word
            key = None
    return out


def load_plan(path):
    """Read the shot list. It is the one clock for the scene, the screen and the edit."""
    with open(path, "r", encoding="utf-8") as handle:
        plan = json.load(handle)
    plan["frames"] = frame_at(plan["duration"], plan["fps"])
    return plan


def frame_at(seconds, fps):
    return int(round(seconds * fps))


def shot_at(plan, seconds):
    """The shot that owns a moment. A cut belongs to the shot that starts on it."""
    for shot in plan["shots"]:
        if shot["start"] <= seconds < shot["end"]:
            return shot
    return plan["shots"][-1]


# ----------------------------------------------------------------- easing

def clamp01(u):
    return max(0.0, min(1.0, u))


def progress(t, start, end):
    """0 before start, 1 after end, linear in between."""
    return clamp01((t - start) / (end - start))


def smooth(u):
    """Ease in and out."""
    u = clamp01(u)
    return u * u * (3.0 - 2.0 * u)


def lerp(a, b, u):
    return a + (b - a) * u


def lerp3(a, b, u):
    return Vector(a).lerp(Vector(b), u)


# ----------------------------------------------------------------- scene basics

def empty_scene():
    """Start from nothing so the result never depends on a startup file."""
    bpy.ops.wm.read_factory_settings(use_empty=True)
    scene = bpy.context.scene
    scene.unit_settings.system = "METRIC"
    scene.unit_settings.scale_length = 1.0
    return scene


def collection(name):
    """Get or make a collection linked to the scene."""
    found = bpy.data.collections.get(name)
    if found is None:
        found = bpy.data.collections.new(name)
        bpy.context.scene.collection.children.link(found)
    return found


def srgb(hex_colour, alpha=1.0):
    """'#RRGGBB' as the linear RGBA that Blender colour inputs expect."""
    text = hex_colour.lstrip("#")
    channels = [int(text[i:i + 2], 16) / 255.0 for i in (0, 2, 4)]
    linear = [c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4 for c in channels]
    return (linear[0], linear[1], linear[2], alpha)


def _set_input(node, names, value):
    """Set the first socket that exists. Socket names changed between Blender versions."""
    for name in names:
        socket = node.inputs.get(name)
        if socket is not None:
            socket.default_value = value
            return True
    return False


def material(name, colour="#808080", roughness=0.5, metallic=0.0, glow=None, glow_strength=0.0):
    """A Principled material from a few numbers. Reuses an existing one with the same name."""
    mat = bpy.data.materials.get(name)
    if mat is not None:
        return mat
    mat = bpy.data.materials.new(name)
    mat.use_nodes = True
    shader = mat.node_tree.nodes["Principled BSDF"]
    _set_input(shader, ["Base Color"], srgb(colour))
    _set_input(shader, ["Roughness"], roughness)
    _set_input(shader, ["Metallic"], metallic)
    if glow:
        _set_input(shader, ["Emission Color", "Emission"], srgb(glow))
        _set_input(shader, ["Emission Strength"], glow_strength)
    return mat


def screen_material(name, first_frame_path=None, frame_count=0, strength=1.0):
    """A screen that glows with an image sequence. File number = scene frame.

    Without frames on disk it glows a flat placeholder colour, so the scene
    still builds and the missing screen is easy to see in a still.
    """
    mat = bpy.data.materials.new(name)
    mat.use_nodes = True
    nodes, links = mat.node_tree.nodes, mat.node_tree.links
    shader = nodes["Principled BSDF"]
    _set_input(shader, ["Base Color"], (0.0, 0.0, 0.0, 1.0))
    _set_input(shader, ["Roughness"], 0.15)
    _set_input(shader, ["Emission Strength"], strength)
    if not first_frame_path or not os.path.exists(first_frame_path):
        _set_input(shader, ["Emission Color", "Emission"], srgb("#2F6FED"))
        return mat
    image = bpy.data.images.load(first_frame_path, check_existing=True)
    image.source = "SEQUENCE"
    texture = nodes.new("ShaderNodeTexImage")
    texture.name = "SCREEN_FRAMES"
    texture.image = image
    texture.extension = "EXTEND"
    texture.image_user.frame_start = 0      # scene frame 0 shows ...
    texture.image_user.frame_offset = -1    # ... file number 0
    texture.image_user.frame_duration = max(1, frame_count)
    texture.image_user.use_auto_refresh = True
    emission = shader.inputs.get("Emission Color") or shader.inputs.get("Emission")
    links.new(texture.outputs["Color"], emission)
    return mat


# ----------------------------------------------------------------- geometry

def _finish(name, mesh_data, into, mat, location, rotation, parent, smooth_faces):
    mesh = bpy.data.meshes.new(name)
    mesh_data.to_mesh(mesh)
    mesh_data.free()
    obj = bpy.data.objects.new(name, mesh)
    into.objects.link(obj)
    obj.location = location
    obj.rotation_euler = rotation
    if parent is not None:
        obj.parent = parent
    if mat is not None:
        mesh.materials.append(mat)
    if smooth_faces:
        for face in mesh.polygons:
            face.use_smooth = True
    return obj


def box(name, size, location, into, mat=None, rotation=(0, 0, 0), parent=None, bevel=0.0):
    """A box of size (x, y, z) centred on location. bevel rounds the edges with a modifier."""
    data = bmesh.new()
    bmesh.ops.create_cube(data, size=1.0)
    for vert in data.verts:
        vert.co = Vector((vert.co.x * size[0], vert.co.y * size[1], vert.co.z * size[2]))
    obj = _finish(name, data, into, mat, location, rotation, parent, False)
    if bevel > 0.0:
        modifier = obj.modifiers.new("round", "BEVEL")
        modifier.width = bevel
        modifier.segments = 3
    return obj


def cylinder(name, radius, height, location, into, mat=None, top_radius=None,
             rotation=(0, 0, 0), parent=None, segments=48):
    """An upright cylinder or cone, centred on location."""
    data = bmesh.new()
    bmesh.ops.create_cone(data, cap_ends=True, segments=segments, radius1=radius,
                          radius2=radius if top_radius is None else top_radius, depth=height)
    return _finish(name, data, into, mat, location, rotation, parent, True)


def panel(name, width, height, location, into, mat=None, rotation=(0, 0, 0), parent=None):
    """A flat rectangle in local XY with UVs from 0 to 1, for screens and pictures."""
    data = bmesh.new()
    half_w, half_h = width / 2.0, height / 2.0
    corners = [(-half_w, -half_h), (half_w, -half_h), (half_w, half_h), (-half_w, half_h)]
    face = data.faces.new([data.verts.new((x, y, 0.0)) for x, y in corners])
    uv_layer = data.loops.layers.uv.new("UVMap")
    for loop, uv in zip(face.loops, [(0, 0), (1, 0), (1, 1), (0, 1)]):
        loop[uv_layer].uv = uv
    return _finish(name, data, into, mat, location, rotation, parent, False)


def pivot(name, location, into, parent=None):
    """An empty to hang parts from: a hinge, a turntable, a character root."""
    obj = bpy.data.objects.new(name, None)
    obj.empty_display_size = 0.02
    into.objects.link(obj)
    obj.location = location
    if parent is not None:
        obj.parent = parent
    return obj


# ----------------------------------------------------------------- lights and cameras

def aim(obj, target):
    """Point an object's -Z axis (camera and light forward) at a world position."""
    direction = Vector(target) - Vector(obj.location)
    obj.rotation_euler = direction.to_track_quat("-Z", "Y").to_euler()


def area_light(name, location, target, watts, size, into, colour="#FFFFFF"):
    data = bpy.data.lights.new(name, "AREA")
    data.energy = watts
    data.size = size
    data.color = srgb(colour)[:3]
    obj = bpy.data.objects.new(name, data)
    into.objects.link(obj)
    obj.location = location
    aim(obj, target)
    return obj


def flat_world(scene, colour="#1B1D22", strength=1.0):
    """A plain coloured sky. Enough ambient light that shadows never go fully black."""
    world = bpy.data.worlds.new("world")
    world.use_nodes = True
    background = world.node_tree.nodes["Background"]
    background.inputs["Color"].default_value = srgb(colour)
    background.inputs["Strength"].default_value = strength
    scene.world = world
    return world


def camera(name, into, lens=35.0):
    data = bpy.data.cameras.new(name)
    data.lens = lens
    data.sensor_width = 36.0
    data.clip_start = 0.01
    data.clip_end = 100.0
    obj = bpy.data.objects.new(name, data)
    into.objects.link(obj)
    return obj


# ----------------------------------------------------------------- render settings

def use_engine(scene, engine, samples):
    """engine is 'eevee' or 'cycles'. Returns the identifier Blender accepted."""
    if engine == "cycles":
        scene.render.engine = "CYCLES"
        scene.cycles.samples = samples
        scene.cycles.use_denoising = True
        print("DEVICE", pick_cycles_device(scene), flush=True)
        return "CYCLES"
    # The EEVEE identifier was BLENDER_EEVEE_NEXT in 4.2 to 4.5 and is BLENDER_EEVEE before and after.
    for identifier in ("BLENDER_EEVEE_NEXT", "BLENDER_EEVEE"):
        try:
            scene.render.engine = identifier
            break
        except TypeError:
            continue
    scene.eevee.taa_render_samples = samples
    if hasattr(scene.eevee, "use_raytracing"):
        scene.eevee.use_raytracing = True      # screen light and reflections on nearby surfaces
    print("DEVICE", "EEVEE uses the system GPU", flush=True)
    return scene.render.engine


def pick_cycles_device(scene):
    """Turn on the GPU for Cycles and say which one. Falls back to CPU, loudly."""
    try:
        prefs = bpy.context.preferences.addons["cycles"].preferences
    except KeyError:
        scene.cycles.device = "CPU"
        return "CPU (Cycles add-on preferences not found)"
    for kind in ("OPTIX", "CUDA", "METAL", "HIP", "ONEAPI"):
        try:
            prefs.compute_device_type = kind
        except TypeError:
            continue                            # this build does not have that backend
        prefs.get_devices()
        chosen = [d for d in prefs.devices if d.type == kind]
        if not chosen:
            continue
        for device in prefs.devices:
            device.use = device.type == kind
        scene.cycles.device = "GPU"
        return kind + " " + ", ".join(d.name for d in chosen)
    scene.cycles.device = "CPU"
    return "CPU (no GPU backend found, expect slow frames)"


def use_output(scene, plan, scale_percent=100):
    scene.render.resolution_x = plan["width"]
    scene.render.resolution_y = plan["height"]
    scene.render.resolution_percentage = scale_percent
    scene.render.fps = plan["fps"]
    scene.frame_start = 0
    scene.frame_end = plan["frames"]
    scene.render.image_settings.file_format = "PNG"
    scene.render.film_transparent = False
    # Colour: AgX keeps bright screens and lamps from clipping to flat white.
    for transform in ("AgX", "Filmic", "Standard"):
        try:
            scene.view_settings.view_transform = transform
            break
        except TypeError:
            continue
