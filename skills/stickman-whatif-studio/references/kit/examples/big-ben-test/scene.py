# Big Ben Runs on Pennies: the Subclip test scene (about 17 s, 10 shots).
# Two sets 1000 m apart: A = the clock room with the pendulum and the penny stack, B = a golden street under the tower.
# Every cut and event is tied to a spoken word (T.at), read from timing.json made from Subclip's transcript.
from studio import *
import math

A, B = V(0, 0, 0), V(1000, 0, 0)

# ====================================================================== A: the clock room
BRICK = M("#b5654a", "brick", scale=0.8)
box((10, 8, 0.2), A + V(0, 0, -0.2), M("#7a5432", "planks", scale=0.5), bevel=0, name="floor")
box((10, 0.3, 7.5), A + V(0, 3.0, 0), BRICK, bevel=0, name="wall_back")
box((0.3, 8, 7.5), A + V(-4.6, 0, 0), BRICK, bevel=0, name="wall_left")
box((0.3, 8, 7.5), A + V(4.6, 0, 0), BRICK, bevel=0, name="wall_right")
box((10, 0.32, 0.3), A + V(0, 2.84, 0), M("#3d2a1a", "wood"), bevel=0.02, name="skirting")
# the back of a clock dial: a big glowing glass disc with dark hour marks, seen from inside the tower
DIAL = A + V(-2.0, 2.8, 4.3)
cyl(1.9, 0.12, DIAL, M("#fff1c9", "glow", emit=2.2), axis="Y", seg=64, origin="center", name="dial")
cyl(2.05, 0.1, DIAL + V(0, 0.05, 0), M("#2e3238", "metal"), axis="Y", seg=64, origin="center", name="dial_ring")
for k in range(12):
    a = math.radians(k * 30)
    box((0.1, 0.05, 0.35), DIAL + V(1.55 * math.sin(a), -0.08, 1.55 * math.cos(a)), M("#26221e"), bevel=0, rot=(0, -k * 30, 0), name="mark")
light("AREA", DIAL + V(0, -1.2, 0), energy=260, color=(1.0, 0.9, 0.7), radius=2.5, reach=10, rot=(90, 0, 0))
# brass gears on the back wall that turn all the time
gears = []
for k, (gx, gz, r) in enumerate(((1.7, 4.8, 0.7), (2.9, 4.2, 0.45), (2.4, 5.7, 0.35))):
    g = cyl(r, 0.12, A + V(gx, 2.7, gz), M("#d4a23c", "gold"), axis="Y", seg=24, origin="center", name=f"gear{k}")
    gears.append(g)
    key_move(g, 0, 18, rot=(0, (1 if k % 2 else -1) * 70 / r, 0), kind="linear")
window(A + V(-4.45, 0.2, 2.2), w=1.4, h=1.8, rot=90, lit=True)
light("AREA", A + V(-3.4, 0.2, 2.6), energy=380, color=(1.0, 0.85, 0.6), radius=1.8, reach=12, rot=(90, 0, -90))
shelf(A + V(3.4, 2.6, 0), w=1.6, h=2.2)
table(A + V(-2.6, 1.2, 0), w=1.6, d=0.8)
crate(A + V(-3.6, -1.6, 0), s=0.6, rot=15); barrel(A + V(3.6, -1.0, 0))
light("AREA", A + V(0, -1.0, 6.5), energy=700, color=(1.0, 0.93, 0.82), radius=4.0, reach=14)
light("POINT", A + V(0.9, -0.6, 2.4), energy=45, color=(1.0, 0.75, 0.45), radius=0.2, reach=5)

# the pendulum: pivot high up, a brass rod, an iron bob, a small tray of pennies on the rod
PIV = A + V(0.9, 1.0, 6.2)
BRASS = M("#d4a23c", "gold")
TRAY_Z = 1.35
parts = [cyl(0.045, 6.2 - 0.7, A + V(0.9, 1.0, 0.7), BRASS, seg=12, name="rod"),
         cyl(0.5, 0.22, A + V(0.9, 1.0, 0.7), M("#3a3d44", "metal", rough=0.35), axis="Y", seg=48, origin="center", name="bob"),
         cyl(0.53, 0.08, A + V(0.9, 0.96, 0.7), BRASS, axis="Y", seg=48, origin="center", name="bob_rim"),
         box((0.42, 0.42, 0.04), A + V(0.9, 1.0, TRAY_Z), BRASS, bevel=0.01, name="tray")]
COIN = M("#b87333", "metal", rough=0.3)   # old copper pennies
for k in range(5):
    parts.append(cyl(0.1, 0.028, A + V(0.9 + 0.01 * (k % 2), 1.0, TRAY_Z + 0.04 + 0.03 * k), COIN, seg=24, name="penny"))
