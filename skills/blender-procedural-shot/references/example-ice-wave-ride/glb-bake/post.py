"""Display-referred bakes -> emissive textures that survive Subclip's renderer.
Subclip draws custom GLBs with three.js NeutralToneMapping. A baked material ships as black base colour +
emissive texture x emissive_strength E (specular 0), so the screen shows Neutral(E * tex_linear).
This inverts Neutral so the screen pixel equals the Cycles AgX Punchy pixel.
Usage: Blender -b --factory-startup -P post.py"""
import bpy, os, glob, json, time
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
BAKE = os.path.join(HERE, "bake")
TEX = os.path.join(HERE, "tex")
os.makedirs(TEX, exist_ok=True)
E = 2.0


def s2l(x):
    return np.where(x <= 0.04045, x / 12.92, ((x + 0.055) / 1.055) ** 2.4)


def l2s(x):
    x = np.clip(x, 0, 1)
    return np.where(x <= 0.0031308, x * 12.92, 1.055 * np.power(x, 1 / 2.4) - 0.055)


def neutral(c):
    start, desat = 0.8 - 0.04, 0.15
    x = c.min(1, keepdims=True)
    off = np.where(x < 0.08, x - 6.25 * x * x, 0.04)
    c = c - off
    peak = c.max(1, keepdims=True)
    d = 1 - start
    newpeak = 1 - d * d / (peak + d - start)
    comp = peak >= start
    scale = np.where(comp, newpeak / np.maximum(peak, 1e-6), 1.0)
    cc = c * scale
    g = 1 - 1 / (desat * (peak - newpeak) + 1)
    out = cc * (1 - g) + newpeak * g
    return np.where(comp, out, c)


def invert(D):
    L = np.where(D < 0.04, 0.4 * np.sqrt(np.maximum(D, 0)), D + 0.04)
    L = np.clip(L, 0, E)
    for _ in range(80):
        L = np.clip(L + (D - neutral(L)), 0, E)
    return L


t_all = time.time()
report = {}
only = os.environ.get("ONLY")
for p in sorted(glob.glob(os.path.join(BAKE, "*_disp.png"))):
    name = os.path.basename(p)[:-9]
    if only and name not in only.split(","):
        continue
    t0 = time.time()
    img = bpy.data.images.load(p)
    w, h = img.size
    px = np.empty(w * h * 4, np.float32)
    img.pixels.foreach_get(px)
    px = px.reshape(-1, 4)
    D = s2l(px[:, :3].astype(np.float64))
    L = invert(D)
    err = np.abs(neutral(L) - D)
    out = px.copy()
    out[:, :3] = l2s(L / E)
    out[:, 3] = 1.0
    o = bpy.data.images.new("T_" + name, w, h, alpha=False)
    o.pixels.foreach_set(out.ravel())
    o.filepath_raw = os.path.join(TEX, name + ".png")
    o.file_format = "PNG"
    o.save()
    report[name] = {"sec": round(time.time() - t0, 1), "max_err": float(err.max()), "p99_err": float(np.percentile(err, 99)),
                    "clipped_frac": float((L >= E - 1e-4).any(1).mean())}
    print("POST", name, report[name], flush=True)
    bpy.data.images.remove(img)
    bpy.data.images.remove(o)
report["_total_sec"] = round(time.time() - t_all, 1)
old = json.load(open(os.path.join(HERE, "timing_post.json"))) if os.path.exists(os.path.join(HERE, "timing_post.json")) else {}
old.update(report)
json.dump(old, open(os.path.join(HERE, "timing_post.json"), "w"), indent=1)
