"""Stage 4: a hardtail 29er built part by part.

Bike space: origin at the rear tyre contact patch, +X forward, +Y left, +Z up.
Drive side is the right (-Y). Hierarchy:
  BikeRoot (path position + yaw) > BikeLean (roll) > frame parts
      > Steer (axis along the head tube) > fork, bar, grips, levers, front caliper, FrontSpin > front wheel
      > RearSpin > rear wheel, cassette, rear rotor
      > Crank > chainring, arms, spindle > PedalR / PedalL
      > Chain (curve-deformed link array), JockeyU / JockeyL
"""
import math
import numpy as np
import bpy
from mathutils import Vector, Matrix
from common import (collection, empty, parent_keep, MeshBuilder, tube, lathe, box, toothed_ring, new_mat,
                    principled, WHEEL_R, CHAIN_PITCH, CHAINRING_T, COG_T)

R = WHEEL_R
RA = Vector((0.0, 0.0, R))
BB = Vector((0.433, 0.0, R - 0.060))
FA = Vector((1.19, 0.0, R))
HA = math.radians(65.5)
U = Vector((-math.cos(HA), 0.0, math.sin(HA)))      # steer axis, pointing up
N = Vector((math.sin(HA), 0.0, math.cos(HA)))       # perpendicular, pointing forward
Q = FA - N * 0.044                                  # steer axis foot (fork offset 44 mm)
H0 = Q + U * 0.565
H1 = Q + U * 0.685
STEM_C = Q + U * 0.715
BAR_C = STEM_C + N * 0.05 + U * 0.006
ST_DIR = Vector((-math.cos(math.radians(74)), 0.0, math.sin(math.radians(74))))
ST_TOP = BB + ST_DIR * 0.44
SADDLE = BB + ST_DIR * 0.75
CRANK_L = 0.170
Q_PEDAL = 0.126           # pedal body centre from bike centre line
Y_CHAIN = -0.052
CASSETTE = [10, 12, 14, 16, 18, 21, 24, 28, 33, 39, 45, 51]
JOCKEY_U = Vector((0.014, Y_CHAIN, R - 0.061))
JOCKEY_L = Vector((0.046, Y_CHAIN, R - 0.137))
JOCKEY_T = 12

M = {}


def mats():
    M["paint"] = principled("FramePaint", (0.012, 0.03, 0.11), rough=0.28, metal=0.35, coat=1.0)
    M["black"] = principled("MatteBlack", (0.012, 0.012, 0.013), rough=0.55)
    M["gloss"] = principled("GlossBlack", (0.01, 0.01, 0.011), rough=0.18, coat=0.6)
    M["alu"] = principled("Aluminium", (0.62, 0.62, 0.64), rough=0.3, metal=1.0)
    M["steel"] = principled("Steel", (0.5, 0.5, 0.52), rough=0.22, metal=1.0)
    M["gold"] = principled("Kashima", (0.75, 0.52, 0.22), rough=0.2, metal=1.0)
    M["rubber"] = principled("TyreRubber", (0.025, 0.022, 0.02), rough=0.8, bump=(160.0, 0.25))
    M["grip"] = principled("GripRubber", (0.03, 0.03, 0.032), rough=0.85, bump=(300.0, 0.3))
    M["saddle"] = principled("Saddle", (0.02, 0.02, 0.022), rough=0.45, coat=0.2)
    M["orange"] = principled("AnoOrange", (0.9, 0.22, 0.02), rough=0.3, metal=0.8)
    return M


def add_tube(mb, a, b, r0, r1=None, seg=14, mat=0):
    v, f = tube(a, b, r0, r1, seg)
    mb.add(v, f, mat)


def add_poly_tube(mb, pts, r, seg=12, mat=0):
    pts = [Vector(p) for p in pts]
    for a, b in zip(pts[:-1], pts[1:]):
        add_tube(mb, a, b, r, r, seg, mat)
    for p in pts[1:-1]:
        add_sphere(mb, p, r, mat=mat)


