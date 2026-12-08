"""build_layer.py PROJECT [--from S] [--to S] [--name NAME] : one HyperFrames layer source for Subclip.

Added for the Subclip adaptation. It replaces the original's headless Chrome renderer (renderer/render.py): the same
2D library (guess.js) and the video's own scenes.js draw every frame from the time alone inside a Subclip HyperFrames
layer, on a transparent 1080x1920 canvas. Whatever a scene does not paint stays transparent, so a Subclip globe or a
colour card placed under the layer shows through.

What is left out of guess.js here: its three.js props (G.prop, G.propImg draw nothing in the layer; use Subclip's own 3D
layers for an object). The original's globe.js is not included either: G.globe, G.fly, G.label, G.onGlobe, G.arc,
G.cable, G.dot, G.scatter, G.stander, G.sphereWeb, G.space, G.geo and G.offset are stubs that draw nothing (the globe is
Subclip's Cesium globe, under the layer), so scenes written for the original still run their 2D parts.

Reads PROJECT/build/timeline.json (timeline_from_captions.py), PROJECT/scenes.js and guess.js next to this script.
Writes PROJECT/build/layers/NAME.html. Pass its text as `source` to validate_runtime_layer_source, then add_runtime_layer
at --from, full frame, above the globe and card layers.
Plain Python 3, no packages, no network."""
import json, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
GSAP = "https://cdn.jsdelivr.net/npm/gsap@3.15.0/dist/gsap.min.js"

STUBS = r"""
/* Subclip adaptation: the 3D props and the original globe are not in this layer; these draw nothing. */
(function () {
  const G = window.G;
  G.prop = () => null; G.propImg = () => null;
  const hidden = { x: -9999, y: -9999, vis: false, s: 0, ang: 0 };
  const projector = { pt: () => hidden, up: () => hidden, c: { x: G.CX, y: G.CY }, r: 0 };
  G.globe = () => projector; G.space = () => projector; G.fly = (T, keys) => (keys && keys.length ? keys[0][1] : {});
  ["label", "onGlobe", "arc", "cable", "dot", "scatter", "stander", "sphereWeb"].forEach((k) => { G[k] = () => null; });
  G.geo = () => hidden; G.offset = () => [0, 0];
})();
"""

DRIVER = r"""
(function () {
  "use strict";
  const T0 = %(t0).3f, DUR = %(dur).3f, ID = %(id)s, FPS = 30;
  let last = -1;
  function draw(time) {
    const f = Math.max(0, Math.round((T0 + Math.max(0, time)) * FPS));
    if (f === last) return;
    last = f;
    G.render(f);
  }
  const onSeek = (e) => draw(e.detail.time);
  window.addEventListener("hf-seek", onSeek);
  const clock = { time: 0 }, tl = gsap.timeline({ paused: true });
  tl.to(clock, { time: DUR, duration: DUR, ease: "none", onUpdate: () => draw(clock.time) });
  window.__timelines = window.__timelines || {};
  window.__timelines[ID] = tl;
  draw(0);
  window.addEventListener("pagehide", () => { window.removeEventListener("hf-seek", onSeek); tl.kill(); });
})();
"""

PAGE = """<!doctype html>
<html lang="en"><head><meta charset="utf-8"><title>%(id)s</title>
<script src="%(gsap)s"></script>
<style>
html, body { margin: 0; padding: 0; width: 100%%; height: 100%%; overflow: hidden; background: transparent; }
#root { position: relative; width: 1080px; height: 1920px; overflow: hidden; background: transparent; }
#c { position: absolute; left: 0; top: 0; width: 1080px; height: 1920px; }
</style></head>
<body>
<div id="root" data-composition-id="%(id)s" data-start="0" data-duration="%(dur).3f" data-width="1080" data-height="1920" data-fps="30">
<canvas id="c" width="1080" height="1920"></canvas>
</div>
<script>window.TIMELINE = %(timeline)s;</script>
<script>
%(guess)s
</script>
<script>%(stubs)s</script>
<script>
%(scenes)s
</script>
<script>%(driver)s</script>
</body></html>
"""


def arg(name, default=None):
    return sys.argv[sys.argv.index(name) + 1] if name in sys.argv else default


