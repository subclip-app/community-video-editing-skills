"""Measurable checks over every frame of a baked shot. Numbers, not impressions.

blender -b work/scene.blend -P checks.py -- checks.json [--stills work/checks/closeup]

checks.json (every block is optional; object and bone names are the ones your stages create):
{
  "frames": [1, 720],
  "framing":   {"camera": "ShotCam", "objects": ["BodyMesh", "FrameMesh"], "min_margin": 0.0},
  "rolling":   [{"wheel": "RearSpin", "axis": 1, "radius": 0.368, "carrier": "BikeRoot", "max_mm": 2.0}],
  "ik_locks":  [{"armature": "RiderRig", "chain": "shinL", "lock": "FootLockL", "max_mm": 5.0}],
  "attached":  [{"armature": "RiderRig", "bone": "footL", "holder": "PedalL", "max_mm": 2.0}],
  "clearance": {"camera": "ShotCam", "objects": ["Cliff", "Wave"], "min_m": 0.25},
  "closeups":  [{"frame": 400, "relative_to": "BikeRoot", "offset": [0.6, -3.6, 1.0], "target": [0.6, 0, 0.85], "lens": 35}]
}

- framing: smallest distance of any bounding-box corner of the subject to the frame edge, in frame units
  (0 = touching the edge, negative = cut off). Reports the worst frame and every frame out of view.
- rolling: per frame, |angle change x radius - distance the carrier moved|. Above a millimetre or two the
  wheel, roller or track visibly slides.
- ik_locks: gap between the tail of each IK chain and its lock. Large gaps mean the limb cannot reach.
- attached: a bone's position measured in its holder's frame must stay constant (a foot on a pedal, a hand
  on a lever). Reports the drift from frame one.
- clearance: the camera's nearest distance to the named meshes, and frames where it is inside one of them.
- closeups: renders small side views relative to a moving object so you can look at contacts yourself.

Prints one line `CHECKS {json}` with every worst value and `"pass": true/false`. Exit code 1 on a failure.
"""
import json
import sys
import bpy
from mathutils import Vector
from mathutils.bvhtree import BVHTree

argv = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
cfg = json.load(open(argv[0]))
stills = argv[argv.index("--stills") + 1] if "--stills" in argv else None
sc = bpy.context.scene
f0, f1 = cfg.get("frames", [sc.frame_start, sc.frame_end])
O = bpy.data.objects
out = {}
fails = []


def bvh_of(names):
    dg = bpy.context.evaluated_depsgraph_get()
    verts, polys = [], []
    for nm in names:
        ob = O[nm].evaluated_get(dg)
        me = ob.to_mesh()
        mw = ob.matrix_world
        off = len(verts)
        verts += [(mw @ v.co)[:] for v in me.vertices]
        polys += [[off + i for i in p.vertices] for p in me.polygons]
        ob.to_mesh_clear()
    return BVHTree.FromPolygons(verts, polys)


fr_cfg = cfg.get("framing")
rl_cfg = cfg.get("rolling", [])
ik_cfg = cfg.get("ik_locks", [])
at_cfg = cfg.get("attached", [])
cl_cfg = cfg.get("clearance")
if fr_cfg:
    from bpy_extras.object_utils import world_to_camera_view
    out["framing"] = {"worst_margin": 1.0, "worst_frame": None, "frames_out": []}
for r in rl_cfg:
    r["_worst"], r["_prev"] = 0.0, None
for k in ik_cfg:
    k["_worst"] = 0.0
for a in at_cfg:
    a["_worst"], a["_rest"] = 0.0, None
if cl_cfg:
    sc.frame_set(f0)
    static = bvh_of(cl_cfg["objects"])
    out["clearance"] = {"min_m": 99.0, "frame": None, "inside_frames": 0}

