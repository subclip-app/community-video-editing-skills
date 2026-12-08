"""Prepare a bake-ready copy: camera samples, applied ocean/subsurf, static scenery split into s-chunks,
per-chunk single-user materials with bake target images, BakeUV maps, sky dome and far-sea disc.
Usage: Blender -b work.blend -P prep.py"""
import bpy, bmesh, sys, os, json, time, math
import numpy as np
from mathutils import Vector
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, ROOT)
from common import world_to_path, SEA_Z

T = {}
t_all = time.time()
sc = bpy.context.scene
cam = bpy.data.objects["FPV"]

# ---------------------------------------------------------------- camera samples
t0 = time.time()
ocean = bpy.data.objects["Ocean"]
ocean.modifiers["Ocean"].show_viewport = False
ice = bpy.data.objects["IceWave"]
ice.modifiers["Subsurf"].show_viewport = False
camrec = []
for f in range(1, 721):
    sc.frame_set(f)
    m = cam.matrix_world
    camrec.append({"f": f, "pos": list(m.translation), "lens": cam.data.lens})
P = np.array([c["pos"] for c in camrec])
cs, cd = world_to_path(P[:, 0], P[:, 1])
for c, s in zip(camrec, cs):
    c["s"] = float(s)
json.dump(camrec, open(os.path.join(HERE, "cam_samples.json"), "w"))
T["camera_samples"] = round(time.time() - t0, 1)
print("CAM s range", cs.min(), cs.max(), "z", P[:, 2].min(), P[:, 2].max(), "lens", min(c["lens"] for c in camrec), max(c["lens"] for c in camrec), flush=True)


def frame_for_s(s_target):
    i = int(np.argmin(np.abs(cs - s_target)))
    return i + 1


def bake_ready(ob):
    ob.data = ob.data  # noop


# ---------------------------------------------------------------- apply ocean (frame 360) and ice subsurf
t0 = time.time()
sc.frame_set(360)
mod = ocean.modifiers["Ocean"]
mod.show_viewport = True
mod.viewport_resolution = 10
dg = bpy.context.evaluated_depsgraph_get()
me = bpy.data.meshes.new_from_object(ocean.evaluated_get(dg), preserve_all_data_layers=True, depsgraph=dg)
ocean.modifiers.remove(mod)
if ocean.animation_data:
    ocean.animation_data_clear()
old = ocean.data
ocean.data = me
me.materials.clear()
me.materials.append(bpy.data.materials["Sea"])
print("OCEAN faces", len(me.polygons), flush=True)
ice.modifiers["Subsurf"].show_viewport = True
ice.modifiers["Subsurf"].levels = ice.modifiers["Subsurf"].render_levels
dg = bpy.context.evaluated_depsgraph_get()
me = bpy.data.meshes.new_from_object(ice.evaluated_get(dg), preserve_all_data_layers=True, depsgraph=dg)
ice.modifiers.remove(ice.modifiers["Subsurf"])
ice.data = me
print("ICE faces", len(me.polygons), flush=True)
T["apply_ocean_ice"] = round(time.time() - t0, 1)

# decimate ice (before bake so the bake matches the shipped geometry)
t0 = time.time()
for name, ratio in (("IceWave", 0.5), ("Icicles", 0.6)):
    ob = bpy.data.objects[name]
    d = ob.modifiers.new("Dec", "DECIMATE")
    d.ratio = ratio
    dg = bpy.context.evaluated_depsgraph_get()
    me = bpy.data.meshes.new_from_object(ob.evaluated_get(dg), preserve_all_data_layers=True, depsgraph=dg)
    ob.modifiers.remove(d)
    ob.data = me
    print("DECIMATED", name, len(me.polygons), flush=True)
T["decimate_ice"] = round(time.time() - t0, 1)

