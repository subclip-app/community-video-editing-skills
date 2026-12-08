"""Stage 6: animation from distance travelled.

Rear wheel rolls on the path (angle = s / R), front wheel integrates its own (longer) arc,
cranks turn at wheel * 14/32, chain travel = crank * chainring pitch radius, jockeys turn with the
chain, pedals counter-rotate to stay level (plus a little ankling). Lean comes from the path's own
curvature (tan(phi) = v^2 k / g), steer from the kinematic relation (tan(delta) = wheelbase * k).
The FPV camera follows a keyed path in path coordinates with banking and slight jitter.
Also exports per-frame motion data for the sound design and checks framing and clearances."""
import json
import math
import os
import numpy as np
import bpy
from mathutils import Vector, Matrix, Euler, Quaternion
from mathutils.bvhtree import BVHTree
from common import (path_eval, path_frame, rider_s, rider_v, fbm1, WHEEL_R, CHAINRING_T, COG_T,
                    NFRAMES, FPS, TUNNEL_END, SEA_Z, work_dir)
from rolling import (wheel_angle, steered_wheel_angle, geared_angle, lean_from_curvature,
                     steer_from_curvature)
from camera_beats import hermite_keys, bank_roll
import s04_bike as B
import s03_ice_wave as IW

G = 9.81
# t, back, lateral (+ = sea side), height, lens
CAM_KEYS = [
    (0.0, 3.0, 0.0, 0.55, 16),
    (3.0, 3.3, 0.15, 0.7, 16),
    (5.5, 4.6, 0.5, 1.6, 16),
    (8.5, 8.5, 1.3, 3.8, 17),
    (11.5, 10.5, 1.5, 4.6, 18),
    (13.3, 6.6, 0.2, 2.4, 17),
    (14.4, 4.2, -1.25, 1.05, 16),
    (15.6, 2.8, 0.05, 0.62, 16),
    (19.0, 2.6, 0.15, 0.6, 16),
    (22.5, 6.5, 1.8, 1.9, 18),
    (30.0, 17.0, 5.5, 5.0, 22),
]


def kinematics():
    """Everything follows from distance travelled s(t): rolling wheels, gearing, lean and steer."""
    t = np.arange(NFRAMES) / FPS
    s = rider_s(t)
    v = rider_v(t)
    x, y, th, k = path_eval(s)
    wb = (B.FA - B.RA).length
    caster = math.pi / 2 - B.HA
    lean = lean_from_curvature(v, path_eval(s + 0.6)[3], smooth_frames=13)
    steer = steer_from_curvature(path_eval(s + wb)[3], wb, caster, smooth_frames=9)
    delta = np.arctan(wb * path_eval(s + wb)[3])          # unsmoothed steer angle at the ground
    wheel = wheel_angle(s, WHEEL_R)
    fwheel = steered_wheel_angle(s, WHEEL_R, delta)
    crank = geared_angle(wheel, CHAINRING_T, COG_T)
    return dict(t=t, s=s, v=v, x=x, y=y, th=th, k=k, lean=lean, steer=steer, wheel=wheel, fwheel=fwheel, crank=crank)


def camera_path(K):
    n = len(K["t"])
    pos = np.zeros((n, 3))
    tgt = np.zeros((n, 3))
    lens = np.zeros(n)
    for i, t in enumerate(K["t"]):
        back, lat, h, ln = hermite_keys(CAM_KEYS, t)
        sc = K["s"][i] - back
        p, tan, right, _ = path_frame(sc)
        pos[i] = p + right * lat + Vector((0, 0, h))
        q, tq, rq, _ = path_frame(K["s"][i] + 0.6)
        tgt[i] = q + Vector((0, 0, 0.92 - 0.06 * min(back / 10, 1)))
        lens[i] = ln
    # FPV banking from the camera's own sideways acceleration (kit camera_beats.bank_roll)
    roll = bank_roll(pos, tgt, FPS, gain=0.55, smooth_frames=9)
    tt = K["t"]
    jitter = np.stack([0.004 * fbm1(tt * 3.1, 71), 0.004 * fbm1(tt * 2.7, 73), 0.0035 * fbm1(tt * 3.7, 79)], -1)
    return pos, tgt, lens, roll, jitter


def key(obj, path, frame, index=-1):
    obj.keyframe_insert(path, frame=frame, index=index)