def cut_3d(src):
    """guess.js without its three.js prop section (from "function studio" up to "the format's other moves")."""
    a = src.find("  function studio(r) {")
    b = src.find("  /* ---------- the format's other moves ---------- */")
    if a < 0 or b < 0 or b < a:
        print("WARN could not find the 3D section in guess.js; it is kept whole")
        return src
    return src[:a] + "  /* Subclip adaptation: the three.js props are left out of the layer (see build_layer.py). */\n" + src[b:]


def strip_comments(text):
    text = re.sub(r"/\*.*?\*/", lambda m: re.sub(r"[^\n]", " ", m.group(0)), text, flags=re.S)
    return re.sub(r"(^|[\s;{}(),])//[^\n]*", lambda m: m.group(1), text, flags=re.M)


def checks(label, text):
    for m in re.finditer(r"\b(?:parent|top|opener)\s*[.[]|\b(?:electron|require|process)\b", text, flags=re.I):
        print("CHECK %s line %d: %r, even in a comment, reads as host access to Subclip's validator; reword it" % (label, text.count("\n", 0, m.start()) + 1, m.group(0)))
    code = strip_comments(text)
    for pat, what in [(r"\.(innerHTML|outerHTML)\s*=(?!=)", "assignment to innerHTML/outerHTML"),
                      (r"(?<![A-Za-z0-9_$])(token|secret|password|passwd|cookie|session_id|credentials?)(?![A-Za-z0-9_$])", "a credential-shaped name"),
                      (r"\b(location|history|navigator|localStorage|sessionStorage|globalThis)\s*\.|\b(setTimeout|setInterval|requestAnimationFrame|eval|fetch)\s*\(|\b(Date\.now|performance\.now|Math\.random)\b", "a refused or non-deterministic API"),
                      (r"http://(?!www\.w3\.org/)", "a plain http URL")]:
        for m in re.finditer(pat, code):
            print("CHECK %s line %d: %s (%r); Subclip's validator may refuse it" % (label, code.count("\n", 0, m.start()) + 1, what, m.group(0)))


def main():
    if len(sys.argv) < 2 or sys.argv[1].startswith("--"):
        sys.exit(__doc__)
    P = os.path.abspath(sys.argv[1])
    tl = json.load(open(os.path.join(P, "build", "timeline.json"), encoding="utf-8"))
    t0 = float(arg("--from", 0))
    t1 = min(float(arg("--to", tl["duration"])), tl["duration"])
    if t1 - t0 < 0.5:
        sys.exit("the layer must cover at least 0.5 s")
    name = re.sub(r"[^a-z0-9-]+", "-", (arg("--name") or "history-%g-%g" % (t0, t1)).lower()).strip("-")
    guess = cut_3d(open(os.path.join(HERE, "guess.js"), encoding="utf-8").read())
    scenes = open(os.path.join(P, "scenes.js"), encoding="utf-8").read()
    checks("guess.js", guess)
    checks("scenes.js", scenes)
    for k in ("G.prop(", "G.propImg("):
        if k in scenes:
            print("NOTE scenes.js calls %s: it draws nothing in the layer; use a Subclip 3D layer for that object" % k[:-1])
    if "G.globe(" in scenes or "G.space(" in scenes:
        print("NOTE scenes.js draws the original globe: in the layer it is transparent; put Subclip's globe under this layer for those scenes")
    html = PAGE % {"id": name, "gsap": GSAP, "dur": t1 - t0, "timeline": json.dumps(tl, separators=(",", ":"), ensure_ascii=False),
                   "guess": guess, "stubs": STUBS, "scenes": scenes, "driver": DRIVER % {"t0": t0, "dur": t1 - t0, "id": json.dumps(name)}}
    out = os.path.join(P, "build", "layers", name + ".html")
    os.makedirs(os.path.dirname(out), exist_ok=True)
    open(out, "w", encoding="utf-8").write(html)
    print("wrote %s: %.2f to %.2f s, %d KB" % (out, t0, t1, len(html.encode()) // 1024))
    print("on the Subclip timeline: startTime %.3f, duration %.3f, x 0, y 0, width 100, height 100, above the globe and card layers" % (t0, t1 - t0))


if __name__ == "__main__":
    main()