# ---------------------------------------------------------------- chunking
t0 = time.time()
s0, s1 = float(cs.min()), float(cs.max())
step = 25.0
inner = list(np.arange(s0 + step, s1, step))
EDGES = {
    "ROCK": [-1e9] + inner + [s1 + 40.0, 1e9],
    "PATH": [-1e9] + inner + [s1 + 40.0, 1e9],
    "ICE": [-1e9] + inner + [1e9],
    "SEA": [-1e9] + list(np.arange(s0 + 50.0, s1, 50.0)) + [1e9],
}
GROUPS = {
    "ROCK": ["BasaltColumns", "Rubble", "Grass", "SeaStacks"],
    "PATH": ["WetPath"],
    "ICE": ["IceWave", "Icicles"],
    "SEA": ["Ocean"],
}
coll = bpy.data.collections.new("Baked")
sc.collection.children.link(coll)
chunks = []


def face_s(ob):
    me = ob.data
    n = len(me.polygons)
    c = np.empty(n * 3)
    me.polygons.foreach_get("center", c)
    c = c.reshape(-1, 3)
    mw = np.array(ob.matrix_world)
    w = c @ mw[:3, :3].T + mw[:3, 3]
    s, d = world_to_path(w[:, 0], w[:, 1])
    return s


def split_copy(ob, keep_mask, name):
    me = ob.data.copy()
    bm = bmesh.new()
    bm.from_mesh(me)
    bm.faces.ensure_lookup_table()
    dele = [f for f, k in zip(bm.faces, keep_mask) if not k]
    bmesh.ops.delete(bm, geom=dele, context="FACES")
    bm.to_mesh(me)
    bm.free()
    nob = bpy.data.objects.new(name, me)
    nob.matrix_world = ob.matrix_world.copy()
    coll.objects.link(nob)
    return nob


for g, names in GROUPS.items():
    edges = EDGES[g]
    parts = {i: [] for i in range(len(edges) - 1)}
    for nm in names:
        ob = bpy.data.objects[nm]
        fs = face_s(ob)
        idx = np.clip(np.searchsorted(edges, fs, side="right") - 1, 0, len(edges) - 2)
        for i in range(len(edges) - 1):
            mask = idx == i
            if mask.sum() == 0:
                continue
            parts[i].append(split_copy(ob, mask, f"{g}_{i:02d}_{nm}"))
    for i, obs in parts.items():
        if not obs:
            continue
        # join
        bpy.ops.object.select_all(action="DESELECT")
        for o in obs:
            o.select_set(True)
        bpy.context.view_layer.objects.active = obs[0]
        if len(obs) > 1:
            bpy.ops.object.join()
        j = bpy.context.view_layer.objects.active
        j.name = f"{g}_{i:02d}"
        j.data.name = j.name
        lo, hi = edges[i], edges[i + 1]
        frame = frame_for_s(max(lo, s0) - 10.0) if lo > -1e8 else 1
        if lo > s1:
            frame = 720
        res = {"ROCK": 2048, "PATH": 1024, "ICE": 2048, "SEA": 2048}[g]
        chunks.append({"name": j.name, "group": g, "lo": float(lo), "hi": float(hi), "frame": int(frame), "res": res,
                       "faces": len(j.data.polygons)})
        print("CHUNK", chunks[-1], flush=True)
# hide sources
for names in GROUPS.values():
    for nm in names:
        o = bpy.data.objects[nm]
        o.hide_render = True
        o.hide_viewport = True
T["chunking"] = round(time.time() - t0, 1)

