"""Stage 5: the rider. One continuous body surface (metaball union of tapered limb, torso and head
volumes, smoothed), skinned to an armature with computed weights. IK chains lock feet to the pedals
and hands to the grips. Clothing regions (orange jacket, trousers, gloves, shoes) come from the
skin regions; helmet, sunglasses, collar, shoe soles and backpack are separate lofted meshes."""
import math
import numpy as np
import bpy
import bmesh
from mathutils import Vector, Matrix, Quaternion
from common import collection, empty, parent_keep, MeshBuilder, new_mat, principled, tube
from ik_locks import add_lock, add_pole, ik_chain, fit_pole_angle
import s04_bike as B

L_THIGH, L_SHIN = 0.455, 0.452
L_UPPER, L_FORE = 0.30, 0.27


def two_bone(a, c, l1, l2, bend):
    d = c - a
    L = min(d.length, l1 + l2 - 1e-3)
    dirv = d.normalized()
    x = (l1 * l1 - l2 * l2 + L * L) / (2 * L)
    h = math.sqrt(max(l1 * l1 - x * x, 0.0))
    perp = (bend - dirv * bend.dot(dirv)).normalized()
    return a + dirv * x + perp * h


def joints():
    J = {}
    J["pelvis"] = Vector((0.235, 0, 1.15))
    J["lumbar"] = Vector((0.36, 0, 1.315))
    J["chest"] = Vector((0.50, 0, 1.435))
    J["neck"] = Vector((0.615, 0, 1.505))
    J["neck_top"] = Vector((0.665, 0, 1.565))
    J["head_top"] = Vector((0.71, 0, 1.76))
    gL = bpy.data.objects["GripL"].matrix_world.translation.copy()
    gR = bpy.data.objects["GripR"].matrix_world.translation.copy()
    for side, nm, g in ((1, "L", gL), (-1, "R", gR)):
        J["hip" + nm] = Vector((0.255, 0.092 * side, 1.135))
        J["shoulder" + nm] = Vector((0.565, 0.185 * side, 1.47))
        J["clav" + nm] = Vector((0.53, 0.03 * side, 1.47))
        J["grip" + nm] = g
        J["wrist" + nm] = g + Vector((-0.05, -0.012 * side, 0.03))
        J["hand_tip" + nm] = g + Vector((0.035, 0.0, -0.01))
        J["elbow" + nm] = two_bone(J["shoulder" + nm], J["wrist" + nm], L_UPPER, L_FORE, Vector((-0.4, 0.75 * side, -0.55)))
        # feet at crank angle 0: right crank forward, left crank back
        bb = B.BB
        px = bb.x + (B.CRANK_L if side < 0 else -B.CRANK_L)
        ball = Vector((px, B.Q_PEDAL * side, bb.z + 0.036))
        J["ball" + nm] = ball
        J["ankle" + nm] = ball + Vector((-0.135, -0.006 * side, 0.072))
        J["toe" + nm] = ball + Vector((0.075, 0, -0.012))
        J["knee" + nm] = two_bone(J["hip" + nm], J["ankle" + nm], L_THIGH, L_SHIN, Vector((1.0, 0.12 * side, 0.15)))
    return J


BONES = [  # name, head, tail, parent
    ("pelvis", "pelvis", "lumbar", None),
    ("spine", "lumbar", "chest", "pelvis"),
    ("chest", "chest", "neck", "spine"),
    ("neck", "neck", "neck_top", "chest"),
    ("head", "neck_top", "head_top", "neck"),
]
for _s in ("L", "R"):
    BONES += [
        ("clav" + _s, "clav" + _s, "shoulder" + _s, "chest"),
        ("upperarm" + _s, "shoulder" + _s, "elbow" + _s, "clav" + _s),
        ("forearm" + _s, "elbow" + _s, "wrist" + _s, "upperarm" + _s),
        ("hand" + _s, "wrist" + _s, "hand_tip" + _s, "forearm" + _s),
        ("thigh" + _s, "hip" + _s, "knee" + _s, "pelvis"),
        ("shin" + _s, "knee" + _s, "ankle" + _s, "thigh" + _s),
        ("foot" + _s, "ankle" + _s, "ball" + _s, "shin" + _s),
    ]


