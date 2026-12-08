"""Bake every camera move and every moving part from the shot list, one key per frame.

    blender -b work/scene.blend -P animate.py -- --plan shots.json --out work/anim.blend

Original example code for the blender-scene-from-code skill. MIT licence.
Each moving thing is a plain function of film time. The loop at the bottom asks every function
for its value on every frame and writes it down, so any frame can be rendered alone, in any order.
"""
import math
import os
import sys

import bpy
from mathutils import Vector

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import scene_kit as kit


def lid_angle(t, events):
    """Hinge rotation in radians: shut until the lid_open event, then eased open to 110 degrees."""
    start, end = events["lid_open"]
    return math.radians(-110.0) * kit.smooth(kit.progress(t, start, end))


def lamp_level(t, events):
    """0 to 1. A quick ramp instead of a switch so the change reads on a single still."""
    start, end = events["lamp_on"]
    return kit.smooth(kit.progress(t, start, end))


def token_pose(t, events, hop_time=0.34, hop_height=0.07):
    """Height above the desk and vertical stretch of the token. Each hop: crouch, arc, land."""
    for start in events["hops"]:
        if start - 0.12 <= t < start:                       # crouch before the jump
            return 0.0, 1.0 - 0.25 * kit.progress(t, start - 0.12, start)
        if start <= t <= start + hop_time:                  # in the air
            u = (t - start) / hop_time
            return hop_height * 4.0 * u * (1.0 - u), 1.0 + 0.18 * math.sin(u * math.pi)
        if start + hop_time < t <= start + hop_time + 0.2:  # landing squash that settles
            u = kit.progress(t, start + hop_time, start + hop_time + 0.2)
            return 0.0, 1.0 - 0.22 * (1.0 - u) * math.cos(u * 6.0)
    return 0.0, 1.0


def camera_state(shot, t):
    """Position and aim point for a shot at film time t."""
    u = kit.smooth(kit.progress(t, shot["start"], shot["end"]))
    return kit.lerp3(shot["from"], shot["to"], u), kit.lerp3(shot["look_from"], shot["look_to"], u)


def main():
    args = kit.script_args()
    plan = kit.load_plan(args["plan"])
    fps, events = plan["fps"], plan["events"]
    scene, objects = bpy.context.scene, bpy.data.objects
    # New keys are linear, so nothing eases a second time between baked frames.
    bpy.context.preferences.edit.keyframe_new_interpolation_type = "LINEAR"

    hinge, token = objects["laptop_hinge"], objects["token_root"]
    lamp = objects["lamp_light"].data
    bulb = bpy.data.materials["lamp_bulb"].node_tree.nodes["Principled BSDF"].inputs["Emission Strength"]

    for frame in range(0, plan["frames"] + 1):
        t = frame / fps
        hinge.rotation_euler = (lid_angle(t, events), 0.0, 0.0)
        hinge.keyframe_insert("rotation_euler", frame=frame)
        height, stretch = token_pose(t, events)
        side = 1.0 / math.sqrt(stretch)                     # keep the volume: thinner when taller
        token.location.z = height
        token.scale = (side, side, stretch)
        token.keyframe_insert("location", frame=frame)
        token.keyframe_insert("scale", frame=frame)
        level = lamp_level(t, events)
        lamp.energy = 18.0 * level
        lamp.keyframe_insert("energy", frame=frame)
        bulb.default_value = 12.0 * level
        bulb.keyframe_insert("default_value", frame=frame)

    # One camera per shot. Each is keyed only inside its own shot.
    cameras = kit.collection("cameras")
    scene.timeline_markers.clear()
    for shot in plan["shots"]:
        cam = kit.camera("cam_" + shot["name"], cameras, shot["lens"])
        cam.data.dof.use_dof = True
        cam.data.dof.aperture_fstop = shot["fstop"]
        first, last = kit.frame_at(shot["start"], fps), kit.frame_at(shot["end"], fps)
        previous = None
        # Keyed one frame past each end, so motion blur at a cut reads this camera's own move.
        for frame in range(max(0, first - 1), last + 1):
            t = max(shot["start"], min(frame / fps, shot["end"] - 1e-4))
            scene.frame_set(frame)                          # so the focus target is where it will be
            position, look = camera_state(shot, t)
            cam.location = position
            turn = (look - position).to_track_quat("-Z", "Y")
            cam.rotation_euler = turn.to_euler("XYZ", previous) if previous else turn.to_euler("XYZ")
            previous = cam.rotation_euler.copy()
            focus = objects[shot["focus"]].matrix_world.translation
            cam.data.dof.focus_distance = max(0.05, (focus - position).dot((look - position).normalized()))
            cam.keyframe_insert("location", frame=frame)
            cam.keyframe_insert("rotation_euler", frame=frame)
            cam.data.dof.keyframe_insert("focus_distance", frame=frame)
        # A marker bound to the camera makes a plain "blender -b file -a" cut at the right frame too.
        marker = scene.timeline_markers.new(shot["name"], frame=first)
        marker.camera = cam
        print("SHOT", shot["name"], "frames", first, "to", last - 1, flush=True)

    scene.camera = objects["cam_" + plan["shots"][0]["name"]]
    scene.frame_set(0)
    out = os.path.abspath(args["out"])
    bpy.ops.wm.save_as_mainfile(filepath=out)
    print("BAKED", plan["frames"] + 1, "frames ->", out, flush=True)


main()
