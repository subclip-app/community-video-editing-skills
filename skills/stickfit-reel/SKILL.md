---
name: stickfit-reel
description: Make the viral "A vs B" gym study reel as an exercise animation, for $0 and no AI model. Two faceless stick figure mannequins under spotlights do the same lift two ways (light vs heavy, full vs half squat, fast vs slow curls) in a Blender animation built through the Blender MCP; the viewport playback is recorded with the Subclip recorder, and one HyperFrames layer adds the two-tone headline, the "Week 1 of 8" counter, growing result bars, TIE / X WINS chips, the verdict and the real study source. Music from search_public_audio. Use when a fitness content creator or gym app asks for a stick figure workout video, a workout animation, "the gym A vs B format", "light vs heavy video", "full vs half squat video", "mannequin gym reel", "the appforthegym format" or "/stickfit-reel".
---

# StickFit reel

A 15 to 17 second vertical reel. Two pearl-white, faceless figures stand on a dark stage, each under its own light cone, and do the same exercise two different ways (lighter and faster, heavier and slower, deeper or shallower) without ever stopping. A two-tone headline asks the question. A week counter ticks while result bars grow under the figures. The verdict lands with one line and one chip per result, then the source of the real study, and the headline returns so the reel loops.

Here every part is native to the tools you already have:

```
PICK A REAL STUDY -> PLAN (sides, tempo, numbers, times) -> BLENDER MCP: stage, figures, rig keys
  -> VIEWPORT CHECK -> RECORD PLAYBACK (SUBCLIP RECORDER, half speed) -> IMPORT RAW, TRIM, SPEED x2, FRAME
  -> ONE HYPERFRAMES LAYER (all words, bars, chips) -> MUSIC -> CHECK FRAMES -> EXPORT
```

Nothing is rendered frame by frame in Blender and no AI model is used. The figures come from the creator's pose library and two-bone IK running inside Blender, the picture is Blender's viewport, and Subclip is the edit.

## The format this copies

