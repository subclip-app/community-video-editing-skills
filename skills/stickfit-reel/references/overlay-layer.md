# The overlay layer: every word, bar and chip in one HyperFrames layer

One transparent 1080x1920 HyperFrames layer covers the whole reel. A `PLAN` object at the top of its script holds the words, colors, numbers and seconds; the rest builds the elements and one paused GSAP timeline from it. For a new reel, change only `PLAN` (and the two `x` values if the figures sit elsewhere in the frame).

Add it with:

- `add_runtime_layer`: `kind: "hyperframes"`, `startTime: 0`, `duration: 16`, `x: 50`, `y: 50`, `width: 100`, `height: 100`, `intrinsicWidth: 1080`, `intrinsicHeight: 1920`, `fitMode: "contain"`, a clear `name`.
- It must sit above the media item (the default for motion layers).
- Revise it later with `read_layer_source` and `edit_layer_source`, or `update_runtime_layer` with the whole source.

Things the HyperFrames sandbox refused while we built it:

- `innerHTML`: build text with `textContent` and `span` elements (the `paint` helper below turns `{a:Light} vs {b:heavy}.` into colored spans).
- A function argument named `parent`: it reads as host access and the layer is rejected. Any other name works.

Fonts: Inter, loaded from a pinned public copy (`@fontsource-variable/inter@5.1.0` on jsDelivr, CORS open). Check a frame after adding: if the font did not load, the text falls back to the system font and looks wider.

Timing that matters: the bar tweens use `immediateRender: false`, so each week's step starts from the width the previous week left; fades use `autoAlpha` so hidden text does not catch the eye in any frame.

