"""Sound design synthesised from the scene's own motion data (motion.json from motion_export.py).
No samples and no music: every layer is driven by a number the picture also uses, so it cannot drift.

Needs Python 3 with numpy and scipy (outside Blender). A scene's mix script imports this and builds layers:

    from motion_sound import Motion, rolling, periodic, wind, proximity_whoosh, ambience, scatter_events, \
        reverb, master, write_wav
    m = Motion("work/motion.json", speed=1.0)
    rng = np.random.default_rng(1)
    layers = {
        "wheels": rolling(m, rng, rate_key="wheel_omega", per_rev=36, source_key="rear_axle"),
        "drive":  periodic(m, rng, angle_key="crank_angle", per_rev=32, source_key="bb"),
        "wind":   wind(m, rng),
    }
    mix = master(sum(layers.values()), lufs_target=-16.0)
    write_wav("work/sound.wav", mix)

Layer ideas by subject:
  wheels, rollers, tracks   rolling(): impacts at the real tread or link rate, plus surface hiss with speed
  chain, gears, motor       periodic(): tooth or firing rate from an angle; for an engine use cylinders/2 per rev
  hooves, footsteps         scatter at foot_phase stance starts (from rolling.foot_phase), one event each
  wind, air                 wind(): camera speed and height; whoosh near rock, trees or walls
  place                     ambience(): sea, river, crowd hum, machine room, muffled while something blocks it
  events                    scatter_events(): drips, creaks, clanks, sparks, only while a flag is true

speed: playback speed of the delivered video. 1.5 means the frames play 1.5x faster (for example 720 frames
rendered for 24 fps played at 36 fps), and every rate is scaled to match.
Each source is panned to where it sits in the frame, from the camera rotation and lens of that frame.
master() normalises to an integrated loudness (ITU-R BS.1770 K-weighting with gating) and holds peaks under
the ceiling with a look-ahead limiter.
"""
import json
import math
import wave
import numpy as np
from scipy import signal

SR = 48000


# --------------------------------------------------------------------------- filters
def bp(x, lo, hi, order=2):
    return signal.sosfilt(signal.butter(order, [lo, hi], btype="band", fs=SR, output="sos"), x)


def lp(x, f, order=2):
    return signal.sosfilt(signal.butter(order, f, btype="low", fs=SR, output="sos"), x)


def hp(x, f, order=2):
    return signal.sosfilt(signal.butter(order, f, btype="high", fs=SR, output="sos"), x)


def phase(rate_hz):
    """Running phase (cycles) of a time-varying rate, per sample."""
    return np.cumsum(rate_hz) / SR


def pan_stereo(mono, pan):
    a = (pan + 1) * math.pi / 4
    return np.stack([mono * np.cos(a), mono * np.sin(a)], -1)


# --------------------------------------------------------------------------- motion data
class Motion:
    def __init__(self, path, speed=1.0):
        d = json.load(open(path))
        self.meta = {k: v for k, v in d.items() if k != "frames"}
        self.fr = d["frames"]
        self.fps = d["fps"]
        self.speed = speed
        self.n_frames = len(self.fr)
        self.dur_out = self.n_frames / self.fps / speed
        self.N = int(self.dur_out * SR)
        self.tau = np.arange(self.N) / SR
        self.fidx = self.tau * speed * self.fps
        self.fi = np.arange(self.n_frames)
        self.cam = self.get("cam")
        self.rot = np.array([f["cam_rot"] for f in self.fr])
        self.lens = self.get("lens")

    def get(self, key):
        return np.array([f[key] for f in self.fr], float)

    def per_sample(self, arr):
        arr = np.asarray(arr, float)
        if arr.ndim == 1:
            return np.interp(self.fidx, self.fi, arr)
        return np.stack([np.interp(self.fidx, self.fi, arr[:, k]) for k in range(arr.shape[1])], -1)

    def project(self, pts, sensor_half=18.0):
        """Per-frame pan (-1..1 from the horizontal position in frame) and distance of a point or a track."""
        pts = np.asarray(pts, float)
        if pts.ndim == 1:
            pts = np.broadcast_to(pts, self.cam.shape)
        rel = pts - self.cam
        right, back = self.rot[:, :, 0], self.rot[:, :, 2]
        x = np.einsum("ij,ij->i", rel, right)
        z = -np.einsum("ij,ij->i", rel, back)
        ndc = x / np.maximum(np.abs(z), 0.3) / (sensor_half / self.lens)
        pan = np.where(z > 0, np.clip(ndc, -1, 1), np.clip(np.sign(x) * 0.8, -1, 1))
        return pan, np.linalg.norm(rel, axis=1)

    def place(self, mono, source):
        """Pan and attenuate a mono layer by a source track (key name or array of xyz per frame)."""
        pts = self.get(source) if isinstance(source, str) else source
        pan, dist = self.project(pts)
        return pan_stereo(mono * self.per_sample(1.0 / np.maximum(dist, 1.0)), self.per_sample(pan))


