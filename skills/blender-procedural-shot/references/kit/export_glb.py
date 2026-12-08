"""Export the subject, its baked animation and the shot camera as one .glb for Subclip's 3D layer.

blender -b work/scene.blend -P export_glb.py -- --out work/shot.glb --collections Bike,Rider --camera FPV
        [--frames 1-720] [--no-draco]

Only the named collections and the camera are exported: Subclip scales the longest side of the file to 2 units,
so a whole landscape would leave the subject tiny. Every frame is sampled (constraints, IK and drivers become
plain keys). Lights, Cycles shading, procedural textures, the ocean modifier's motion, depth of field and motion
blur do not travel in glTF: the GLB is the lighter, real-time version of the shot.
"""
import sys
import bpy

argv = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
opt = lambda k, d=None: argv[argv.index(k) + 1] if k in argv else d
out = opt("--out", "work/shot.glb")
colls = [c for c in opt("--collections", "").split(",") if c]
cam_name = opt("--camera")
sc = bpy.context.scene
if opt("--frames"):
    sc.frame_start, sc.frame_end = (int(x) for x in opt("--frames").split("-"))

for ob in bpy.data.objects:
    ob.select_set(False)
picked = 0
for name in colls:
    for ob in bpy.data.collections[name].all_objects:
        ob.hide_set(False)
        ob.select_set(True)
        picked += 1
if cam_name:
    bpy.data.objects[cam_name].select_set(True)
    picked += 1
sc.frame_set(sc.frame_start)

kw = dict(filepath=out, export_format="GLB", use_selection=True, export_apply=True, export_cameras=True,
          export_lights=False, export_animations=True, export_animation_mode="SCENE",
          export_force_sampling=True, export_draco_mesh_compression_enable="--no-draco" not in argv)
props = bpy.ops.export_scene.gltf.get_rna_type().properties.keys()
if "export_anim_scene_split_object" in props:
    kw["export_anim_scene_split_object"] = False   # one clip for the whole shot, not one per object
bpy.ops.export_scene.gltf(**{k: v for k, v in kw.items() if k in props or k == "filepath"})
print("GLB_EXPORTED", out, "objects", picked, "frames", sc.frame_start, sc.frame_end, flush=True)
