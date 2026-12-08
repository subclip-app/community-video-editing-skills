"""Mesh, material and noise helpers for building a Blender scene from numbers.

Import from a stage script (after adding the kit folder to sys.path):
    from mesh_kit import collection, MeshBuilder, tube, lathe, box, principled, fbm1

Everything here works headless (no operators that need a window). Metres, Z up.
"""
import math
import random
import bpy
import bmesh
import numpy as np
from mathutils import Vector, Matrix


# --------------------------------------------------------------------------- noise
def hash_noise1(x, seed=0):
    """Smooth 1D value noise in [-1, 1], vectorised."""
    x = np.asarray(x, dtype=float)
    i = np.floor(x).astype(np.int64)
    f = x - i
    def h(n):
        n = (n * 374761393 + seed * 668265263) & 0xFFFFFFFF
        n = ((n ^ (n >> 13)) * 1274126177) & 0xFFFFFFFF
        return ((n & 0xFFFF) / 32767.5) - 1.0
    u = f * f * (3 - 2 * f)
    return h(i) * (1 - u) + h(i + 1) * u


def fbm1(x, seed=0, octaves=3):
    v, a, fq = 0.0, 0.5, 1.0
    for o in range(octaves):
        v = v + a * hash_noise1(x * fq, seed + o * 17)
        a *= 0.5
        fq *= 2.03
    return v


def smoothstep(e0, e1, x):
    t = np.clip((np.asarray(x, float) - e0) / (e1 - e0), 0, 1)
    return t * t * (3 - 2 * t)


# --------------------------------------------------------------------------- scene helpers
def collection(name):
    c = bpy.data.collections.get(name)
    if c is None:
        c = bpy.data.collections.new(name)
        bpy.context.scene.collection.children.link(c)
    return c


def mesh_obj(name, verts, faces, coll, mat=None, smooth=False, mats=None, face_mat=None):
    me = bpy.data.meshes.new(name)
    me.from_pydata([tuple(v) for v in np.asarray(verts, float)], [], [list(map(int, f)) for f in faces])
    me.update()
    if smooth:
        me.shade_smooth()
    ob = bpy.data.objects.new(name, me)
    coll.objects.link(ob)
    if mats:
        for m in mats:
            me.materials.append(m)
        if face_mat is not None:
            me.polygons.foreach_set("material_index", np.asarray(face_mat, np.int32))
    elif mat is not None:
        me.materials.append(mat)
    return ob


def empty(name, coll, loc=(0, 0, 0), parent=None, size=0.05):
    e = bpy.data.objects.new(name, None)
    e.empty_display_size = size
    e.location = loc
    coll.objects.link(e)
    if parent is not None:
        parent_keep(e, parent)
    return e


def parent_keep(child, parent):
    bpy.context.view_layer.update()
    mw = child.matrix_world.copy()
    child.parent = parent
    child.matrix_parent_inverse = parent.matrix_world.inverted()
    child.matrix_world = mw


class MeshBuilder:
    """Accumulate many primitives into one mesh (fast, few objects)."""

    def __init__(self):
        self.v = []
        self.f = []
        self.m = []
        self.n = 0

    def add(self, verts, faces, mat=0):
        verts = np.asarray(verts, float)
        self.v.append(verts)
        for f in faces:
            self.f.append([i + self.n for i in f])
            self.m.append(mat)
        self.n += len(verts)

    def build(self, name, coll, mats, smooth=False, recalc=True):
        verts = np.concatenate(self.v) if self.v else np.zeros((0, 3))
        ob = mesh_obj(name, verts, self.f, coll, mats=mats, face_mat=self.m, smooth=smooth)
        if recalc:
            bm = bmesh.new()
            bm.from_mesh(ob.data)
            bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
            bm.to_mesh(ob.data)
            bm.free()
        return ob


def frame_from_axis(z_axis, hint=Vector((0, 0, 1))):
    z = Vector(z_axis).normalized()
    if abs(z.dot(hint)) > 0.95:
        hint = Vector((1, 0, 0)) if abs(z.x) < 0.9 else Vector((0, 1, 0))
    x = hint.cross(z).normalized()
    y = z.cross(x)
    return x, y, z


def tube(p0, p1, r0, r1=None, seg=12, caps=True):
    """Frustum between two points. Returns verts, faces."""
    r1 = r0 if r1 is None else r1
    p0, p1 = Vector(p0), Vector(p1)
    x, y, _ = frame_from_axis(p1 - p0)
    verts, faces = [], []
    for k, (p, r) in enumerate(((p0, r0), (p1, r1))):
        for i in range(seg):
            a = 2 * math.pi * i / seg
            verts.append(p + (x * math.cos(a) + y * math.sin(a)) * r)
    for i in range(seg):
        j = (i + 1) % seg
        faces.append([i, j, seg + j, seg + i])
    if caps:
        faces.append(list(range(seg))[::-1])
        faces.append([seg + i for i in range(seg)])
    return [tuple(v) for v in verts], faces


