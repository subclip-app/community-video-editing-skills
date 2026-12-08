"""build_layer.py REEL [--from S] [--to S] [--name NAME] [--size WxH] : one HyperFrames layer source for Subclip.

Added for the Subclip adaptation. It replaces the original's headless Chrome renderer (renderers/cartoon/render.py)
and encode.py: instead of screenshotting frames, the same drawing code runs inside a Subclip HyperFrames layer and
Subclip renders it, so the picture stays an editable item on the timeline.

It reads REEL/build/plan.json (made by plan.py), REEL/cartoon/moment.js (the reel's shots) and cartoon.js (next to
this script), and writes REEL/build/layers/NAME.html: one standalone HTML document with the plan, the library and
moment.js inline, a paused GSAP clock and an hf-seek listener. Every frame is drawn from its frame number alone, as in
the original. Pass the file's text as `source` to validate_runtime_layer_source, then add_runtime_layer.

  --from / --to   the part of the reel this layer covers, in seconds (default: the whole reel). Split a long reel at
                  hard cuts into 2 or 3 layers; each layer starts at --from on the Subclip timeline.
  --name          the layer's name and composition id (default: moment-<from>-<to>).
  --size          the drawing size (default: the plan's 1080x1920). 1080x1080 draws a square cut with the
                  library's wide-frame re-framing (C.WIDE, window.FIT78 per shot).

It also checks for what Subclip's layer validator refuses (an innerHTML assignment, the words token, secret,
password, cookie or session as names, member names like .parent or .top, plain http URLs) and prints them.
Plain Python 3, no packages, no network."""
import json, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
GSAP = "https://cdn.jsdelivr.net/npm/gsap@3.15.0/dist/gsap.min.js"

DRIVER = r"""
(function () {
  "use strict";
  const P = window.PLAN, F0 = %(f0)d, DUR = %(dur).3f, ID = %(id)s;
  const svg = document.getElementById("s"), parser = new DOMParser();
  const paper = Cartoon.paperCanvas();
  paper.className = "paper";
  document.getElementById("root").appendChild(paper);
  let lastFrame = -1;
  function draw(time) {
    const f = Math.min(P.frames - 1, F0 + Math.max(0, Math.round(time * P.fps)));
    if (f === lastFrame) return;
    lastFrame = f;
    const sh = P.shots.find((s) => f >= s.f0 && f < s.f1) || P.shots[P.shots.length - 1];
    const fn = window[sh.fn];
    window.SHOT = sh.fn;
    const t = (f - sh.f0) / P.fps, T = (sh.f1 - sh.f0) / P.fps;
    const body = typeof fn === "function" ? fn(t, T, sh, f) : Cartoon.missing(sh, t, T);
    const doc = parser.parseFromString('<svg xmlns="http://www.w3.org/2000/svg">' + Cartoon.DEFS + body + "</svg>", "image/svg+xml");
    svg.replaceChildren(...Array.from(doc.documentElement.childNodes, (n) => document.importNode(n, true)));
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
html, body { margin: 0; padding: 0; width: 100%%; height: 100%%; overflow: hidden; background: #000; }
#root { position: relative; width: %(w)dpx; height: %(h)dpx; overflow: hidden; background: #000; }
#s { position: absolute; left: 0; top: 0; display: block; }
#root .paper { position: absolute; left: 0; top: 0; width: %(w)dpx; height: %(h)dpx; mix-blend-mode: multiply; opacity: 0.55; pointer-events: none; }
</style></head>
<body>
<div id="root" data-composition-id="%(id)s" data-start="0" data-duration="%(dur).3f" data-width="%(w)d" data-height="%(h)d" data-fps="%(fps)d">
<svg id="s" xmlns="http://www.w3.org/2000/svg" width="%(w)d" height="%(h)d" viewBox="0 0 %(w)d %(h)d"></svg>
</div>
<script>window.PLAN = %(plan)s;</script>
<script>
%(cartoon)s
</script>
<script>
%(moment)s
</script>
<script>%(driver)s</script>
</body></html>
"""

