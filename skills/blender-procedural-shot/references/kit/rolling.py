"""Rolling contact, gearing, lean and steer: the maths that keeps a moving subject from sliding.

Every function takes arrays over frames and returns arrays, so a stage can compute the whole shot first,
check it, then key it. All angles in radians, distances in metres, speeds in m/s.

    wheel = wheel_angle(s, radius)                         # rolls without slip: angle = distance / radius
    front = steered_wheel_angle(s, radius, steer)          # a steered wheel runs a longer arc
    crank = geared_angle(wheel, driver_teeth=32, driven_teeth=14)
    lean  = lean_from_curvature(v, k_ahead)                # bikes, motorbikes, skiers, birds: tan(phi) = v^2 k / g
    bank  = bank_from_curvature(v, k, max_deg=30)          # trains, rollercoasters, planes: same law, capped
    steer = steer_from_curvature(k_front, wheelbase, caster_rad)
    yaw   = heading_follow(heading, lag_frames)            # a trailer, a carriage, a towed object

Wheels, tracks and belts: one rule, angle = distance / radius. Tank tracks and conveyor belts: offset the
texture or the link array by the same distance. Legs (horse, robot walker): plant each foot for a stance
phase that lasts stride_length / v and swing it in the rest; foot_phase gives the phase per frame.
"""
import math
import numpy as np

G = 9.81


def smooth(a, w):
    a = np.asarray(a, float)
    if w < 3:
        return a
    k = np.hanning(w)
    k /= k.sum()
    pad = np.pad(a, (w // 2, w - 1 - w // 2), mode="edge")
    return np.convolve(pad, k, mode="valid")


def wheel_angle(s, radius):
    s = np.asarray(s, float)
    return (s - s[0]) / radius


def steered_wheel_angle(s, radius, steer):
    """A steered wheel travels ds / cos(steer) for each ds of the rear contact point."""
    s = np.asarray(s, float)
    ds = np.diff(s, prepend=s[0])
    return np.cumsum(ds / np.cos(np.asarray(steer, float))) / radius


def geared_angle(driven_angle, driver_teeth, driven_teeth):
    """Angle of the driving gear (crank, motor) from the driven one (wheel): driver turns slower by teeth ratio."""
    return np.asarray(driven_angle, float) * driven_teeth / driver_teeth


def chain_travel(driver_angle, driver_pitch_radius):
    """Length of chain or belt that has passed a point."""
    return np.asarray(driver_angle, float) * driver_pitch_radius


def sprocket_pitch_radius(teeth, pitch=0.0127):
    return pitch / (2 * math.sin(math.pi / teeth))


def lean_from_curvature(v, k, smooth_frames=13):
    """Steady-turn lean of a balancing vehicle: tan(phi) = v^2 k / g. Positive k (turning left) leans left."""
    return smooth(np.arctan(np.asarray(v, float) ** 2 * np.asarray(k, float) / G), smooth_frames)


def bank_from_curvature(v, k, max_deg=35.0, gain=1.0, smooth_frames=13):
    """Banking of a track, rail or aircraft. Same law, scaled and capped."""
    phi = np.arctan(gain * np.asarray(v, float) ** 2 * np.asarray(k, float) / G)
    return smooth(np.clip(phi, -math.radians(max_deg), math.radians(max_deg)), smooth_frames)


def steer_from_curvature(k_front, wheelbase, caster_rad=0.0, smooth_frames=9):
    """Kinematic steer angle about the steering axis: tan(delta) = wheelbase * k, divided by cos(caster)."""
    delta = np.arctan(wheelbase * np.asarray(k_front, float))
    return smooth(delta / math.cos(caster_rad), smooth_frames)


def heading_follow(heading, lag_frames):
    """Heading of something towed or trailing, lagging the leader by a number of frames."""
    h = np.asarray(heading, float)
    return np.concatenate([np.full(lag_frames, h[0]), h[:-lag_frames]]) if lag_frames > 0 else h


def foot_phase(s, stride_length, offset=0.0):
    """Gait phase in [0, 1) per frame from distance travelled. Stance while phase < duty, swing after."""
    return np.mod(np.asarray(s, float) / stride_length + offset, 1.0)


def contact_slip_mm(angle, travelled, radius):
    """Worst per-frame difference between arc rolled and distance travelled, in millimetres.
    angle: wheel angle per frame. travelled: distance per frame (from positions). 0 means no slip."""
    a = np.diff(np.asarray(angle, float)) * radius
    d = np.diff(np.asarray(travelled, float))
    return float(np.max(np.abs(np.abs(a) - np.abs(d))) * 1000) if len(a) else 0.0
