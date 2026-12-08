"""Shared constants, the ride path and helpers for the example scene: a bike ride under a frozen wave.

Coordinates: metres, Z up. The ride path is an arc-length parametrised curve s -> (x, y) built by the kit's
CurvaturePath from a curvature function. d is the signed lateral offset: d > 0 is the sea (open) side,
d < 0 is the cliff side. The mesh, material and noise helpers come from the kit (mesh_kit.py).
"""
import os
import sys
import math
import numpy as np

KIT = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "kit")
if KIT not in sys.path:
    sys.path.insert(0, KIT)

from mesh_kit import *            # noqa: F401,F403  collection, MeshBuilder, tube, lathe, box, principled, fbm1
from mesh_kit import collection, mesh_obj, empty, parent_keep, MeshBuilder, tube, lathe, box, toothed_ring, \
    new_mat, principled, fbm1, hash_noise1, smoothstep  # noqa: F401
from path_curve import CurvaturePath

FPS = 24
NFRAMES = 720
DUR = NFRAMES / FPS
WHEEL_R = 0.368          # 29 x 2.3 tyre outer radius
CHAINRING_T = 32
COG_T = 14
CHAIN_PITCH = 0.0127
KNOBS_PER_REV = 36       # centre-row knobs per tyre revolution
TUNNEL_END = 84.0        # s where the curl has fully peeled away
PEEL_START = 66.0        # s where the lip starts to tear
S_MIN, S_MAX, DS = -70.0, 270.0, 0.05
PATH_HALF_W = 1.6
SEA_Z = -0.45


def work_dir():
    """Where outputs such as motion.json go: the folder of the .blend being built (set by shot_build.py)."""
    import bpy
    return bpy.context.scene.get("work_dir") or os.getcwd()


# --------------------------------------------------------------------------- path
def _kappa(s):
    ramp = np.clip((s - 4.0) / 14.0, 0.0, 1.0)
    ramp = ramp * ramp * (3 - 2 * ramp)
    k = 0.040 * np.sin(2 * np.pi * (s - 4.0) / 74.0) + 0.012 * np.sin(2 * np.pi * (s - 4.0) / 31.0 + 1.0)
    return k * ramp


PATH = CurvaturePath.from_curvature(_kappa, S_MIN, S_MAX, DS)


def path_eval(s):
    """Vectorised: returns x, y, heading, curvature at arc length s."""
    return PATH.eval(s)


def path_frame(s):
    return PATH.frame(s)


def to_world(s, d, z):
    """Vectorised path coords -> world xyz (N,3)."""
    return PATH.to_world(s, d, z)


def world_to_path(xs, ys):
    """Nearest-point projection of world xy onto the path. Returns s, d arrays."""
    return PATH.to_path(xs, ys)


def rider_s(t):
    """Distance travelled along the path at time t (seconds). Speed 5.5 m/s +- 0.3."""
    t = np.asarray(t, dtype=float)
    return 5.5 * t + 0.3 * 13.0 / (2 * np.pi) * (1 - np.cos(2 * np.pi * t / 13.0))


def rider_v(t):
    t = np.asarray(t, dtype=float)
    return 5.5 + 0.3 * np.sin(2 * np.pi * t / 13.0)