def build_armature(coll, J, lean):
    ad = bpy.data.armatures.new("RiderRig")
    arm = bpy.data.objects.new("RiderRig", ad)
    coll.objects.link(arm)
    bpy.context.view_layer.objects.active = arm
    arm.select_set(True)
    bpy.ops.object.mode_set(mode="EDIT")
    for name, h, t, par in BONES:
        eb = ad.edit_bones.new(name)
        eb.head = J[h]
        eb.tail = J[t]
        if par:
            eb.parent = ad.edit_bones[par]
        if name.startswith(("thigh", "shin")):
            eb.align_roll(Vector((1, 0, 0)))
        elif name.startswith(("upperarm", "forearm")):
            eb.align_roll(Vector((0, 0, -1)))
        else:
            eb.align_roll(Vector((0, 0, 1)) if not name.startswith("foot") else Vector((0, 0, 1)))
    bpy.ops.object.mode_set(mode="OBJECT")
    parent_keep(arm, lean)
    return arm


# ----------------------------------------------------------------------------- body surface
def torso_frame(J):
    s = (J["neck"] - J["pelvis"]).normalized()
    y = Vector((0, 1, 0))
    b = s.cross(y).normalized()       # points up-back (away from belly)
    return s, y, b


def quat_from_axes(x, y, z):
    return Matrix((x, y, z)).transposed().to_quaternion()