for f in range(f0, f1 + 1):
    sc.frame_set(f)
    dg = bpy.context.evaluated_depsgraph_get()
    if fr_cfg:
        cam = O[fr_cfg["camera"]]
        m = 1.0
        for nm in fr_cfg["objects"]:
            ob = O[nm].evaluated_get(dg)
            for c in ob.bound_box:
                ndc = world_to_camera_view(sc, cam, ob.matrix_world @ Vector(c))
                m = min(m, -1.0 if ndc.z <= 0 else min(ndc.x, 1 - ndc.x, ndc.y, 1 - ndc.y))
        F = out["framing"]
        if m < F["worst_margin"]:
            F["worst_margin"], F["worst_frame"] = round(m, 4), f
        if m < fr_cfg.get("min_margin", 0.0):
            F["frames_out"].append(f)
    for r in rl_cfg:
        ang = O[r["wheel"]].rotation_euler[r.get("axis", 1)]
        pos = O[r.get("carrier", r["wheel"])].matrix_world.translation.copy()
        if r["_prev"] is not None:
            a0, p0 = r["_prev"]
            slip = abs(abs(ang - a0) * r["radius"] - (pos - p0).length) * 1000
            r["_worst"] = max(r["_worst"], slip)
        r["_prev"] = (ang, pos)
    for k in ik_cfg:
        arm = O[k["armature"]]
        gap = ((arm.matrix_world @ arm.pose.bones[k["chain"]].tail) - O[k["lock"]].matrix_world.translation).length * 1000
        k["_worst"] = max(k["_worst"], gap)
    for a in at_cfg:
        arm = O[a["armature"]]
        loc = O[a["holder"]].matrix_world.inverted() @ (arm.matrix_world @ arm.pose.bones[a["bone"]].head)
        if a["_rest"] is None:
            a["_rest"] = loc
        a["_worst"] = max(a["_worst"], (loc - a["_rest"]).length * 1000)
    if cl_cfg:
        cp = O[cl_cfg["camera"]].matrix_world.translation
        hit = static.find_nearest(cp)
        d = hit[3] if hit[0] is not None else 99.0
        n_hits, o = 0, cp.copy()
        while True:
            h = static.ray_cast(o, Vector((0, 0, 1)), 200.0)
            if h[0] is None:
                break
            n_hits += 1
            o = h[0] + Vector((0, 0, 1e-3))
        C = out["clearance"]
        # An odd hit count straight up means inside a closed mesh. Open meshes (terrain, a wave shell) give
        # false hits, so this only counts when the config says the meshes are closed.
        if cl_cfg.get("closed_meshes", False) and n_hits % 2 == 1:
            C["inside_frames"] += 1
        if d < C["min_m"]:
            C["min_m"], C["frame"] = round(d, 3), f

if fr_cfg:
    F = out["framing"]
    F["n_out"] = len(F["frames_out"])
    F["frames_out"] = F["frames_out"][:40]
    if F["n_out"]:
        fails.append("framing")
for r in rl_cfg:
    out.setdefault("rolling_slip_mm", {})[r["wheel"]] = round(r["_worst"], 3)
    if r["_worst"] > r.get("max_mm", 2.0):
        fails.append("rolling:" + r["wheel"])
for k in ik_cfg:
    out.setdefault("ik_gap_mm", {})[k["chain"]] = round(k["_worst"], 3)
    if k["_worst"] > k.get("max_mm", 5.0):
        fails.append("ik:" + k["chain"])
for a in at_cfg:
    out.setdefault("attached_drift_mm", {})[a["bone"]] = round(a["_worst"], 3)
    if a["_worst"] > a.get("max_mm", 2.0):
        fails.append("attached:" + a["bone"])
if cl_cfg and (out["clearance"]["min_m"] < cl_cfg.get("min_m", 0.2) or out["clearance"]["inside_frames"]):
    fails.append("clearance")
out["fails"] = fails
out["pass"] = not fails
print("CHECKS", json.dumps(out), flush=True)

if stills and cfg.get("closeups"):
    sc.render.use_motion_blur = False
    if sc.render.engine == "CYCLES":
        sc.cycles.samples = min(sc.cycles.samples, 24)
    cam = O.new("CheckCam", bpy.data.cameras.new("CheckCam"))
    sc.collection.objects.link(cam)
    sc.camera = cam
    for i, c in enumerate(cfg["closeups"]):
        sc.frame_set(c["frame"])
        M = O[c["relative_to"]].matrix_world
        cam.data.lens = c.get("lens", 35)
        cam.location = M @ Vector(c["offset"])
        cam.rotation_euler = ((M @ Vector(c["target"])) - cam.location).to_track_quat("-Z", "Y").to_euler()
        sc.render.filepath = f"{stills}_{i}_f{c['frame']}.png"
        bpy.ops.render.render(write_still=True)
sys.exit(0 if not fails else 1)
