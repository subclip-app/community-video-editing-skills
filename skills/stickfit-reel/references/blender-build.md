# Build the stage in Blender through the MCP, then record it

Everything here runs through the Blender MCP's `execute_blender_code`. No frame is rendered in Blender; the viewport in Rendered shading is the picture and the Subclip recorder is the camera. Measured in our test on 2026-12-10: Blender 5.3, Apple M-series Mac, window 1470x804 points on a Retina screen.

## 1. The stage code

Save this block as a file in the creator's scratch folder (for example `stickfit_stage.py`), then run it from Blender with a small call that sets `PLAN` and `KIT` first:

```python
import json
W = "/path/to/scratch/"                       # where stickfit_stage.py and plan.json live
KIT = "/path/to/stickfit-reel"                # the creator's unzipped kit (uses scripts/rig.py only)
PLAN = json.load(open(W + "plan.json"))       # duration, fps, sides with exercise, params, tempo
exec(open(W + "stickfit_stage.py").read())
bpy.ops.wm.save_as_mainfile(filepath=W + "stickfit.blend")
```

`PLAN["sides"]` uses the same fields as the creator's plan files: `exercise`, `params` (`depth`, `plates` as "light", "medium" or "heavy"), `tempo`, and optional `range` and `offset`. The words, weeks and bars are not built here; they live in the overlay layer.

The code is ours. Its sizes (figure spacing 1.83 m, a 4 degree turn, plate sizes, outline widths, colors) were matched to the creator's example frames. It builds the side-view look; the kit's 3/4 "pearl" look needs real spot lights and shadows and plays much slower in the viewport.

