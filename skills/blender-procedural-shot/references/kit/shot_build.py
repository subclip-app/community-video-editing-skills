"""One build script for a staged scene: runs every stage in order and saves the .blend.

blender -b --factory-startup -P shot_build.py -- --stages-dir path/to/stages --out work/scene.blend
        [--only 1,2,4] [--fps 24 --frames 720]

A stage is a Python file named sNN_<name>.py in the stages folder with a build() function that returns a
small dict for the report (counts, sizes, checks). Stages run in file-name order in one fresh, empty scene,
so the whole shot rebuilds from code in seconds. The kit folder and the stages folder are both on sys.path.

Typical stages (rename and replace freely):
  s01_environment   terrain, ground, set dressing
  s02_sky_light     world, sun, sea or atmosphere
  s03_set_piece     the hero element of the place (a wave, a bridge, a canyon arch, a stage)
  s04_subject       the vehicle, product, creature or machine, with its moving parts as named pivots
  s05_character     a rider, driver or operator, rigged, with IK locks to the subject
  s06_animation     path motion, mechanics from distance, camera beats, motion data for sound
  s07_render        engine, samples, colour, motion blur, output
"""
import importlib
import json
import os
import sys
import time

import bpy

KIT = os.path.dirname(os.path.abspath(__file__))


def main():
    argv = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
    opt = lambda k, d=None: argv[argv.index(k) + 1] if k in argv else d
    stages_dir = os.path.abspath(opt("--stages-dir", os.getcwd()))
    out = os.path.abspath(opt("--out", "work/scene.blend"))
    only = [int(x) for x in opt("--only").split(",")] if opt("--only") else None
    for p in (KIT, stages_dir):
        if p not in sys.path:
            sys.path.insert(0, p)
    stages = sorted(f[:-3] for f in os.listdir(stages_dir) if f[0] == "s" and f[1:3].isdigit() and f.endswith(".py"))
    bpy.ops.wm.read_factory_settings(use_empty=True)
    bpy.context.preferences.edit.keyframe_new_interpolation_type = "LINEAR"
    sc = bpy.context.scene
    sc.render.fps = int(opt("--fps", 24))
    sc.frame_start, sc.frame_end = 1, int(opt("--frames", 720))
    sc["work_dir"] = os.path.dirname(out)
    os.makedirs(os.path.dirname(out), exist_ok=True)
    report = {}
    for name in stages:
        if only and int(name[1:3]) not in only:
            continue
        t0 = time.time()
        mod = importlib.import_module(name)
        report[name] = mod.build()
        report[name + "_sec"] = round(time.time() - t0, 1)
        print("STAGE", name, report[name], report[name + "_sec"], "s", flush=True)
    bpy.ops.wm.save_as_mainfile(filepath=out, compress=False)
    print("BUILD_REPORT", json.dumps(report, default=str))


main()