The format comes from the gym app account **@appforthegym** (IRON, "The app for the gym", https://appforthegym.com) on TikTok: https://www.tiktok.com/@appforthegym. Their A vs B study reels pass millions of views each, for example:

- Half reps vs full reps for calves, 4.9M views: https://www.tiktok.com/@appforthegym/video/7707477159782255902
- Same curls, different focus, 2.8M views: https://www.tiktok.com/@appforthegym/video/7708046940147043615
- Seated vs lying leg curls, 2M views: https://www.tiktok.com/@appforthegym/video/7708514050405092639
- Fast vs slow curls, 1.6M views: https://www.tiktok.com/@appforthegym/video/7712648544401853709

Watch them on TikTok for timing and taste. Do not download, re-upload or crop their videos, and never put their handle, logo or watermark in yours.

## When to use it, and when not

| The request | Use |
| --- | --- |
| A side-by-side comparison of two ways to train, backed by a study | This skill |
| A narrated stick figure explainer from a script | `stickman-video-director` |
| One expensive-looking Blender explainer shot (x-ray, labels, chart) recorded from the viewport | `blender-explainer-shots` |
| A long continuous Blender shot rendered in Cycles where feet and wheels must touch the ground | `blender-procedural-shot` |
| A Blender scene exported as .glb for Subclip's 3D layer | `blender-scene-from-code` |

## What you need

- Blender 4.2 or newer (tested on 5.3), open, with a Blender MCP connected (`execute_blender_code`, `get_screenshot_of_window_as_image`). If the tools answer "Cannot connect to Blender", ask the creator to open Blender and start the MCP add-on's server.
- The creator's free StickFit kit by @Deserclaude, from his page https://dsrx.vercel.app/r/stickfit-reel-skill. Unzip it anywhere; this skill uses only its `scripts/rig.py` (the mannequin sizes, the exercise library and the IK, pure Python, no network). Read the file before you run it. Without the kit, write your own pose function per exercise (see [references/exercise-library.md](references/exercise-library.md)) and feed it to the same stage code.
- The Subclip AI Editor with its MCP (recorder and editor tools).

## Step 1: Pick the comparison and a real study

The format lives on a real result: "8 weeks", "+19.6%", the author and year. Follow [references/exercise-library.md](references/exercise-library.md):

1. Pick the claim (light vs heavy, full vs half squat, fast vs slow curls, failure vs two reps in reserve).
2. Find the study that tested it. Read the abstract (PubMed has it) and take its numbers exactly as the paper reports them, rounded the way the paper rounds them.
3. **Never invent or "adjust" a result.** If you cannot find a study, drop the weeks, bars and source and use a plain verdict ("Go deep.") or show reps and tempo only. Say so to the creator.
4. Ask the creator once for anything you cannot decide: the claim, the colors, a hook line. Otherwise choose and say what you chose.

## Step 2: Write the plan

One plan holds everything; the Blender build and the overlay layer read the same numbers. Full field list and pacing in [references/format-and-pacing.md](references/format-and-pacing.md). The short version:

- 16 s at 30 fps, 1080x1920.
- Two sides, each with a label, a reps line, a color (blue `#85D3FA` and orange `#F2742F` are the classic pair), an exercise, its params (depth, plates) and a tempo `[down, hold, up, hold]` in seconds. Make the difference big: light at about 0.26 s down and up, heavy at about 1 s down, 0.12 s hold, 0.88 s up, 0.25 s hold.
- Headline 0 to 2 s (the question line at about 0.9 s), weeks 1 s each, the verdict about 0.6 s after the last week, then one result line and its chip about every second, the source with the last line, the headline back about 1 s before the end so the reel loops.

## Step 3: Build the stage in Blender through the MCP

Follow [references/blender-build.md](references/blender-build.md). It holds our stage code, run with `execute_blender_code`:

1. Look first with `get_objects_summary`. Work in a new .blend in the creator's project or scratch folder, never over someone else's file.
2. Set `PLAN` (the sides and tempo from step 2) and `KIT` (the kit folder), then run the stage code. It clears the scene and builds: a dark backdrop with a soft glow, one see-through light cone and floor pool per side, the side-view camera (about 262 pixels per metre at the figures), the figures as outlined white pill shapes, the barbell with its plates (the heavy side's plates fanned so three read from the side) and a thin guide pole, then keys every part of both figures on every frame from the kit's rig. All materials are emission, so the viewport plays fast. 480 frames build in about 2 seconds.
3. Viewport in camera view, Rendered shading, overlays and gizmos off, the 3D view filling the window, the camera frame centred, passepartout 1.0. Close Blender's splash first.
4. `get_screenshot_of_window_as_image` at the start, a bottom position and a top position. Check: both figures inside their cones, feet planted, the plates never hide the whole head, nothing in the top third (that is where the words go) and nothing below the floor line except the pools. Fix and save.

## Step 4: Record the viewport playback

The playback is recorded in real time, so every frame must be drawn. From [references/blender-build.md](references/blender-build.md) and `blender-explainer-shots` (its `references/viewport-capture.md`):

1. Measure playback with the timer probe. Our stage held 30 fps on an Apple M-series Mac; it still records at half speed to be safe.
2. `scene.sync_mode = 'NONE'` (play every frame) and `scene.render.fps = 15` for the 30 fps plan. Play once before recording so shaders are compiled.
3. `recording_status` (idle), `list_app_windows` (the Blender window, `onScreen` true), then `start_recording` with that `windowId`, a clear `name` (never starting with "QA-"), `clickEmphasis: "none"` and no camera, microphone or system audio.
4. Hold the first frame about 1 s, play once with the stop-at-end timer, wait until the last frame holds, `stop_recording`. Put `scene.render.fps` back to 30 and save the .blend.

Start playback with `animation_play()` inside a `temp_override` that passes `window`, `area` and `screen`, and check `screen.is_animation_playing` is true right after. Without `screen` the call can return without playing.

## Step 5: Bring the take into a 9:16 project

1. `create_project` with `canvasPreset: "vertical"` and a name that does not start with "QA-". Pass its `projectId` on every call after that. One edit call at a time.
2. `import_recording_to_project` with the `recordingId` and **`version: "raw"`**. The default edited version cuts the playback away as idle time.
3. Find the first moving frame and the last frame (`get_media_context` with `inspectAtSeconds`, or a contact sheet of the raw take). `trim_media_item` with `sourceStartTime` at the first moving frame, `sourceEndTime` 32 s later for a 16 s plan played at 15 fps, and `playbackRate: 2`. If the viewport fell below 15 fps, the rate is the recorded span divided by 16.
4. Frame it: the Blender window is wider than the camera frame, and `fitMode: "cover"` on a 9:16 canvas already crops the sides close to the camera frame. Hide the window's title bar with `sourceZoom` (about 1.05) and `focusY: 1`, and set `muted: true`. The crop fields cut before cover scaling and zoom far in on a window this wide; use them only when the window is close to 9:16.
5. `view_current_frame` once: the stage must fill the frame with no title bar, no grey camera border and no other window.

## Step 6: One HyperFrames layer for every word, bar and chip

Read `read_subclip_skill` `subclip-hyperframes-layer` first. Then use the layer in [references/overlay-layer.md](references/overlay-layer.md): a single 1080x1920 transparent HyperFrames layer, full frame, 0 to 16 s, driven by one `PLAN` object at the top of its script. Change only the plan for a new reel. It draws:

- the two-tone headline and the question line, gone at 2 s and back for the loop,
- the side labels and reps lines over each figure (set each side's `x` to the figure's centre in the frame),
- "Week n of N" with one dash per week,
- one row of two bars per result, growing one step per week, the values and the chip on the beat the result is told,
- the verdict title and its lines, and the study source in small grey type.

`add_runtime_layer` with `kind: "hyperframes"`, `x: 50, y: 50, width: 100, height: 100`, `intrinsicWidth: 1080`, `intrinsicHeight: 1920`. HyperFrames refuses `innerHTML` and a variable named `parent`; the layer builds its text with `textContent` and spans. Then `get_timeline_contact_sheet` at the headline, a mid week, the last week and each verdict line. Text must not touch the figures or leave the 5% margin.

## Step 7: Music

- Default: `search_public_audio` for a calm beat (CC0 or CC BY; keep the attribution), `import_public_asset_to_timeline` with `audioType: "music"`, then `update_audio_item` to cut it to 16 s with a short fade out. Keep the peak under -1 dB.
- A new track: `generate_music` after a quote with `estimate_ai_generation` and the creator's yes.
- The reference account posts with a trending sound: the creator can also mute the bed and add one inside TikTok or Instagram.
- Optional: a tick on each week and a pop on each chip from `search_public_audio` with `source: "sfx"`.
- `set_project_duration` to 16 s so there is no blank tail.

## Step 8: Check and export

- `get_timeline_contact_sheet` at 1 s steps. Check that the reps never stop, both figures stay in their cones, every bar reaches its value before the verdict, the chips match the lines (TIE in white, a win in the winner's color), the source is legible and the last frame matches the first for the loop.
- Export only when the creator asks: `list_render_queue` (no duplicate), then `export_video`. A cloud export needs the creator's own answers for `sync` and the tier.
- Finish with `update_project_director_brief` (the plan, the study, the .blend path, the recording id, trim and rate) and `write_session_summary`.

## Costs

Blender, the rig, the viewport recording, the overlay layer and CC0 or CC BY music cost no Subclip credits. Credits are spent only on generated music and cloud exports; quote each before spending.

## Checklist

- [ ] The numbers come from a real study, quoted exactly; the source line names it.
- [ ] The two sides differ in a way you can see with the sound off (depth, speed or plates).
- [ ] Figures keep repping the whole reel; feet stay planted; plates never hide the whole head.
- [ ] The raw take imported, trimmed to the playback, sped to 16 s, framed with no title bar, muted.
- [ ] One HyperFrames layer, every word inside the frame and clear of the figures.
- [ ] Music credited, peak under -1 dB, no blank tail.
- [ ] Frames checked; brief and session summary written.

## Reference

- [references/format-and-pacing.md](references/format-and-pacing.md): the format beat by beat, the plan fields and the layout numbers.
- [references/exercise-library.md](references/exercise-library.md): the eight moves in the creator's rig, how to show each kind of difference, proven titles and the study rule.
- [references/blender-build.md](references/blender-build.md): our stage code for the Blender MCP, the viewport setup, the playback probe and the recording timer, with what we measured.
- [references/overlay-layer.md](references/overlay-layer.md): the overlay HyperFrames layer, ready to change.
- [references/example-light-vs-heavy.md](references/example-light-vs-heavy.md): our test, call by call.
- Our test export: [examples/stickfit-light-vs-heavy-test.mp4](examples/stickfit-light-vs-heavy-test.mp4), a 16 s "Light vs heavy." reel built in Blender 5.3 through the Blender MCP, recorded from the viewport and finished in Subclip with the overlay layer and a CC BY beat. Contact sheet: [examples/stickfit-light-vs-heavy-contact-sheet.jpg](examples/stickfit-light-vs-heavy-contact-sheet.jpg).
- The study in our test: Schoenfeld BJ, Peterson MD, Ogborn D, Contreras B, Sonmez GT. Effects of Low- vs. High-Load Resistance Training on Muscle Strength and Hypertrophy in Well-Trained Men. J Strength Cond Res. 2015;29(10):2954-63. https://pubmed.ncbi.nlm.nih.gov/25853914/
- Related skills: `blender-explainer-shots` (the viewport capture route), `blender-procedural-shot` (rendered Blender shots), `stickman-video-director` (narrated stick figure films).

## Credit

Adapted for Subclip from the StickFit reel kit (https://dsrx.vercel.app/r/stickfit-reel-skill) by Deser (@Deserclaude on X, https://x.com/Deserclaude/status/2130767099593138369), Not stated. Rewritten in our own words; the Blender build, the overlay layer and the test are our own, and only the kit's rig.py is used, from the creator's own download. The format it copies is by @appforthegym (https://www.tiktok.com/@appforthegym). The kit states no license, so confirm permission with the creator before relying on this skill.