```python
# Subclip test glue for the stickfit-reel skill (our own code).
# Runs INSIDE Blender through the Blender MCP:  exec(open(PATH).read())
# Needs PLAN (dict) and KIT (path to the creator's stickfit-reel folder) defined before exec.
# Builds the side-view "toon" stage: two faceless figures, barbells, spotlight cones, backdrop, camera,
# and keys every frame of both figures from the kit's rig (poses + IK). No frame render.
import importlib
import math
import sys

import bpy
from mathutils import Quaternion, Vector

sys.path.insert(0, KIT + '/scripts')
import rig  # the creator's pose library and 2-bone IK
importlib.reload(rig)

sc = bpy.context.scene
FPS = PLAN.get('fps', 30)
N = int(round(PLAN['duration'] * FPS))
B = rig.BODIES['toon']
SPACING, YAW = 1.83, 4.0
PLATE_SETS = {'light': [(0.175, 0.05)], 'medium': [(0.285, 0.085)] * 2, 'heavy': [(0.285, 0.085)] * 3, 'none': []}


def lin(h):
    h = h.lstrip('#')
    c = [int(h[i:i + 2], 16) / 255 for i in (0, 2, 4)]
    return tuple(x / 12.92 if x <= 0.04045 else ((x + 0.055) / 1.055) ** 2.4 for x in c) + (1.0,)


# ---------------------------------------------------------------- clean slate + settings
for o in list(bpy.data.objects):
    bpy.data.objects.remove(o, do_unlink=True)
for coll in (bpy.data.meshes, bpy.data.materials, bpy.data.cameras, bpy.data.lights, bpy.data.actions):
    for d in list(coll):
        if d.users == 0:
            coll.remove(d)
sc.render.engine = 'BLENDER_EEVEE'
sc.render.resolution_x, sc.render.resolution_y = 1080, 1920
sc.render.fps = FPS
sc.frame_start, sc.frame_end = 1, N
sc.view_settings.view_transform = 'Standard'
sc.view_settings.look = 'None'
sc.eevee.use_shadows = False
w = bpy.data.worlds.get('stage') or bpy.data.worlds.new('stage')
sc.world = w
w.use_nodes = True
w.node_tree.nodes['Background'].inputs[0].default_value = lin('#0b0d11')


# ---------------------------------------------------------------- materials (all emission: fast in the viewport)
def mat_new(name):
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    nt = m.node_tree
    nt.nodes.clear()
    return m, nt, nt.nodes.new('ShaderNodeOutputMaterial')


def flat(name, hexcol, cull=False):
    m, nt, out = mat_new(name)
    e = nt.nodes.new('ShaderNodeEmission')
    e.inputs[0].default_value = lin(hexcol)
    nt.links.new(e.outputs[0], out.inputs[0])
    m.use_backface_culling = cull
    return m


def pill_shade(name):
    """bright centre, greyer toward the silhouette: reads as a rounded white pill"""
    m, nt, out = mat_new(name)
    lw = nt.nodes.new('ShaderNodeLayerWeight')
    lw.inputs[0].default_value = 0.45
    r = nt.nodes.new('ShaderNodeValToRGB')
    els = r.color_ramp.elements
    els[0].position, els[0].color = 0.0, (0.97, 0.97, 0.97, 1)
    els[1].position, els[1].color = 1.0, (0.33, 0.33, 0.34, 1)
    mid = els.new(0.55)
    mid.color = (0.80, 0.80, 0.81, 1)
    nt.links.new(lw.outputs['Facing'], r.inputs[0])
    e = nt.nodes.new('ShaderNodeEmission')
    nt.links.new(r.outputs[0], e.inputs[0])
    nt.links.new(e.outputs[0], out.inputs[0])
    return m


def beam(name, a_bottom, a_top):
    """see-through light cone: alpha fades from the floor up (Generated Z)"""
    m, nt, out = mat_new(name)
    m.surface_render_method = 'BLENDED'
    tc = nt.nodes.new('ShaderNodeTexCoord')
    sep = nt.nodes.new('ShaderNodeSeparateXYZ')
    nt.links.new(tc.outputs['Generated'], sep.inputs[0])
    mr = nt.nodes.new('ShaderNodeMapRange')
    nt.links.new(sep.outputs['Z'], mr.inputs[0])
    mr.inputs[3].default_value, mr.inputs[4].default_value = a_bottom, a_top
    tr = nt.nodes.new('ShaderNodeBsdfTransparent')
    e = nt.nodes.new('ShaderNodeEmission')
    e.inputs[0].default_value = (1, 1, 1, 1)
    mix = nt.nodes.new('ShaderNodeMixShader')
    nt.links.new(mr.outputs[0], mix.inputs[0])
    nt.links.new(tr.outputs[0], mix.inputs[1])
    nt.links.new(e.outputs[0], mix.inputs[2])
    nt.links.new(mix.outputs[0], out.inputs[0])
    return m


BODY = pill_shade('body')
EDGE = flat('edge', '#4a4d54', cull=True)
PLATE = flat('plate', '#1b1d22')
PLATE_EDGE = flat('plate_edge', '#63666e', cull=True)
HUB = flat('hub', '#c9cbd2')
BAR = flat('bar', '#3a3d44')
POLE = flat('pole', '#4a4c52')


# ---------------------------------------------------------------- meshes
def obj(name, verts, faces, mat, smooth=True):
    me = bpy.data.meshes.new(name)
    me.from_pydata(verts, [], faces)
    me.validate()
    for p in me.polygons:
        p.use_smooth = smooth
    me.materials.append(mat)
    ob = bpy.data.objects.new(name, me)
    sc.collection.objects.link(ob)
    ob.rotation_mode = 'QUATERNION'
    return ob


def revolve(profile, seg=32):
    """profile [(r, z)] bottom to top, revolved around +Z (quads, poles closed by tiny radius)"""
    v, f = [], []
    for r, z in profile:
        for i in range(seg):
            a = 2 * math.pi * i / seg
            v.append((r * math.cos(a), r * math.sin(a), z))
    for k in range(len(profile) - 1):
        for i in range(seg):
            a, b = k * seg + i, k * seg + (i + 1) % seg
            f.append((a, b, b + seg, a + seg))
    return v, f


def capsule(name, length, r, mat, rings=8):
    prof = [(max(1e-4, r * math.cos(-math.pi / 2 + math.pi / 2 * i / rings)), r * math.sin(-math.pi / 2 + math.pi / 2 * i / rings)) for i in range(rings + 1)]
    prof += [(max(1e-4, r * math.cos(math.pi / 2 * i / rings)), length + r * math.sin(math.pi / 2 * i / rings)) for i in range(1, rings + 1)]
    return obj(name, *revolve(prof), mat)


def outline(ob, mat, t):
    ob.data.materials.append(mat)
    mod = ob.modifiers.new('outline', 'SOLIDIFY')
    mod.thickness, mod.offset, mod.use_flip_normals, mod.use_rim = t, 1.0, True, False
    mod.material_offset = len(ob.data.materials) - 1


def plate_disc(name, r, t, mat):
    prof = [(1e-4, -t / 2), (r * 0.97, -t / 2), (r, -t / 2 + t * 0.2), (r, t / 2 - t * 0.2), (r * 0.97, t / 2), (1e-4, t / 2)]
    v, f = revolve(prof, 48)
    return obj(name, [(x, z, y) for x, y, z in v], f, mat)   # axis along Y (the bar)


def place(side_index, loc, quat=None):
    """figure space -> world: shift the side left/right and turn it by YAW"""
    n = len(PLAN['sides'])
    x0 = (side_index - (n - 1) / 2) * SPACING
    q = Quaternion((0, 0, 1), math.radians(YAW))
    L = q @ Vector(loc) + Vector((x0, 0, 0))
    return L, (q @ Quaternion(quat) if quat is not None else q)


# ---------------------------------------------------------------- stage: backdrop, cones, floor pools, camera
bd = obj('backdrop', [(-12, 0, -8), (12, 0, -8), (12, 0, 12), (-12, 0, 12)], [(0, 1, 2, 3)], flat('bd', '#0b0d11'), False)
m, nt, out = mat_new('backdrop_glow')
tc = nt.nodes.new('ShaderNodeTexCoord')
mp = nt.nodes.new('ShaderNodeMapping')
mp.inputs['Location'].default_value = (0, 0, -0.14)
mp.inputs['Scale'].default_value = (1 / 7.0, 1, 1 / 8.5)
g = nt.nodes.new('ShaderNodeTexGradient')
g.gradient_type = 'SPHERICAL'
cr = nt.nodes.new('ShaderNodeValToRGB')
cr.color_ramp.elements[0].color = lin('#0b0d11')
cr.color_ramp.elements[1].color = lin('#191a20')
e = nt.nodes.new('ShaderNodeEmission')
nt.links.new(tc.outputs['Object'], mp.inputs[0])
nt.links.new(mp.outputs[0], g.inputs[0])
nt.links.new(g.outputs[0], cr.inputs[0])
nt.links.new(cr.outputs[0], e.inputs[0])
nt.links.new(e.outputs[0], out.inputs[0])
bd.data.materials[0] = m
bd.location = (0, 9, 0)

for i, side in enumerate(PLAN['sides']):
    x0 = (i - (len(PLAN['sides']) - 1) / 2) * SPACING
    cone = obj(f'cone{i}', [(-0.88, 0, 0), (0.88, 0, 0), (0.12, 0, 1.76), (-0.12, 0, 1.76)], [(0, 1, 2, 3)],
               beam(f'cone{i}', 0.07, 0.025), False)
    cone.location = (x0, 0.45, 0)
    pv = [(0, 0, 0)] + [(0.7 * math.cos(2 * math.pi * k / 64), 0.7 * math.sin(2 * math.pi * k / 64), 0) for k in range(64)]
    pool = obj(f'pool{i}', pv, [(0, k + 1, (k + 1) % 64 + 1) for k in range(64)], beam(f'pool{i}', 0.035, 0.035), False)
    pool.location = (x0, 0.0, 0.001)

cd = bpy.data.cameras.new('cam')
cam = bpy.data.objects.new('cam', cd)
sc.collection.objects.link(cam)
sc.camera = cam
cam.location = (0, -7.0, 0.74)
cam.rotation_mode = 'QUATERNION'
cam.rotation_quaternion = (Vector((0, 0, 0.74)) - cam.location).to_track_quat('-Z', 'Y')
cd.sensor_fit, cd.sensor_width = 'AUTO', 36
cd.lens = 262 * 7.0 * 36 / 1920   # about 262 px per metre at the figures in a 1080x1920 frame
cd.passepartout_alpha = 1.0

# ---------------------------------------------------------------- figures + props
KEYS = []   # (object, [(loc, quat) per frame])
for i, side in enumerate(PLAN['sides']):
    ex = rig.EXERCISES[side['exercise']]
    prm = dict(side.get('params', {}))
    if isinstance(prm.get('plates'), str):
        prm['plates'] = [list(p) for p in PLATE_SETS[prm['plates']]]
    tempo, rng, off = side['tempo'], side.get('range', [0, 1]), side.get('offset', 0.0)
    parts, frames, prop_frames, prop = None, [], [], None
    for f in range(N):
        a = rig.amount(f / FPS, tempo, off, rng)
        pose = ex(a, prm, B)
        segs = rig.segments(rig.solve(pose, B), B, 'toon')
        if parts is None:
            parts = []
            for s in segs:
                if s[0] == 'capsule':
                    length = float(((s[3] - s[2]) ** 2).sum() ** 0.5)
                    ob = capsule(f'{i}_{s[1]}', length, s[4], BODY)
                else:
                    ob = obj(f'{i}_{s[1]}', *revolve([(max(1e-4, math.cos(-math.pi / 2 + math.pi * k / 16)), math.sin(-math.pi / 2 + math.pi * k / 16)) for k in range(17)]), BODY)
                    ob.scale = tuple(s[4])
                outline(ob, EDGE, 0.019)
                parts.append(ob)
            frames = [[] for _ in parts]
        for k, s in enumerate(segs):
            loc, quat, _ = rig.part_transform(s)
            frames[k].append(place(i, loc, quat))
        for pr in pose.get('props', []):
            if pr['type'] == 'barbell':
                prop_frames.append(place(i, pr['centre']))
                prop = pr
    for ob, fr in zip(parts, frames):
        KEYS.append((ob, fr))
    if prop is not None:
        root = bpy.data.objects.new(f'barbell{i}', None)
        sc.collection.objects.link(root)
        root.rotation_mode = 'QUATERNION'
        plates = prm.get('plates') or [list(p) for p in PLATE_SETS['light']]
        inner, gap = 0.46, 0.012
        length = sum(t + gap for _, t in plates) + 0.01
        bar = capsule(f'bar{i}', length, 0.016, BAR, 3)
        bar.rotation_quaternion = Quaternion((1, 0, 0), math.radians(90))
        bar.location = (0, -inner + 0.005, 0)
        kids = [bar]
        y = inner
        for j, (r, t) in enumerate(plates):
            d = plate_disc(f'plate{i}_{j}', r, t, PLATE)
            d.location = (0, -(y + t / 2), 0)
            outline(d, PLATE_EDGE, 0.026)
            kids.append(d)
            y += t + gap
        hub = plate_disc(f'hub{i}', 0.044, 0.02, HUB)
        hub.location = (0, -(y + 0.004), 0)
        kids.append(hub)
        if len(plates) > 1:   # fan the stack so three plates read from the side
            y_out = inner + sum(t + gap for _, t in plates[:-1]) + plates[-1][1] / 2
            pivot, qz = Vector((0, -y_out, 0)), Quaternion((0, 0, 1), math.radians(24))
            for ob in kids:
                ob.location = pivot + qz @ (Vector(ob.location) - pivot)
                ob.rotation_quaternion = qz @ ob.rotation_quaternion
        for ob in kids:
            ob.parent = root
        KEYS.append((root, prop_frames))
    if side['exercise'] not in rig.CENTER and side['exercise'] not in rig.FRONT_VIEW:
        a_, _ = place(i, (-0.075, 0.30, 0.0))
        pole = capsule(f'pole{i}', 1.70, 0.007, POLE, 2)
        pole.location = a_

# ---------------------------------------------------------------- keys: one per frame per part
for ob, fr in KEYS:
    ob.animation_data_clear()
    for f, (L, Q) in enumerate(fr):
        ob.location = L
        ob.rotation_quaternion = Q
        ob.keyframe_insert('location', frame=f + 1)
        ob.keyframe_insert('rotation_quaternion', frame=f + 1)
sc.frame_set(1)
result = {'frames': N, 'animated': len(KEYS), 'objects': len(bpy.data.objects)}
```