# --------------------------------------------------------------------------- layers
def rolling(m, rng, rate_key, per_rev, source_key, speed_key="v", hiss_band=(2500, 7500), hiss_ref=6.0):
    """Tread impacts at the real rate: rate_key is an angular speed in rad/s per frame, per_rev the knobs,
    lugs or links per revolution. Plus a surface hiss that grows with the square of speed."""
    rate = m.per_sample(m.get(rate_key) / (2 * math.pi) * per_rev) * m.speed
    ph = phase(rate)
    env = np.exp(-(ph - np.floor(ph)) * 9.0)
    knock = bp(rng.standard_normal(m.N), 120, 900) * env
    hum = 0.5 * np.sin(2 * np.pi * ph) + 0.25 * np.sin(4 * np.pi * ph + 0.4)
    hiss = bp(rng.standard_normal(m.N), *hiss_band) * (m.per_sample(m.get(speed_key)) / hiss_ref) ** 2 * 0.35
    return m.place(0.6 * knock + 0.18 * hum + hiss, source_key)


def periodic(m, rng, angle_key, per_rev, source_key, band=(1400, 3600), strokes_per_rev=2):
    """A whir or buzz at teeth (or firings) per revolution of an angle track, swelling with each stroke."""
    ang = m.per_sample(m.get(angle_key))
    rate = np.gradient(ang) * SR / (2 * np.pi)
    tooth = phase(rate * per_rev)
    tick = np.exp(-(tooth - np.floor(tooth)) * 14.0)
    whir = bp(rng.standard_normal(m.N), *band) * (0.35 + 0.65 * tick)
    stroke = 0.55 + 0.45 * np.abs(np.sin(ang * strokes_per_rev / 2))
    return m.place((whir * 0.6 + 0.3 * np.sin(2 * np.pi * tooth) * tick) * stroke, source_key)


def wind(m, rng, ground_key=None, ref_speed=7.0):
    """Wind from the camera's own speed, louder when it is high above the ground."""
    spd = np.linalg.norm(np.gradient(m.cam, 1.0 / m.fps, axis=0), axis=1)
    ground = m.get(ground_key) if ground_key else np.zeros(m.n_frames)
    height = np.clip(m.cam[:, 2] - ground, 0, 10)
    amt = m.per_sample((spd / ref_speed) ** 2 * (0.6 + 0.4 * height / 5.0))
    out = []
    for ch in range(2):
        n = rng.standard_normal(m.N)
        gust = 0.75 + 0.25 * np.sin(2 * np.pi * phase(np.full(m.N, 0.23 + 0.05 * ch)) + ch)
        out.append((lp(n, 500) + bp(n, 500, 2500) * 0.25 * np.clip(amt, 0, 2)) * amt * gust)
    return np.stack(out, -1) * 0.5


def proximity_whoosh(m, rng, dist_key, source, near=1.6, span=1.1):
    """A whoosh when the camera skims something: dist_key is the per-frame distance in metres."""
    spd = np.linalg.norm(np.gradient(m.cam, 1.0 / m.fps, axis=0), axis=1)
    p = m.per_sample(np.clip((near - m.get(dist_key)) / span, 0, 1) ** 1.5 * np.clip(spd / 5.0, 0, 1.5))
    n = rng.standard_normal(m.N)
    sig = bp(n, 300, 900) * p + bp(n, 900, 2400) * p ** 1.5 + bp(n, 2400, 6000) * p ** 2.5 * 0.6
    pts = m.get(source) if isinstance(source, str) else source
    pan, _ = m.project(pts)
    return pan_stereo(sig * 1.8, m.per_sample(pan))


