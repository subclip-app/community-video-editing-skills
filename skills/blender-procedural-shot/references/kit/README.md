# The kit

Reusable modules for a procedural Blender shot. Nothing here knows about bikes or waves: the example in [../example-ice-wave-ride](../example-ice-wave-ride/README.md) shows one scene built on top of it.

Copy this folder next to your stage scripts. Modules that run inside Blender import `bpy` and `mathutils`; `render_chunks.py` and `motion_sound.py` run in a normal Python 3 (`motion_sound.py` needs numpy and scipy).

| File | Runs in | Use |
| --- | --- | --- |
| `shot_build.py` | Blender | `blender -b --factory-startup -P shot_build.py -- --stages-dir STAGES --out work/scene.blend [--only 1,2] [--fps 24 --frames 720]`. Runs `sNN_*.py` in order, each `build()` returns a small report dict. Sets `scene["work_dir"]` to the folder of the output. |
| `path_curve.py` | Blender | `CurvaturePath.from_curvature(kappa, s_min, s_max)` or `CurvaturePath.from_points(points, heights=None)`; `eval`, `frame`, `to_world`, `to_path`; `SpeedProfile([(0, 5.0), (8, 7.5)])` (time, speed keys) with `s(t)` and `v(t)`. |
| `rolling.py` | anywhere (numpy) | `wheel_angle`, `steered_wheel_angle`, `geared_angle`, `chain_travel`, `sprocket_pitch_radius`, `lean_from_curvature`, `bank_from_curvature`, `steer_from_curvature`, `heading_follow`, `foot_phase`, `contact_slip_mm`. |
| `ik_locks.py` | Blender | `add_lock`, `add_pole`, `ik_chain`, `fit_pole_angle`, `lock_gap_mm`. |
| `camera_beats.py` | Blender | `hermite_keys`, `follow_camera` (beats in path coordinates), `orbit_camera` (turntables), `bank_roll`, `fpv_jitter`, `make_camera`, `key_camera`. |
| `mesh_kit.py` | Blender | `collection`, `mesh_obj`, `empty`, `parent_keep`, `MeshBuilder`, `tube`, `lathe`, `box`, `toothed_ring`, `new_mat`, `principled`, `NodeHelper`, `hash_noise1`, `fbm1`, `smoothstep`. |
| `checks.py` | Blender | `blender -b work/scene.blend -P checks.py -- checks.json [--stills work/checks/closeup]`. Framing, rolling slip, IK gaps, attachment drift, camera clearance, close-up renders. Prints one `CHECKS` JSON line, exits 1 on a failure. |
| `render_frames.py` | Blender | Called by `render_chunks.py`: renders listed frames with atomic writes and GPU selection. |
| `render_chunks.py` | Python 3 | `python3 render_chunks.py --blend work/scene.blend --frames 1-720 [--step 4] [--chunk 30] [--out work/frames] [--dry-run]`. Resumable. |
| `motion_export.py` | Blender | `export_motion(path, cam, frames, fps, sources, extra, meta)` writes `motion.json`. |
| `motion_sound.py` | Python 3 + numpy, scipy | `Motion`, layers `rolling`, `periodic`, `wind`, `proximity_whoosh`, `ambience`, `scatter_events`, `reverb`, then `master`, `write_wav`, `report`. |
| `export_glb.py` | Blender | `blender -b work/scene.blend -P export_glb.py -- --out work/shot.glb --collections Subject,Character --camera ShotCam`. |

Tested with Blender 5.3.0 on macOS (Apple M2, Metal). The renderer also tries OptiX, CUDA, HIP and oneAPI, in that order, and prints which one it used.
