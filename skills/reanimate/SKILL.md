---
name: reanimate
description: Recreate an animation, or copy animation from a video, screen recording, gif, Lottie file or a recording of a live website, as an editable Subclip HyperFrames layer, or a Remotion layer when asked, then prove the rebuild moves the same with side-by-side contact sheets at matching times, round after round, until timing, easing, order and layout match. Use when the creator wants to recreate, copy, clone, replicate or reverse-engineer an animation, says "copy the animation from this video", "make it move like this", "same animation as", "match this exactly", or hands over a clip and asks to rebuild one widget, title, loader, transition or a few seconds of it, also with their own text, colours or extras on top. Matching fonts, colours and pixels happens only when they ask for it. One of Subclip's Claude Code skills and agent skills for motion.
---

# reanimate for Subclip

> Modified for Subclip (2026-12-10) from reanimate by Niaz Morshed, MIT (upstream commit 3f7a55a). Kept: the fidelity levels, the scope, spec, build, verify and repeat loop, the motion spec table, the pass criteria, the failure-to-fix table and the five-round stop rule. Changed: the reference comes in as project media and is read with Subclip's frame tools; the rebuild is a HyperFrames runtime layer (Remotion on request); "prove it moves the same" is done with side-by-side contact sheets and frames inside Subclip. The Bun capture, browser and install scripts are not used. The original skill and its pure analysis scripts are kept in `upstream/reanimate/` for reading.

Rebuild what the creator points at so it moves the way the reference moves. Prove it with a frame-by-frame comparison inside Subclip and keep going until the comparison passes. The deliverable is an editable layer in the project plus evidence: a spec with numbers and side-by-side sheets. "It looks about right" is not a result.

Nearby skills: [motion-polish](../motion-polish/SKILL.md) and [motion-design-principles](../motion-design-principles/SKILL.md) judge and improve motion you design yourself; this skill measures motion someone already designed. [figma-to-motion](../figma-to-motion/SKILL.md) starts from Figma frames, [transitions-dev](../transitions-dev/SKILL.md) picks UI transitions by name, [motionmaxxing](../motionmaxxing/SKILL.md) directs whole launch films, and [hyperframes-motion-layers](../hyperframes-motion-layers/SKILL.md) and [remotion-motion-layers](../remotion-motion-layers/SKILL.md) are the engines the rebuild is written in. To borrow only the general look of a reference for new scenes, use Subclip's internal `subclip-style-sampling` skill instead.

## What "done" means

Pick the fidelity level from the creator's words and say it in your first message. It decides what you verify.

| Level | When | Must match | May differ |
|---|---|---|---|
| **motion-faithful** (default) | "recreate this animation", "make ours move like theirs", "same intro as X but with our words" | trigger moment, order, stagger, timing of every step (within 80 ms), easing family, direction and distance relative to the element size, layout proportions | words, colours, fonts, images, brand details |
| **pixel-faithful** | "match it exactly", "pixel-perfect", "1:1" | all of the above plus fonts, sizes, colours, spacing, radii, shadows and assets | nothing the creator did not ask to change |
| **mixed** | "recreate X and add Y" | the recreated parts at one of the levels above | the additions, kept in their own layer, checked only for not breaking the recreated motion |

The creator can narrow the target to one widget or a time range ("0:12 to 0:15", "the first 3 seconds"). Rebuild exactly that.

**Rights.** Motion is a technique; the reference's logos, artwork, footage, fonts and copy still belong to their owners. Motion-faithful work uses the creator's own words, colours and assets. Pixel-faithful work is for the creator's own designs or material they have the right to copy; otherwise say so and stay motion-faithful. The reference clip is a measuring tool in the project: it never stays in the finished edit unless it is the creator's own and they want it there.

## Work in Subclip

Pass the same explicit `projectId` on every project call and make one edit call at a time. Start with `get_project_outline`, then `read_project_section` for the lanes you need and `list_editor_assets` for real item and file IDs. Re-read after each edit.