What it does, in order: clears the scene and sets 1080x1920, EEVEE, Standard view transform and shadows off; makes emission-only materials (a pill shade that goes from white in the middle to grey at the silhouette, flat dark plates, a light hub, a see-through cone that fades upward); adds the backdrop with its glow, one cone and floor pool per side and the camera at 7 m, 0.74 m high; asks the kit's rig for every part of every figure on every frame (pose, IK, then one capsule or sphere per segment) and keys location and rotation per frame; adds each barbell as one keyed empty with its plates as children. 480 frames for two figures built in 1.6 s.

## 2. Viewport setup

```python
import bpy
win = bpy.context.window_manager.windows[0]
area = [a for a in win.screen.areas if a.type == "VIEW_3D"][0]
region = [r for r in area.regions if r.type == "WINDOW"][0]
space = area.spaces.active
space.shading.type = "RENDERED"
space.overlay.show_overlays = False
space.show_gizmo = False
space.region_3d.view_perspective = "CAMERA"
with bpy.context.temp_override(window=win, area=area, region=region, screen=win.screen):
    bpy.ops.screen.screen_full_area(use_hide_panels=True)
win = bpy.context.window_manager.windows[0]
area = [a for a in win.screen.areas if a.type == "VIEW_3D"][0]
region = [r for r in area.regions if r.type == "WINDOW"][0]
with bpy.context.temp_override(window=win, area=area, region=region, screen=win.screen):
    bpy.ops.view3d.view_center_camera()
result = {"ok": True}
```