CHECKS = [
    (r"\.(innerHTML|outerHTML)\s*=(?!=)", "assignment to innerHTML/outerHTML"),
    (r"insertAdjacentHTML", "insertAdjacentHTML"),
    (r"\.(parent|top|opener|prototype|constructor|cookie|__proto__)\b", "a refused member name"),
    (r"(?<![A-Za-z0-9_$])(token|secret|password|passwd|cookie|session_id|credentials?)(?![A-Za-z0-9_$])", "a credential-shaped name"),
    (r"\b(location|history|navigator|localStorage|sessionStorage|globalThis)\s*\.|\b(setTimeout|setInterval|requestAnimationFrame|eval|fetch)\s*\(|\b(Date\.now|performance\.now|Math\.random)\b", "a refused or non-deterministic API"),
    (r"http://(?!www\.w3\.org/(2000/svg|1999/xlink|1999/xhtml))", "a plain http URL"),
]


def strip_comments(text):
    """Blank out /* */ comments and // comments (not the // inside a URL), keeping the line numbers."""
    text = re.sub(r"/\*.*?\*/", lambda m: re.sub(r"[^\n]", " ", m.group(0)), text, flags=re.S)
    return re.sub(r"(^|[\s;{}(),])//[^\n]*", lambda m: m.group(1), text, flags=re.M)


def arg(name, default=None):
    return sys.argv[sys.argv.index(name) + 1] if name in sys.argv else default


def main():
    if len(sys.argv) < 2 or sys.argv[1].startswith("--"):
        sys.exit(__doc__)
    reel = os.path.abspath(sys.argv[1])
    plan = json.load(open(os.path.join(reel, "build", "plan.json"), encoding="utf-8"))
    if arg("--size"):
        plan["size"] = [int(v) for v in arg("--size").lower().split("x")]
    w, h = plan["size"]
    fps = int(plan.get("fps", 30))
    t0 = float(arg("--from", 0))
    t1 = min(float(arg("--to", plan["total"])), plan["total"])
    if t1 - t0 < 0.5:
        sys.exit("the layer must cover at least 0.5 s")
    f0 = int(round(t0 * fps))
    name = arg("--name") or "moment-%g-%g" % (t0, t1)
    name = re.sub(r"[^a-z0-9-]+", "-", name.lower()).strip("-")
    moment_path = os.path.join(reel, "cartoon", "moment.js")
    cartoon = open(os.path.join(HERE, "cartoon.js"), encoding="utf-8").read()
    moment = open(moment_path, encoding="utf-8").read()
    used = [s["fn"] for s in plan["shots"] if s["end"] > t0 and s["start"] < t1]
    missing = [fn for fn in used if not re.search(r"function\s+%s\s*\(" % re.escape(fn), moment)]
    html = PAGE % {"id": name, "gsap": GSAP, "w": w, "h": h, "dur": t1 - t0, "fps": fps,
                   "plan": json.dumps(plan, separators=(",", ":")), "cartoon": cartoon, "moment": moment,
                   "driver": DRIVER % {"f0": f0, "dur": t1 - t0, "id": json.dumps(name)}}
    out = os.path.join(reel, "build", "layers", name + ".html")
    os.makedirs(os.path.dirname(out), exist_ok=True)
    open(out, "w", encoding="utf-8").write(html)
    print("wrote %s: %.2f to %.2f s (%.2f s), %d shots, %dx%d, %d KB" % (out, t0, t1, t1 - t0, len(used), w, h, len(html.encode()) // 1024))
    print("on the Subclip timeline: startTime %.3f, duration %.3f, x 0, y 0, width 100, height 100 (a full-frame scene)" % (t0, t1 - t0))
    if missing:
        print("not written yet in moment.js (they draw as grey cards):", ", ".join(missing))
    for label, text in (("cartoon.js", cartoon), ("moment.js", moment)):
        code = strip_comments(text)
        for pat, what in CHECKS:
            for m in re.finditer(pat, code):
                line = code.count("\n", 0, m.start()) + 1
                print("CHECK %s line %d: %s (%r); Subclip's validator may refuse it, rename or rewrite it" % (label, line, what, m.group(0)))
        # this one is matched on the raw text, comments included, and ignores case
        for m in re.finditer(r"\b(?:parent|top|opener)\s*[.[]|\b(?:electron|require|process)\b", text, flags=re.I):
            line = text.count("\n", 0, m.start()) + 1
            print("CHECK %s line %d: %r, even in a comment, reads as host access to the validator; reword it" % (label, line, m.group(0)))


if __name__ == "__main__":
    main()