# ---------------------------------------------------------------- UVs
t0 = time.time()
for ch in chunks:
    ob = bpy.data.objects[ch["name"]]
    me = ob.data
    uv = me.uv_layers.new(name="BakeUV")
    me.uv_layers.active = uv
    if ch["group"] == "PATH":
        n = len(me.loops)
        vi = np.empty(n, np.int32)
        me.loops.foreach_get("vertex_index", vi)
        co = np.empty(len(me.vertices) * 3)
        me.vertices.foreach_get("co", co)
        co = co.reshape(-1, 3)
        mw = np.array(ob.matrix_world)
        wco = co @ mw[:3, :3].T + mw[:3, 3]
        vs, vd = world_to_path(wco[:, 0], wco[:, 1])
        vs, vd = vs[vi], vd[vi]
        u = (vd - vd.min()) / max(1e-6, vd.max() - vd.min())
        v = (vs - vs.min()) / max(1e-6, vs.max() - vs.min())
        uv.data.foreach_set("uv", np.stack([0.004 + 0.992 * u, 0.004 + 0.992 * v], 1).ravel())
        continue
    if ch["group"] == "SEA":
        n = len(me.loops)
        vi = np.empty(n, np.int32)
        me.loops.foreach_get("vertex_index", vi)
        co = np.empty(len(me.vertices) * 3)
        me.vertices.foreach_get("co", co)
        co = co.reshape(-1, 3)[vi]
        mn, mx = co.min(0), co.max(0)
        span = max(mx[0] - mn[0], mx[1] - mn[1])
        u = (co[:, 0] - mn[0]) / span
        v = (co[:, 1] - mn[1]) / span
        uv.data.foreach_set("uv", np.stack([u, v], 1).ravel())
        continue
    bpy.ops.object.select_all(action="DESELECT")
    ob.select_set(True)
    bpy.context.view_layer.objects.active = ob
    bpy.ops.object.mode_set(mode="EDIT")
    bpy.ops.mesh.select_all(action="SELECT")
    bpy.ops.uv.smart_project(angle_limit=math.radians(66), island_margin=0.002, area_weight=0.0, correct_aspect=True, scale_to_bounds=False)
    bpy.ops.uv.select_all(action="SELECT")
    try:
        bpy.ops.uv.pack_islands(udim_source="CLOSEST_UDIM", rotate=True, margin_method="FRACTION", margin=0.0015, shape_method="AABB")
    except Exception as e:
        print("PACK fallback", e, flush=True)
        bpy.ops.uv.pack_islands(rotate=True, margin=0.0015)
    bpy.ops.object.mode_set(mode="OBJECT")
    uv = me.uv_layers["BakeUV"]
    uvc = np.empty(len(me.loops) * 2); uv.data.foreach_get("uv", uvc); uvc = uvc.reshape(-1, 2)
    ls = np.empty(len(me.polygons), np.int32); me.polygons.foreach_get("loop_start", ls)
    lt = np.empty(len(me.polygons), np.int32); me.polygons.foreach_get("loop_total", lt)
    area = 0.0
    for k in range(1, lt.max() - 1):
        m = lt > k + 1
        a, b, c = uvc[ls[m]], uvc[ls[m] + k], uvc[ls[m] + k + 1]
        area += np.abs(np.cross(b - a, c - a)).sum() / 2
    ch["uv_coverage"] = round(float(area), 3)
    print("UV", ch["name"], ch["uv_coverage"], flush=True)
T["uv_unwrap"] = round(time.time() - t0, 1)

# ---------------------------------------------------------------- materials + bake images
t0 = time.time()
for ch in chunks:
    ob = bpy.data.objects[ch["name"]]
    wres = ch["res"] // 2 if ch["group"] == "PATH" else ch["res"]
    hres = ch["res"] * 2 if ch["group"] == "PATH" else ch["res"]
    ch["size"] = [wres, hres]
    img = bpy.data.images.new("BK_" + ch["name"], wres, hres, alpha=False, float_buffer=True)
    for i, slot in enumerate(ob.material_slots):
        if not slot.material:
            continue
        m = slot.material.copy()
        m.name = f"{slot.material.name}__{ch['name']}"
        ob.material_slots[i].material = m if slot.link == "OBJECT" else m
        ob.data.materials[i] = m
        nt = m.node_tree
        n = nt.nodes.new("ShaderNodeTexImage")
        n.name = "BakeTarget"
        n.image = img
        for x in nt.nodes:
            x.select = False
        n.select = True
        nt.nodes.active = n
T["materials"] = round(time.time() - t0, 1)

# ---------------------------------------------------------------- sky dome + far-sea disc
t0 = time.time()
w = sc.world.node_tree
skycam = w.nodes["Sky Texture.001"]
bpy.ops.mesh.primitive_uv_sphere_add(segments=128, ring_count=64, radius=900.0, location=(0, 0, 0))
dome = bpy.context.active_object
dome.name = "SkyDome"
dome.data.name = "SkyDome"
for c in dome.users_collection:
    c.objects.unlink(dome)