def build_body(coll, J):
    mbd = bpy.data.metaballs.new("RiderMeta")
    mbd.resolution = 0.011
    mbd.render_resolution = 0.011
    mbd.threshold = 0.6
    mo = bpy.data.objects.new("RiderMeta", mbd)
    coll.objects.link(mo)
    K = 1.0 / 0.575   # field radius for a wanted surface radius (stiffness 2, threshold 0.6)

    def ball(c, r, stiff=2.0):
        e = mbd.elements.new()
        e.type = "BALL"
        e.co = c
        e.radius = r * K
        e.stiffness = stiff

    def ellip(c, sx, sy, sz, axes=None, stiff=2.0):
        e = mbd.elements.new()
        e.type = "ELLIPSOID"
        e.co = c
        m = max(sx, sy, sz)
        e.radius = m * K
        e.size_x, e.size_y, e.size_z = sx / m, sy / m, sz / m
        if axes is not None:
            e.rotation = quat_from_axes(*axes)
        e.stiffness = stiff

    def limb(a, b, ra, rb, stiff=2.0):
        L = (b - a).length
        n = max(3, int(L / (0.45 * min(ra, rb))))
        for i in range(n + 1):
            t = i / n
            ball(a.lerp(b, t), (ra + (rb - ra) * t) * 0.86, stiff)

    s, y, b = torso_frame(J)
    f = -b  # belly direction
    P, Lb, C, Nk = J["pelvis"], J["lumbar"], J["chest"], J["neck"]
    # torso volumes (jacket is cut a little loose, so the chest is boxy)
    ellip(P + s * -0.01 + b * 0.0, 0.13, 0.165, 0.115, (s, y, b))
    for side in (1, -1):
        ellip(P + s * -0.07 + b * 0.05 + y * 0.075 * side, 0.085, 0.085, 0.075, (s, y, b))  # glutes on the saddle
    ellip(Lb + b * 0.005, 0.12, 0.15, 0.112, (s, y, b))
    ellip(C + s * -0.01 + b * 0.008, 0.15, 0.175, 0.128, (s, y, b))
    ellip(C + s * 0.07 + b * 0.01, 0.1, 0.19, 0.11, (s, y, b))           # shoulder girdle
    for side in (1, -1):
        ball(J["shoulder" + ("L" if side > 0 else "R")] + s * 0.01, 0.062)
    limb(Nk - s * 0.02, J["neck_top"], 0.058, 0.052)
    # head: cranium, jaw, nose, ears (head looks forward; axis mostly vertical)
    hc = J["neck_top"] + Vector((0.035, 0, 0.075))
    hx, hy, hz = Vector((1, 0, 0.12)).normalized(), Vector((0, 1, 0)), None
    hz = hx.cross(hy)
    ellip(hc, 0.098, 0.078, 0.108, (hx, hy, hz))
    ellip(hc + hx * 0.045 - hz * 0.06, 0.055, 0.06, 0.05, (hx, hy, hz))
    ellip(hc + hx * 0.095 - hz * 0.012, 0.02, 0.012, 0.028, (hx, hy, hz), 1.5)
    for side in (1, -1):
        ellip(hc + hy * 0.077 * side - hx * 0.005, 0.022, 0.01, 0.032, (hx, hy, hz), 1.5)
    J["head_center"] = hc
    for nm in ("L", "R"):
        sh, el, wr, gp = J["shoulder" + nm], J["elbow" + nm], J["wrist" + nm], J["grip" + nm]
        limb(sh, el, 0.058, 0.047)
        ellip(sh.lerp(el, 0.45) + Vector((0, 0, 0.0)), 0.075, 0.06, 0.06, None)          # jacket sleeve volume
        limb(el, wr, 0.047, 0.035)
        ball(wr + (wr - el).normalized() * -0.015, 0.039)                                 # cuff
        # gloved fist wrapped round the grip + thumb over the top
        gdir = (J["grip" + nm] - J["wrist" + nm]).normalized()
        ellip(gp + Vector((-0.004, 0, 0.004)), 0.05, 0.048, 0.04, None)
        limb(wr, gp, 0.033, 0.04)
        ball(gp + Vector((0.012, 0, 0.028)), 0.017)
        hp, kn, an, bl, to = J["hip" + nm], J["knee" + nm], J["ankle" + nm], J["ball" + nm], J["toe" + nm]
        limb(hp, kn, 0.088, 0.058)
        ellip(hp.lerp(kn, 0.45) + (kn - hp).cross(Vector((0, 1, 0))).normalized() * -0.012, 0.13, 0.075, 0.07,
              ((kn - hp).normalized(), Vector((0, 1, 0)), (kn - hp).normalized().cross(Vector((0, 1, 0)))))
        limb(kn, an, 0.054, 0.04)
        sd = (an - kn).normalized()
        back = sd.cross(Vector((0, 1, 0))).normalized()
        if back.x > 0:
            back = -back
        ellip(kn.lerp(an, 0.3) + back * 0.022, 0.1, 0.05, 0.05, (sd, Vector((0, 1, 0)), sd.cross(Vector((0, 1, 0)))))  # calf
        # shoe: heel to toe, flattened
        heel = an + Vector((-0.055, 0, -0.06))
        fdir = (to - heel).normalized()
        fz = fdir.cross(Vector((0, 1, 0)))
        if fz.z < 0:
            fz = -fz
        fy = fz.cross(fdir)
        mid = heel.lerp(to, 0.5) + fz * 0.012
        ellip(mid, 0.15, 0.048, 0.04, (fdir, fy, fz))
        ellip(an + Vector((-0.01, 0, -0.02)), 0.05, 0.045, 0.05, None)
    dg = bpy.context.evaluated_depsgraph_get()
    me = bpy.data.meshes.new_from_object(mo.evaluated_get(dg))
    me.name = "RiderBody"
    bpy.data.objects.remove(mo)
    bm = bmesh.new()
    bm.from_mesh(me)
    for _ in range(4):
        bmesh.ops.smooth_vert(bm, verts=bm.verts, factor=0.5, use_axis_x=True, use_axis_y=True, use_axis_z=True)
    bm.to_mesh(me)
    bm.free()
    ob = bpy.data.objects.new("RiderBody", me)
    coll.objects.link(ob)
    me.shade_smooth()
    return ob


def seg_dist(P, a, b):
    ab = b - a
    t = np.clip(((P - a) @ ab) / (ab @ ab), 0, 1)
    proj = a + t[:, None] * ab
    return np.linalg.norm(P - proj, axis=1), t


