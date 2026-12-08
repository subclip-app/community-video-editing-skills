"""Stage 2: ocean (Ocean modifier), far sea, sea stacks, procedural sunset sky and sun."""
import math
import random
import numpy as np
import bpy
from mathutils import Vector
from common import collection, mesh_obj, new_mat, to_world, path_frame, SEA_Z, NFRAMES, FPS, MeshBuilder

SUN_AZ = math.radians(38.0)    # from +X towards +Y: sea side, ahead of the rider
SUN_EL = math.radians(5.0)


def sun_dir():
    return Vector((math.cos(SUN_AZ) * math.cos(SUN_EL), math.sin(SUN_AZ) * math.cos(SUN_EL), math.sin(SUN_EL)))


def sea_material():
    m, h = new_mat("Sea")
    out = h.n("ShaderNodeOutputMaterial")
    b = h.n("ShaderNodeBsdfPrincipled")
    b.inputs["Base Color"].default_value = (0.004, 0.018, 0.022, 1)
    b.inputs["Roughness"].default_value = 0.06
    b.inputs["IOR"].default_value = 1.33
    b.inputs["Subsurface Weight"].default_value = 0.0
    foam = h.n("ShaderNodeAttribute", attribute_name="foam")
    fr = h.n("ShaderNodeMapRange")
    fr.inputs[1].default_value = 0.25
    fr.inputs[2].default_value = 0.9
    h.l(foam.outputs["Fac"], fr.inputs[0])
    tc = h.n("ShaderNodeTexCoord")
    nz = h.n("ShaderNodeTexNoise", i_Scale=3.0, i_Detail=6.0)
    h.l(tc.outputs["Object"], nz.inputs["Vector"])
    fm = h.n("ShaderNodeMath", operation="MULTIPLY")
    h.l(fr.outputs[0], fm.inputs[0])
    h.l(nz.outputs["Fac"], fm.inputs[1])
    foamb = h.n("ShaderNodeBsdfPrincipled")
    foamb.inputs["Base Color"].default_value = (0.75, 0.8, 0.8, 1)
    foamb.inputs["Roughness"].default_value = 0.7
    mix = h.n("ShaderNodeMixShader")
    h.l(fm.outputs[0], mix.inputs[0])
    h.l(b.outputs[0], mix.inputs[1])
    h.l(foamb.outputs[0], mix.inputs[2])
    bump = h.n("ShaderNodeBump", i_Strength=0.15, i_Distance=0.05)
    nz2 = h.n("ShaderNodeTexNoise", i_Scale=1.5, i_Detail=8.0)
    h.l(tc.outputs["Object"], nz2.inputs["Vector"])
    h.l(nz2.outputs["Fac"], bump.inputs["Height"])
    h.l(bump.outputs["Normal"], b.inputs["Normal"])
    h.l(mix.outputs[0], out.inputs["Surface"])
    return m


def build_ocean(coll, mat):
    me = bpy.data.meshes.new("OceanMesh")
    ob = bpy.data.objects.new("Ocean", me)
    coll.objects.link(ob)
    mod = ob.modifiers.new("Ocean", "OCEAN")
    mod.geometry_mode = "GENERATE"
    mod.resolution = 14
    try:
        mod.viewport_resolution = 6
    except AttributeError:
        pass
    mod.spatial_size = 60
    mod.repeat_x = 7
    mod.repeat_y = 7
    mod.wave_scale = 0.6
    mod.choppiness = 1.1
    mod.wind_velocity = 9.0
    mod.wave_alignment = 0.4
    mod.wave_direction = math.radians(200)
    mod.use_normals = True
    mod.use_foam = True
    mod.foam_layer_name = "foam"
    mod.foam_coverage = 0.25
    mod.random_seed = 4
    mod.time = 0.0
    mod.keyframe_insert("time", frame=1)
    mod.time = NFRAMES / FPS
    mod.keyframe_insert("time", frame=NFRAMES + 1)
    me.materials.append(mat)
    ob.visible_shadow = False   # low sun: crests must not shade the land
    # generated grid spans [0, size*spatial*repeat]; centre it on the sea side of the ride
    span = mod.spatial_size * mod.repeat_x
    c = to_world(np.array([110.0]), np.array([60.0]), np.array([0.0]))[0]
    ob.location = (c[0] - span / 2, c[1] - span / 2, SEA_Z)
    ob.scale = (1, 1, 1)
    return ob


def build_far_sea(coll, mat):
    R = 6000.0
    verts = [(-R, -R, SEA_Z - 0.05), (R, -R, SEA_Z - 0.05), (R, R, SEA_Z - 0.05), (-R, R, SEA_Z - 0.05)]
    ob = mesh_obj("FarSea", verts, [[0, 1, 2, 3]], coll, mat=mat)
    ob.visible_shadow = False
    return ob