coll.objects.link(dome)
bm = bmesh.new(); bm.from_mesh(dome.data)
bmesh.ops.reverse_faces(bm, faces=bm.faces[:])
bm.to_mesh(dome.data); bm.free()
dome.data.uv_layers[0].name = "BakeUV"
md = bpy.data.materials.new("SkyDomeMat")
md.use_nodes = True
nt = md.node_tree
nt.nodes.clear()
o = nt.nodes.new("ShaderNodeOutputMaterial")
em = nt.nodes.new("ShaderNodeEmission")
em.inputs["Strength"].default_value = 0.3
sk = nt.nodes.new("ShaderNodeTexSky")
for k in ("sky_type", "sun_elevation", "sun_rotation", "altitude", "air_density", "aerosol_density", "ozone_density", "sun_disc", "sun_size", "sun_intensity", "ground_albedo"):
    try:
        setattr(sk, k, getattr(skycam, k))
    except Exception as e:
        print("skyattr", k, e)
tc = nt.nodes.new("ShaderNodeTexCoord")
nv = nt.nodes.new("ShaderNodeVectorMath"); nv.operation = "NORMALIZE"
nt.links.new(tc.outputs["Object"], nv.inputs[0])
print("SKYNODE_IN",[i.name for i in sk.inputs]); nt.links.new(nv.outputs[0], sk.inputs[0])
nt.links.new(sk.outputs["Color"], em.inputs["Color"])
nt.links.new(em.outputs[0], o.inputs["Surface"])
img = bpy.data.images.new("BK_SkyDome", 4096, 2048, alpha=False, float_buffer=True)
n = nt.nodes.new("ShaderNodeTexImage"); n.name = "BakeTarget"; n.image = img; nt.nodes.active = n
dome.data.materials.append(md)
dome.visible_shadow = False
dome.hide_render = True  # only shown for its own bake
chunks.append({"name": "SkyDome", "group": "SKY", "frame": 360, "res": 4096, "faces": len(dome.data.polygons)})

# far-sea disc (follows the camera in x,y)
bpy.ops.mesh.primitive_circle_add(vertices=256, radius=900.0, fill_type="TRIFAN", location=(0, 0, SEA_Z - 0.05))
disc = bpy.context.active_object
disc.name = "SeaDisc"; disc.data.name = "SeaDisc"
for c in disc.users_collection:
    c.objects.unlink(disc)
coll.objects.link(disc)
me = disc.data
uv = me.uv_layers.new(name="BakeUV")
n = len(me.loops); vi = np.empty(n, np.int32); me.loops.foreach_get("vertex_index", vi)
co = np.empty(len(me.vertices) * 3); me.vertices.foreach_get("co", co); co = co.reshape(-1, 3)[vi]
uv.data.foreach_set("uv", np.stack([(co[:, 0] + 900) / 1800, (co[:, 1] + 900) / 1800], 1).ravel())
ms = bpy.data.materials["Sea"].copy(); ms.name = "Sea__SeaDisc"
img = bpy.data.images.new("BK_SeaDisc", 2048, 2048, alpha=False, float_buffer=True)
n = ms.node_tree.nodes.new("ShaderNodeTexImage"); n.name = "BakeTarget"; n.image = img; ms.node_tree.nodes.active = n
me.materials.append(ms)
disc.visible_shadow = False
disc.hide_render = True
chunks.append({"name": "SeaDisc", "group": "SEADISC", "frame": 360, "res": 2048, "faces": len(me.polygons)})
bpy.data.objects["FarSea"].hide_render = True
bpy.data.objects["FarSea"].hide_viewport = True
T["dome_disc"] = round(time.time() - t0, 1)

json.dump(chunks, open(os.path.join(HERE, "chunks.json"), "w"), indent=1)
T["prep_total"] = round(time.time() - t_all, 1)
json.dump(T, open(os.path.join(HERE, "timing_prep.json"), "w"), indent=1)
bpy.ops.wm.save_as_mainfile(filepath=os.path.join(HERE, "prepped.blend"), compress=False)
print("PREP_DONE", T, flush=True)
