# Build the rebuild as a Subclip layer

Adapted from the original's `implementation.md` (kept in `upstream/reanimate/references/`). The original builds into a web codebase; here the target is a seekable HyperFrames layer, or a Remotion layer when the creator asks. Subclip's internal `subclip-hyperframes-layer` and `subclip-remotion-layer` skills are the contract; read them first.

## HyperFrames skeleton

The root has the reference crop's size, so distances read off the sheets go into the code unchanged. The Subclip item rectangle scales it on the canvas.

```html
<!doctype html>
<html lang="en">
  <head>
    <meta charset="utf-8" />
    <style>
      html, body { margin: 0; width: 100%; height: 100%; overflow: hidden; background: transparent; }
      #rebuild { position: relative; width: 1120px; height: 908px; overflow: hidden; }
      .card { position: absolute; opacity: 0; }
    </style>
    <script src="https://cdn.jsdelivr.net/npm/gsap@3.15.0/dist/gsap.min.js"></script>
  </head>
  <body>
    <div id="rebuild" data-composition-id="rebuild" data-start="0" data-duration="3.2" data-width="1120" data-height="908">
      <div class="card" style="left:80px;top:120px;width:300px;height:420px"></div>
      <div class="card" style="left:410px;top:120px;width:300px;height:420px"></div>
      <div class="card" style="left:740px;top:120px;width:300px;height:420px"></div>
    </div>
    <script>
      // One tween per spec row. Times in seconds from t = 0 of the spec.
      const tl = gsap.timeline({ paused: true });
      tl.fromTo('.card', { y: 32, opacity: 0 }, { y: 0, opacity: 1, duration: 0.6, ease: 'quint.out', stagger: 0.08 }, 0.44);
      window.__timelines['rebuild'] = tl;
    </script>
  </body>
</html>
```

Rules that matter for a measured rebuild:

- `data-duration` equals the spec's window, and the Subclip item's duration equals it too.
- Write the pre-motion state in CSS (opacity 0, the start offset) so the first frame already matches the reference.
- Use `fromTo` when an element has an authored start. Animate `x`, `y`, `scale`, `rotation` and `opacity`, not `left` or `top`.
- Copy `transform-origin` from the reference: a menu scales from its button corner, a modal from its centre.
- Copy `overflow: hidden` wrappers: they decide whether a sliding element is clipped.
- No `filter` or `backdrop-filter` on text or on anything that contains text (Subclip export rule). Fake a blur-in on text with opacity and a small scale instead, and note it as a residual.
- No timers, `Date.now()`, `performance.now()` or `Math.random()`. Particles use a seeded generator so every render is the same.

## Easing equivalents

| Reference | CSS | GSAP | Remotion |
|---|---|---|---|
| ease out expo `cubic-bezier(0.16,1,0.3,1)` | same | `expo.out` | `Easing.bezier(0.16, 1, 0.3, 1)` |
| ease out quint `cubic-bezier(0.22,1,0.36,1)` | same | `quint.out` | `Easing.bezier(0.22, 1, 0.36, 1)` |
| ease out cubic `cubic-bezier(0.33,1,0.68,1)` | same | `power2.out` | `Easing.bezier(0.33, 1, 0.68, 1)` |
| ease in-out cubic `cubic-bezier(0.65,0,0.35,1)` | same | `power2.inOut` | `Easing.bezier(0.65, 0, 0.35, 1)` |
| standard `cubic-bezier(0.4,0,0.2,1)` | same | close to `power1.inOut` | `Easing.bezier(0.4, 0, 0.2, 1)` |
| ease out back `cubic-bezier(0.34,1.56,0.64,1)` | same | `back.out(1.7)` | `Easing.bezier(0.34, 1.56, 0.64, 1)` |
| linear | `linear` | `none` | `Easing.linear` |

GSAP accepts a function as `ease`, so an exact bezier or a measured curve needs no plugin: write `ease: (p) => value` with a deterministic function.

## Springs

From the sheets, read the overshoot (OS, as a fraction, 0.10 for 10 percent) and the settle time Ts in seconds (when it stays within 2 percent of the end).

- damping ratio: `zeta = -ln(OS) / sqrt(pi^2 + ln(OS)^2)`. 10 percent gives about 0.59, 5 percent 0.69, 20 percent 0.46.
- natural frequency: `omega = 4 / (zeta * Ts)`.
- Remotion: `spring({ frame, fps, config: { mass: 1, stiffness: omega * omega, damping: 2 * zeta * omega } })`.
- GSAP, as an ease over a tween of length Ts:

```js
function springEase(zeta, omega, Ts) {
  const wd = omega * Math.sqrt(1 - zeta * zeta);
  return (p) => {
    const t = p * Ts;
    return 1 - Math.exp(-zeta * omega * t) * (Math.cos(wd * t) + (zeta * omega / wd) * Math.sin(wd * t));
  };
}
tl.fromTo('.badge', { scale: 0.6 }, { scale: 1, duration: 0.6, ease: springEase(0.59, 11.3, 0.6) }, 0.2);
```

Then compare the overshoot frame and the settle frame against the reference and tune `zeta` first, then `omega`.

## Patterns

- **Fade-up stagger**: one `fromTo` with `stagger: step` and the measured start as the position.
- **Text reveal by line or word**: split into spans inside an `overflow: hidden` wrapper per line, animate `yPercent: 110 -> 0`. Keep the real text readable to screen readers on the wrapper.
- **Clip reveal**: tween `clipPath` from `inset(0 100% 0 0)` to `inset(0 0% 0 0)`.
- **Marquee**: duplicate the row once and tween `xPercent: 0 -> -50` with `ease: 'none'` over the measured period. A loop must still be finite: repeat a whole number of periods inside `data-duration`.
- **Count-up**: tween a plain object's value and write the rounded number in `onUpdate`, which GSAP also calls on seek.
- **Loader pulse**: `repeat` with `yoyo` for a whole number of periods.
- **Pointer-follow lag** recorded from a site: it is time-based in the recording. Rebuild it as the measured curve, not as live pointer code.

## Remotion

Use it when the creator asks for React, TSX or Remotion. Every row becomes `interpolate(frame, [startFrame, endFrame], [from, to], { easing, extrapolateLeft: 'clamp', extrapolateRight: 'clamp' })` with frames = seconds times the project fps. Staggers are `startFrame + index * stepFrames`. Pass the creator's words and colours as props so they stay editable. Validate with `validate_runtime_layer_source` with `kind: "remotion"`.

## Canvas and 3D

Use the pinned three.js module in a HyperFrames layer and render only from the seek time (`renderAt(time)`), as `subclip-hyperframes-layer` describes. Read each moving value (rotation, camera move, a glow) off the sheets like any other row. Copy the reference's look only for pixel-faithful work on material the creator may copy.