def add_sphere(mb, c, r, seg=10, rings=6, mat=0):
    verts, faces = [], []
    for i in range(rings + 1):
        th = math.pi * i / rings
        for j in range(seg):
            ph = 2 * math.pi * j / seg
            verts.append((c[0] + r * math.sin(th) * math.cos(ph), c[1] + r * math.sin(th) * math.sin(ph), c[2] + r * math.cos(th)))
    for i in range(rings):
        for j in range(seg):
            j2 = (j + 1) % seg
            faces.append([i * seg + j, i * seg + j2, (i + 1) * seg + j2, (i + 1) * seg + j])
    mb.add(verts, faces, mat)


def add_box(mb, c, size, rot=None, mat=0):
    v, f = box(c, size, rot)
    mb.add(v, f, mat)


def oriented(x_axis, z_hint=Vector((0, 0, 1))):
    x = Vector(x_axis).normalized()
    y = z_hint.cross(x)
    if y.length < 1e-6:
        y = Vector((0, 1, 0))
    y.normalize()
    z = x.cross(y)
    return Matrix((x, y, z)).transposed()


MATS = ["paint", "black", "gloss", "alu", "steel", "gold", "rubber", "grip", "saddle", "orange"]
MI = {k: i for i, k in enumerate(MATS)}


def matlist():
    return [M[k] for k in MATS]


# ---------------------------------------------------------------- frame
def build_frame(coll, parent):
    mb = MeshBuilder()
    p = MI["paint"]
    add_tube(mb, H0 - U * 0.012, H1 + U * 0.01, 0.029, 0.024, 20, p)           # tapered head tube
    tt0 = H1 - U * 0.03
    tt1 = ST_TOP - ST_DIR * 0.035
    add_tube(mb, tt0, tt1, 0.019, 0.016, 16, p)                                  # top tube
    dt0 = H0 + U * 0.04
    dt1 = BB + Vector((0.02, 0, 0.035))
    add_tube(mb, dt0, dt1, 0.026, 0.024, 18, p)                                  # down tube
    add_tube(mb, BB, ST_TOP + ST_DIR * 0.02, 0.018, 0.017, 16, p)                # seat tube
    add_tube(mb, ST_TOP - ST_DIR * 0.01, ST_TOP + ST_DIR * 0.025, 0.0195, 0.0195, 16, MI["black"])  # seat clamp
    for side in (1, -1):
        ss0 = ST_TOP - ST_DIR * 0.045 + Vector((0, 0.012 * side, 0))
        ss1 = RA + Vector((0.018, 0.066 * side, 0.016))
        mid = (ss0 + ss1) / 2 + Vector((0, 0.03 * side, 0))
        add_poly_tube(mb, [ss0, mid, ss1], 0.0095, 12, p)                        # seat stays
        cs0 = BB + Vector((-0.035, 0.034 * side, 0.0))
        cs1 = RA + Vector((0.016, 0.066 * side, -0.006))
        midc = (cs0 + cs1) / 2 + Vector((0, 0.025 * side, 0.005))
        add_poly_tube(mb, [cs0, midc, cs1], 0.0115, 12, p)                       # chain stays
        add_box(mb, RA + Vector((0.006, 0.07 * side, 0.0)), (0.05, 0.008, 0.045), mat=p)   # dropouts
    add_tube(mb, BB + Vector((0, 0.037, 0)), BB - Vector((0, 0.037, 0)), 0.022, 0.022, 20, p)  # BB shell
    add_tube(mb, RA + Vector((0, 0.088, 0)), RA - Vector((0, 0.088, 0)), 0.0075, 0.0075, 10, MI["alu"])  # thru axle
    # headset cups
    add_tube(mb, H0 - U * 0.02, H0 - U * 0.008, 0.031, 0.031, 20, MI["black"])
    add_tube(mb, H1 + U * 0.008, H1 + U * 0.02, 0.026, 0.026, 20, MI["black"])
    # rear disc caliper (left side) and mount
    ang = math.radians(18)
    cpos = RA + Vector((math.cos(ang) * 0.088, 0.066, math.sin(ang) * 0.088))
    rot = oriented(Vector((-math.sin(ang), 0, math.cos(ang))))
    add_box(mb, cpos, (0.052, 0.026, 0.024), rot, MI["black"])
    add_box(mb, cpos + Vector((0, 0.013, 0)), (0.04, 0.006, 0.018), rot, MI["orange"])
    # bottle bosses + rear hose along the down tube
    hose = [H0 + U * 0.05 + Vector((0, 0.03, 0.0)), dt0.lerp(dt1, 0.5) + Vector((0, 0.03, 0.02)),
            BB + Vector((-0.02, 0.04, 0.02)), (BB + RA) / 2 + Vector((0, 0.05, 0.022)), cpos + Vector((0.02, 0, 0.0))]
    add_poly_tube(mb, hose, 0.0026, 8, MI["black"])
    # seatpost (dropper) + collar, saddle rails
    add_tube(mb, ST_TOP, ST_TOP + ST_DIR * 0.18, 0.0158, 0.0158, 16, MI["gloss"])
    add_tube(mb, ST_TOP + ST_DIR * 0.18, SADDLE - ST_DIR * 0.02, 0.0153, 0.0153, 16, MI["black"])
    add_tube(mb, ST_TOP + ST_DIR * 0.17, ST_TOP + ST_DIR * 0.19, 0.0175, 0.0175, 16, MI["black"])
    head = SADDLE - ST_DIR * 0.02
    add_box(mb, head + Vector((0, 0, 0.006)), (0.05, 0.03, 0.018), mat=MI["black"])
    for side in (1, -1):
        add_poly_tube(mb, [SADDLE + Vector((0.11, 0.012 * side, 0.03)), SADDLE + Vector((0.05, 0.022 * side, 0.006)),
                           SADDLE + Vector((-0.06, 0.022 * side, 0.006)), SADDLE + Vector((-0.1, 0.03 * side, 0.03))],
                      0.0035, 8, MI["steel"])
    ob = mb.build("BikeFrame", coll, matlist(), smooth=True)
    parent_keep(ob, parent)
    sad = build_saddle(coll)
    parent_keep(sad, parent)
    return ob, cpos