def build():
    sc = bpy.context.scene
    K = kinematics()
    bike = sc["bike"]
    rc, rj, pe = bike["rc"], bike["rj"], bike["link_pitch"]
    root = bpy.data.objects["BikeRoot"]
    lean = bpy.data.objects["BikeLean"]
    steer = bpy.data.objects["Steer"]
    rear = bpy.data.objects["RearSpin"]
    front = bpy.data.objects["FrontSpin"]
    crank = bpy.data.objects["Crank"]
    pedL, pedR = bpy.data.objects["PedalL"], bpy.data.objects["PedalR"]
    chain = bpy.data.objects["Chain"]
    jU, jL = bpy.data.objects["JockeyU"], bpy.data.objects["JockeyL"]
    arm = bpy.data.objects["RiderRig"]
    for o in (root, lean, steer, rear, front, crank, pedL, pedR, jU, jL):
        o.rotation_mode = "XYZ"
    base = {o.name: o.rotation_euler.copy() for o in (steer, rear, front, crank, pedL, pedR, jU, jL)}
    chain_x0 = chain.location.x
    pel = arm.pose.bones["pelvis"]
    chest = arm.pose.bones["chest"]
    neck = arm.pose.bones["neck"]
    for pb in (pel, chest, neck):
        pb.rotation_mode = "XYZ"
    # camera
    cam_d = bpy.data.cameras.new("FPV")
    cam_d.sensor_width = 36
    cam_d.clip_start = 0.05
    cam = bpy.data.objects.new("FPV", cam_d)
    sc.collection.objects.link(cam)
    sc.camera = cam
    cam.rotation_mode = "QUATERNION"
    cpos, ctgt, lens, roll, jit = camera_path(K)
    steer_q0 = steer.rotation_euler.copy()
    for i in range(NFRAMES):
        f = i + 1
        root.location = (K["x"][i], K["y"][i], 0.03)
        root.rotation_euler = (0, 0, K["th"][i])
        key(root, "location", f)
        key(root, "rotation_euler", f, 2)
        lean.rotation_euler = (-K["lean"][i], 0, 0)
        key(lean, "rotation_euler", f, 0)
        # steer: rotate about the empty's own Z (= head tube axis)
        steer.rotation_euler = (base["Steer"].to_matrix() @ Matrix.Rotation(K["steer"][i], 3, "Z")).to_euler("XYZ", base["Steer"])
        key(steer, "rotation_euler", f)
        rear.rotation_euler = (0, K["wheel"][i], 0)
        key(rear, "rotation_euler", f, 1)
        front.rotation_euler = (0, K["fwheel"][i], 0)
        key(front, "rotation_euler", f, 1)
        th = K["crank"][i]
        crank.rotation_euler = (0, th, 0)
        key(crank, "rotation_euler", f, 1)
        pedR.rotation_euler = (0, -th + 0.12 * math.sin(th - 0.6), 0)
        pedL.rotation_euler = (0, -th + 0.12 * math.sin(th + math.pi - 0.6), 0)
        key(pedR, "rotation_euler", f, 1)
        key(pedL, "rotation_euler", f, 1)
        travel = th * rc
        chain.location.x = chain_x0 + travel
        key(chain, "location", f, 0)
        jL.rotation_euler = (0, travel / rj, 0)
        jU.rotation_euler = (0, -travel / rj, 0)
        key(jL, "rotation_euler", f, 1)
        key(jU, "rotation_euler", f, 1)
        # rider sway with the pedal strokes: hips rock, shoulders counter, head steadies
        sw = math.sin(2 * th)
        pel.rotation_euler = (0, 0.035 * math.sin(th), 0.0)
        pel.location = (0.006 * math.sin(th), 0.004 * sw, 0)
        chest.rotation_euler = (0.01 * sw, -0.045 * math.sin(th), 0)
        neck.rotation_euler = (0, 0.012 * math.sin(th), 0)
        pel.keyframe_insert("rotation_euler", frame=f)
        pel.keyframe_insert("location", frame=f)
        chest.keyframe_insert("rotation_euler", frame=f)
        neck.keyframe_insert("rotation_euler", frame=f)
        # camera
        p = Vector(cpos[i])
        fwd = (Vector(ctgt[i]) - p).normalized()
        q = fwd.to_track_quat("-Z", "Y")
        q = q @ Quaternion((0, 0, 1), roll[i]) @ Euler(tuple(jit[i])).to_quaternion()
        cam.location = p
        cam.rotation_quaternion = q
        cam_d.lens = lens[i]
        key(cam, "location", f)
        key(cam, "rotation_quaternion", f)
        cam_d.keyframe_insert("lens", frame=f)
    report = analyse(K, cam, cpos)
    return report


def bvh_of(names):
    dg = bpy.context.evaluated_depsgraph_get()
    verts, polys = [], []
    for nm in names:
        ob = bpy.data.objects[nm]
        me = ob.evaluated_get(dg).to_mesh()
        mw = ob.matrix_world
        off = len(verts)
        verts += [(mw @ v.co)[:] for v in me.vertices]
        polys += [[off + i for i in p.vertices] for p in me.polygons]
        ob.evaluated_get(dg).to_mesh_clear()
    return BVHTree.FromPolygons(verts, polys)