def build_sea_stacks(coll):
    random.seed(31)
    bmat = bpy.data.materials["Basalt"]
    mb = MeshBuilder()
    colvar = []
    stacks = [(132, 34, 4.0, 17), (178, 52, 5.5, 24), (214, 27, 3.0, 12), (252, 64, 6.0, 28), (40, 70, 5.0, 20)]
    for (s, d, rad, H) in stacks:
        c = to_world(np.array([float(s)]), np.array([float(d)]), np.array([0.0]))[0]
        hr = 0.55
        dx, dy = math.sqrt(3) * hr, 1.5 * hr
        for iy in range(-12, 13):
            for ix in range(-12, 13):
                x = ix * dx + (dx / 2 if iy % 2 else 0)
                y = iy * dy
                r = math.hypot(x, y)
                if r > rad * random.uniform(0.85, 1.15):
                    continue
                top = H * (1 - (r / rad) ** 2 * 0.55) * random.uniform(0.8, 1.05)
                if random.random() < 0.15:
                    top *= random.uniform(0.4, 0.8)
                vs, fs = [], []
                for k in range(6):
                    a = math.radians(30) + k * math.pi / 3
                    ox, oy = math.cos(a) * hr * 0.92, math.sin(a) * hr * 0.92
                    vs.append((c[0] + x + ox, c[1] + y + oy, SEA_Z - 3))
                for k in range(6):
                    a = math.radians(30) + k * math.pi / 3
                    ox, oy = math.cos(a) * hr * 0.92, math.sin(a) * hr * 0.92
                    vs.append((c[0] + x + ox, c[1] + y + oy, top - 0.05))
                for k in range(6):
                    a = math.radians(30) + k * math.pi / 3
                    ox, oy = math.cos(a) * hr * 0.8, math.sin(a) * hr * 0.8
                    vs.append((c[0] + x + ox, c[1] + y + oy, top))
                for k in range(6):
                    k2 = (k + 1) % 6
                    fs.append([k, k2, 6 + k2, 6 + k])
                    fs.append([6 + k, 6 + k2, 12 + k2, 12 + k])
                fs.append([12 + k for k in range(6)])
                mb.add(vs, fs)
                colvar += [random.random()] * 18
    ob = mb.build("SeaStacks", coll, [bmat])
    a = ob.data.attributes.new("colvar", "FLOAT", "POINT")
    a.data.foreach_set("value", np.array(colvar, np.float32))
    return ob


def build_world():
    w = bpy.data.worlds.new("SunsetSky")
    bpy.context.scene.world = w
    w.use_nodes = True
    nt = w.node_tree
    nt.nodes.clear()
    out = nt.nodes.new("ShaderNodeOutputWorld")
    rot = math.atan2(sun_dir().x, sun_dir().y)  # sky texture: rotation measured from +Y towards +X (verified by probe)
    skies = []
    for disc in (False, True):
        sk = nt.nodes.new("ShaderNodeTexSky")
        sk.sky_type = "MULTIPLE_SCATTERING"
        sk.sun_elevation = SUN_EL
        sk.sun_rotation = rot
        sk.altitude = 30.0
        sk.air_density = 1.0
        sk.aerosol_density = 2.0
        sk.ozone_density = 1.0
        sk.sun_disc = disc
        sk.sun_size = math.radians(1.2)
        sk.sun_intensity = 0.25
        skies.append(sk)
    bg_light = nt.nodes.new("ShaderNodeBackground")
    bg_light.inputs["Strength"].default_value = 0.35
    bg_cam = nt.nodes.new("ShaderNodeBackground")
    bg_cam.inputs["Strength"].default_value = 0.3
    nt.links.new(skies[0].outputs["Color"], bg_light.inputs["Color"])
    nt.links.new(skies[1].outputs["Color"], bg_cam.inputs["Color"])
    lp = nt.nodes.new("ShaderNodeLightPath")
    mix = nt.nodes.new("ShaderNodeMixShader")
    nt.links.new(lp.outputs["Is Camera Ray"], mix.inputs[0])
    nt.links.new(bg_light.outputs[0], mix.inputs[1])
    nt.links.new(bg_cam.outputs[0], mix.inputs[2])
    nt.links.new(mix.outputs[0], out.inputs["Surface"])
    return w, rot


def build_sun(coll):
    ld = bpy.data.lights.new("Sun", "SUN")
    ld.energy = 6.5
    ld.color = (1.0, 0.45, 0.2)
    ld.angle = math.radians(0.9)
    ob = bpy.data.objects.new("Sun", ld)
    coll.objects.link(ob)
    d = sun_dir()
    ob.rotation_euler = (-d).to_track_quat("-Z", "Y").to_euler()
    # cool fill from the open sky opposite the sun (the sky texture does most of this)
    return ob


def build():
    coll = collection("SeaSky")
    sm = sea_material()
    ocean = build_ocean(coll, sm)
    far = build_far_sea(coll, sm)
    stacks = build_sea_stacks(coll)
    w, rot = build_world()
    sun = build_sun(coll)
    return {"ocean": ocean.name, "stacks_faces": len(stacks.data.polygons), "sky_rot_deg": math.degrees(rot)}
