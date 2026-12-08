"""flat_map.py PROJECT [--name NAME] : a flat world map layer for the globe beats, as one HyperFrames layer source.

Added for the Subclip adaptation. Use it when Subclip's Cesium globe (map-explainer) does not render: on 2026-12-08 our
globe beats failed in the cloud render, in a local export ("Cesium map tiles did not settle") and in view_frame.
This layer draws an equirectangular world map instead: land from Natural Earth 110m (the world-atlas package, loaded
with fetch from a public CDN), a dive from the whole world to a place, a yellow arc drawn from place to place with a
moving camera, white pins and lowercase labels. It is opaque only during the beats, so put it UNDER the text layer.

Reads PROJECT/map.json:
  {"places": {"luoyang": [34.62, 112.45], "samarkand": [39.65, 66.96]},
   "beats": [[0.0, 1.9, "luoyang", null], [7.1, 11.55, "luoyang", "samarkand"]]}
places are [latitude, longitude] from sources.md; each beat is [start s, end s, from, to or null for a dive].
Writes PROJECT/build/layers/NAME.html (default flat-map). Pass its text as `source` to add_runtime_layer
(kind hyperframes) at time 0 with the returned duration, full frame, with a zIndex below the text layer.
Plain Python 3, no packages, no network."""
import json, os, sys

GSAP = "https://cdn.jsdelivr.net/npm/gsap@3.15.0/dist/gsap.min.js"
K, X0, Y0 = 1508 / 360, 46, 73