def skin(body, arm, J):
    me = body.data
    P = np.array([v.co[:] for v in me.vertices])
    names = [b[0] for b in BONES]
    D = np.zeros((len(P), len(names)))
    T = np.zeros_like(D)
    for i, (nm, h, t, _) in enumerate(BONES):
        D[:, i], T[:, i] = seg_dist(P, np.array(J[h][:]), np.array(J[t][:]))
    # keep the buttocks and belly on the pelvis rather than the thighs
    for i, nm in enumerate(names):
        if nm.startswith("thigh"):
            D[:, i] += 0.06 * (1 - np.clip(T[:, i] / 0.3, 0, 1))
        if nm.startswith("clav"):
            D[:, i] += 0.02
    W = 1.0 / (D ** 5 + 1e-9)
    dmin = D.min(1, keepdims=True)
    W[D > dmin * 1.5 + 0.015] = 0
    W /= W.sum(1, keepdims=True)
    groups = {nm: body.vertex_groups.new(name=nm) for nm in names}
    for i, nm in enumerate(names):
        idx = np.nonzero(W[:, i] > 0.01)[0]
        g = groups[nm]
        for j in idx:
            g.add([int(j)], float(W[j, i]), "REPLACE")
    mod = body.modifiers.new("Armature", "ARMATURE")
    mod.object = arm
    body.parent = arm
    body.matrix_parent_inverse = arm.matrix_world.inverted()
    return names, W, D


def materials():
    m = {}
    def cloth(name, col, rough, scale, strength, sheen=0.3):
        mat, h = new_mat(name)
        out = h.n("ShaderNodeOutputMaterial")
        b = h.n("ShaderNodeBsdfPrincipled")
        b.inputs["Base Color"].default_value = (*col, 1)
        b.inputs["Roughness"].default_value = rough
        b.inputs["Sheen Weight"].default_value = sheen
        tc = h.n("ShaderNodeTexCoord")
        mp = h.n("ShaderNodeMapping")
        mp.inputs["Scale"].default_value = (1.0, 1.0, 3.5)
        h.l(tc.outputs["Object"], mp.inputs["Vector"])
        nz = h.n("ShaderNodeTexNoise", i_Scale=scale, i_Detail=3.0, i_Distortion=1.5)
        h.l(mp.outputs["Vector"], nz.inputs["Vector"])
        bp = h.n("ShaderNodeBump", i_Strength=strength, i_Distance=0.01)
        h.l(nz.outputs["Fac"], bp.inputs["Height"])
        h.l(bp.outputs["Normal"], b.inputs["Normal"])
        h.l(b.outputs[0], out.inputs["Surface"])
        return mat
    m["jacket"] = cloth("JacketOrange", (0.78, 0.13, 0.008), 0.62, 14.0, 0.6, 0.5)
    m["trousers"] = cloth("Trousers", (0.02, 0.022, 0.026), 0.8, 12.0, 0.45)
    m["gloves"] = cloth("Gloves", (0.02, 0.02, 0.022), 0.6, 40.0, 0.2, 0.0)
    m["shoes"] = cloth("Shoes", (0.05, 0.05, 0.055), 0.5, 60.0, 0.15, 0.0)
    skin_m, h = new_mat("Skin")
    out = h.n("ShaderNodeOutputMaterial")
    b = h.n("ShaderNodeBsdfPrincipled")
    b.inputs["Base Color"].default_value = (0.4, 0.22, 0.14, 1)
    b.inputs["Roughness"].default_value = 0.45
    b.inputs["Subsurface Weight"].default_value = 0.25
    b.inputs["Subsurface Radius"].default_value = (0.9, 0.35, 0.2)
    b.inputs["Subsurface Scale"].default_value = 0.01
    h.l(b.outputs[0], out.inputs["Surface"])
    m["skin"] = skin_m
    m["helmet"] = principled("HelmetShell", (0.75, 0.76, 0.78), rough=0.35, coat=0.5)
    m["helmet_dark"] = principled("HelmetDark", (0.015, 0.015, 0.017), rough=0.5)
    m["lens"] = principled("Lens", (0.02, 0.01, 0.005), rough=0.05, metal=0.6, coat=1.0)
    m["pack"] = cloth("Pack", (0.04, 0.045, 0.05), 0.7, 30.0, 0.25)
    m["sole"] = principled("Sole", (0.5, 0.48, 0.45), rough=0.8)
    m["zip"] = principled("Zip", (0.02, 0.02, 0.02), rough=0.4)
    return m