def build_saddle(coll):
    xs = np.linspace(0.14, -0.13, 16)
    sections = []
    for x in xs:
        t = (0.14 - x) / 0.27
        w = 0.018 + 0.054 * math.sin(min(t, 0.999) * math.pi / 2) ** 3 + 0.0 * t
        w = 0.016 + 0.056 * (1 / (1 + math.exp(-(t - 0.55) * 11)))
        hgt = 0.026 + 0.012 * t
        top = 0.045 + 0.004 * math.sin(t * math.pi) - 0.006 * t + (0.006 if t > 0.92 else 0.0)
        ring = []
        for k in range(18):
            a = 2 * math.pi * k / 18
            c, s = math.cos(a), math.sin(a)
            y = w * np.sign(c) * abs(c) ** 0.6
            z = top - hgt * 0.5 + hgt * 0.5 * np.sign(s) * abs(s) ** (0.5 if s > 0 else 1.5)
            z -= 0.01 * (y / 0.072) ** 2
            ring.append((SADDLE.x + x, y, SADDLE.z + z - 0.02))
        sections.append(ring)
    verts = [v for r in sections for v in r]
    faces = []
    for i in range(len(sections) - 1):
        for k in range(18):
            k2 = (k + 1) % 18
            faces.append([i * 18 + k, i * 18 + k2, (i + 1) * 18 + k2, (i + 1) * 18 + k])
    faces.append(list(range(18))[::-1])
    faces.append([(len(sections) - 1) * 18 + k for k in range(18)])
    mb = MeshBuilder()
    mb.add(verts, faces, MI["saddle"])
    ob = mb.build("Saddle", coll, matlist(), smooth=True)
    ob.modifiers.new("Sub", "SUBSURF").levels = 1
    return ob


