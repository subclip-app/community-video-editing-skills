"""Stage 1: wet path, bevelled hexagonal basalt columns (cliff + causeway), rubble and grass."""
import math
import random
import numpy as np
import bpy
from common import (collection, mesh_obj, new_mat, path_eval, to_world, world_to_path, fbm1, smoothstep,
                    MeshBuilder, PATH_HALF_W, SEA_Z, TUNNEL_END)

S_LO, S_HI = -45.0, 245.0
D_CLIFF, D_SEA = -15.0, 15.5
HEX_R = 0.5
BOTTOM = -2.6


def basalt_material():
    m, h = new_mat("Basalt")
    out = h.n("ShaderNodeOutputMaterial")
    b = h.n("ShaderNodeBsdfPrincipled")
    attr = h.n("ShaderNodeAttribute", attribute_name="colvar")
    geo = h.n("ShaderNodeNewGeometry")
    sep = h.n("ShaderNodeSeparateXYZ")
    h.l(geo.outputs["Normal"], sep.inputs[0])
    ramp = h.n("ShaderNodeValToRGB")
    ramp.color_ramp.elements[0].color = (0.02, 0.019, 0.019, 1)
    ramp.color_ramp.elements[1].color = (0.062, 0.056, 0.05, 1)
    tc = h.n("ShaderNodeTexCoord")
    nz = h.n("ShaderNodeTexNoise", i_Scale=6.0, i_Detail=8.0, i_Roughness=0.6)
    h.l(tc.outputs["Object"], nz.inputs["Vector"])
    mixf = h.n("ShaderNodeMath", operation="MULTIPLY_ADD", i_1=0.35)
    mixf.inputs[1].default_value = 0.35
    h.l(nz.outputs["Fac"], mixf.inputs[0])
    h.l(attr.outputs["Fac"], mixf.inputs[2])
    h.l(mixf.outputs[0], ramp.inputs["Fac"])
    # wet, glossy low tops; rough dry faces
    zpos = h.n("ShaderNodeSeparateXYZ")
    h.l(geo.outputs["Position"], zpos.inputs[0])
    wet = h.n("ShaderNodeMapRange")
    wet.inputs[1].default_value = 2.2
    wet.inputs[2].default_value = 0.2
    wet.inputs[3].default_value = 0.62
    wet.inputs[4].default_value = 0.22
    h.l(zpos.outputs["Z"], wet.inputs[0])
    # lichen on upward faces high on the cliff
    lich = h.n("ShaderNodeMapRange")
    lich.inputs[1].default_value = 0.8
    lich.inputs[2].default_value = 0.98
    h.l(sep.outputs["Z"], lich.inputs[0])
    nz2 = h.n("ShaderNodeTexNoise", i_Scale=1.3, i_Detail=4.0)
    h.l(tc.outputs["Object"], nz2.inputs["Vector"])
    lm = h.n("ShaderNodeMath", operation="MULTIPLY")
    h.l(lich.outputs[0], lm.inputs[0])
    lm2 = h.n("ShaderNodeMapRange")
    lm2.inputs[1].default_value = 0.5
    lm2.inputs[2].default_value = 0.68
    h.l(nz2.outputs["Fac"], lm2.inputs[0])
    h.l(lm2.outputs[0], lm.inputs[1])
    mixc = h.n("ShaderNodeMix", data_type="RGBA")
    mixc.inputs["B"].default_value = (0.11, 0.115, 0.05, 1)
    h.l(lm.outputs[0], mixc.inputs["Factor"])
    h.l(ramp.outputs["Color"], mixc.inputs["A"])
    h.l(mixc.outputs["Result"], b.inputs["Base Color"])
    h.l(wet.outputs[0], b.inputs["Roughness"])
    bump = h.n("ShaderNodeBump", i_Strength=0.35, i_Distance=0.02)
    nz3 = h.n("ShaderNodeTexNoise", i_Scale=14.0, i_Detail=10.0)
    h.l(tc.outputs["Object"], nz3.inputs["Vector"])
    h.l(nz3.outputs["Fac"], bump.inputs["Height"])
    h.l(bump.outputs["Normal"], b.inputs["Normal"])
    h.l(b.outputs["BSDF"], out.inputs["Surface"])
    return m


