# Building the loop in Subclip

How the original's `loop.html` (a canvas and a pure `draw(t)`) becomes one HyperFrames layer, how the sound is placed, and how the seam is checked without the original's render scripts. Read `read_subclip_skill` for `subclip-hyperframes-layer` (and its `references/authoring-contract.md`) once before the first layer.

## 1. The project

- `create_project` with `canvasPreset: "vertical"`, `durationSeconds: 7` and a clear name. Keep its id and pass `projectId` on every later call.
- The canvas is 1080x1920 at 30 fps, so the export has exactly 210 frames: frame 0 is t = 0.000 and the last is t = 6.967. Frame 0 plays right after the last one, so draw(7) must equal draw(0) and the last frame is one ordinary step before it.

## 2. The layer source

One standalone HTML document. The drawing code stays exactly as the original writes it (helpers, `state(p)`, `draw(t)`); only the shell changes:

```html
<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8" />
<style>
  html, body { margin: 0; width: 100%; height: 100%; overflow: hidden; background: transparent; }
  #loop { position: relative; width: 1080px; height: 1920px; overflow: hidden; }
  #c { display: block; width: 1080px; height: 1920px; }
</style>
<script src="https://cdn.jsdelivr.net/npm/gsap@3.15.0/dist/gsap.min.js"></script>
</head>
<body>
<div id="loop" data-composition-id="loop" data-start="0" data-duration="7" data-width="1080" data-height="1920">
  <canvas id="c" width="1080" height="1920"></canvas>
</div>
<script>
const T = 7;
const ctx = document.getElementById('c').getContext('2d');
// ... helpers, state(p) and draw(t) from the original method ...
window.draw = draw;
draw(0);
const clock = { t: 0 };
const timeline = gsap.timeline({ paused: true });
timeline.to(clock, { t: T, duration: T, ease: 'none', onUpdate: () => draw(clock.t) });
window.__timelines = window.__timelines || {};
window.__timelines['loop'] = timeline;
</script>
</body>
</html>
```

What changes from the original `loop.html`:

- No `?render=1` switch and no `requestAnimationFrame` preview. Subclip seeks the paused GSAP timeline, and the `onUpdate` calls `draw` at the seek time. That is the whole clock.
- Start `draw` with `ctx.setTransform(1, 0, 0, 1, 0, 0)` and wrap any zoom in `ctx.save()` / `ctx.restore()`, so nothing is carried from one seek to the next.
- The same purity rules apply: no `Math.random`, `Date` or `performance.now`, no state between calls. Use the seeded `hash`.
- The layer paints its own opaque background, so it is an explicit full-frame scene: add it with `x: 50, y: 50, width: 100, height: 100, intrinsicWidth: 1080, intrinsicHeight: 1920, fitMode: "cover"`, `startTime: 0`, `duration: 7`.
- No text on screen, so the house text style and caption rules do not come into play.

Run `validate_runtime_layer_source` (kind `hyperframes`) on the full source, then `add_runtime_layer`. For a full rewrite use `update_runtime_layer` with the item id; for small changes `read_layer_source` and `edit_layer_source`.

The tested source of our toaster loop is in [examples/toaster-subclip-test/loop.html](examples/toaster-subclip-test/loop.html). The creator's blob, cactus and snail `loop.html` files in [examples/](examples/) port the same way: keep everything between the canvas lookup and `window.draw = draw`, drop their render switch and preview loop, and add the GSAP lines.

## 3. Looking at frames

- `get_timeline_contact_sheet` with `times` for the 6 to 8 key moments (for example 0, 1.5, 2.8, the big moment, just after it, the landing, the reset, 6.933 and 6.967). This replaces the original's "open frames/f_000.png ... f_209".
- The seam look: put 0 and 6.967 (and 0.033 and 6.933) on the same sheet. The last frame must show the start pose one small step before frame 0, not a different pose.
- Our test: frames rendered in about 2 to 5 s per sheet of 11 to 13 tiles, on a very busy Mac.

## 4. Sound

The original synthesizes a tick, a pop and a whoosh. In Subclip, the free route is the built-in sound catalog:

- `search_public_audio` with `source: "sfx"` and the words `pop`, `click` (for the tick) and `whoosh`.
- `import_public_asset_to_timeline` with `assetKind: "audio"`, `audioType: "sfx"` and the start time, one import at a time.
- Catalog files can start with a short silence. Our Pop.mp3 started about 0.18 s late and mouse-click.wav about 0.12 s late. Check where the sound really starts (`get_audio_analysis`, or the export) and move the item earlier with `update_audio_item` so the hit lands on the frame.
- Keep the first and last 0.2 s silent and end every sound by 6.75 s, as the original asks: trim with `update_audio_item` (`sourceEndTime`, `fadeOut`) when a file runs long.
- Two or three sounds is enough. The creator may also bring their own synthesized WAV and import it with `import_external_media`.

## 5. Export and the seam check

- `get_export_configuration`, `list_render_queue`, then one `export_video` (MP4, 1080p, `outputDirectory` when the creator named a folder) and `get_export_status` until it is done. Our 7 s test took about 3.5 minutes on a busy Mac.
- Export loudness: `export_video` masters to -14 LUFS by default. A loop with only three short effects measured about -21.6 LUFS before and -16.8 after (the limiter stops it before -14). That is normal for an effects-only loop.
- Seam check: [kit/seam_check_mp4.py](kit/seam_check_mp4.py) reads the exported MP4 one frame at a time and applies the original's rule (the last-to-first step must be no bigger than twice the median step, or 1.5x the steps beside it). It writes `report.md` and `joins.png` (last 2 frames, then the first 2). It is optional and creator-run: it needs numpy, Pillow and ffmpeg. Without it, judge the seam from the contact sheet in step 3 and say that the numeric check was not run.
- The exported MP4 is 7.0 s of video; the AAC audio track can run a few hundredths longer. Shorts, Reels and TikTok loop it themselves. The original also makes a 3x loop and a 7:8 cut for X; in Subclip make those only when asked (for example a 21 s project with the same layer placed three times, or a 7:8 export from a square-ish canvas).