```html
<!doctype html>
<html lang="en"><head><meta charset="utf-8" />
<style>
@font-face { font-family: "InterHF"; src: url("https://cdn.jsdelivr.net/npm/@fontsource-variable/inter@5.1.0/files/inter-latin-wght-normal.woff2") format("woff2"); font-weight: 100 900; }
html, body { margin:0; width:100%; height:100%; overflow:hidden; background:transparent; }
#reel { position:relative; width:1080px; height:1920px; overflow:clip; font-family:"InterHF", system-ui, sans-serif; }
.t { position:absolute; line-height:1; white-space:nowrap; font-weight:600; color:#fff; }
.grp { position:absolute; left:0; top:0; width:1080px; height:1920px; }
.pill { position:absolute; border-radius:999px; }
.chip { position:absolute; height:32px; line-height:32px; padding:0 14px; border-radius:16px; font-size:22px; font-weight:560; letter-spacing:0.06em; color:#141519; transform-origin:left center; white-space:nowrap; }
</style>
<script src="https://cdn.jsdelivr.net/npm/gsap@3.15.0/dist/gsap.min.js"></script>
</head><body>
<div id="reel" data-composition-id="reel" data-start="0" data-duration="16" data-width="1080" data-height="1920"></div>
<script>
// One plan drives every word, bar and chip. Times are seconds on the reel clock.
const PLAN = {
  colors: { a: "#85D3FA", b: "#F2742F", w: "#FFFFFF", g: "#D3D5DB", dim: "#8E9199", track: "#22252B" },
  title: "{a:Light} vs {b:heavy}.", subtitle: "Which builds more muscle?",
  sides: [ { label: "Light", sub: "25-35 reps", color: "a", x: 305 }, { label: "Heavy", sub: "8-12 reps", color: "b", x: 775 } ],
  timeline: { subtitleAt: 0.9, titleOut: 2.0, verdict: 10.6, outro: 15.0, end: 16.0 },
  weeks: { start: 2.0, each: 1.0, count: 8 },
  metrics: [
    { name: "Muscle", values: [9.5, 9.3], chip: "Tie", chipColor: "w", at: 10.9 },
    { name: "Strength", values: [8.8, 19.6], chip: "Heavy wins", chipColor: "b", at: 11.8 },
    { name: "Endurance", values: [16.6, -1.2], chip: "Light wins", chipColor: "a", at: 12.8 } ],
  verdict: { title: "Same muscle.", lines: [ { text: "Heavy: more strength.", color: "b", at: 11.8 }, { text: "Light: more endurance.", color: "a", at: 12.8 } ] },
  source: { text: "Schoenfeld et al., 2015: 8 weeks, 18 trained men, sets to failure", at: 13.4 }
};
const C = PLAN.colors, root = document.getElementById("reel");
// "{a:Light} vs {b:heavy}." -> coloured runs
const paint = (s) => s.split(/(\{\w+:[^}]*\})/).filter(Boolean).map((p) => { const m = p.match(/^\{(\w+):([^}]*)\}$/); return m ? [m[2], C[m[1]] || m[1]] : [p, null]; });
function el(box, cls, css, content) {
  const d = document.createElement("div"); d.className = cls; Object.assign(d.style, css);
  if (typeof content === "string") d.textContent = content;
  else if (content) content.forEach(([words, color]) => { const s = document.createElement("span"); s.textContent = words; if (color) s.style.color = color; d.appendChild(s); });
  box.appendChild(d); return d;
}
// text by baseline y (Inter: baseline sits 0.864 of the size below the top at line-height 1)
function text(box, content, y, size, o = {}) {
  const w = o.w || 1080, align = o.align || "center";
  const left = o.x === undefined ? 0 : (align === "center" ? o.x - w / 2 : o.x);
  return el(box, "t", { left: left + "px", top: (y - 0.864 * size) + "px", width: w + "px", fontSize: size + "px",
    color: o.color || "#fff", fontWeight: o.weight || 600, letterSpacing: (o.track ?? -0.035) + "em", textAlign: align }, content);
}
const T = PLAN.timeline, WK = PLAN.weeks, tl = gsap.timeline({ paused: true });
const fadeIn = (t, at, d = 0.25) => tl.fromTo(t, { autoAlpha: 0 }, { autoAlpha: 1, duration: d, ease: "sine.inOut" }, at);
const fadeOut = (t, at, d = 0.25) => tl.to(t, { autoAlpha: 0, duration: d, ease: "sine.inOut" }, at);

// headline: on at the start, back at the outro so the reel loops
const title = text(root, paint(PLAN.title), 368, 122, { track: -0.058 });
const sub = text(root, PLAN.subtitle, 436, 44, { color: C.g, weight: 500, track: -0.01 });
fadeIn(sub, T.subtitleAt); fadeOut([title, sub], T.titleOut);
tl.to(title, { autoAlpha: 1, duration: 0.35 }, T.outro); tl.to(sub, { autoAlpha: 1, duration: 0.35 }, T.outro + 0.15);

// side labels: always on, centred over each figure
PLAN.sides.forEach((s) => {
  text(root, s.label, 603, 74, { x: s.x, w: 600, color: C[s.color], track: -0.04 });
  text(root, s.sub, 657, 36, { x: s.x, w: 420, color: C.g, weight: 420, track: -0.005 });
});

// week counter with dashes
const weeks = el(root, "grp", {});
const dw = 52, gap = 11.5, x0 = 540 - (WK.count * dw + (WK.count - 1) * gap) / 2;
for (let k = 1; k <= WK.count; k++) {
  const t0 = WK.start + (k - 1) * WK.each;
  const label = text(weeks, `Week ${k} of ${WK.count}`, 345, 94, { track: -0.06 });
  gsap.set(label, { autoAlpha: 0 });
  tl.set(label, { autoAlpha: 1 }, t0);
  if (k < WK.count) tl.set(label, { autoAlpha: 0 }, t0 + WK.each);
  const pos = { left: x0 + (k - 1) * (dw + gap) + "px", top: "377px", width: dw + "px", height: "12px" };
  el(weeks, "pill", { ...pos, background: C.track });
  tl.fromTo(el(weeks, "pill", { ...pos, background: C.w }), { autoAlpha: 0 }, { autoAlpha: 1, duration: 0.55, ease: "power3.out" }, t0);
}
gsap.set(weeks, { autoAlpha: 0 }); fadeIn(weeks, WK.start); fadeOut(weeks, T.verdict - 0.3);

// verdict title + one line per result
const verdict = el(root, "grp", {});
const vt = text(verdict, PLAN.verdict.title, 363, 112, { track: -0.045 });
tl.fromTo(vt, { autoAlpha: 0, y: 14 }, { autoAlpha: 1, y: 0, duration: 0.35, ease: "power3.out" }, T.verdict);
PLAN.verdict.lines.forEach((ln, j) => {
  const d = text(verdict, ln.text, 440 + j * 58, 56, { color: C[ln.color] });
  tl.fromTo(d, { autoAlpha: 0, y: 12 }, { autoAlpha: 1, y: 0, duration: 0.35, ease: "power3.out" }, ln.at);
});

// result bars: grow one step per week, values and chips land with the verdict
const bars = el(root, "grp", {});
const vmax = Math.max(...PLAN.metrics.flatMap((m) => m.values.map(Math.abs))) * 1.27;
const L0 = 330, L1 = 850, bh = 20;
PLAN.metrics.forEach((m, r) => {
  const y0 = 1197 + r * 94;
  text(bars, m.name, y0 + 28, 38, { x: 80, w: 540, align: "left", track: -0.03 });
  m.values.forEach((v, j) => {
    const yb = y0 + j * (bh + 10), col = C[PLAN.sides[j].color], full = (L1 - L0) * Math.max(0, v) / vmax;
    el(bars, "pill", { left: L0 + "px", top: yb + "px", width: (L1 - L0) + "px", height: bh + "px", background: C.track });
    const bar = el(bars, "pill", { left: L0 + "px", top: yb + "px", width: (v > 0 ? bh : 7) + "px", height: bh + "px", background: col });
    if (v > 0) for (let k = 1; k <= WK.count; k++) {
      tl.fromTo(bar, { width: Math.max(bh, full * (k - 1) / WK.count) }, { width: Math.max(bh, full * k / WK.count),
        duration: 0.55, ease: "power3.out", immediateRender: false }, WK.start + (k - 1) * WK.each);
    }
    const end = v > 0 ? Math.max(bh, full) : 7;
    const val = text(bars, (v > 0 ? "+" : "") + v.toFixed(1) + "%", yb + bh / 2 + 12, 34, { x: L0 + end + 14, w: 300, align: "left", color: col, track: -0.01 });
    gsap.set(val, { autoAlpha: 0 }); fadeIn(val, m.at);
  });
  if (m.chip) {
    const chip = el(bars, "chip", { left: "80px", top: (y0 + 41) + "px", background: C[m.chipColor] }, m.chip.toUpperCase());
    tl.fromTo(chip, { autoAlpha: 0, scale: 0.9 }, { autoAlpha: 1, scale: 1, duration: 0.25, ease: "power3.out" }, m.at);
  }
});
gsap.set(bars, { autoAlpha: 0 }); fadeIn(bars, WK.start);

// the study, small and dim, with the last verdict line
const src = text(root, PLAN.source.text, 1494, 28, { color: C.dim, weight: 420, track: -0.005 });
gsap.set(src, { autoAlpha: 0 }); fadeIn(src, PLAN.source.at);

fadeOut([bars, verdict, src], T.outro);
tl.set({}, {}, T.end);
window.__timelines = window.__timelines || {};
window.__timelines["reel"] = tl;
</script>
</body></html>
```

Check after adding: `get_timeline_contact_sheet` at 0.5, 1.5, 2.6, a mid week, the last week, the verdict title and each verdict line, the source, and 15.6 s. Look for text that touches a figure, a bar value that runs off the right edge (lower the 1.27 headroom), a chip that does not match its line, and a headline that is wider than the frame.