def path_material():
    m, h = new_mat("WetPath")
    out = h.n("ShaderNodeOutputMaterial")
    b = h.n("ShaderNodeBsdfPrincipled")
    tc = h.n("ShaderNodeTexCoord")
    vor = h.n("ShaderNodeTexVoronoi", feature="DISTANCE_TO_EDGE", i_Scale=1.6)
    h.l(tc.outputs["Object"], vor.inputs["Vector"])
    joint = h.n("ShaderNodeMapRange")
    joint.inputs[1].default_value = 0.0
    joint.inputs[2].default_value = 0.035
    h.l(vor.outputs["Distance"], joint.inputs[0])
    nz = h.n("ShaderNodeTexNoise", i_Scale=0.9, i_Detail=5.0)
    h.l(tc.outputs["Object"], nz.inputs["Vector"])
    pud = h.n("ShaderNodeMapRange")       # puddles: mirror-smooth patches
    pud.inputs[1].default_value = 0.46
    pud.inputs[2].default_value = 0.56
    pud.inputs[3].default_value = 0.02
    pud.inputs[4].default_value = 0.3
    h.l(nz.outputs["Fac"], pud.inputs[0])
    col = h.n("ShaderNodeMix", data_type="RGBA")
    col.inputs["A"].default_value = (0.01, 0.01, 0.011, 1)
    col.inputs["B"].default_value = (0.055, 0.05, 0.046, 1)
    h.l(joint.outputs[0], col.inputs["Factor"])
    h.l(col.outputs["Result"], b.inputs["Base Color"])
    h.l(pud.outputs[0], b.inputs["Roughness"])
    bump = h.n("ShaderNodeBump", i_Strength=0.25, i_Distance=0.01)
    inv = h.n("ShaderNodeMath", operation="SUBTRACT", i_0=1.0)
    inv.inputs[0].default_value = 1.0
    h.l(joint.outputs[0], inv.inputs[1])
    h.l(joint.outputs[0], bump.inputs["Height"])
    h.l(bump.outputs["Normal"], b.inputs["Normal"])
    b.inputs["Coat Weight"].default_value = 0.2
    b.inputs["Coat Roughness"].default_value = 0.03
    h.l(b.outputs["BSDF"], out.inputs["Surface"])
    return m


def grass_material():
    m, h = new_mat("Grass")
    out = h.n("ShaderNodeOutputMaterial")
    b = h.n("ShaderNodeBsdfPrincipled")
    b.inputs["Base Color"].default_value = (0.09, 0.16, 0.03, 1)
    b.inputs["Roughness"].default_value = 0.55
    b.inputs["Subsurface Weight"].default_value = 0.0
    tr = h.n("ShaderNodeBsdfTranslucent")
    tr.inputs["Color"].default_value = (0.18, 0.3, 0.04, 1)
    mix = h.n("ShaderNodeMixShader", i_Fac=0.35)
    mix.inputs[0].default_value = 0.35
    h.l(b.outputs[0], mix.inputs[1])
    h.l(tr.outputs[0], mix.inputs[2])
    h.l(mix.outputs[0], out.inputs["Surface"])
    return m


def column_height(s, d, r1, r2):
    """Top height of a basalt column at path coords (s, d). r1, r2 uniform randoms."""
    if d < 0:
        dc = -2.9 - 0.9 * (fbm1(s / 9.0, 3) * 0.5 + 0.5)
        H = 11.0 + 5.0 * fbm1(s / 23.0, 5) + 2.5 * fbm1(s / 6.0, 9)
        if d < dc:
            depth = dc - d
            if depth < 2.2 and r1 < 0.3:
                h = H * (0.25 + 0.6 * r2)          # broken-off columns forming steps
            else:
                h = H - 0.7 * r2 + 0.6 * smoothstep(0, 6, depth)
            return max(h, 0.4)
        t = float(smoothstep(-PATH_HALF_W - 0.15, dc, d))
        return 0.08 + 0.15 * r2 + t * (0.35 + 1.3 * r1 * r1)
    if d < 2.5:
        return 0.06 + 0.16 * r2
    base = 0.45 - (d - 2.5) * 0.12 + 0.25 * fbm1(s / 6.0, 11)
    return base + 0.4 * r2 * r2