def assign_regions(body, names, W, J, mats):
    order = ["jacket", "trousers", "gloves", "shoes", "skin"]
    me = body.data
    for k in order:
        me.materials.append(mats[k])
    P = np.array([v.co[:] for v in me.vertices])
    dom = np.array(names)[W.argmax(1)]
    s, y, b = torso_frame(J)
    along = (P - np.array(J["pelvis"][:])) @ np.array(s[:])
    reg = np.zeros(len(P), int)
    for i, nm in enumerate(dom):
        if nm in ("head",):
            reg[i] = 4
        elif nm == "neck":
            reg[i] = 4 if P[i][2] > J["neck"].z + 0.035 else 0
        elif nm.startswith("hand"):
            reg[i] = 2
        elif nm.startswith("foot"):
            reg[i] = 3
        elif nm.startswith(("thigh", "shin")):
            reg[i] = 1
            if nm.startswith("shin"):
                an = J["ankle" + nm[-1]]
                if (Vector(P[i]) - an).length < 0.07:
                    reg[i] = 3
        elif nm == "pelvis":
            reg[i] = 0 if along[i] > 0.035 else 1
        elif nm.startswith("forearm"):
            wr = J["wrist" + nm[-1]]
            reg[i] = 2 if (Vector(P[i]) - wr).length < 0.03 else 0
        else:
            reg[i] = 0
    fm = []
    for poly in me.polygons:
        vals = [reg[v] for v in poly.vertices]
        fm.append(max(set(vals), key=vals.count))
    me.polygons.foreach_set("material_index", np.array(fm, np.int32))


def bone_child(ob, arm, bone):
    mw = ob.matrix_world.copy()
    ob.parent = arm
    ob.parent_type = "BONE"
    ob.parent_bone = bone
    ob.matrix_world = mw