def analyse(K, cam, cpos):
    """Framing + clearance check and motion export for the sound design."""
    sc = bpy.context.scene
    from bpy_extras.object_utils import world_to_camera_view
    sc.frame_set(1)
    ice = bvh_of(["IceWave"])
    rock = bvh_of(["BasaltColumns", "Rubble"])
    rider_parts = ["RiderBody", "Helmet", "BikeFrame", "RearWheel", "FrontWheel", "FrontEnd", "Backpack"]
    worst = (1.0, -1)
    out_frames = []
    frames = []
    up = Vector((0, 0, 1))
    min_ice, min_rock = 9.0, 9.0
    for i in range(NFRAMES):
        f = i + 1
        sc.frame_set(f)
        dg = bpy.context.evaluated_depsgraph_get()
        cp = cam.matrix_world.translation.copy()
        margin = 1.0
        for nm in rider_parts:
            ob = bpy.data.objects[nm].evaluated_get(dg)
            for c in ob.bound_box:
                w = ob.matrix_world @ Vector(c)
                ndc = world_to_camera_view(sc, cam, w)
                m = min(ndc.x, 1 - ndc.x, ndc.y, 1 - ndc.y)
                if ndc.z <= 0:
                    m = -1
                margin = min(margin, m)
        if margin < worst[0]:
            worst = (margin, f)
        if margin < 0.0:
            out_frames.append(f)
        # clearances
        hit_up = ice.ray_cast(cp, up, 60.0)
        overhead = hit_up[0] is not None
        n_hits, o = 0, cp.copy()
        while True:
            h = ice.ray_cast(o, up, 80.0)
            if h[0] is None:
                break
            n_hits += 1
            o = h[0] + up * 1e-3
        inside_ice = n_hits % 2 == 1
        nd = ice.find_nearest(cp)
        di = nd[3] if nd[0] is not None else 99.0
        nr = rock.find_nearest(cp)
        dr = nr[3] if nr[0] is not None else 99.0
        gh = rock.ray_cast(cp, -up, 30.0)
        ground = gh[0].z if gh[0] is not None else 0.03
        if abs(cp.z) < 100 and (abs(np.interp(0, [0], [0])) == 0):
            pass
        min_ice = min(min_ice, di) if not inside_ice else -1
        min_rock = min(min_rock, dr)
        rider_pos = bpy.data.objects["BikeRoot"].matrix_world.translation
        r_hit = ice.ray_cast(rider_pos + Vector((0, 0, 2.0)), up, 60.0)
        s_c = K["s"][i] - hermite_keys(CAM_KEYS, K["t"][i])[0]
        sp, st, sr, _ = path_frame(s_c)
        sea_pt = sp + sr * 16.0
        sea_pt.z = SEA_Z
        rmat = cam.matrix_world.to_3x3()
        lean = bpy.data.objects["BikeLean"].matrix_world
        rear_ax = lean @ B.RA
        front_ax = bpy.data.objects["FrontSpin"].matrix_world.translation
        bbp = lean @ B.BB
        frames.append({
            "t": round(float(K["t"][i]), 5), "s": float(K["s"][i]), "v": float(K["v"][i]),
            "wheel_omega": float(K["v"][i] / WHEEL_R), "crank_angle": float(K["crank"][i]),
            "cam": list(cp), "cam_rot": [list(r) for r in rmat], "lens": cam.data.lens,
            "cam_ground": float(ground), "rock_dist": float(dr), "ice_dist": float(di),
            "ice_overhead": bool(overhead), "inside_ice": bool(inside_ice), "rider_under_ice": r_hit[0] is not None,
            "rear_axle": list(rear_ax), "front_axle": list(front_ax), "bb": list(bbp), "sea_point": list(sea_pt),
            "lean_deg": math.degrees(float(K["lean"][i])), "steer_deg": math.degrees(float(K["steer"][i])),
            "frame_margin": margin,
        })
    # candidate positions for ice sounds on the barrel ceiling and lip
    rng = np.random.default_rng(3)
    ice_pts = []
    for s in np.arange(-10, TUNNEL_END, 0.7):
        R0, zc, amax, g = IW.wave_params(float(s))
        if amax < 80:
            continue
        a = rng.uniform(60, amax)
        r = float(IW.radius_at(R0, a, float(s)))
        d = IW.DC + r * math.cos(math.radians(a))
        z = zc + r * math.sin(math.radians(a))
        p, tan, right, _ = path_frame(float(s))
        w = p + right * d + Vector((0, 0, z))
        ice_pts.append([w.x, w.y, w.z, float(s)])
    data = {"fps": FPS, "frames": frames, "ice_points": ice_pts, "wheel_r": WHEEL_R,
            "knobs_per_rev": 36, "chainring": CHAINRING_T, "cog": COG_T}
    os.makedirs(work_dir(), exist_ok=True)
    with open(os.path.join(work_dir(), "motion.json"), "w") as fh:
        json.dump(data, fh)
    sc.frame_set(1)
    return {"worst_margin": round(worst[0], 3), "worst_frame": worst[1], "frames_out_of_view": out_frames[:40],
            "n_out": len(out_frames), "camera_inside_ice_frames": sum(fr["inside_ice"] for fr in frames),
            "min_rock_dist": round(min_rock, 3), "max_lean_deg": round(max(abs(fr["lean_deg"]) for fr in frames), 2),
            "max_steer_deg": round(max(abs(fr["steer_deg"]) for fr in frames), 2),
            "ice_overhead_frames": sum(fr["ice_overhead"] for fr in frames)}