def build_columns(coll, mat):
    random.seed(7)
    xs, ys, _, _ = path_eval(np.array([S_LO, S_HI]))
    sg = np.linspace(S_LO, S_HI, 400)
    px, py, _, _ = path_eval(sg)
    x0, x1 = px.min() - 20, px.max() + 20
    y0, y1 = py.min() - 20, py.max() + 20
    dx = math.sqrt(3) * HEX_R
    dy = 1.5 * HEX_R
    cx, cy = [], []
    row = 0
    y = y0
    while y < y1:
        off = dx / 2 if row % 2 else 0.0
        x = x0 + off
        while x < x1:
            cx.append(x)
            cy.append(y)
            x += dx
        y += dy
        row += 1
    cx, cy = np.array(cx), np.array(cy)
    ss, dd = world_to_path(cx, cy)
    keep = (ss > S_LO) & (ss < S_HI) & (dd > D_CLIFF) & (dd < D_SEA) & (np.abs(dd) > PATH_HALF_W + 0.18)
    cx, cy, ss, dd = cx[keep], cy[keep], ss[keep], dd[keep]
    verts, faces, colvar = [], [], []
    tops = []
    n = 0
    bev = 0.045
    for i in range(len(cx)):
        r1, r2, r3 = random.random(), random.random(), random.random()
        h = column_height(ss[i], dd[i], r1, r2)
        if h < SEA_Z - 0.7:
            continue
        if dd[i] > 2.9 and ss[i] < TUNNEL_END - 3:   # buried inside the wave's base
            continue
        rad = HEX_R * (0.9 + 0.07 * r3)
        rot = math.radians(30) + random.uniform(-0.08, 0.08)
        gx, gy = random.uniform(-0.05, 0.05), random.uniform(-0.05, 0.05)
        jit = [random.uniform(0.92, 1.06) for _ in range(6)]
        ring_b, ring_m, ring_t = [], [], []
        for k in range(6):
            a = rot + k * math.pi / 3
            ox, oy = math.cos(a) * rad * jit[k], math.sin(a) * rad * jit[k]
            tz = h + gx * ox + gy * oy
            ring_b.append((cx[i] + ox, cy[i] + oy, BOTTOM))
            ring_m.append((cx[i] + ox, cy[i] + oy, tz - bev))
            ix, iy = ox * (1 - bev / rad * 1.6), oy * (1 - bev / rad * 1.6)
            ring_t.append((cx[i] + ix, cy[i] + iy, tz))
        verts += ring_b + ring_m + ring_t
        for k in range(6):
            k2 = (k + 1) % 6
            faces.append([n + k, n + k2, n + 6 + k2, n + 6 + k])
            faces.append([n + 6 + k, n + 6 + k2, n + 12 + k2, n + 12 + k])
        faces.append([n + 12 + k for k in range(6)])
        cv = random.random()
        colvar += [cv] * 18
        tops.append((cx[i], cy[i], h, ss[i], dd[i]))
        n += 18
    ob = mesh_obj("BasaltColumns", np.array(verts), faces, coll, mat=mat)
    attr = ob.data.attributes.new("colvar", "FLOAT", "POINT")
    attr.data.foreach_set("value", np.array(colvar, np.float32))
    return ob, tops


def build_path(coll, mat):
    s = np.arange(-50.0, 250.0, 0.25)
    d = np.linspace(-PATH_HALF_W - 0.25, PATH_HALF_W + 0.25, 11)
    S, D = np.meshgrid(s, d, indexing="ij")
    Z = 0.03 - 0.035 * (D / PATH_HALF_W) ** 2 + 0.008 * fbm1(S * 1.7, 21)
    P = to_world(S.ravel(), D.ravel(), Z.ravel())
    ns, nd = len(s), len(d)
    faces = []
    for i in range(ns - 1):
        for j in range(nd - 1):
            a = i * nd + j
            faces.append([a, a + 1, a + nd + 1, a + nd])
    return mesh_obj("WetPath", P, faces, coll, mat=mat, smooth=True)


