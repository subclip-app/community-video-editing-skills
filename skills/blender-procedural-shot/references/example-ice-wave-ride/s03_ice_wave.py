"""Stage 3: the frozen breaking wave: a swept barrel cross-section with a spiral lip, a ragged
peeled end, flow streaks in the shader and icicles under the lip and the ceiling."""
import math
import random
import numpy as np
import bpy
import bmesh
from common import (collection, new_mat, to_world, fbm1, smoothstep, MeshBuilder,
                    PEEL_START, TUNNEL_END, SEA_Z)

S_START, S_END = -40.0, TUNNEL_END + 8.0
NI, NO = 64, 44
DC = 2.0


def wave_params(s):
    R0 = 5.3 + 1.3 * float(smoothstep(5, 55, s)) + 0.25 * float(fbm1(s / 11.0, 41))
    zc = 0.98 * R0
    amax = 215.0 + 6.0 * float(fbm1(s / 1.7, 43))
    if s > PEEL_START:
        t = float(smoothstep(PEEL_START, TUNNEL_END, s))
        jag = abs(float(fbm1(s / 0.5, 47))) * 55.0 * math.sin(math.pi * min(t * 1.2, 1.0))
        amax = amax - t * 165.0 - jag
    g = 1.0 - 0.4 * float(smoothstep(TUNNEL_END - 6, S_END, s))
    return R0, zc, amax, g


def radius_at(R0, a_deg, s):
    k = np.clip((a_deg - 80.0) / 135.0, 0, 1)
    return R0 * (1 - 0.38 * k) * (1 + 0.03 * fbm1(a_deg / 23.0 + s / 4.0, 53))


def thick_at(a_deg):
    return np.interp(a_deg, [-80, 40, 90, 180, 215], [3.2, 2.6, 1.6, 0.7, 0.28])


def profile(s):
    R0, zc, amax, g = wave_params(s)
    a_in = np.linspace(-80.0, amax, NI)
    r_in = radius_at(R0, a_in, s)
    rad = np.radians(a_in)
    inner = np.stack([DC + r_in * np.cos(rad), zc + r_in * np.sin(rad)], -1)
    pts = [p for p in inner]
    # rounded, slightly torn lip cap
    tl = thick_at(amax) * (1 + 0.35 * abs(float(fbm1(s / 0.8, 59))))
    ra = math.radians(amax)
    radial = np.array([math.cos(ra), math.sin(ra)])
    tang = np.array([-math.sin(ra), math.cos(ra)])
    for k in (0.3, 0.5, 0.7):
        pts.append(inner[-1] + radial * tl * k + tang * tl * 0.45 * math.sin(math.pi * k))
    a_out = np.linspace(amax, 15.0, NO)
    r_out = radius_at(R0, a_out, s) + thick_at(a_out) * np.where(a_out > amax - 1e-6, tl / thick_at(amax), 1.0)
    ro = np.radians(a_out)
    outer = np.stack([DC + r_out * np.cos(ro), zc + r_out * np.sin(ro)], -1)
    pts += [p for p in outer]
    d0, z0 = outer[-1]
    pts += [np.array([d0 + 1.6, z0 * 0.62]), np.array([d0 + 3.0, z0 * 0.28]),
            np.array([d0 + 4.4, SEA_Z - 0.05]), np.array([d0 + 4.4, SEA_Z - 0.9]),
            np.array([inner[0][0], SEA_Z - 0.9])]
    P = np.array(pts)
    P[:, 1] = SEA_Z - 0.9 + (P[:, 1] - (SEA_Z - 0.9)) * g
    return P, R0, zc, amax