PAGE = r"""<!doctype html>
<html lang="en"><head><meta charset="utf-8"><title>%(name)s</title>
<script src="GSAP_URL"></script>
<style>
html, body { margin: 0; padding: 0; width: 100%%; height: 100%%; overflow: hidden; background: transparent; }
#root { position: relative; width: 1080px; height: 1920px; overflow: clip; background: transparent; }
#m { position: absolute; left: 0; top: 0; width: 1080px; height: 1920px; }
</style></head>
<body>
<div id="root" data-composition-id="%(name)s" data-start="0" data-duration="%(dur).3f" data-width="1080" data-height="1920" data-fps="30">
<canvas id="m" width="1080" height="1920"></canvas>
</div>
<script>
(function(){
"use strict";
let LAND = new Path2D();
const GRAT = new Path2D();
let lastTime = 0, last = -1;
const CACHE = { world: null, region: null };
function bake(x, y, w, h, k) {
  const cv = document.createElement("canvas"); cv.width = Math.ceil(w * k); cv.height = Math.ceil(h * k);
  const c = cv.getContext("2d"); c.fillStyle = "#2f6bff"; c.fillRect(0, 0, cv.width, cv.height);
  c.scale(k, k); c.translate(-x, -y);
  c.strokeStyle = "rgba(255,255,255,0.18)"; c.lineWidth = 1.2 / k * 1.5; c.stroke(GRAT);
  c.fillStyle = "#7be38a"; c.fill(LAND, "evenodd");
  c.strokeStyle = "#1f8a46"; c.lineWidth = 0.5; c.stroke(LAND);
  return { cv, x, y, w, h };
}
function buildLand(topo) {
  const K = 1508 / 360, P = (lon, lat) => [46 + (lon + 180) * K, 73 + (90 - lat) * K];
  const sc = topo.transform.scale, tr = topo.transform.translate, path = new Path2D();
  const arcs = topo.arcs.map(a => { let x = 0, y = 0; return a.map(p => { x += p[0]; y += p[1]; return [x * sc[0] + tr[0], y * sc[1] + tr[1]]; }); });
  const ring = (ids) => { const pts = []; ids.forEach(i => { const a = i < 0 ? arcs[~i].slice().reverse() : arcs[i]; a.forEach((p, k) => { if (k || !pts.length) pts.push(p); }); }); return pts; };
  topo.objects.land.geometries.forEach(geo => {
    const polys = geo.type === "Polygon" ? [geo.arcs] : geo.arcs;
    polys.forEach(poly => poly.forEach(r => { let prev = null, off = 0; const un = ring(r).map(p => { if (prev !== null) { const d = p[0] + off - prev; if (d > 180) off -= 360; else if (d < -180) off += 360; } prev = p[0] + off; return [p[0] + off, p[1]]; }); const xs = un.map(p => p[0]).sort((u, v) => u - v), sh = -360 * Math.round(xs[xs.length >> 1] / 360); un.forEach((p, k) => { const q = P(p[0] + sh, p[1]); k ? path.lineTo(q[0], q[1]) : path.moveTo(q[0], q[1]); }); path.closePath(); }));
  });
  return path;
}
for (let i = 0; i <= 24; i++) { const x = 46 + i * 62.833; GRAT.moveTo(x, 73); GRAT.lineTo(x, 827); }
for (let j = 0; j <= 12; j++) { const y = 73 + j * 62.833; GRAT.moveTo(46, y); GRAT.lineTo(1554, y); }
const PL = %(pl)s, BEATS = %(beats)s, DUR = %(dur).3f, ID = %(id)s, FPS = 30;
const cv = document.getElementById("m"), g = cv.getContext("2d");
const W = 1080, H = 1920, CY = 1330;
const ease = (t) => t < 0.5 ? 4*t*t*t : 1 - Math.pow(-2*t + 2, 3) / 2;
const cl = (v) => Math.max(0, Math.min(1, v));
const lerp = (a, b, t) => a + (b - a) * t;
function label(txt, x, y) {
  g.font = "bold 72px Arial, sans-serif"; g.textAlign = "center"; g.textBaseline = "top";
  g.lineWidth = 14; g.strokeStyle = "#071319"; g.lineJoin = "round"; g.strokeText(txt, x, y);
  g.fillStyle = "#ffffff"; g.fillText(txt, x, y);
}
function pin(x, y, r) {
  g.beginPath(); g.arc(x, y, r + 7, 0, Math.PI*2); g.fillStyle = "#071319"; g.fill();
  g.beginPath(); g.arc(x, y, r, 0, Math.PI*2); g.fillStyle = "#ffffff"; g.fill();
}
function draw(t) {
  g.clearRect(0, 0, W, H);
  const b = BEATS.find(q => t >= q[0] && t < q[1]);
  if (!b) return;
  const lt = t - b[0], len = b[1] - b[0];
  const A = PL[b[2]], B = b[3] ? PL[b[3]] : null;
  let cx, cy, s, prog = 0;
  if (!B) {
    const k = ease(cl(lt / 1.2));
    s = lerp(0.9, 4.5, k); cx = lerp(800, A[0], k); cy = lerp(450, A[1], k);
  } else {
    const hold = 0.35, travel = Math.max(1.2, len - 1.6);
    const k = cl((lt - hold) / travel); prog = ease(k);
    const span = Math.max(Math.abs(B[0]-A[0]), Math.abs(B[1]-A[1]));
    const wide = Math.min(4.5, 700 / Math.max(span, 1));
    const z = Math.sin(Math.PI * prog);
    s = lerp(4.5, wide, z) ; cx = lerp(A[0], B[0], prog); cy = lerp(A[1], B[1], prog);
  }
  g.save();
  g.fillStyle = "#2f6bff"; g.fillRect(0, 0, W, H);
  g.translate(W/2, CY); g.scale(s, s); g.translate(-cx, -cy);
  g.imageSmoothingEnabled = true; g.imageSmoothingQuality = "high";
  const c = (s < 1.6 || !CACHE.region) ? CACHE.world : CACHE.region;
  if (c) g.drawImage(c.cv, c.x, c.y, c.w, c.h);
  g.restore();
  const sx = (p) => [W/2 + (p[0]-cx)*s, CY + (p[1]-cy)*s];
  const a = sx(A);
  if (B) {
    const bb = sx(B), mx = (a[0]+bb[0])/2, my = (a[1]+bb[1])/2 - Math.hypot(bb[0]-a[0], bb[1]-a[1]) * 0.18;
    const n = 60, m = Math.round(n * prog);
    g.lineCap = "round"; g.lineJoin = "round";
    for (const [w, c] of [[26, "#071319"], [14, "#ffe14d"]]) {
      g.beginPath();
      for (let i = 0; i <= m; i++) { const u = i / n, x = (1-u)*(1-u)*a[0] + 2*(1-u)*u*mx + u*u*bb[0], y = (1-u)*(1-u)*a[1] + 2*(1-u)*u*my + u*u*bb[1]; i ? g.lineTo(x, y) : g.moveTo(x, y); }
      g.lineWidth = w; g.strokeStyle = c; g.stroke();
    }
    pin(a[0], a[1], 16);
    if (prog < 0.45) label(b[2], a[0], a[1] + 34);
    if (prog >= 0.98) { pin(bb[0], bb[1], 18); label(b[3], bb[0], bb[1] + 34); }
  } else {
    pin(a[0], a[1], 18);
    if (lt > 0.9) label(b[2], a[0], a[1] + 34);
  }
}
function frame(time) { lastTime = time; const f = Math.round(Math.max(0, time) * FPS); if (f === last) return; last = f; draw(f / FPS); }
const onSeek = (e) => frame(e.detail.time);
window.addEventListener("hf-seek", onSeek);
const clock = { time: 0 }, tl = gsap.timeline({ paused: true });
tl.to(clock, { time: DUR, duration: DUR, ease: "none", onUpdate: () => frame(clock.time) });
window.__timelines = window.__timelines || {}; window.__timelines[ID] = tl;
frame(0);
fetch("https://cdn.jsdelivr.net/npm/world-atlas@2.0.2/land-110m.json").then(r => r.json()).then(topo => { LAND = buildLand(topo); CACHE.world = bake(0, 0, 1600, 900, 1.6); const xs = Object.values(PL).map(p => p[0]), ys = Object.values(PL).map(p => p[1]); const x0 = Math.max(0, Math.min(...xs) - 300), y0 = Math.max(0, Math.min(...ys) - 400), x1 = Math.min(1600, Math.max(...xs) + 300), y1 = Math.min(900, Math.max(...ys) + 250); CACHE.region = bake(x0, y0, x1 - x0, y1 - y0, 4); last = -1; frame(lastTime); }).catch(() => {});
window.addEventListener("pagehide", () => { window.removeEventListener("hf-seek", onSeek); tl.kill(); });
})();
</script>
</body></html>
"""


def main(argv):
    if not argv or argv[0].startswith("-"):
        print(__doc__)
        return 1
    project, name = os.path.abspath(argv[0]), "flat-map"
    if "--name" in argv:
        name = argv[argv.index("--name") + 1]
    cfg = json.load(open(os.path.join(project, "map.json")))
    places = {k: [round(X0 + (v[1] + 180) * K, 2), round(Y0 + (90 - v[0]) * K, 2)] for k, v in cfg["places"].items()}
    beats = cfg["beats"]
    for b in beats:
        for p in b[2:4]:
            if p is not None and p not in places:
                print("FAIL: beat place %s is not in places" % p)
                return 1
    dur = max(b[1] for b in beats)
    html = PAGE % {"name": name, "id": json.dumps(name), "dur": dur, "pl": json.dumps(places), "beats": json.dumps(beats)}
    html = html.replace("GSAP_URL", GSAP)
    out_dir = os.path.join(project, "build", "layers")
    os.makedirs(out_dir, exist_ok=True)
    out = os.path.join(out_dir, name + ".html")
    open(out, "w").write(html)
    print("%s  duration %.2f s  %d beats" % (out, dur, len(beats)))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