The first screenshot after switching to Rendered can be black while shaders compile; take it again after a second. The portrait camera frame sits in the middle of the landscape window with black on both sides (passepartout 1.0).

## 3. Playback probe

```python
import bpy, time
sc = bpy.context.scene
sc.sync_mode = "NONE"
LOG = []
bpy.app.driver_namespace["probe_log"] = LOG
def probe():
    LOG.append((time.time(), sc.frame_current))
    return None if len(LOG) > 20 else 0.5
sc.frame_set(1)
win = bpy.context.window_manager.windows[0]
area = [a for a in win.screen.areas if a.type == "VIEW_3D"][0]
with bpy.context.temp_override(window=win, area=area, screen=win.screen):
    bpy.ops.screen.animation_play()
bpy.app.timers.register(probe, first_interval=0.5)
result = {"playing": win.screen.is_animation_playing}
```

Wait about 11 s, then read `probe_log`, work out frames per second between samples and stop with `animation_cancel(restore_frame=False)` in the same kind of override. Our stage played a steady 29.5 to 30 fps. Our first try passed no `screen` to the override: the call returned FINISHED but nothing played. Always pass `screen` and check `is_animation_playing`.

## 4. Record at half speed

```python
import bpy
sc = bpy.context.scene
sc.render.fps = 15          # half speed for a 30 fps plan; every frame is drawn
sc.sync_mode = "NONE"
sc.frame_set(1)
def stop_at_end():
    scene = bpy.context.scene
    w = bpy.context.window_manager.windows[0]
    if scene.frame_current >= scene.frame_end or not w.screen.is_animation_playing:
        if w.screen.is_animation_playing:
            a = [a for a in w.screen.areas if a.type == "VIEW_3D"][0]
            with bpy.context.temp_override(window=w, area=a, screen=w.screen):
                bpy.ops.screen.animation_cancel(restore_frame=False)
            scene.frame_set(scene.frame_end)
        return None
    return 0.01
bpy.app.driver_namespace["stop_at_end"] = stop_at_end
result = {"ready": True}
```