def hex_chunk(center, rad, length, rotm):
    verts, faces = [], []
    for side in (-length / 2, length / 2):
        for k in range(6):
            a = k * math.pi / 3
            p = np.array([math.cos(a) * rad, math.sin(a) * rad, side]) * np.array([random.uniform(0.85, 1.1)] * 2 + [1])
            verts.append(np.array(center) + rotm @ p)
    for k in range(6):
        k2 = (k + 1) % 6
        faces.append([k, k2, 6 + k2, 6 + k])
    faces.append([5, 4, 3, 2, 1, 0])
    faces.append([6, 7, 8, 9, 10, 11])
    return verts, faces


def rand_rot():
    a, b, c = (random.uniform(0, 2 * math.pi) for _ in range(3))
    Rz = np.array([[math.cos(a), -math.sin(a), 0], [math.sin(a), math.cos(a), 0], [0, 0, 1]])
    Rx = np.array([[1, 0, 0], [0, math.cos(b), -math.sin(b)], [0, math.sin(b), math.cos(b)]])
    Ry = np.array([[math.cos(c), 0, math.sin(c)], [0, 1, 0], [-math.sin(c), 0, math.cos(c)]])
    return Rz @ Rx @ Ry


def build_rubble(coll, mat):
    random.seed(11)
    mb = MeshBuilder()
    for _ in range(1300):
        s = random.uniform(-40, 240)
        if random.random() < 0.6:
            d = -random.uniform(PATH_HALF_W + 0.25, 3.6)
        else:
            d = random.uniform(PATH_HALF_W + 0.3, 8.0)
        rad = random.uniform(0.08, 0.28)
        length = random.uniform(0.12, 0.7)
        p = to_world(np.array([s]), np.array([d]), np.array([0.0]))[0]
        h = column_height(s, d, random.random() * 0.5, random.random() * 0.5)
        p[2] = max(h, 0.05) + rad * 0.3
        v, f = hex_chunk(p, rad, length, rand_rot())
        mb.add(v, f)
    # pebbles on the path edges
    for _ in range(900):
        s = random.uniform(-40, 240)
        d = random.choice((-1, 1)) * random.uniform(PATH_HALF_W - 0.1, PATH_HALF_W + 0.3)
        r = random.uniform(0.025, 0.07)
        p = to_world(np.array([s]), np.array([d]), np.array([0.02]))[0]
        v, f = hex_chunk(p, r, r * random.uniform(0.6, 1.4), rand_rot())
        mb.add(v, f)
    return mb.build("Rubble", coll, [mat])


def build_grass(coll, mat, tops):
    random.seed(23)
    mb = MeshBuilder()
    for (x, y, h, s, d) in tops:
        if d < 0:
            p = 0.07 if d > -4.2 else (0.02 if h < 6 else 0.004)
        else:
            p = 0.10 if (s > TUNNEL_END - 6 and 2.4 < d < 6.5) else 0.015
        if h < 0.15 or random.random() > p:
            continue
        for _ in range(random.randint(10, 22)):
            bx = x + random.uniform(-0.3, 0.3)
            by = y + random.uniform(-0.3, 0.3)
            ht = random.uniform(0.12, 0.38)
            ang = random.uniform(0, 2 * math.pi)
            lean = random.uniform(0.1, 0.6)
            w = random.uniform(0.006, 0.012)
            dirx, diry = math.cos(ang), math.sin(ang)
            px, py = -diry, dirx
            vs = []
            for k in range(4):
                t = k / 3
                ox = dirx * lean * ht * t * t
                oy = diry * lean * ht * t * t
                z = h + ht * t - lean * ht * 0.3 * t * t
                ww = w * (1 - t * 0.85)
                vs.append((bx + ox + px * ww, by + oy + py * ww, z))
                vs.append((bx + ox - px * ww, by + oy - py * ww, z))
            fs = [[0, 1, 3, 2], [2, 3, 5, 4], [4, 5, 7, 6]]
            mb.add(vs, fs)
    return mb.build("Grass", coll, [mat])


def build():
    coll = collection("Terrain")
    bmat = basalt_material()
    cols, tops = build_columns(coll, bmat)
    path = build_path(coll, path_material())
    rub = build_rubble(coll, bmat)
    grass = build_grass(coll, grass_material(), tops)
    return {"columns": len(tops), "path": path.name, "grass_faces": len(grass.data.polygons),
            "column_faces": len(cols.data.polygons), "rubble_faces": len(rub.data.polygons)}
