"""Look for camera jumps inside each shot before rendering. Prints one line per problem.

    blender -b work/anim.blend -P check_cameras.py -- --plan shots.json

A camera can point the same way with Euler angles of 179 and -181 degrees. The picture on each whole
frame is right, but anything that reads between frames (motion blur, frame blending, a GLB player
that interpolates) sees the camera spin a full turn. This check compares the raw keyed values of
neighbouring frames, which is where that kind of flip shows.
Original example code for the blender-scene-from-code skill. MIT licence.
"""
import math
import os
import sys

import bpy

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import scene_kit as kit

MAX_TURN = math.radians(20.0)     # per frame, on any one Euler axis
MAX_MOVE = 0.25                   # metres per frame


def main():
    args = kit.script_args()
    plan = kit.load_plan(args["plan"])
    fps, scene, problems = plan["fps"], bpy.context.scene, 0
    for shot in plan["shots"]:
        cam = bpy.data.objects["cam_" + shot["name"]]
        before = None
        for frame in range(kit.frame_at(shot["start"], fps), kit.frame_at(shot["end"], fps)):
            scene.frame_set(frame)
            now = (tuple(cam.rotation_euler), cam.location.copy())
            if before is not None:
                turn = max(abs(a - b) for a, b in zip(now[0], before[0]))
                move = (now[1] - before[1]).length
                if turn > MAX_TURN:
                    problems += 1
                    print("JUMP %s frame %d: rotation changes %.0f degrees in one frame" % (shot["name"], frame, math.degrees(turn)))
                if move > MAX_MOVE:
                    problems += 1
                    print("JUMP %s frame %d: camera moves %.2f m in one frame" % (shot["name"], frame, move))
            before = now
    print("CAMERAS", "ok" if problems == 0 else "%d problems" % problems, flush=True)
    if problems:
        sys.exit(1)


main()