def lathe(profile, seg=48, axis="Y", center=(0, 0, 0), close=True):
    """Revolve [(r, a)] (r radial, a along axis) around an axis through center."""
    cx, cy, cz = center
    verts, faces = [], []
    n = len(profile)
    for i in range(seg):
        ang = 2 * math.pi * i / seg
        c, s = math.cos(ang), math.sin(ang)
        for (r, a) in profile:
            if axis == "Y":
                verts.append((cx + r * c, cy + a, cz + r * s))
            elif axis == "Z":
                verts.append((cx + r * c, cy + r * s, cz + a))
            else:
                verts.append((cx + a, cy + r * c, cz + r * s))
    for i in range(seg):
        i2 = (i + 1) % seg
        for k in range(n - 1 + (1 if close else 0)):
            k2 = (k + 1) % n
            faces.append([i * n + k, i2 * n + k, i2 * n + k2, i * n + k2])
    return verts, faces


def box(center, size, rot=None):
    cx, cy, cz = center
    sx, sy, sz = (s / 2 for s in size)
    pts = [(-sx, -sy, -sz), (sx, -sy, -sz), (sx, sy, -sz), (-sx, sy, -sz),
           (-sx, -sy, sz), (sx, -sy, sz), (sx, sy, sz), (-sx, sy, sz)]
    R = rot if rot is not None else Matrix.Identity(3)
    verts = [tuple(Vector((cx, cy, cz)) + R @ Vector(p)) for p in pts]
    faces = [[0, 3, 2, 1], [4, 5, 6, 7], [0, 1, 5, 4], [1, 2, 6, 5], [2, 3, 7, 6], [3, 0, 4, 7]]
    return verts, faces


def toothed_ring(teeth, pitch=0.0127, inner=None, thick=0.003, y=0.0, center=(0, 0, 0), tooth_h=0.0045):
    """A sprocket in the XZ plane at lateral offset y, centred at center (x, z given in center[0], center[2])."""
    rp = pitch / (2 * math.sin(math.pi / teeth))
    inner = inner if inner is not None else max(rp - 0.012, 0.006)
    samples = teeth * 4
    outer = []
    for i in range(samples):
        a = 2 * math.pi * i / samples
        ph = (i % 4)
        r = rp + (tooth_h * 0.55 if ph in (1, 2) else -tooth_h * 0.35)
        outer.append((r, a))
    verts, faces = [], []
    cx, _, cz = center
    for side in (-thick / 2, thick / 2):
        for (r, a) in outer:
            verts.append((cx + r * math.cos(a), y + side, cz + r * math.sin(a)))
        for (r, a) in outer:
            verts.append((cx + inner * math.cos(a), y + side, cz + inner * math.sin(a)))
    n = samples
    o0, i0, o1, i1 = 0, n, 2 * n, 3 * n
    for k in range(n):
        k2 = (k + 1) % n
        faces.append([o0 + k, o0 + k2, i0 + k2, i0 + k])      # face side A
        faces.append([o1 + k, i1 + k, i1 + k2, o1 + k2])      # face side B
        faces.append([o0 + k, o1 + k, o1 + k2, o0 + k2])      # tooth rim
        faces.append([i0 + k, i0 + k2, i1 + k2, i1 + k])      # bore
    return verts, faces, rp


# --------------------------------------------------------------------------- materials
class NodeHelper:
    def __init__(self, mat):
        mat.use_nodes = True
        self.nt = mat.node_tree
        self.nt.nodes.clear()
        self.x = 0

    def n(self, kind, **kw):
        node = self.nt.nodes.new(kind)
        for k, v in kw.items():
            if k.startswith("i_"):
                key = k[2:].replace("__", " ")
                node.inputs[int(key) if key.isdigit() else key].default_value = v
            else:
                setattr(node, k, v)
        node.location = (self.x, 0)
        self.x += 200
        return node

    def l(self, a, b):
        self.nt.links.new(a, b)


def new_mat(name):
    m = bpy.data.materials.get(name)
    if m:
        bpy.data.materials.remove(m)
    m = bpy.data.materials.new(name)
    return m, NodeHelper(m)


def principled(name, color, rough=0.5, metal=0.0, coat=0.0, spec=0.5, bump=None):
    m, h = new_mat(name)
    out = h.n("ShaderNodeOutputMaterial")
    b = h.n("ShaderNodeBsdfPrincipled")
    b.inputs["Base Color"].default_value = (*color, 1)
    b.inputs["Roughness"].default_value = rough
    b.inputs["Metallic"].default_value = metal
    b.inputs["Coat Weight"].default_value = coat
    b.inputs["Specular IOR Level"].default_value = spec
    if bump:
        tc = h.n("ShaderNodeTexCoord")
        nz = h.n("ShaderNodeTexNoise", i_Scale=bump[0], i_Detail=6.0)
        bp = h.n("ShaderNodeBump", i_Strength=bump[1], i_Distance=0.01)
        h.l(tc.outputs["Object"], nz.inputs["Vector"])
        h.l(nz.outputs["Fac"], bp.inputs["Height"])
        h.l(bp.outputs["Normal"], b.inputs["Normal"])
    h.l(b.outputs["BSDF"], out.inputs["Surface"])
    return m
