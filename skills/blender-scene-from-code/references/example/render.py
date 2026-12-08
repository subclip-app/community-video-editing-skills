"""Render stills at chosen film times, or a range of frames, each with its shot's camera.

    blender -b work/anim.blend -P render.py -- --plan shots.json --out work/stills --times 0.2,3.4,5.6 --scale 50 --samples 16
    blender -b work/anim.blend -P render.py -- --plan shots.json --out work/frames --range 0,6 --scale 34 --samples 8

Options: --engine eevee (default) or cycles, --step N (every Nth frame of a range).
Original example code for the blender-scene-from-code skill. MIT licence.
"""
import os
import sys
import time

import bpy

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import scene_kit as kit


def mean_difference(path_a, path_b):
    """Average pixel change between two renders, 0 to 255. Near 0 means nothing moved."""
    import numpy
    pixels = []
    for path in (path_a, path_b):
        image = bpy.data.images.load(path)
        data = numpy.empty(image.size[0] * image.size[1] * 4, dtype=numpy.float32)
        image.pixels.foreach_get(data)
        pixels.append(data)
        bpy.data.images.remove(image)
    if pixels[0].shape != pixels[1].shape:
        return float("nan")
    return float(numpy.abs(pixels[0] - pixels[1]).mean() * 255.0)


def main():
    args = kit.script_args()
    plan = kit.load_plan(args["plan"])
    fps = plan["fps"]
    scene = bpy.context.scene
    kit.use_output(scene, plan, int(args.get("scale", 50)))
    kit.use_engine(scene, args.get("engine", "eevee"), int(args.get("samples", 16)))
    out = os.path.abspath(args["out"])
    os.makedirs(out, exist_ok=True)

    jobs = []                                               # (frame, file name)
    if "times" in args:
        for text in args["times"].split(","):
            frame = min(kit.frame_at(float(text), fps), plan["frames"] - 1)
            shot = kit.shot_at(plan, frame / fps)
            jobs.append((frame, "t%06.2f_%s.png" % (frame / fps, shot["name"])))
    else:
        start, end = (float(x) for x in args.get("range", "0,%s" % plan["duration"]).split(","))
        last = min(kit.frame_at(end, fps), plan["frames"]) - 1          # the end time itself is not a frame
        for frame in range(kit.frame_at(start, fps), last + 1, int(args.get("step", 1))):
            jobs.append((frame, "%05d.png" % frame))

    began, written = time.time(), []
    for frame, name in jobs:
        shot = kit.shot_at(plan, frame / fps)
        scene.camera = bpy.data.objects["cam_" + shot["name"]]
        scene.frame_set(frame)
        scene.render.filepath = os.path.join(out, name)
        bpy.ops.render.render(write_still=True)
        written.append(scene.render.filepath)
        print("FRAME %d t=%.2f shot=%s %.1fs" % (frame, frame / fps, shot["name"], time.time() - began), flush=True)

    if "times" in args:
        for a, b in zip(written, written[1:]):
            print("DIFF %s -> %s: %.2f" % (os.path.basename(a), os.path.basename(b), mean_difference(a, b)), flush=True)
    print("RENDERED", len(written), "files ->", out, flush=True)


main()