def build_gear(coll, arm, J, mats):
    hc = J["head_center"]
    # helmet: lofted half-shell with a visor and vent ribs
    hx = Vector((1, 0, 0.12)).normalized()
    hy = Vector((0, 1, 0))
    hz = hx.cross(hy)
    rows, cols = 12, 32
    verts, faces = [], []
    c0 = hc + hz * 0.028 - hx * 0.006
    for i in range(rows + 1):
        for j in range(cols):
            ph = 2 * math.pi * j / cols
            fx = math.cos(ph)
            th = math.radians(78 + 26 * (1 - fx) / 2) * i / rows   # brow-high at the front, lower at the back
            back = 1.0 if fx < 0 else 0.0
            drop = th + math.radians(14) * back * (-fx)  # extends lower at the back
            p = c0 + hx * (0.128 * math.sin(th) * fx) + hy * (0.106 * math.sin(th) * math.sin(ph)) + hz * (0.118 * math.cos(th) - 0.03 * back * (-fx) * i / rows)
            verts.append(p)
    for i in range(rows):
        for j in range(cols):
            j2 = (j + 1) % cols
            faces.append([i * cols + j, i * cols + j2, (i + 1) * cols + j2, (i + 1) * cols + j])
    hm = MeshBuilder()
    hm.add(verts, faces, 0)
    for k in range(5):   # vents ribs
        yy = (k - 2) * 0.032
        p0 = c0 + hx * 0.07 + hy * yy * 1.05 + hz * 0.104
        p1 = c0 - hx * 0.06 + hy * yy * 1.05 + hz * 0.11
        hm.add(*tube(p0, p1, 0.0045, 0.0045, 6), 1)
    vis = [c0 + hx * 0.12 + hz * 0.045 + hy * yy for yy in (-0.08, -0.04, 0, 0.04, 0.08)]
    vverts, vfaces = [], []
    for i, p in enumerate(vis):
        q = p + hx * 0.055 + hz * 0.005 - hx * 0.025 * (abs(i - 2) / 2)
        vverts += [p, q]
    for i in range(len(vis) - 1):
        vfaces.append([2 * i, 2 * i + 1, 2 * i + 3, 2 * i + 2])
    hm.add(vverts, vfaces, 1)
    helmet = hm.build("Helmet", coll, [mats["helmet"], mats["helmet_dark"]], smooth=True, recalc=False)
    sol = helmet.modifiers.new("Shell", "SOLIDIFY")
    sol.thickness = 0.014
    bone_child(helmet, arm, "head")
    # sunglasses: wrap lens band
    gm = MeshBuilder()
    gv, gf = [], []
    for i in range(13):
        a = math.radians(-75 + 150 * i / 12)
        p = hc + hx * (0.103 * math.cos(a)) + hy * (0.088 * math.sin(a)) - hz * 0.004
        gv += [p + hz * 0.019, p - hz * 0.017]
    for i in range(12):
        gf.append([2 * i, 2 * i + 1, 2 * i + 3, 2 * i + 2])
    gm.add(gv, gf, 0)
    glasses = gm.build("Sunglasses", coll, [mats["lens"]], smooth=True, recalc=False)
    glasses.modifiers.new("Shell", "SOLIDIFY").thickness = 0.004
    bone_child(glasses, arm, "head")
    # collar
    s, y, b = torso_frame(J)
    cm = MeshBuilder()
    cv, cf = [], []
    ring = 24
    for k in range(2):
        for j in range(ring):
            a = 2 * math.pi * j / ring
            p = J["neck"] + s * (0.0 + 0.045 * k) + y * (0.072 - 0.006 * k) * math.sin(a) + b * (0.068 - 0.006 * k) * math.cos(a)
            cv.append(p)
    for j in range(ring):
        j2 = (j + 1) % ring
        cf.append([j, j2, ring + j2, ring + j])
    cm.add(cv, cf, 0)
    collar = cm.build("Collar", coll, [mats["jacket"]], smooth=True, recalc=False)
    collar.modifiers.new("Shell", "SOLIDIFY").thickness = 0.008
    bone_child(collar, arm, "chest")
    # backpack: rounded box on the back + straps
    pc = J["chest"].lerp(J["lumbar"], 0.55) + b * 0.16
    pm = MeshBuilder()
    pv, pf = [], []
    nsec, nring = 10, 20
    for i in range(nsec + 1):
        t = i / nsec - 0.5
        for j in range(nring):
            a = 2 * math.pi * j / nring
            ca, sa = math.cos(a), math.sin(a)
            w = 0.14 * (1 - 0.15 * (t + 0.5))
            th = 0.06 * (1 - 4 * t * t) ** 0.35 + 0.01
            pv.append(pc + s * (0.2 * math.copysign(abs(2 * t) ** 1.0, t) * (1 - 0.0)) + y * w * math.copysign(abs(ca) ** 0.4, ca) + b * th * math.copysign(abs(sa) ** 0.5, sa))
    for i in range(nsec):
        for j in range(nring):
            j2 = (j + 1) % nring
            pf.append([i * nring + j, i * nring + j2, (i + 1) * nring + j2, (i + 1) * nring + j])
    pf.append(list(range(nring))[::-1])
    pf.append([nsec * nring + j for j in range(nring)])
    pm.add(pv, pf, 0)
    for side in (1, -1):
        sh = J["shoulder" + ("L" if side > 0 else "R")]
        strap = [pc + s * 0.17 + y * 0.075 * side + b * -0.03, sh + b * 0.06 + s * 0.03 - y * 0.06 * side,
                 sh + s * 0.02 - b * 0.09 - y * 0.075 * side, J["chest"] - b * 0.14 + y * 0.085 * side - s * 0.06,
                 J["lumbar"] - b * 0.11 + y * 0.1 * side]
        for a, bb in zip(strap[:-1], strap[1:]):
            pm.add(*tube(a, bb, 0.012, 0.012, 6), 1)
    pm.add(*tube(pc + s * 0.05 + y * 0.145, pc - s * 0.12 + y * 0.145, 0.006, 0.006, 6), 2)
    pack = pm.build("Backpack", coll, [mats["pack"], mats["pack"], mats["jacket"]], smooth=True)
    bone_child(pack, arm, "chest")
    # shoe soles + zip line
    for nm in ("L", "R"):
        an, bl, to = J["ankle" + nm], J["ball" + nm], J["toe" + nm]
        heel = an + Vector((-0.06, 0, -0.088))
        sm = MeshBuilder()
        sv, sf = [], []
        fdir = (to + Vector((0.02, 0, -0.03)) - heel)
        for i in range(9):
            t = i / 8
            p = heel + fdir * t
            w = 0.042 * (0.8 + 0.3 * math.sin(t * math.pi))
            sv += [p + Vector((0, w, 0)), p - Vector((0, w, 0)), p - Vector((0, w, 0.014)), p + Vector((0, w, -0.014))]
        for i in range(8):
            for k in range(4):
                k2 = (k + 1) % 4
                sf.append([i * 4 + k, i * 4 + k2, (i + 1) * 4 + k2, (i + 1) * 4 + k])
        sf.append([0, 1, 2, 3][::-1])
        sf.append([32, 33, 34, 35])
        sm.add(sv, sf, 0)
        sole = sm.build("Sole" + nm, coll, [mats["sole"]], smooth=False)
        bone_child(sole, arm, "foot" + nm)
    hem = MeshBuilder()
    hv, hf = [], []
    ring = 28
    hc0 = J["pelvis"] + s * 0.045
    for k in range(2):
        for j in range(ring):
            a = 2 * math.pi * j / ring
            hv.append(hc0 + s * 0.035 * k + y * 0.168 * math.sin(a) + b * (0.122 if math.cos(a) > 0 else 0.128) * math.cos(a))
    for j in range(ring):
        j2 = (j + 1) % ring
        hf.append([j, j2, ring + j2, ring + j])
    hem.add(hv, hf, 0)
    for nm in ("L", "R"):
        el, wr = J["elbow" + nm], J["wrist" + nm]
        ax = (wr - el).normalized()
        c0 = wr - ax * 0.03
        hem.add(*tube(c0 - ax * 0.015, c0 + ax * 0.015, 0.041, 0.039, 14), 1)
    hemo = hem.build("JacketHem", coll, [mats["zip"], mats["zip"]], smooth=True, recalc=False)
    hemo.modifiers.new("Shell", "SOLIDIFY").thickness = 0.006
    bone_child(hemo, arm, "pelvis")
    zm = MeshBuilder()
    zp = [J["neck"] - b * 0.075 + s * 0.02, J["chest"] - b * 0.135, J["lumbar"] - b * 0.12, J["pelvis"] - b * 0.115 + s * 0.04]
    for a, bb in zip(zp[:-1], zp[1:]):
        zm.add(*tube(a, bb, 0.004, 0.004, 6), 0)
    zipo = zm.build("Zip", coll, [mats["zip"]], smooth=True)
    bone_child(zipo, arm, "chest")
    return [helmet, glasses, collar, pack, zipo]


