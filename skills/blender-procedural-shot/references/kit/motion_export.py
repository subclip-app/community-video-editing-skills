"""Export per-frame motion data from the baked scene, for the sound design and for any later analysis.

Call from the animation stage after keying (inside Blender):

    from motion_export import export_motion
    export_motion(os.path.join(work_dir, "motion.json"), cam, frames=range(1, 721), fps=24,
                  sources={"rear_axle": "RearSpin", "engine": "EngineBlock"},
                  extra=lambda f, i: {"v": float(v[i]), "wheel_omega": float(v[i] / R)},
                  meta={"knobs_per_rev": 36})

Every frame gets the camera position, its 3x3 rotation (rows), the lens, the world position of each named
source object, and whatever `extra(frame, index)` returns (speeds, angles, distances, flags such as
"inside_tunnel"). The sound script reads only this file, so sound and picture can never drift apart.
"""
import json
import os
import bpy


def export_motion(path, cam, frames, fps, sources=None, extra=None, meta=None):
    sc = bpy.context.scene
    sources = sources or {}
    data_frames = []
    for i, f in enumerate(frames):
        sc.frame_set(f)
        row = {
            "t": round((f - frames[0]) / fps, 5),
            "cam": list(cam.matrix_world.translation),
            "cam_rot": [list(r) for r in cam.matrix_world.to_3x3()],
            "lens": cam.data.lens,
        }
        for key, name in sources.items():
            row[key] = list(bpy.data.objects[name].matrix_world.translation)
        if extra is not None:
            row.update(extra(f, i))
        data_frames.append(row)
    data = {"fps": fps, "frames": data_frames}
    data.update(meta or {})
    os.makedirs(os.path.dirname(os.path.abspath(path)), exist_ok=True)
    with open(path, "w") as fh:
        json.dump(data, fh)
    return len(data_frames)
