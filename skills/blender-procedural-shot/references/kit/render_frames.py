"""Render a list of frames in this Blender process. Atomic writes: a frame is written to a temporary name and
renamed when complete, so a killed process never leaves a half-written PNG. Frames already on disk are skipped.

blender -b work/scene.blend -P render_frames.py -- OUTDIR 1 5 9 13

Picks the first GPU backend Blender offers (METAL, OPTIX, CUDA, HIP, ONEAPI) and prints which one, because a
silent fall back to CPU makes a render many times slower. Set RENDER_DEVICE=CPU to force the CPU.
"""
import os
import sys
import time
import bpy

argv = sys.argv[sys.argv.index("--") + 1:]
outdir, frames = argv[0], [int(x) for x in argv[1:]]
os.makedirs(outdir, exist_ok=True)
sc = bpy.context.scene

if sc.render.engine == "CYCLES" and os.environ.get("RENDER_DEVICE", "GPU") != "CPU":
    prefs = bpy.context.preferences.addons["cycles"].preferences
    chosen = None
    for backend in ("METAL", "OPTIX", "CUDA", "HIP", "ONEAPI"):
        try:
            prefs.compute_device_type = backend
        except TypeError:
            continue
        prefs.get_devices()
        gpus = [d for d in prefs.devices if d.type == backend]
        if gpus:
            for d in prefs.devices:
                d.use = d.type == backend
            chosen = backend
            break
    sc.cycles.device = "GPU" if chosen else "CPU"
    print("RENDER_DEVICE", chosen or "CPU", flush=True)

for f in frames:
    final = os.path.join(outdir, f"f_{f:04d}.png")
    if os.path.exists(final) and os.path.getsize(final) > 0:
        continue
    t0 = time.time()
    sc.frame_set(f)
    tmp = os.path.join(outdir, f".tmp_{f:04d}.png")
    sc.render.filepath = tmp
    bpy.ops.render.render(write_still=True)
    os.replace(tmp, final)
    print(f"FRAME_DONE {f} {time.time() - t0:.2f}", flush=True)