hook_coin = cyl(0.1, 0.028, A + V(0.9, 1.0, TRAY_Z + 0.04 + 0.03 * 5), COIN, seg=24, name="penny_hook")
end_coin = cyl(0.1, 0.028, A + V(0.91, 1.0, TRAY_Z + 0.04 + 0.03 * 6), COIN, seg=24, name="penny_end")
parts += [hook_coin, end_coin]
cyl(0.25, 0.3, PIV + V(0, 0, -0.15), M("#2e3238", "metal"), axis="Y", seg=24, origin="center", name="pivot")
box((3.0, 0.4, 0.3), PIV + V(0, 0, 0.1), M("#3d2a1a", "wood"), bevel=0.02, name="beam")
pend = group(parts, "pendulum", at=PIV)
pop_in(hook_coin, 0.55, 0.3)
pop_in(end_coin, T.at("penny", after=16.5) - 0.05, 0.3)

# swing: about one swing a second (a 2 s period), a little quicker after "faster"
FAST = T.at("faster")
end_f = fr(T.dur) + 2
ph = 0.0
for f in range(1, end_f + 1):
    t = (f - 1) / FPS
    hz = 0.5 if t < FAST else 0.62
    ph += 2 * math.pi * hz / FPS
    pend.rotation_euler = (0, math.radians(5) * math.sin(ph + 0.8), 0); pend.keyframe_insert("rotation_euler", frame=f)

keeper = char("keeper", A + V(-0.25, 0.8, 0), face=1)
keeper.expr(0, "determined"); keeper.gesture(0, 0.9, "reach"); keeper.expr(0.9, "smug")
keeper.gesture(T.at("Each") - 0.1, T.at("faster"), "hold"); keeper.expr(T.at("Each"), "grin"); keeper.say(T.at("Yes") , T.at("Each") + 0.2)
keeper.gesture(T.at("someone"), T.at("penny", after=16.5) + 0.1, "reach"); keeper.expr(T.at("penny", after=16.5), "happy")
keeper.gag(T.at("penny", after=16.5) + 0.05, T.dur + 1, "sparkle")
tour_a = char("tourist", A + V(2.6, -0.6, 0), face=-1)
tour_a.expr(0, "worried"); tour_a.expr(T.at("You", after=6), "shocked"); tour_a.say(T.at("You", after=6), T.at("pennies", after=7))
tour_a.gesture(T.at("You", after=6), T.at("Each"), "shrug"); tour_a.gag(T.at("pennies", after=7) - 0.2, T.at("Each") + 0.5, "question")

# ====================================================================== B: the street under the tower
terrain(B, size=(140, 140), hills=0.3)
road(B + V(-60, 0, 0), B + V(60, 0, 0), w=6, color="#8a8378", kind="cobble")
TW = B + V(0, 16, 0)
STONE = M("#d8c39a", "stone", scale=1.2)
box((6, 6, 26), TW, STONE, bevel=0.05, name="tower")
for z in (6, 12, 18):
    box((6.3, 6.3, 0.35), TW + V(0, 0, z), M("#c2ab80", "stone"), bevel=0.03, name="band")
box((6.8, 6.8, 7), TW + V(0, 0, 26), M("#e3cfa4", "stone"), bevel=0.05, name="clock_stage")
FACE = TW + V(0, -3.45, 29.5)
cyl(2.3, 0.15, FACE, M("#2e3238", "metal"), axis="Y", seg=64, origin="center", name="face_ring")
cyl(2.05, 0.18, FACE + V(0, -0.04, 0), M("#fff6dc", "glow", emit=1.2), axis="Y", seg=64, origin="center", name="face")
for k in range(12):
    a = math.radians(k * 30)
    box((0.12, 0.05, 0.4), FACE + V(1.7 * math.sin(a), -0.15, 1.7 * math.cos(a)), M("#1c1c20"), bevel=0, rot=(0, k * 30, 0), name="mark")
hour = group([box((0.14, 0.05, 1.1), FACE + V(0, -0.2, 0), M("#1c1c20"), bevel=0, name="hour")], "hour_hand", at=FACE)
minute = group([box((0.09, 0.05, 1.7), FACE + V(0, -0.24, 0), M("#1c1c20"), bevel=0, name="minute")], "minute_hand", at=FACE)
hour.rotation_euler = (0, math.radians(120), 0); minute.rotation_euler = (0, math.radians(-10), 0)
key_move(minute, 0, 18, rot=(0, 40, 0), kind="linear")
ball(0.22, FACE + V(0, -0.3, 0), M("#d4a23c", "gold"), name="hub")
cone(4.4, 11, TW + V(0, 0, 33), M("#3c4a5e", "paint"), seg=4, name="spire")
ball(0.45, TW + V(0, 0, 44), M("#d4a23c", "gold"), name="finial")
house_row(B + V(-44, 18, 0), n=7, seed=4, floors=(2, 3))
house_row(B + V(7, 18, 0), n=7, seed=9, floors=(2, 3))
house_row(B + V(40, -14, 0), n=8, seed=12, facing=180, floors=(2, 3))
for x in (-12, -4, 4, 12):
    lamp_post(B + V(x, 4, 0), lit=False)
