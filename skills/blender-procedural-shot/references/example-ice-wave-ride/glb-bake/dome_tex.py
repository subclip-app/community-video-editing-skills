"""Sky dome texture from the rendered equirect panorama (display-referred): fill below the horizon with the
horizon colour (the sea disc covers it; this hides the thin gap), then invert Neutral like post.py."""
import bpy, os, time, json
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
src = open(os.path.join(HERE, "post.py")).read()
exec(src[:src.index("t_all = time.time()")])
t0 = time.time()
img = bpy.data.images.load(os.path.join(HERE, "sky_panorama_4096x2048.png"))
w, h = img.size
px = np.empty(w * h * 4, np.float32); img.pixels.foreach_get(px); px = px.reshape(h, w, 4)  # row 0 = bottom
hz = h // 2
ref = px[hz + 2:hz + 6].mean(0)  # just above the horizon
px[:hz + 1] = ref[None] * 0.9
D = s2l(px[..., :3].reshape(-1, 3).astype(np.float64))
L = invert(D)
out = np.ones((h * w, 4), np.float32); out[:, :3] = l2s(L / E)
o = bpy.data.images.new("T_SkyDome", w, h, alpha=False)
o.pixels.foreach_set(out.ravel()); o.filepath_raw = os.path.join(TEX, "SkyDome.png"); o.file_format = "PNG"; o.save()
print("DOME_TEX", round(time.time() - t0, 1), "clipped", float((L >= E - 1e-4).any(1).mean()), flush=True)
