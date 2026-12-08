"""Export the hero objects, their baked animation and the shot cameras as one self-contained .glb.

    blender -b work/anim.blend -P export_glb.py -- --plan shots.json --out work/desk.glb [--collection hero] [--poster 5.0] [--no-draco]

Original example code for the blender-scene-from-code skill. MIT licence.
What goes in: meshes with modifiers applied, object animation sampled on every frame as one clip,
the cameras, base colours. What stays behind: lights, light and material animation, depth of field,
and the moving screen (glTF keeps one image, so --poster picks the film second it shows).
"""
import os
import sys

import bpy

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import scene_kit as kit


def main():
    args = kit.script_args()
    plan = kit.load_plan(args["plan"])
    scene = bpy.context.scene
    scene.frame_set(kit.frame_at(float(args.get("poster", plan["duration"] - 0.5)), plan["fps"]))

    # Select by data, not by clicking: the chosen collection plus every camera.
    chosen = set(bpy.data.collections[args.get("collection", "hero")].all_objects)
    chosen.update(obj for obj in scene.objects if obj.type == "CAMERA")
    for obj in scene.objects:
        obj.select_set(obj in chosen)

    out = os.path.abspath(args["out"])
    os.makedirs(os.path.dirname(out), exist_ok=True)
    bpy.ops.export_scene.gltf(
        filepath=out,
        export_format="GLB",                 # one binary file, textures inside
        use_selection=True,
        export_apply=True,                   # bevels and other modifiers become real geometry
        export_cameras=True,
        export_lights=False,                 # Blender light units wash out most viewers
        export_yup=True,
        export_animations=True,
        export_animation_mode="SCENE",       # one clip for the whole timeline ...
        export_anim_scene_split_object=False,  # ... instead of one clip per object
        export_force_sampling=True,          # a key on every frame, whatever drove the motion
        export_frame_range=True,
        export_draco_mesh_compression_enable="no-draco" not in args,
    )
    print("EXPORTED", len(chosen), "objects ->", out, "%.1f KB" % (os.path.getsize(out) / 1024.0), flush=True)


main()