def ambience(m, rng, source, swell_hz=0.09, muffle_key=None, muffle=0.25):
    """Broadband place sound (sea, river, traffic, crowd) that swells slowly; muffled while a flag is set."""
    T = m.N
    n = hp(np.cumsum(rng.standard_normal(T)), 40)
    brown = n / (np.abs(n).max() + 1e-9)
    sw = 0.55 + 0.45 * np.sin(2 * np.pi * phase(np.full(T, swell_hz * m.speed))) ** 2
    wash = bp(rng.standard_normal(T), 400, 3000) * sw ** 3
    g = np.ones(T)
    if muffle_key:
        g = lp(m.per_sample(np.where(m.get(muffle_key) > 0, muffle, 1.0)), 2.0, 1)
    pts = m.get(source) if isinstance(source, str) else source
    pan, _ = m.project(pts)
    return pan_stereo((lp(brown, 900) * 1.4 + wash * 0.6) * sw * g, m.per_sample(pan) * 0.85)


def synth_event(kind, rng):
    """A short synthesised one-shot: drip, creak, groan, crack, clank, tick."""
    if kind == "drip":
        tt = np.arange(int(0.09 * SR)) / SR
        f0 = rng.uniform(1400, 3800)
        return np.sin(2 * np.pi * (f0 * tt + f0 * 4.8 * tt * tt)) * np.exp(-tt * 55) * 0.5
    if kind == "creak":
        tt = np.arange(int(rng.uniform(0.5, 1.3) * SR)) / SR
        f = rng.uniform(70, 160) * (1 + 0.4 * np.sin(2 * np.pi * rng.uniform(0.6, 1.4) * tt))
        saw = signal.sawtooth(2 * np.pi * np.cumsum(f) / SR)
        grain = (rng.random(len(tt)) < 0.02).astype(float)
        return (bp(saw, 150, 1200) * 0.6 + bp(grain, 300, 2000) * 0.8) * np.sin(np.pi * tt / tt[-1]) ** 2 * 0.6
    if kind == "groan":
        tt = np.arange(int(rng.uniform(1.8, 3.2) * SR)) / SR
        f = rng.uniform(38, 70) * (1 - 0.25 * tt / tt[-1])
        ph = np.cumsum(f) / SR
        s = (np.sin(2 * np.pi * ph) + 0.4 * np.sin(4 * np.pi * ph)) * np.sin(np.pi * tt / tt[-1]) * 1.2
        return lp(s + 0.15 * bp(rng.standard_normal(len(tt)), 60, 300), 400)
    if kind == "clank":
        tt = np.arange(int(0.4 * SR)) / SR
        return sum(np.sin(2 * np.pi * fr * tt) * np.exp(-tt * rng.uniform(10, 25)) for fr in rng.uniform(300, 2400, 5)) * 0.3
    if kind == "tick":
        tt = np.arange(int(0.03 * SR)) / SR
        return hp(rng.standard_normal(len(tt)), 2000) * np.exp(-tt * 200) * 0.6
    tt = np.arange(int(0.6 * SR)) / SR  # crack
    click = rng.standard_normal(len(tt)) * np.exp(-tt * 90)
    ring = sum(np.sin(2 * np.pi * fr * tt + rng.uniform(0, 6)) * np.exp(-tt * rng.uniform(8, 20)) for fr in rng.uniform(700, 3200, 4))
    return hp(click, 400) * 1.6 + ring * 0.25


def scatter_events(m, rng, rates, active_key=None, position=None, gain=3.0):
    """Poisson-scattered one-shots in scene time. rates: {"drip": 3.5, "creak": 0.45} events per second.
    active_key: a per-frame flag; events only sound while it is true. position(frame_index, rng) -> xyz or None
    places each event in the world (None skips it); without it events sit in the centre."""
    dry = np.zeros((m.N, 2))
    T = m.n_frames / m.fps
    active = m.get(active_key) if active_key else np.ones(m.n_frames)
    events = []
    for kind, r in rates.items():
        t = rng.exponential(1 / r)
        while t < T:
            events.append((t, kind))
            t += rng.exponential(1 / r)
    counts = {k: 0 for k in rates}
    for t, kind in events:
        fi = int(t * m.fps)
        if fi >= m.n_frames or not active[fi]:
            continue
        pan, g = 0.0, 0.5
        if position is not None:
            src = position(fi, rng)
            if src is None:
                continue
            rel = np.asarray(src) - m.cam[fi]
            right, back = m.rot[fi][:, 0], m.rot[fi][:, 2]
            x, z = rel @ right, -(rel @ back)
            pan = float(np.clip(x / max(abs(z), 0.3) / (18.0 / m.lens[fi]), -1, 1)) if z > 0 else float(np.sign(x) * 0.8)
            g = 1.0 / max(np.linalg.norm(rel), 1.5)
        s = synth_event(kind, rng)
        n0 = int(t / m.speed * SR)
        end = min(m.N, n0 + len(s))
        if end <= n0:
            continue
        seg = s[: end - n0] * g * gain
        a = (pan + 1) * math.pi / 4
        dry[n0:end, 0] += seg * math.cos(a)
        dry[n0:end, 1] += seg * math.sin(a)
        counts[kind] += 1
    return dry, counts


