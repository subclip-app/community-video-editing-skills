"""Assemble the baked GLB: baked chunk materials, camera-following sky dome + sea disc, rig baked to keys, export.
Usage: Blender -b prepped.blend -P export.py"""
import bpy, os, sys, json, time
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
TEX = os.path.join(HERE, "tex")
OUTGLB = os.path.join(HERE, "bike_scene_baked_raw.glb")
T = {}
t_all = time.time()
sc = bpy.context.scene
chunks = json.load(open(os.path.join(HERE, "chunks.json")))
cams = json.load(open(os.path.join(HERE, "cam_samples.json")))

# ---------------------------------------------------------------- dome UVs = panorama convention
# pano: u = 0.5 + azimuth/2pi (azimuth from +Y towards +X), v = 0.5 + elevation/pi
dm = bpy.data.objects["SkyDome"].data
co = np.empty(len(dm.vertices) * 3); dm.vertices.foreach_get("co", co); co = co.reshape(-1, 3)
vi = np.empty(len(dm.loops), np.int32); dm.loops.foreach_get("vertex_index", vi)
d = co[vi] / np.linalg.norm(co[vi], axis=1, keepdims=True)
u = 0.5 + np.arctan2(d[:, 0], d[:, 1]) / (2 * np.pi)
v = 0.5 + np.arcsin(np.clip(d[:, 2], -1, 1)) / np.pi
ls = np.empty(len(dm.polygons), np.int32); dm.polygons.foreach_get("loop_start", ls)
lt = np.empty(len(dm.polygons), np.int32); dm.polygons.foreach_get("loop_total", lt)
for st, n in zip(ls, lt):
    seg = u[st:st + n]
    polar = np.abs(d[st:st + n, 2]) > 0.9999
    if seg[~polar].size and seg[~polar].max() - seg[~polar].min() > 0.5:
        seg[seg < 0.5] += 1.0
    if polar.any() and (~polar).any():  # pole vertex: use the face's mean azimuth
        seg[polar] = seg[~polar].mean()
    u[st:st + n] = seg
dm.uv_layers["BakeUV"].data.foreach_set("uv", np.stack([u, v], 1).ravel())

# ---------------------------------------------------------------- baked materials
t0 = time.time()
for ch in chunks:
    ob = bpy.data.objects[ch["name"]]
    me = ob.data
    for uv in [u for u in me.uv_layers if u.name != "BakeUV"]:
        me.uv_layers.remove(uv)
    for a in list(me.color_attributes):
        me.color_attributes.remove(a)
    img = bpy.data.images.load(os.path.join(TEX, ch["name"] + ".png"))
    img.colorspace_settings.name = "sRGB"
    m = bpy.data.materials.new("BK_" + ch["name"])
    m.use_nodes = True
    nt = m.node_tree
    bsdf = nt.nodes["Principled BSDF"]
    tx = nt.nodes.new("ShaderNodeTexImage")
    tx.image = img
    nt.links.new(tx.outputs["Color"], bsdf.inputs["Base Color"])
    me.materials.clear()
    me.materials.append(m)
    pi = np.zeros(len(me.polygons), np.int32)
    me.polygons.foreach_set("material_index", pi)
    ob.hide_render = False
    if ch["group"] == "SEA":
        d = ob.modifiers.new("Dec", "DECIMATE")
        d.ratio = 0.15
T["materials_assign"] = round(time.time() - t0, 1)

# ---------------------------------------------------------------- dome + disc follow the camera
t0 = time.time()
dome = bpy.data.objects["SkyDome"]
disc = bpy.data.objects["SeaDisc"]
for c in cams:
    x, y, z = c["pos"]
    dome.location = (x, y, z)
    dome.keyframe_insert("location", frame=c["f"])
    disc.location.x, disc.location.y = x, y
    disc.keyframe_insert("location", frame=c["f"])
for ob in (dome, disc):
    for fc in ob.animation_data.action.fcurves if hasattr(ob.animation_data.action, "fcurves") else []:
        for k in fc.keyframe_points:
            k.interpolation = "LINEAR"
T["dome_disc_keys"] = round(time.time() - t0, 1)

# ---------------------------------------------------------------- bake rig + bike + camera to keys
t0 = time.time()
anim = [o for o in sc.objects if any(c.name in ("Bike", "Rider") for c in o.users_collection) and o.type in ("EMPTY", "ARMATURE")]
anim.append(bpy.data.objects["FPV"])
rig = bpy.data.objects["RiderRig"]
bpy.ops.object.select_all(action="DESELECT")
rig.select_set(True)
bpy.context.view_layer.objects.active = rig
bpy.ops.object.mode_set(mode="POSE")
bpy.ops.pose.select_all(action="SELECT")
bpy.ops.nla.bake(frame_start=1, frame_end=720, step=1, only_selected=True, visual_keying=True, clear_constraints=True,
                 clear_parents=False, use_current_action=True, bake_types={"POSE"})
bpy.ops.object.mode_set(mode="OBJECT")
left = sum(len(pb.constraints) for pb in rig.pose.bones)
print("POSE constraints left", left, flush=True)
# bike empties and the FPV camera are plain keyframed (no constraints or drivers): exported as they are
# drivers on baked objects would fight the keys
for o in anim:
    if o.animation_data:
        for d in list(o.animation_data.drivers):
            o.animation_data.drivers.remove(d)
T["rig_bake"] = round(time.time() - t0, 1)

# ---------------------------------------------------------------- export
t0 = time.time()
sc.frame_set(1)
kw = dict(filepath=OUTGLB, export_format="GLB", use_renderable=True, export_apply=True, export_cameras=True,
          export_lights=True, export_animations=True, export_animation_mode="ACTIONS", export_force_sampling=True,
          export_frame_range=True, export_image_format="JPEG", export_jpeg_quality=86,
          export_draco_mesh_compression_enable=True, export_draco_mesh_compression_level=6,
          export_draco_position_quantization=14, export_draco_normal_quantization=10,
          export_draco_texcoord_quantization=12, export_yup=True)
try:
    bpy.ops.export_scene.gltf(**kw)
except TypeError as e:
    print("EXPORT kw problem", e, flush=True)
    raise
T["export"] = round(time.time() - t0, 1)
T["export_total"] = round(time.time() - t_all, 1)
json.dump(T, open(os.path.join(HERE, "timing_export.json"), "w"), indent=1)
print("EXPORT_DONE", T, os.path.getsize(OUTGLB), flush=True)
