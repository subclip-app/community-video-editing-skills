"""An arc-length path for a subject that travels: a road, a trail, a track, a river, a flight line.

Two ways to make one:
    path = CurvaturePath.from_curvature(kappa, s_min=-70, s_max=270)   # kappa(s) -> 1/m, smooth by design
    path = CurvaturePath.from_points([(0, 0), (20, 5), (60, -10), (90, 0)])  # a polyline you sketched in metres

Everything is vectorised over s (metres along the path):
    x, y, heading, curvature = path.eval(s)
    pos, tangent, right, k = path.frame(s)         # mathutils vectors at one s
    xyz = path.to_world(s, d, z)                   # path coordinates (s along, d sideways, z up) to world
    s, d = path.to_path(xs, ys)                    # world xy back to path coordinates

d > 0 is the right-hand side when facing along the path. Building the set in (s, d, z) makes
"the cliff on the left, the sea on the right" a one-line rule that survives any change to the path.

Speed: a SpeedProfile maps film time to distance. Wheels, hooves, tracks and props read the same s(t),
so nothing can slide.

Pure numpy plus mathutils; runs inside Blender's Python.
"""
import math
import numpy as np
from mathutils import Vector, kdtree


def _smooth(a, w):
    if w < 3:
        return a
    k = np.hanning(w)
    k /= k.sum()
    pad = np.pad(a, (w // 2, w - 1 - w // 2), mode="edge")
    return np.convolve(pad, k, mode="valid")


class CurvaturePath:
    def __init__(self, S, X, Y, TH, K, z=None):
        self.S, self.X, self.Y, self.TH, self.K = S, X, Y, TH, K
        self.Z = np.zeros_like(S) if z is None else z
        self._kd = None

    # ------------------------------------------------------------------ constructors
    @classmethod
    def from_curvature(cls, kappa, s_min=-50.0, s_max=250.0, ds=0.05, origin_s=0.0, heading0=math.pi / 2):
        """Integrate heading from curvature, then position from heading. The path passes through the world
        origin at s = origin_s with the given heading (default: facing +Y)."""
        S = np.arange(s_min, s_max + ds * 0.5, ds)
        K = np.asarray(kappa(S), float)
        TH = np.concatenate([[0.0], np.cumsum((K[1:] + K[:-1]) * 0.5 * ds)])
        i0 = int(np.argmin(np.abs(S - origin_s)))
        TH = TH - TH[i0] + heading0
        cx, cy = np.cos(TH), np.sin(TH)
        X = np.concatenate([[0.0], np.cumsum((cx[1:] + cx[:-1]) * 0.5 * ds)])
        Y = np.concatenate([[0.0], np.cumsum((cy[1:] + cy[:-1]) * 0.5 * ds)])
        return cls(S, X - X[i0], Y - Y[i0], TH, K)

    @classmethod
    def from_points(cls, pts, ds=0.05, smooth_m=6.0, closed=False, heights=None):
        """A path through sketched xy points (metres). Resampled by arc length with a Catmull-Rom spline,
        curvature from the smoothed heading, so lean and steer stay continuous. heights: optional z per point."""
        P = np.asarray(pts, float)
        if closed:
            P = np.vstack([P, P[:1]])
        Pp = np.vstack([2 * P[0] - P[1], P, 2 * P[-1] - P[-2]])
        dense = []
        for i in range(1, len(Pp) - 2):
            p0, p1, p2, p3 = Pp[i - 1], Pp[i], Pp[i + 1], Pp[i + 2]
            for u in np.linspace(0, 1, 40, endpoint=False):
                dense.append(0.5 * ((2 * p1) + (-p0 + p2) * u + (2 * p0 - 5 * p1 + 4 * p2 - p3) * u ** 2
                                    + (-p0 + 3 * p1 - 3 * p2 + p3) * u ** 3))
        dense.append(P[-1])
        D = np.asarray(dense)
        seg = np.linalg.norm(np.diff(D, axis=0), axis=1)
        L = np.concatenate([[0.0], np.cumsum(seg)])
        S = np.arange(0.0, L[-1], ds)
        X, Y = np.interp(S, L, D[:, 0]), np.interp(S, L, D[:, 1])
        TH = np.unwrap(np.arctan2(np.gradient(Y), np.gradient(X)))
        TH = _smooth(TH, max(3, int(smooth_m / ds) | 1))
        K = np.gradient(TH, ds)
        Z = None
        if heights is not None:
            Lp = np.concatenate([[0.0], np.cumsum(np.linalg.norm(np.diff(P, axis=0), axis=1))])
            Z = np.interp(S, Lp / Lp[-1] * L[-1], np.asarray(heights, float))
        return cls(S, X, Y, TH, K, Z)

    # ------------------------------------------------------------------ queries
    @property
    def length(self):
        return float(self.S[-1] - self.S[0])

    def eval(self, s):
        s = np.asarray(s, dtype=float)
        return (np.interp(s, self.S, self.X), np.interp(s, self.S, self.Y),
                np.interp(s, self.S, self.TH), np.interp(s, self.S, self.K))

    def height(self, s):
        return np.interp(np.asarray(s, float), self.S, self.Z)

    def frame(self, s):
        x, y, th, k = self.eval(float(s))
        pos = Vector((float(x), float(y), float(self.height(s))))
        tan = Vector((math.cos(th), math.sin(th), 0.0))
        right = Vector((math.sin(th), -math.cos(th), 0.0))
        return pos, tan, right, float(k)

    def to_world(self, s, d, z):
        x, y, th, _ = self.eval(s)
        d = np.asarray(d, dtype=float)
        return np.stack([x + d * np.sin(th), y - d * np.cos(th),
                         np.broadcast_to(np.asarray(z, float), x.shape)], -1)

    def to_path(self, xs, ys):
        if self._kd is None:
            self._kd = kdtree.KDTree(len(self.S))
            for i in range(len(self.S)):
                self._kd.insert((self.X[i], self.Y[i], 0.0), i)
            self._kd.balance()
        xs, ys = np.atleast_1d(xs), np.atleast_1d(ys)
        out_s, out_d = np.empty(len(xs)), np.empty(len(xs))
        for j in range(len(xs)):
            _, i, _ = self._kd.find((xs[j], ys[j], 0.0))
            th = self.TH[i]
            out_s[j] = self.S[i]
            out_d[j] = (xs[j] - self.X[i]) * math.sin(th) - (ys[j] - self.Y[i]) * math.cos(th)
        return out_s, out_d


class SpeedProfile:
    """Distance along the path as a function of film time. Give speed keys (t, m/s); distance is the exact
    integral of the smoothstep-blended speed, so s(t) and v(t) always agree."""

    def __init__(self, keys, s0=0.0, dt=1.0 / 480):
        self.keys = sorted(keys)
        T = np.array([k[0] for k in self.keys], float)
        V = np.array([k[1] for k in self.keys], float)
        self._t = np.arange(min(0.0, T[0]), T[-1] + 60.0, dt)
        idx = np.clip(np.searchsorted(T, self._t) - 1, 0, len(T) - 1)
        nxt = np.clip(idx + 1, 0, len(T) - 1)
        span = np.maximum(T[nxt] - T[idx], 1e-9)
        u = np.clip((self._t - T[idx]) / span, 0, 1)
        u = u * u * (3 - 2 * u)
        self._v = V[idx] + (V[nxt] - V[idx]) * u
        self._s = s0 + np.concatenate([[0.0], np.cumsum((self._v[1:] + self._v[:-1]) * 0.5 * dt)])
        self._s -= np.interp(0.0, self._t, self._s) - s0

    def s(self, t):
        return np.interp(np.asarray(t, float), self._t, self._s)

    def v(self, t):
        return np.interp(np.asarray(t, float), self._t, self._v)


def smooth(a, w):
    """Hann-window smoothing that keeps the array length (odd w)."""
    return _smooth(np.asarray(a, float), w)