def reverb(x, rng, rt60=3.8, length=4.5, early=((0.011, 0.6), (0.023, 0.45), (0.037, 0.35), (0.053, 0.3), (0.079, 0.22))):
    """A synthetic room: decaying noise with early reflections. Long rt60 for caves and halls, short for rooms."""
    L = int(length * SR)
    tt = np.arange(L) / SR
    out = np.zeros((len(x) + L - 1, 2))
    for ch in range(2):
        n = rng.standard_normal(L)
        ir = lp(n, 2200) * np.exp(-6.9 * tt / rt60) + hp(n, 2200) * np.exp(-6.9 * tt / (rt60 * 0.3)) * 0.5
        for d, g in early:
            ir[int((d + 0.004 * ch * (d > 0.03)) * SR)] += g
        ir /= np.sqrt(np.sum(ir ** 2))
        out[:, ch] = signal.fftconvolve(x[:, ch] + 0.3 * x[:, 1 - ch], ir)
    return out[: len(x)]


# --------------------------------------------------------------------------- loudness and output
def k_weight(x):
    b1, a1 = [1.53512485958697, -2.69169618940638, 1.19839281085285], [1.0, -1.69065929318241, 0.73248077421585]
    b2, a2 = [1.0, -2.0, 1.0], [1.0, -1.99004745483398, 0.99007225036621]
    return signal.lfilter(b2, a2, signal.lfilter(b1, a1, x, axis=0), axis=0)


def lufs(x):
    y = k_weight(x)
    blk, hop = int(0.4 * SR), int(0.1 * SR)
    ms = np.array([np.mean(y[i:i + blk] ** 2, axis=0).sum() for i in range(0, len(y) - blk, hop)])
    ms_a = ms[-0.691 + 10 * np.log10(ms + 1e-12) > -70]
    rel = -0.691 + 10 * np.log10(ms_a.mean()) - 10
    ms_r = ms_a[(-0.691 + 10 * np.log10(ms_a + 1e-12)) > rel]
    return -0.691 + 10 * np.log10(ms_r.mean())


def limiter(x, ceiling=0.89, release=0.08):
    peak = np.abs(x).max(1)
    look = int(0.005 * SR)
    pk = np.lib.stride_tricks.sliding_window_view(np.pad(peak, (0, look)), look + 1).max(1)
    g = np.minimum(1.0, ceiling / np.maximum(pk, 1e-9))
    a = math.exp(-1 / (release * SR))
    out = np.empty_like(g)
    cur = 1.0
    for i in range(len(g)):
        cur = g[i] if g[i] < cur else g[i] + (cur - g[i]) * a
        out[i] = cur
    return x * out[:, None]


def master(mix, lufs_target=-16.0, ceiling=0.89, passes=6):
    mix = hp(mix.T, 25).T
    for _ in range(passes):
        mix = limiter(mix * 10 ** ((lufs_target - lufs(mix)) / 20), ceiling)
    return mix


def write_wav(path, x):
    y = np.clip(x, -1, 1)
    with wave.open(path, "wb") as w:
        w.setnchannels(2)
        w.setsampwidth(2)
        w.setframerate(SR)
        w.writeframes((y * 32767).astype("<i2").tobytes())


def report(path, mix, layers, extra=None):
    r = {"out": path, "seconds": round(len(mix) / SR, 3), "lufs": round(lufs(mix), 2),
         "peak_dbfs": round(20 * math.log10(np.abs(mix).max() + 1e-12), 2),
         "layer_rms_db": {k: round(20 * math.log10(np.sqrt(np.mean(v ** 2)) + 1e-12), 1) for k, v in layers.items()}}
    r.update(extra or {})
    return r