### 0. Scope

Write three lines into the director brief (`update_project_director_brief`) before anything else:

- **Target**: what to rebuild, as precisely as the creator said it (file and time range, "the card in the gif", the URL and section).
- **Destination**: where the layer goes on this timeline, its size on the canvas, and the engine: HyperFrames by default, Remotion when the creator asks for React, TSX or Remotion or the project already uses a Remotion layer for this.
- **Fidelity**: motion-faithful, pixel-faithful or mixed, plus the list of additions for mixed.

Ask only when two readings lead to different work. For a test, name the project `Test-<date>-<topic>`; the `QA-` prefix is reserved.

### 1. Bring the reference in

| Reference | Subclip route |
|---|---|
| Attached video, gif or recording | `import_attachment_to_project_media` |
| A file path or a public HTTPS file | `import_external_media` with `addToTimeline: false` |
| A public post link (X, TikTok, YouTube, Instagram, Vimeo and similar) | `fetch_linked_media` returns `originalPath`; import that path with `import_external_media`. Only for a clip the creator may study. |
| A live website | Record it with the Subclip recorder: `start_recording` at a fixed window size, perform the trigger (load, scroll, hover, click) once, `stop_recording`, then `import_recording_to_project` with `version: "raw"` and `destination: "media"`. Raw matters: the edited version adds click zooms that are not part of the reference. `inspect_public_website` adds verified fonts, colours and copy for pixel-faithful work. |
| A Lottie file | The file is the spec: read its frame rate, in and out points and keyframes instead of measuring pixels. A public Lottie JSON loads into a Remotion layer with `import_public_lottie_json`; HyperFrames plays Lottie 5.13.0. |
| A Figma prototype | Use [figma-to-motion](../figma-to-motion/SKILL.md), and its export as the reference here. |

Never claim to have seen a reference you only know by name.

### 2. Read it frame by frame