# ---------------------------------------------------------------- wheels
def build_wheel(coll, center, name, rotor_y, hub_half, front):
    mb = MeshBuilder()
    c = (center.x, center.y, center.z)
    # tyre carcass
    Rc = R - 0.029
    prof = []
    for k in range(15):
        phi = math.radians(-125 + 250 * k / 14)
        prof.append((Rc + 0.026 * math.cos(phi), 0.0295 * math.sin(phi)))
    v, f = lathe(prof, 120, "Y", c, close=False)
    mb.add(v, f, MI["rubber"])
    # knobs: centre row + two shoulder rows, offset by half a pitch
    for row, (phi_d, n, size) in enumerate(((0, 36, (0.012, 0.017, 0.006)), (62, 36, (0.011, 0.011, 0.007)), (-62, 36, (0.011, 0.011, 0.007)))):
        phi = math.radians(phi_d)
        for k in range(n):
            th = 2 * math.pi * (k + (0.5 if row else 0.0)) / n
            er = Vector((math.cos(th), 0, math.sin(th)))
            et = Vector((-math.sin(th), 0, math.cos(th)))
            ey = Vector((0, 1, 0))
            nrm = er * math.cos(phi) + ey * math.sin(phi)
            lat = -er * math.sin(phi) + ey * math.cos(phi)
            pos = center + er * (Rc + 0.026 * math.cos(phi)) + ey * (0.0295 * math.sin(phi)) + nrm * size[2] * 0.3
            rot = Matrix((et, lat, nrm)).transposed()
            add_box(mb, pos, size, rot, MI["rubber"])
    # rim
    rim = [(0.298, -0.012), (0.306, -0.0152), (0.319, -0.0156), (0.319, -0.0125), (0.312, -0.011),
           (0.312, 0.011), (0.319, 0.0125), (0.319, 0.0156), (0.306, 0.0152), (0.298, 0.012)]
    v, f = lathe(rim, 120, "Y", c, close=True)
    mb.add(v, f, MI["gloss"])
    # hub
    hp = [(0.008, -hub_half), (0.013, -hub_half), (0.013, -hub_half + 0.008), (0.032, -0.036), (0.032, -0.031),
          (0.019, -0.028), (0.017, 0.0), (0.019, 0.028), (0.032, 0.031), (0.032, 0.036), (0.013, hub_half - 0.008),
          (0.013, hub_half), (0.008, hub_half)]
    v, f = lathe(hp, 32, "Y", c, close=False)
    mb.add(v, f, MI["black"])
    # 32 spokes, 3-cross
    D = 2 * math.pi / 16
    for i in range(32):
        side = 1 if i % 2 == 0 else -1
        k = i // 2
        th_h = k * D + (D / 2 if side < 0 else 0)
        th_r = th_h + (3 * D if k % 2 == 0 else -3 * D) + (D / 4 if side < 0 else -D / 4) * 0
        a = center + Vector((0.029 * math.cos(th_h), side * 0.033, 0.029 * math.sin(th_h)))
        b = center + Vector((0.300 * math.cos(th_r), side * 0.0035, 0.300 * math.sin(th_r)))
        add_tube(mb, a, b, 0.0011, 0.0011, 5, MI["steel"])
        add_tube(mb, b, b + (b - center).normalized() * -0.012, 0.0022, 0.0022, 6, MI["alu"])   # nipple
    # disc rotor + spider
    v, f = lathe([(0.072, rotor_y - 0.0009), (0.090, rotor_y - 0.0009), (0.090, rotor_y + 0.0009), (0.072, rotor_y + 0.0009)], 72, "Y", c)
    mb.add(v, f, MI["steel"])
    for k in range(6):
        th = 2 * math.pi * k / 6
        a = center + Vector((0.022 * math.cos(th), rotor_y, 0.022 * math.sin(th)))
        b = center + Vector((0.075 * math.cos(th + 0.35), rotor_y, 0.075 * math.sin(th + 0.35)))
        add_tube(mb, a, b, 0.0045, 0.0035, 6, MI["steel"])
    if not front:
        for i, t in enumerate(CASSETTE):
            y = -0.065 + i * 0.0039
            v, f, rp = toothed_ring(t, y=y, center=c, inner=0.017, thick=0.0018, tooth_h=0.004)
            mb.add(v, f, MI["steel"] if i < 8 else MI["alu"])
    ob = mb.build(name, coll, matlist(), smooth=False)
    return ob


