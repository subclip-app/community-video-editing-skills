"""One continuous camera move written as beats, in the subject's own path coordinates.

A beat is (t, back, side, height, lens): at film time t the camera sits `back` metres behind the subject
along the path, `side` metres to the right (negative = left), `height` metres up, with that focal length.
Between beats the values follow a smooth Hermite curve, so the move never stops dead or jerks. Because the
camera lives in path coordinates, it follows every bend of the road with no extra keys.

    beats = [(0, 3.0, 0.0, 0.55, 16), (5.5, 4.6, 0.5, 1.6, 16), (11.5, 10.5, 1.5, 4.6, 18)]
    cam = make_camera("ShotCam")
    pos, tgt, lens, roll = follow_camera(path, s_of_t, times, beats, look_ahead=0.6, target_height=0.92)
    key_camera(cam, pos, tgt, lens, roll, jitter=fpv_jitter(times))

Other shot types reuse the same beat idea with different coordinates:
- turntable or product reveal: orbit_camera(center, times, beats) with beats (t, angle_deg, radius, height, lens)
- static subject flythrough (canyon, building): follow_camera on a path that is the camera's own route,
  with back = 0 and the target given by a second, slower path or a fixed point
- locked-off shot: one beat.
Banking (an FPV drone, a chase car) comes from the camera's own sideways acceleration.
"""
import math
import numpy as np
import bpy
from mathutils import Vector, Euler, Quaternion

G = 9.81


def hermite_keys(keys, t):
    """Cubic Hermite through (t, v1, v2, and so on) keys with Catmull-Rom tangents; flat at both ends."""
    T = np.array([k[0] for k in keys], float)
    V = np.array([k[1:] for k in keys], float)
    n = len(T)
    if n == 1:
        return V[0]
    M = np.zeros_like(V)
    for i in range(1, n - 1):
        M[i] = (V[i + 1] - V[i - 1]) / (T[i + 1] - T[i - 1])
    i = int(np.clip(np.searchsorted(T, t) - 1, 0, n - 2))
    h = T[i + 1] - T[i]
    u = float(np.clip((t - T[i]) / h, 0.0, 1.0))
    h00 = 2 * u ** 3 - 3 * u ** 2 + 1
    h10 = u ** 3 - 2 * u ** 2 + u
    h01 = -2 * u ** 3 + 3 * u ** 2
    h11 = u ** 3 - u ** 2
    return h00 * V[i] + h10 * h * M[i] + h01 * V[i + 1] + h11 * h * M[i + 1]


def _smooth(a, w):
    k = np.hanning(w)
    k /= k.sum()
    pad = np.pad(a, (w // 2, w - 1 - w // 2), mode="edge")
    return np.convolve(pad, k, mode="valid")


def follow_camera(path, s_of_t, times, beats, look_ahead=0.6, target_height=0.9, bank_gain=0.55, fps=24):
    """Positions, targets, lenses and roll per frame for a camera that follows a subject along `path`."""
    n = len(times)
    pos, tgt, lens = np.zeros((n, 3)), np.zeros((n, 3)), np.zeros(n)
    s_sub = np.asarray(s_of_t(np.asarray(times)), float)
    for i, t in enumerate(times):
        back, side, h, ln = hermite_keys(beats, t)
        p, tan, right, _ = path.frame(s_sub[i] - back)
        pos[i] = p + right * side + Vector((0, 0, h))
        q, _, _, _ = path.frame(s_sub[i] + look_ahead)
        tgt[i] = q + Vector((0, 0, target_height - 0.06 * min(back / 10, 1)))
        lens[i] = ln
    roll = bank_roll(pos, tgt, fps, bank_gain)
    return pos, tgt, lens, roll


def orbit_camera(center, times, beats):
    """Turntable or reveal: beats are (t, angle_deg, radius, height, lens) around a fixed centre."""
    c = Vector(center)
    n = len(times)
    pos, tgt, lens = np.zeros((n, 3)), np.zeros((n, 3)), np.zeros(n)
    for i, t in enumerate(times):
        ang, r, h, ln = hermite_keys(beats, t)
        a = math.radians(ang)
        pos[i] = c + Vector((r * math.cos(a), r * math.sin(a), h))
        tgt[i] = c
        lens[i] = ln
    return pos, tgt, lens, np.zeros(n)


def bank_roll(pos, tgt, fps, gain=0.55, smooth_frames=9):
    """FPV-style roll from the camera's sideways acceleration. gain 0 = level horizon."""
    n = len(pos)
    if gain == 0 or n < 3:
        return np.zeros(n)
    vel = np.gradient(pos, 1 / fps, axis=0)
    acc = np.gradient(vel, 1 / fps, axis=0)
    roll = np.zeros(n)
    for i in range(n):
        fwd = Vector(tgt[i] - pos[i]).normalized()
        right = fwd.cross(Vector((0, 0, 1))).normalized()
        roll[i] = -math.atan(Vector(acc[i]).dot(right) / G) * gain
    return _smooth(roll, smooth_frames)


def fpv_jitter(times, amount=0.004, seed=71):
    """Small stick jitter in radians (x, y, z) per frame from smooth value noise. amount 0 = none."""
    t = np.asarray(times, float)
    rng = np.random.default_rng(seed)
    out = []
    for k, f in enumerate((3.1, 2.7, 3.7)):
        knots = rng.uniform(-1, 1, int(t.max() * f) + 3)
        x = t * f
        i = np.floor(x).astype(int)
        u = x - i
        u = u * u * (3 - 2 * u)
        out.append(amount * (knots[i] * (1 - u) + knots[i + 1] * u))
    return np.stack(out, -1)


def make_camera(name="ShotCam", sensor_width=36.0, clip_start=0.05):
    sc = bpy.context.scene
    d = bpy.data.cameras.new(name)
    d.sensor_width = sensor_width
    d.clip_start = clip_start
    cam = bpy.data.objects.new(name, d)
    sc.collection.objects.link(cam)
    sc.camera = cam
    cam.rotation_mode = "QUATERNION"
    return cam


def key_camera(cam, pos, tgt, lens, roll=None, jitter=None, frame_start=1):
    """Key location, rotation (quaternion, so it never flips) and lens on every frame."""
    n = len(pos)
    for i in range(n):
        f = frame_start + i
        p = Vector(pos[i])
        q = (Vector(tgt[i]) - p).normalized().to_track_quat("-Z", "Y")
        if roll is not None:
            q = q @ Quaternion((0, 0, 1), float(roll[i]))
        if jitter is not None:
            q = q @ Euler(tuple(jitter[i])).to_quaternion()
        cam.location = p
        cam.rotation_quaternion = q
        cam.data.lens = float(lens[i])
        cam.keyframe_insert("location", frame=f)
        cam.keyframe_insert("rotation_quaternion", frame=f)
        cam.data.keyframe_insert("lens", frame=f)