1. `get_media_context` with `includeContactSheet: true` for the whole file. Look at up to six moments with `fileId` and `inspectAtSeconds` to find the time range and the crop.
2. `get_media_contact_sheet` on the reference: a first pass with `everySeconds: 0.25` over the whole file, then the motion window one frame apart (`everySeconds` = 1 / the file's frame rate, 0.0333 for 30 fps, with `from` and `to`) and `crop` set to the widget. Crop out cursors, browser bars and recorder overlays, but keep the crop at least about a third of the frame tall: on a very flat crop the tile labels cover the content. One call gives up to 96 tiles, 42 per sheet. Every tile carries its time and source frame number.
3. Read every sheet, row by row. Do not judge from the first and last frame only: the easing lives in the middle frames.
4. `extract_video_frames` at exact times for a full-size look at the frames that decide a row (first change, peak, settle). For a take made with the Subclip recorder, `get_frames` returns up to 8 raw screen frames by recording time.

Details in [references/subclip-capture-and-spec.md](references/subclip-capture-and-spec.md).

### 3. Write the motion spec

One row per element per property: start, duration, delay or stagger, from and to, easing, source. A row with a "?" means the frames are not read yet. Get the numbers from the Lottie keyframes or the recording's declared values when they exist; otherwise read them from frames:

- start = first changed frame / fps; duration = (last changed frame minus first changed frame plus 1) / fps
- more than half the distance covered at a third of the duration: ease out; less than a quarter: ease in; symmetric: ease in-out; even steps: linear
- passes the final value and comes back: back or spring; note the overshoot percent and the settle time
- stagger = the gap between siblings' first changed frames
- note what does not move, the static layout (boxes at rest, z-order, clipping, transform origins) and, for pixel-faithful work, fonts, colours, spacing and assets

Store the spec in the director brief, or as project data with `set_project_data` (key `reanimate-spec`) when it is long. Template and the pattern table: [references/subclip-capture-and-spec.md](references/subclip-capture-and-spec.md) and `upstream/reanimate/references/analysis.md`.

### 4. Build the layer

Follow Subclip's `subclip-hyperframes-layer` skill (or `subclip-remotion-layer`). In short:

- One standalone document whose root has the reference crop's size in pixels (`data-width`, `data-height`) and `data-duration` equal to the motion window, `overflow: hidden`, a transparent background unless pixel-faithful work needs the reference's own background.
- One paused GSAP timeline registered on `window.__timelines` under the composition id. Every spec row becomes one tween with the spec's start, duration and ease. Staggers as `index * step`. No timers, no `Date.now()`, no unseeded randomness: seed any particles so every frame is the same on every render.
- Keep the element structure close to the reference's roles so each spec row has one element to point at. Put mixed additions in a separate layer.
- `validate_runtime_layer_source`, then `add_runtime_layer` with explicit `startTime`, `duration`, `x`, `y`, `width` and `height`. Revise with `read_layer_source` and `edit_layer_source`.

Easing equivalents (CSS, GSAP, Remotion), spring maths and a layer skeleton: [references/subclip-build.md](references/subclip-build.md).

### 5. Verify, fix, repeat

Lay the reference (`place_source_range` with the window, muted, then `update_media_item` for its crop and panel) and the rebuild side by side on the timeline at the same start time and the same pixel size, then compare the same instants:

1. `get_timeline_contact_sheet` with `times` one project frame apart (1/30 s on a 30 fps project) across the motion window, or the spec's key moments for longer pieces. Times between frames snap to the nearest frame, so a 0.04 s step on a 30 fps project skips some frames and repeats none. Each tile shows the reference and the rebuild at the same instant; judge cuts by what this sheet shows, not by the file's frame numbers.
2. `get_item_contact_sheet` with `isolate: true` and the same `times` on the reference item and on the layer, for a closer look at each side with identical labels.
3. `view_frame` (up to 8 times) at the worst moments of the round; `view_current_frame` for the final full-size check.

Per spec row, motion-faithful passes when: start and end are within 80 ms (2 frames at 25 or 30 fps), duration within 80 ms, the same easing family, stagger gaps within 40 ms (1 frame), travel within 10 percent relative to the element size in the same direction, and nothing moves in one that is still in the other. Pixel-faithful adds: the same fonts, colours and assets, and at-rest frames that cannot be told apart.

Each round, change the smallest thing the sheets point at, then compare again. Expect 2 to 5 rounds. After 5 rounds without progress on a row, stop and report it with its numbers and the reason (missing font, an asset the creator may not copy, a spring you approximated). Never quietly loosen a threshold or drop a row.

Layout numbers, the failure-to-fix table and the optional same-frame-rate check on a segment export: [references/subclip-side-by-side.md](references/subclip-side-by-side.md).

### 6. Hand over

- Remove the reference item from the timeline with `delete_timeline_item` (it stays in Project Media for later rounds), unless it is the creator's own and they want it kept. Move the layer to its intended place and size with `update_runtime_layer`.
- Report: the fidelity level, what was rebuilt and what was added, the layer's item ID and time, a short table of the last round (timing error per row, easing reference vs rebuild, pass or fail), the paths of the final sheets, and every residual difference with a number and a reason.
- Record the spec, the rounds and the residuals with `update_project_director_brief` and `write_session_summary`.
- Export only when the creator asks: `get_export_configuration`, then `export_video` once and `get_export_status`.

## Cost

Reading frames, contact sheets, code layers and local exports cost 0 credits. A rebuild needs no AI generation. If the creator wants a stand-in for an asset they may not copy (a photo, a texture), first offer their own signed-in Codex CLI for images; otherwise quote the Subclip image model and price from `list_ai_models` and `estimate_ai_generation` and wait for a yes before `generate_ai_media`.

## Canvas, WebGL and 3D references

The original traces GPU calls on live sites; Subclip has no such trace. Rebuild from frames instead: a deterministic three.js scene in a HyperFrames layer (pinned three@0.181.2, `renderAt(time)` driven by the seek, a seeded generator for particles), with every animated value read off the sheets as a curve. For random particles, compare density, colour and motion at the same instants rather than dot by dot, and say so in the report. When the creator needs the exact shaders or uniforms of a site they own, point them to the original repo's capture tool, which runs outside Subclip.

## Pitfalls that waste rounds

- Different crop or size between the two sides: fix the layout before touching the layer.
- Judging from the first and last frame: read the middle frames.
- Fonts: a fallback font changes every frame. For motion-faithful work ignore text pixels and read timing; for pixel-faithful work load the same font first.
- A recording that starts mid-motion: re-record from rest, or set t = 0 at the first frame before the trigger.
- Scroll-linked motion in a recording is a function of how fast it was scrolled. Read it per scroll step, or record the reference with a steady scroll and treat that as the clock.
- Springs: GSAP and Framer springs ignore playback rate. Measure the overshoot and settle time and tune the spring to them.
- A shrink or grow that seems to end early often keeps a long ease-out tail on the whole group. Compare the total width of the moving words on every frame until it stops changing, not only the first word.
- A tool call that times out may still have been applied (`create_project`, `add_runtime_layer`). Re-read with `list_projects` or `get_project_outline` before you retry, so you do not add the layer twice.
- Recordings of someone's screen have compression noise and a non-integer scale. Crop, and convert distances: distance in the layer = distance in the video times (layer root width / crop width).

## Optional local tooling

`upstream/reanimate/scripts/` keeps the original's pure analysis scripts unchanged: `frames.ts` (frames from a file), `compare.ts` (frame-by-frame mismatch, activity curve, timing error), `easing.ts` (fits a measured curve to named easings, finds overshoot) and their helper `lib.ts`. They only read files on the creator's computer and write reports. Subclip never runs them and the workflow above does not need them. A creator who has Bun can run them by hand on two frame folders, for example the reference sheet frames and a segment export, to add numbers to a round. The original's recorder, browser hooks and install script are left out; they are in the original repo.

## Reference

[examples/reanimate-test-side-by-side.mp4](examples/reanimate-test-side-by-side.mp4) is our test of this skill: 3.5 s of a title sequence from our own motionmaxxing preview (left) and its HyperFrames rebuild (right), checked one frame apart in four rounds until every row landed within one frame, then Subclip title cards. [examples/reanimate-test-contact-sheet.jpg](examples/reanimate-test-contact-sheet.jpg) shows one frame per second. The spec and the rounds are in [references/worked-example.md](references/worked-example.md). The [silent preview](preview.mp4) is the hero. Edited by Claude Opus 5.5 (claude-opus-5-5) driving Subclip over MCP, no AI generation model; one cloud render.

## Files

| Path | What it is |
|---|---|
| `references/subclip-capture-and-spec.md` | bringing the reference in, reading frames, the spec template |
| `references/subclip-build.md` | the HyperFrames layer skeleton, easing table, springs, Remotion notes |
| `references/subclip-side-by-side.md` | the comparison layout, the three views, pass criteria and fixes |
| `references/worked-example.md` | our test: a 3.5 s title sequence rebuilt in four rounds, with its spec and what each round fixed |
| `upstream/reanimate/` | the original SKILL.md (as `SKILL.original.md`), its five references and four analysis scripts; unchanged except that a middle dot used as a multiplication sign is written `*`, because this repo forbids middle dots |
| `LICENSE` | MIT, unchanged from the original |

Found through [@woodxbt's X article "Fable 5.2 Motion Studio: More Films, Less Usage"](https://x.com/woodxbt/status/2130694007047032835), which lists reanimate in its toolbox. Creator: Niaz Morshed ([@niazmorshed_](https://x.com/niazmorshed_), [reanimate.niazmorshed.dev](https://reanimate.niazmorshed.dev)).

Adapted for Subclip from https://github.com/NiazMorshed2007/reanimate by Niaz Morshed, MIT