# ---------------------------------------------------------------- front end
def build_front(coll, steer):
    mb = MeshBuilder()
    leg_top = FA + U * 0.52
    for side in (1, -1):
        y = Vector((0, 0.058 * side, 0))
        add_tube(mb, leg_top + y, FA + U * 0.31 + y, 0.0175, 0.0175, 16, MI["gold"])     # stanchions
        add_tube(mb, FA + U * 0.355 + y, FA + U * 0.33 + y, 0.026, 0.0245, 16, MI["black"])  # seal
        add_tube(mb, FA + U * 0.335 + y, FA + U * 0.01 + y, 0.0245, 0.021, 16, MI["black"])   # lowers
        add_box(mb, FA + y, (0.03, 0.016, 0.035), oriented(U), MI["black"])               # dropout
    add_tube(mb, FA + Vector((0, 0.072, 0)), FA - Vector((0, 0.072, 0)), 0.0075, 0.0075, 10, MI["alu"])
    # arch in front of the tyre
    arch = [FA + U * 0.34 + N * 0.016 + Vector((0, 0.058, 0)), FA + U * 0.385 + N * 0.05 + Vector((0, 0.03, 0)),
            FA + U * 0.395 + N * 0.056, FA + U * 0.385 + N * 0.05 + Vector((0, -0.03, 0)),
            FA + U * 0.34 + N * 0.016 + Vector((0, -0.058, 0))]
    add_poly_tube(mb, arch, 0.011, 10, MI["black"])
    # crown + steerer
    crown_c = (leg_top + (Q + U * 0.52)) / 2 + U * 0.01
    add_box(mb, crown_c, (0.07, 0.165, 0.035), oriented(N, U), MI["black"])
    add_tube(mb, Q + U * 0.53, Q + U * 0.735, 0.0165, 0.0145, 16, MI["black"])
    # spacers + stem + bar
    add_tube(mb, H1 + U * 0.02, STEM_C - U * 0.02, 0.018, 0.018, 16, MI["black"])
    add_tube(mb, STEM_C - U * 0.021, STEM_C + U * 0.021, 0.021, 0.021, 16, MI["gloss"])
    add_tube(mb, STEM_C, BAR_C, 0.017, 0.016, 14, MI["gloss"])
    add_box(mb, BAR_C, (0.03, 0.05, 0.04), oriented(N, U), MI["gloss"])
    bar_pts = {}
    for side in (1, -1):
        prof = [(0.0, 0.0, 0.0), (0.04, 0.0, 0.0), (0.09, -0.003, 0.008), (0.14, -0.01, 0.018), (0.25, -0.03, 0.022), (0.39, -0.052, 0.026)]
        pts = [BAR_C + Vector((dx, side * y, dz)) for (y, dx, dz) in prof]
        bar_pts[side] = pts
        add_poly_tube(mb, pts[:3], 0.0159, 16, MI["black"])
        add_poly_tube(mb, pts[2:], 0.011, 14, MI["black"])
        g0 = pts[4] + (pts[5] - pts[4]) * 0.02
        gdir = (pts[5] - pts[4]).normalized()
        add_tube(mb, g0, pts[5] + gdir * 0.004, 0.0165, 0.0165, 18, MI["grip"])          # grip
        add_tube(mb, g0 - gdir * 0.006, g0 + gdir * 0.004, 0.0175, 0.0175, 18, MI["alu"])  # lock ring
        add_tube(mb, pts[5] + gdir * 0.004, pts[5] + gdir * 0.007, 0.0172, 0.0172, 18, MI["black"])  # end plug
        # brake lever: clamp, master cylinder, blade
        lc = pts[4] - gdir * 0.012
        add_tube(mb, lc - gdir * 0.008, lc + gdir * 0.008, 0.016, 0.016, 12, MI["black"])
        add_box(mb, lc + Vector((0.025, 0, 0.012)), (0.05, 0.02, 0.022), mat=MI["black"])
        blade = [lc + Vector((0.045, 0, 0.004)), lc + Vector((0.055, side * 0.04, -0.008)), lc + Vector((0.05, side * 0.075, -0.018))]
        add_poly_tube(mb, blade, 0.0055, 8, MI["alu"])
        if side < 0:  # shifter pod under the right bar
            add_box(mb, lc + Vector((-0.012, 0.016, -0.022)), (0.03, 0.025, 0.02), mat=MI["black"])
            add_poly_tube(mb, [lc + Vector((-0.01, 0.02, -0.03)), lc + Vector((0.01, -0.01, -0.045))], 0.005, 8, MI["black"])
    # front caliper on the left lower, behind the leg
    ang = math.radians(150)
    cpos = FA + Vector((math.cos(ang) * 0.088, 0.064, math.sin(ang) * 0.088))
    rot = oriented(Vector((-math.sin(ang), 0, math.cos(ang))))
    add_box(mb, cpos, (0.052, 0.026, 0.024), rot, MI["black"])
    add_box(mb, cpos + Vector((0, 0.013, 0)), (0.04, 0.006, 0.018), rot, MI["orange"])
    # front hose: lever -> along the left leg -> caliper
    lcL = bar_pts[1][4] + Vector((0.03, -0.01, 0.0))
    hose = [lcL, lcL + Vector((0.08, -0.06, -0.06)), FA + U * 0.46 + N * 0.03 + Vector((0, 0.09, 0)),
            FA + U * 0.25 + Vector((0, 0.085, 0)), cpos + Vector((0.01, 0.01, 0.015))]
    add_poly_tube(mb, hose, 0.0026, 8, MI["black"])
    ob = mb.build("FrontEnd", coll, matlist(), smooth=True)
    parent_keep(ob, steer)
    grips = {s: (bar_pts[s][4] + bar_pts[s][5]) / 2 for s in (1, -1)}
    return ob, grips


