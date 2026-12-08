"""Build the example set from numbers: a desk, a plain laptop, a mug, a lamp, books and a toy token.

    blender -b --factory-startup -P build_scene.py -- --plan shots.json --out work/scene.blend [--screen work/screen]

Original example code for the blender-scene-from-code skill. MIT licence.
The origin is the middle of the desk top, so every prop height is its real height above the desk.
"""
import math
import os
import random
import sys

import bpy

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import scene_kit as kit

LID_SIZE = (0.32, 0.22, 0.006)         # a 14 inch class laptop, in metres
SCREEN_SIZE = (0.300, 0.1875)          # 16:10, matches screen.html at 1280 x 800
HINGE_AT = (0.0, 0.16, 0.012)          # back edge of the base, top face


def build_room(into):
    wall = kit.material("wall", "#C9CED6", roughness=0.9)
    floor = kit.material("floor", "#6B5B4B", roughness=0.7)
    kit.box("floor", (6.0, 6.0, 0.1), (0.0, 0.0, -0.79), into, floor)
    kit.box("back_wall", (6.0, 0.1, 3.0), (0.0, 0.95, 0.71), into, wall)


def build_desk(into):
    top = kit.material("desk_top", "#8A5A3B", roughness=0.45)
    steel = kit.material("desk_leg", "#2A2C30", roughness=0.4, metallic=0.9)
    kit.box("desk", (1.40, 0.70, 0.04), (0.0, 0.0, -0.02), into, top, bevel=0.004)
    for side_x in (-0.62, 0.62):
        for side_y in (-0.28, 0.28):
            kit.box("desk_leg", (0.04, 0.04, 0.70), (side_x, side_y, -0.39), into, steel)


def build_laptop(into, screen_dir, frame_count):
    shell = kit.material("laptop_shell", "#B9BDC4", roughness=0.35, metallic=0.9)
    keys = kit.material("laptop_keys", "#16171A", roughness=0.85)
    base = kit.box("laptop_base", (0.32, 0.22, 0.012), (0.0, 0.05, 0.006), into, shell, bevel=0.003)
    kit.box("laptop_keyboard", (0.27, 0.10, 0.001), (0.0, 0.035, 0.0065), into, keys, parent=base)
    kit.box("laptop_trackpad", (0.10, 0.06, 0.0006), (0.0, -0.065, 0.0063), into, keys, parent=base)

    # The lid hangs from a hinge empty. Rotating the hinge about X opens it: 0 is shut, -110 degrees is open.
    hinge = kit.pivot("laptop_hinge", HINGE_AT, into)
    kit.box("laptop_lid", LID_SIZE, (0.0, -LID_SIZE[1] / 2, LID_SIZE[2] / 2), into, shell, parent=hinge, bevel=0.003)
    first = os.path.join(screen_dir, "00000.png") if screen_dir else None
    glass = kit.screen_material("laptop_screen", first, frame_count, strength=1.6)
    # Flipped about X so it faces the keys when shut and its image is upright when open.
    kit.panel("laptop_screen", SCREEN_SIZE[0], SCREEN_SIZE[1], (0.0, -LID_SIZE[1] / 2, -0.0004), into, glass,
              rotation=(math.pi, 0.0, 0.0), parent=hinge)
    return hinge


def build_props(into, rng):
    ceramic = kit.material("mug", "#E9E4DA", roughness=0.25)
    coffee = kit.material("coffee", "#2B1A10", roughness=0.1)
    kit.cylinder("mug", 0.040, 0.090, (-0.33, -0.05, 0.045), into, ceramic)
    kit.cylinder("mug_coffee", 0.036, 0.002, (-0.33, -0.05, 0.0895), into, coffee)

    # Books: the seed decides sizes, colours and the small turn of each one, so every build matches.
    palette = ["#3E6C8F", "#B4553B", "#D9B45B", "#4F7A5A", "#6C4F7A"]
    height = 0.0
    for index in range(3):
        thick = rng.uniform(0.022, 0.034)
        cover = kit.material("book_%d" % index, rng.choice(palette), roughness=0.6)
        kit.box("book_%d" % index, (rng.uniform(0.15, 0.17), rng.uniform(0.21, 0.23), thick),
                (0.42, 0.14, height + thick / 2), into, cover,
                rotation=(0.0, 0.0, math.radians(rng.uniform(-9, 9))), bevel=0.002)
        height += thick

    # A toy token that hops. Its pivot sits at its feet so squash and stretch keep it on the desk.
    rubber = kit.material("token", "#E4572E", roughness=0.35)
    root = kit.pivot("token_root", (0.27, -0.06, 0.0), into)
    kit.box("token", (0.036, 0.036, 0.036), (0.0, 0.0, 0.018), into, rubber, parent=root, bevel=0.006)


def build_lamp(into, lights):
    steel = kit.material("lamp_body", "#2A2C30", roughness=0.4, metallic=0.9)
    bulb = kit.material("lamp_bulb", "#FFFFFF", glow="#FFD9A0", glow_strength=0.0)
    kit.cylinder("lamp_base", 0.07, 0.012, (-0.48, 0.22, 0.006), into, steel)
    kit.cylinder("lamp_arm", 0.008, 0.34, (-0.48, 0.22, 0.18), into, steel)
    kit.cylinder("lamp_shade", 0.085, 0.07, (-0.42, 0.20, 0.36), into, steel, top_radius=0.03)
    kit.cylinder("lamp_bulb", 0.025, 0.02, (-0.42, 0.20, 0.33), into, bulb)
    # The visible bulb does not light the scene enough on its own, so a real light sits under the shade.
    kit.area_light("lamp_light", (-0.42, 0.20, 0.30), (-0.25, 0.05, 0.0), 0.0, 0.10, lights, "#FFD9A0")


def build_lights(lights):
    kit.area_light("key", (-1.2, -1.4, 1.5), (0.0, 0.05, 0.05), 90.0, 1.2, lights, "#FFF1E0")
    kit.area_light("fill", (1.5, -1.0, 0.8), (0.0, 0.05, 0.05), 22.0, 1.6, lights, "#DDE8FF")
    kit.area_light("rim", (0.6, 1.2, 1.2), (0.0, 0.05, 0.05), 45.0, 0.8, lights, "#FFFFFF")


def main():
    args = kit.script_args()
    plan = kit.load_plan(args["plan"])
    scene = kit.empty_scene()
    rng = random.Random(plan["seed"])

    hero, room, lights = kit.collection("hero"), kit.collection("set"), kit.collection("lights")
    kit.flat_world(scene, "#20242B", 0.4)
    build_room(room)
    build_desk(hero)
    build_laptop(hero, args.get("screen"), plan["frames"] + 1)
    build_props(hero, rng)
    build_lamp(hero, lights)
    build_lights(lights)

    kit.use_output(scene, plan)
    out = os.path.abspath(args["out"])
    os.makedirs(os.path.dirname(out), exist_ok=True)
    bpy.ops.wm.save_as_mainfile(filepath=out)
    print("BUILT", len(bpy.data.objects), "objects ->", out, flush=True)


main()