def ice_material(name="Ice", density=0.06, streak=1.0):
    m, h = new_mat(name)
    out = h.n("ShaderNodeOutputMaterial")
    b = h.n("ShaderNodeBsdfPrincipled")
    b.inputs["IOR"].default_value = 1.31
    b.inputs["Transmission Weight"].default_value = 1.0
    uv = h.n("ShaderNodeUVMap", uv_map="flow")
    sep = h.n("ShaderNodeSeparateXYZ")
    h.l(uv.outputs["UV"], sep.inputs[0])
    # flow streaks: bands across s, stretched along the curl direction (v)
    comb = h.n("ShaderNodeCombineXYZ")
    h.l(sep.outputs["X"], comb.inputs["X"])
    vs = h.n("ShaderNodeMath", operation="MULTIPLY", i_1=0.08)
    h.l(sep.outputs["Y"], vs.inputs[0])
    h.l(vs.outputs[0], comb.inputs["Y"])
    wave = h.n("ShaderNodeTexWave", wave_type="BANDS", bands_direction="X", i_Scale=5.0, i_Distortion=5.0,
               i_Detail=6.0, i_Detail__Scale=1.5)
    h.l(comb.outputs[0], wave.inputs["Vector"])
    nz = h.n("ShaderNodeTexNoise", i_Scale=2.0, i_Detail=4.0)
    h.l(uv.outputs["UV"], nz.inputs["Vector"])
    streak_m = h.n("ShaderNodeMapRange")
    streak_m.inputs[1].default_value = 0.5
    streak_m.inputs[2].default_value = 0.95
    h.l(wave.outputs["Fac"], streak_m.inputs[0])
    sm = h.n("ShaderNodeMath", operation="MULTIPLY", i_1=streak)
    h.l(streak_m.outputs[0], sm.inputs[0])
    col = h.n("ShaderNodeMix", data_type="RGBA")
    col.inputs["A"].default_value = (0.12, 0.84, 0.8, 1)
    col.inputs["B"].default_value = (0.82, 0.97, 0.97, 1)
    cm = h.n("ShaderNodeMath", operation="MULTIPLY", i_1=0.6)
    h.l(sm.outputs[0], cm.inputs[0])
    h.l(cm.outputs[0], col.inputs["Factor"])
    h.l(col.outputs["Result"], b.inputs["Base Color"])
    rough = h.n("ShaderNodeMapRange")
    rough.inputs[3].default_value = 0.05
    rough.inputs[4].default_value = 0.3
    h.l(sm.outputs[0], rough.inputs[0])
    h.l(rough.outputs[0], b.inputs["Roughness"])
    tw = h.n("ShaderNodeMapRange")
    tw.inputs[3].default_value = 1.0
    tw.inputs[4].default_value = 0.72
    h.l(sm.outputs[0], tw.inputs[0])
    h.l(tw.outputs[0], b.inputs["Transmission Weight"])
    bump = h.n("ShaderNodeBump", i_Strength=0.12, i_Distance=0.05)
    h.l(wave.outputs["Fac"], bump.inputs["Height"])
    h.l(bump.outputs["Normal"], b.inputs["Normal"])
    # shadow rays pass through tinted, so the tunnel is lit turquoise instead of black
    lp = h.n("ShaderNodeLightPath")
    tr = h.n("ShaderNodeBsdfTransparent")
    tr.inputs["Color"].default_value = (0.5, 0.95, 0.9, 1)
    mix = h.n("ShaderNodeMixShader")
    h.l(lp.outputs["Is Shadow Ray"], mix.inputs[0])
    h.l(b.outputs[0], mix.inputs[1])
    h.l(tr.outputs[0], mix.inputs[2])
    h.l(mix.outputs[0], out.inputs["Surface"])
    if not density:
        return m   # no volume: long shadow rays through the wave base would black out the low sun
    vol = h.n("ShaderNodeVolumeAbsorption")
    vol.inputs["Color"].default_value = (0.3, 0.86, 0.8, 1)
    vol.inputs["Density"].default_value = density
    h.l(vol.outputs[0], out.inputs["Volume"])
    return m