# ---------------------------------------------------------------- drivetrain
def belt_path(circles, samples_per_m=900):
    """circles: list of (cx, cz, signed_r) with +r clockwise wrap (x right, z up).
    Returns a closed polyline [(x, z)] in travel order."""
    n = len(circles)
    tangents = []
    for i in range(n):
        ax, az, ra = circles[i]
        bx, bz, rb = circles[(i + 1) % n]
        dx, dz = bx - ax, bz - az
        L = math.hypot(dx, dz)
        psi = math.atan2(dz, dx)
        phi = psi + math.acos((ra - rb) / L)
        nx, nz = math.cos(phi), math.sin(phi)
        tangents.append(((ax + ra * nx, az + ra * nz), (bx + rb * nx, bz + rb * nz)))
    pts = []
    for i in range(n):
        cx, cz, r = circles[i]
        arrive = tangents[i - 1][1]
        depart = tangents[i][0]
        a0 = math.atan2(arrive[1] - cz, arrive[0] - cx)
        a1 = math.atan2(depart[1] - cz, depart[0] - cx)
        if r > 0:   # clockwise: angle decreases
            while a1 > a0:
                a1 -= 2 * math.pi
        else:
            while a1 < a0:
                a1 += 2 * math.pi
        steps = max(2, int(abs(a1 - a0) * abs(r) * samples_per_m))
        for k in range(steps):
            a = a0 + (a1 - a0) * k / steps
            pts.append((cx + abs(r) * math.cos(a), cz + abs(r) * math.sin(a)))
        # straight run to next circle
        p0, p1 = tangents[i]
        L = math.hypot(p1[0] - p0[0], p1[1] - p0[1])
        steps = max(2, int(L * samples_per_m))
        for k in range(steps):
            t = k / steps
            pts.append((p0[0] + (p1[0] - p0[0]) * t, p0[1] + (p1[1] - p0[1]) * t))
    return pts