Then: `start_recording` on the Blender window, wait about 2 s on frame 1, and start playback:

```python
import bpy
win = bpy.context.window_manager.windows[0]
area = [a for a in win.screen.areas if a.type == "VIEW_3D"][0]
bpy.context.scene.frame_set(1)
with bpy.context.temp_override(window=win, area=area, screen=win.screen):
    bpy.ops.screen.animation_play()
bpy.app.timers.register(bpy.app.driver_namespace["stop_at_end"], first_interval=0.2)
result = {"playing": win.screen.is_animation_playing}
```

Poll `scene.frame_current` until it equals the last frame, wait a second, `stop_recording`, set `scene.render.fps = 30` again and save.

What we measured: 480 frames played in 31.95 s while recording, a steady 15 fps. The take was 46.9 s long with motion from 6.49 s to 38.49 s (the recorder starts a few seconds before the first frame moves). Trim to that range with `playbackRate: 2` for exactly 16 s.

## 5. Framing the take on a 9:16 canvas

The take is the whole window (2498x1534 pixels in our test) with the portrait camera frame in its middle and the window's title bar on top. On a 1080x1920 canvas, `fitMode: "cover"` scales by height and already shows almost exactly the camera frame's width. `sourceZoom: 1.05` with `focusY: 1` pushes the title bar out of the top. Our first try used `cropLeft`/`cropRight` of about 0.34 each with cover: the crop is applied before the cover scaling, so the picture zoomed in about four times. Reset the crops to 0 if that happens.

## 6. When you are done

Save the .blend next to the plan, put the scene back to 30 fps, and quit Blender only if you opened it for this job.