def build_wave(coll, mat):
    random.seed(5)
    ss = []
    s = S_START
    while s <= S_END + 1e-6:
        ss.append(s)
        s += 0.3 if s < PEEL_START - 2 else 0.18
    rings, meta = [], []
    for s in ss:
        P, R0, zc, amax = profile(s)
        # surface ripples
        k = np.arange(len(P))
        P = P + np.stack([0.06 * fbm1(k / 6.0 + s / 2.3, 61), 0.06 * fbm1(k / 6.0 + s / 2.9, 67)], -1)
        if s > S_END - 3.5:   # torn end: the wall breaks down raggedly into the causeway
            frac = (s - (S_END - 3.5)) / 3.5
            tear = np.clip(1 - frac * (1 + 0.9 * np.abs(fbm1(k / 3.0 + s * 1.7, 83))), 0, 1)
            P[:, 1] = (SEA_Z - 0.9) + (P[:, 1] - (SEA_Z - 0.9)) * tear
        W = to_world(np.full(len(P), s), P[:, 0], P[:, 1])
        rings.append(W)
        meta.append((s, R0, zc, amax))
    K = len(rings[0])
    V = np.concatenate(rings)
    bm = bmesh.new()
    verts = [bm.verts.new(tuple(v)) for v in V]
    uvl = bm.loops.layers.uv.new("flow")
    for i in range(len(rings) - 1):
        for k in range(K):
            k2 = (k + 1) % K
            f = bm.faces.new((verts[i * K + k], verts[i * K + k2], verts[(i + 1) * K + k2], verts[(i + 1) * K + k]))
            uvs = ((ss[i] * 0.12, k / K), (ss[i] * 0.12, (k + 1) / K), (ss[i + 1] * 0.12, (k + 1) / K), (ss[i + 1] * 0.12, k / K))
            for lp, uvv in zip(f.loops, uvs):
                lp[uvl].uv = uvv
            f.smooth = True
    for i in (0, len(rings) - 1):
        cap = bm.faces.new([verts[i * K + k] for k in range(K)])
        res = bmesh.ops.triangulate(bm, faces=[cap], ngon_method="EAR_CLIP")
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    me = bpy.data.meshes.new("IceWave")
    bm.to_mesh(me)
    bm.free()
    ob = bpy.data.objects.new("IceWave", me)
    coll.objects.link(ob)
    me.materials.append(mat)
    sub = ob.modifiers.new("Subsurf", "SUBSURF")
    sub.levels = 0
    sub.render_levels = 1
    return ob, meta


def build_icicles(coll, mat, meta):
    random.seed(9)
    mb = MeshBuilder()
    count = 0
    for (s, R0, zc, amax) in meta:
        if amax < 75:
            continue
        for _ in range(3 if s < PEEL_START else 5):
            # bias towards the lip
            u = random.random() ** 0.45
            a = 70.0 + (amax - 70.0) * u
            r = float(radius_at(R0, a, s))
            d = DC + r * math.cos(math.radians(a))
            z = zc + r * math.sin(math.radians(a))
            near_lip = (amax - a) < 18
            L = random.uniform(0.35, 1.3) if near_lip else random.uniform(0.12, 0.6)
            if abs(d) < 2.2:
                L = min(L, z - 2.6)
            if L < 0.08:
                continue
            base_r = random.uniform(0.025, 0.07) * (1.3 if near_lip else 1.0)
            p0 = to_world(np.array([s + random.uniform(-0.15, 0.15)]), np.array([d]), np.array([z + 0.08]))[0]
            seg, nr = 7, 6
            vs, fs = [], []
            for j in range(nr):
                t = j / (nr - 1)
                rr = base_r * (1 - t) ** 1.3 + 0.002
                wob = 0.25 * base_r * math.sin(t * 9 + s)
                for q in range(seg):
                    ang = 2 * math.pi * q / seg
                    vs.append((p0[0] + rr * math.cos(ang) + wob, p0[1] + rr * math.sin(ang), p0[2] - L * t))
            for j in range(nr - 1):
                for q in range(seg):
                    q2 = (q + 1) % seg
                    fs.append([j * seg + q, (j + 1) * seg + q, (j + 1) * seg + q2, j * seg + q2])
            fs.append([q for q in range(seg)])
            tip = len(vs)
            vs.append((p0[0], p0[1], p0[2] - L - 0.02))
            for q in range(seg):
                fs.append([(nr - 1) * seg + q, tip, (nr - 1) * seg + (q + 1) % seg])
            mb.add(vs, fs)
            count += 1
    ob = mb.build("Icicles", coll, [mat], smooth=True)
    me = ob.data
    me.uv_layers.new(name="flow")
    return ob, count


def build():
    coll = collection("IceWave")
    mat = ice_material(density=0.0)
    imat = ice_material("IceIcicle", density=0.5, streak=0.4)
    wave, meta = build_wave(coll, mat)
    ic, n = build_icicles(coll, imat, meta)
    return {"wave_faces": len(wave.data.polygons), "icicles": n}