def build_drivetrain(coll, lean, rear_spin):
    rc = CHAIN_PITCH / (2 * math.sin(math.pi / CHAINRING_T))
    rg = CHAIN_PITCH / (2 * math.sin(math.pi / COG_T))
    rj = CHAIN_PITCH / (2 * math.sin(math.pi / JOCKEY_T))
    crank = empty("Crank", coll, tuple(BB), lean)
    mb = MeshBuilder()
    v, f, _ = toothed_ring(CHAINRING_T, y=Y_CHAIN, center=(BB.x, 0, BB.z), inner=rc - 0.016, thick=0.003, tooth_h=0.005)
    mb.add(v, f, MI["black"])
    for k in range(4):   # direct-mount spider
        th = math.pi / 4 + k * math.pi / 2
        add_tube(mb, BB + Vector((0.02 * math.cos(th), Y_CHAIN - 0.004, 0.02 * math.sin(th))),
                 BB + Vector(((rc - 0.014) * math.cos(th), Y_CHAIN, (rc - 0.014) * math.sin(th))), 0.006, 0.005, 8, MI["black"])
    add_tube(mb, BB + Vector((0, 0.082, 0)), BB - Vector((0, 0.082, 0)), 0.012, 0.012, 16, MI["alu"])  # spindle
    pedal_pos = {}
    for side, ang in ((-1, 0.0), (1, math.pi)):
        y0 = 0.072 * side
        tip = BB + Vector((CRANK_L * math.cos(ang), y0 + 0.01 * side, CRANK_L * -math.sin(ang) * 0))
        tip = BB + Vector((CRANK_L * math.cos(ang), y0 + 0.008 * side, 0.0))
        add_tube(mb, BB + Vector((0, y0, 0)), tip, 0.019, 0.012, 16, MI["gloss"])
        add_tube(mb, BB + Vector((0, y0 - 0.006 * side, 0)), BB + Vector((0, y0 + 0.008 * side, 0)), 0.021, 0.021, 16, MI["gloss"])
        pedal_pos[side] = tip
    cr = mb.build("Cranks", coll, matlist(), smooth=True)
    parent_keep(cr, crank)
    pedals = {}
    for side in (-1, 1):
        tip = pedal_pos[side]
        pe = empty("Pedal" + ("R" if side < 0 else "L"), coll, tuple(tip), crank)
        pm = MeshBuilder()
        yc = Q_PEDAL * side
        add_tube(pm, tip, Vector((tip.x, yc + 0.045 * side, tip.z)), 0.006, 0.005, 10, MI["steel"])
        for dx in (-0.048, 0.048):
            add_box(pm, Vector((tip.x + dx, yc, tip.z)), (0.008, 0.095, 0.016), mat=MI["black"])
        for dy in (-0.045, 0.045):
            add_box(pm, Vector((tip.x, yc + dy, tip.z)), (0.1, 0.008, 0.016), mat=MI["black"])
        add_box(pm, Vector((tip.x, yc, tip.z)), (0.03, 0.09, 0.02), mat=MI["black"])
        for dx in (-0.048, 0.048):
            for dy in (-0.03, 0.0, 0.03):
                for dz in (-0.011, 0.011):
                    add_tube(pm, Vector((tip.x + dx, yc + dy, tip.z + dz * 0.7)), Vector((tip.x + dx, yc + dy, tip.z + dz * 1.25)), 0.0018, 0.0018, 6, MI["steel"])
        po = pm.build("PedalBody" + ("R" if side < 0 else "L"), coll, matlist(), smooth=False)
        parent_keep(po, pe)
        pedals[side] = pe
    # chain path: chainring (cw) -> lower jockey (cw) -> upper jockey (ccw) -> cog (cw)
    circles = [(BB.x, BB.z, rc), (JOCKEY_L.x, JOCKEY_L.z, rj), (JOCKEY_U.x, JOCKEY_U.z, -rj), (RA.x, RA.z, rg)]
    pts = belt_path(circles)
    pts_np = np.array(pts)
    seglen = np.linalg.norm(np.diff(np.vstack([pts_np, pts_np[:1]]), axis=0), axis=1)
    L = float(seglen.sum())
    nlinks = int(round(L / CHAIN_PITCH / 2)) * 2
    pe_len = L / nlinks
    cu = bpy.data.curves.new("ChainPath", "CURVE")
    cu.dimensions = "2D"
    cu.use_path = True
    sp = cu.splines.new("POLY")
    sp.points.add(len(pts) - 1)
    for i, (x, z) in enumerate(pts):
        sp.points[i].co = (x, z, 0.0, 1.0)
    sp.use_cyclic_u = True
    cpath = bpy.data.objects.new("ChainPath", cu)
    coll.objects.link(cpath)
    cpath.rotation_euler = (math.pi / 2, 0, 0)
    cpath.location = (0, Y_CHAIN, 0)
    cpath.hide_render = True
    parent_keep(cpath, lean)
    # one link pair (inner + outer plates, two rollers), arrayed along X then bent onto the path
    lm = MeshBuilder()
    for (x0, half_w, plate_h) in ((0.0, 0.0036, 0.0105), (pe_len, 0.0046, 0.0105)):
        for sz in (-half_w, half_w):
            add_box(lm, Vector((x0 + pe_len / 2, 0.0, sz)), (pe_len + 0.006, plate_h, 0.0009), mat=MI["steel"])
    for x0 in (0.0, pe_len):
        add_tube(lm, Vector((x0, 0, -0.0052)), Vector((x0, 0, 0.0052)), 0.0024, 0.0024, 8, MI["steel"])
    chain = lm.build("Chain", coll, matlist(), smooth=False)
    chain.rotation_euler = (math.pi / 2, 0, 0)
    chain.location = (0, Y_CHAIN, 0)
    arr = chain.modifiers.new("Links", "ARRAY")
    arr.use_relative_offset = False
    arr.use_constant_offset = True
    arr.constant_offset_displace = (2 * pe_len, 0, 0)
    arr.count = nlinks // 2
    cm = chain.modifiers.new("Bend", "CURVE")
    cm.object = cpath
    cm.deform_axis = "POS_X"
    parent_keep(chain, lean)
    # derailleur: hanger, parallelogram, cage, jockeys
    dm = MeshBuilder()
    hanger = RA + Vector((-0.012, -0.072, -0.01))
    body = RA + Vector((-0.02, -0.08, -0.045))
    add_tube(dm, hanger, body, 0.009, 0.009, 10, MI["black"])
    add_box(dm, body + Vector((0.01, 0.0, -0.01)), (0.045, 0.02, 0.03), oriented(Vector((0.4, 0, -1))), MI["black"])
    add_tube(dm, body + Vector((0.015, 0.01, -0.02)), JOCKEY_U + Vector((0, -0.014, 0)), 0.008, 0.007, 10, MI["black"])
    for dy in (-0.0075, 0.0075):
        mid = (JOCKEY_U + JOCKEY_L) / 2 + Vector((0, dy, 0))
        cage_dir = JOCKEY_L - JOCKEY_U
        add_box(dm, mid, (cage_dir.length + 0.05, 0.0015, 0.03), oriented(cage_dir, Vector((0, 1, 0))), MI["orange"] if dy < 0 else MI["black"])
    der = dm.build("Derailleur", coll, matlist(), smooth=False)
    parent_keep(der, lean)
    jockeys = []
    for nm, pos in (("JockeyU", JOCKEY_U), ("JockeyL", JOCKEY_L)):
        je = empty(nm, coll, tuple(pos), lean)
        jm = MeshBuilder()
        v, f, _ = toothed_ring(JOCKEY_T, y=pos.y, center=(pos.x, 0, pos.z), inner=0.006, thick=0.004, tooth_h=0.003)
        jm.add(v, f, MI["black"])
        add_tube(jm, pos + Vector((0, 0.008, 0)), pos - Vector((0, 0.008, 0)), 0.0045, 0.0045, 10, MI["alu"])
        jo = jm.build(nm + "Wheel", coll, matlist())
        parent_keep(jo, je)
        jockeys.append(je)
    return {"crank": crank, "pedals": pedals, "chain": chain, "chain_len": L, "links": nlinks, "link_pitch": pe_len,
            "rc": rc, "rg": rg, "rj": rj, "jockeys": jockeys}