def build_ik(coll, arm, J, lean):
    """Feet locked to the pedals, hands to the grips, with the kit's IK lock helpers."""
    bpy.context.view_layer.update()
    pedals = {"L": bpy.data.objects["PedalL"], "R": bpy.data.objects["PedalR"]}
    grips = {"L": bpy.data.objects["GripL"], "R": bpy.data.objects["GripR"]}
    pb = arm.pose.bones
    best = {}
    for nm in ("L", "R"):
        side = 1 if nm == "L" else -1
        foot = add_lock(arm, "foot" + nm, pedals[nm], coll, name="FootLock" + nm)
        hand = add_lock(arm, "hand" + nm, grips[nm], coll, name="HandLock" + nm)
        kp = add_pole(coll, J["knee" + nm] + Vector((0.6, 0.12 * side, 0.1)), lean, name="KneePole" + nm)
        ep = add_pole(coll, J["elbow" + nm] + Vector((-0.25, 0.45 * side, -0.35)), lean, name="ElbowPole" + nm)
        ik_chain(arm, "shin" + nm, "foot" + nm, foot, kp, chain_count=2, stretch=0.04)
        ik_chain(arm, "forearm" + nm, "hand" + nm, hand, ep, chain_count=2)   # arms do not stretch
    # pole angles that reproduce the rest pose exactly
    for chain_bone in ("shinL", "shinR", "forearmL", "forearmR"):
        best[chain_bone] = fit_pole_angle(arm, chain_bone, chain_bone, coarse_step=2.0)
    bpy.context.view_layer.update()
    return best


def build():
    coll = collection("Rider")
    lean = bpy.data.objects["BikeLean"]
    J = joints()
    arm = build_armature(coll, J, lean)
    body = build_body(coll, J)
    names, W, D = skin(body, arm, J)
    mats = materials()
    assign_regions(body, names, W, J, mats)
    gear = build_gear(coll, arm, J, mats)
    poles = build_ik(coll, arm, J, lean)
    bpy.context.scene["rider_joints"] = {k: list(v) for k, v in J.items()}
    return {"body_verts": len(body.data.vertices), "body_faces": len(body.data.polygons), "pole_fit": poles}