bench(B + V(-7, 5, 0)); bench(B + V(8, 5, 0))
for x in (-20, -15, 15, 20):
    tree(B + V(x, 8, 0), kind="round", h=5, seed=x + 50)
flag(B + V(-9, 9, 0), h=4, color="#c0392b", color2="#f4f1ea")
scatter(B + V(0, 7, 0), size=(60, 6), n=300, avoid=[(B.x - 3.5, 12.5, B.x + 3.5, 19.5)])
mountains(B, n=9, seed=6); clouds(B, n=14, radius=90, height=(30, 48), seed=4)

tour_b = char("tourist", B + V(1.2, -0.6, 0), face=-1)
tour_b.expr(0, "happy"); tour_b.expr(T.at("four") - 0.1, "shocked"); tour_b.gesture(T.at("four") - 0.2, T.dur + 1, "point")
tour_b.tilt(T.at("four"), T.dur + 1, 8)
spots = crowd_spots(B + V(0, 1.5, 0), 6, spread=(7, 2.0), seed=3, min_gap=1.4)
for k, p in enumerate(spots):
    if abs(p.x - B.x - 1.2) < 1.2 and p.y < B.y + 0.5: p = p + V(2.5, 0, 0)
    c = char(f"crowd_{k + 1:02d}", p, face=1 if k % 2 else -1)
    c.walk(0, T.dur, p + V((1 if k % 2 else -1) * 1.1 * T.dur, 0, 0), hz=1.2 + 0.1 * (k % 3))
    c.expr(0, "happy" if k % 2 else "neutral")

# ====================================================================== the shots (a hard cut at each start)
sh = shot
P = lambda o, x, y, z: o + V(x, y, z)
sh(0.00, T.at("London"), P(A, 0.45, 0.85, 1.3), yaw=(14, 4), pitch=(9, 5), dist=(3.4, 2.8), lens=(28, 30), look="indoor", fstop=2.2)
sh(T.at("London"), T.at("You", after=3), P(B, 0, 14, 22), yaw=(-22, -10), pitch=(-8, -14), dist=(30, 24), lens=(24, 26), look="golden", fstop=8)
sh(T.at("You", after=3), T.at("coins"), P(A, 0.3, 0.8, 2.2), yaw=(18, 6), pitch=(6, 4), dist=(7.0, 5.8), lens=(24, 24), look="indoor", fstop=4)
sh(T.at("coins"), T.at("You", after=6), P(A, 0.9, 0.95, 1.4), yaw=(-50, -38), pitch=(14, 10), dist=(2.9, 2.5), lens=(30, 32), look="indoor", fstop=2.0)
sh(T.at("You", after=6), T.at("Each"), P(A, 2.6, -0.6, 1.4), yaw=(-30, -18), pitch=(4, 6), dist=(2.6, 2.0), lens=(30, 32), look="indoor", fstop=2.0)
sh(T.at("Each"), T.at("the", after=10.3), P(A, -0.15, 0.8, 1.3), yaw=(12, 24), pitch=(5, 6), dist=(3.2, 2.6), lens=(28, 30), look="indoor", fstop=2.6)
sh(T.at("the", after=10.3), T.at("One"), P(A, 0.9, 1.0, 3.0), yaw=(-8, 8), pitch=(-6, -2), dist=(5.6, 5.0), lens=(22, 24), look="indoor", fstop=4)
sh(T.at("One"), T.at("four"), P(B, 0, 12.4, 29.5), yaw=(8, -4), pitch=(-4, -6), dist=(10, 7), lens=(30, 34), look="golden", fstop=5.6)
sh(T.at("four"), T.at("So", after=14), P(B, 1.2, -0.6, 0.7), target_b=P(B, 1.2, -0.6, 1.0), yaw=(160, 172), pitch=(-4, -8), dist=(3.4, 2.8), lens=(24, 24), look="golden", fstop=3.5)
sh(T.at("So", after=14), T.at("someone"), P(B, 0, 12, 18), yaw=(40, 28), pitch=(-4, -10), dist=(36, 30), lens=(24, 24), look="golden", fstop=8)
sh(T.at("someone"), T.dur + 0.1, P(A, 0.45, 0.85, 1.35), yaw=(26, 14), pitch=(8, 6), dist=(3.4, 2.8), lens=(28, 30), look="indoor", fstop=2.2, shake=0.006)