def build():
    coll = collection("Bike")
    mats()
    root = empty("BikeRoot", coll, (0, 0, 0), size=0.3)
    lean = empty("BikeLean", coll, (0, 0, 0), root, size=0.3)
    frame, rear_caliper = build_frame(coll, lean)
    rear_spin = empty("RearSpin", coll, tuple(RA), lean)
    rw = build_wheel(coll, RA, "RearWheel", 0.055, 0.074, front=False)
    parent_keep(rw, rear_spin)
    steer = empty("Steer", coll, tuple(Q + U * 0.6), lean, size=0.1)
    m = Matrix((N, Vector((0, 1, 0)), U)).transposed().to_4x4()
    m.translation = Q + U * 0.6
    # re-orient the steer empty without moving children (none yet)
    steer.matrix_world = lean.matrix_world @ m
    front, grips = build_front(coll, steer)
    front_spin = empty("FrontSpin", coll, tuple(FA), steer)
    fw = build_wheel(coll, FA, "FrontWheel", 0.049, 0.055, front=True)
    parent_keep(fw, front_spin)
    dt = build_drivetrain(coll, lean, rear_spin)
    grip_e = {}
    for side, nm in ((1, "GripL"), (-1, "GripR")):
        grip_e[side] = empty(nm, coll, tuple(grips[side]), steer, size=0.03)
    bpy.context.scene["bike"] = {"chain_len": dt["chain_len"], "links": dt["links"], "link_pitch": dt["link_pitch"],
                                 "rc": dt["rc"], "rg": dt["rg"], "rj": dt["rj"],
                                 "wheelbase": (FA - RA).length, "caster_deg": 90 - math.degrees(HA)}
    return {"links": dt["links"], "chain_len": round(dt["chain_len"], 4), "rc": round(dt["rc"], 4), "rg": round(dt["rg"], 4)}
