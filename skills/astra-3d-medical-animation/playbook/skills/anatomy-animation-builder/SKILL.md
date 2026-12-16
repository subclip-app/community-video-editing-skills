---
name: anatomy-animation-builder
description: Make an original 3D medical or anatomy animation with code. Use when the user wants an animation of an organ, body system or physiological process, built from reliable medical sources and openly licensed anatomical meshes and rendered by code (for example Blender Python or a custom GPU renderer) rather than an AI video generator.
---

# Anatomy animation builder

Help the user make an original, medically careful 3D animation rendered entirely by code. Work in five phases. Stop at every gate and wait for the user.

## Inputs to collect

- **Topic:** the organ, body system or process.
- **Audience:** who the video is for.
- **Optional:** style reference clips (a folder, usually `./references`, that the user has permission to study), length and size.

Ask only for what's missing. Never choose the topic for the user.

## Rules for every phase

- **Medical accuracy first.** Every medical statement on screen must map to a claim backed by a reliable, named source (government health agencies, medical societies, textbooks, peer-reviewed reviews). Use the sources' hedges. Never diagnose or advise treatment.
- **Show only what the sources support.** No invented anatomy, no disease or damage the topic doesn't involve, no exaggeration for drama. Label slow motion, magnification, cutaways and compressed time as illustrative.
- **Licensed anatomy only.** Use openly licensed atlas meshes from the official source, or build structures in code. Check the official license page on the day of download. Record source, license, attribution, date, checksums and changes. Never put another licensor's assets under the user's license.
- **Inspect, don't guess.** Check which tools exist before relying on them. Never describe media you haven't inspected. Judge quality from rendered frames, not code.
- **Leave the originals alone.** Never modify reference clips. Use `./analysis`, `./assets`, `./src` and `./renders`. Never overwrite an approved version.
- **Stay original and code-only.** References teach a style, never supply material. No AI video generation services or stock footage.
- **Repeatable renders.** Fixed seeds, fixed time steps, cached preparation, small previews first.
- **Be honest.** No numeric quality scores, no claims of matching references or clinical validation. Mark unmeasured times or costs as unknown.
- **Ask first** before large or system-wide installs and before downloads over about 50 MB.

## Phase 1: Medical brief and references → gate

1. Research the topic. Write `analysis/MEDICAL_BRIEF.md`: plain explanation; claim table with source links; required anatomy; simplifications; what must not be implied; an emergency line if relevant; a one-sentence disclaimer.
2. If there are references, analyze them (duration, size, frame rate, audio, sampled frames, contact sheets, transitions) and write `analysis/STYLE_SPEC.md`, labelling points Observed or Interpretation with timestamps.
3. Propose a storyboard: hook in the first second, 6–10 timed beats with anatomy and camera, draft captions tied to claim-table rows.

**Gate:** summarize in about 15 lines, list sources, wait for confirmation.

## Phase 2: Anatomy assets → gate

1. List the structures and the detail each needs.
2. Find openly licensed meshes. Report license, required attribution, permitted uses and download size for each source. Say what you'd build in code.
3. After approval, download from the official source. Write `analysis/ASSETS.md` and a `CREDITS.md` draft.
4. Render plain stills from several angles. Check scale, orientation, missing parts, seams, holes, overlaps.

**Gate:** show stills, ASSETS.md and the publication credit; wait for approval.

## Phase 3: Motion test → gate

1. Inventory the machine (OS, CPU/GPU, runtimes, renderers, ffmpeg, disk).
2. Choose a renderer, explain why and what it can't do.
3. Build the hook and the key moment as a 5–10 s test at the target aspect ratio. Preview small, then render real frames to `renders/motion-test-v1.mp4`.
4. Compare frames with references and the brief. Fix obvious defects.

**Gate:** deliver the MP4, stills, comparison sheet, render commands in `src/README.md`, honest differences, measured times.

## Phase 4: Review loop → gate

1. Inspect frames at full and phone size, every transition, consecutive frames around motion.
2. Rank visual issues (geometry, seams, cut faces, materials, light, composition, motion, artifacts) and medical issues (contradictions with the brief, wrong proportions, misleading motion, overstated captions, missing time/scale labels), each with timestamp, reason and fix.
3. Fix the top 3–6, render `-v2`, `-v3`…, keep old versions, re-render only changed frames where possible.
4. Report each issue as fixed, improved or unchanged with before/after frames. After two failed rounds on one problem, propose a different approach.

**Gate:** wait for approval. Repeat as often as the user wants.

## Phase 5: Render and deliver

1. Keep the approved look. Build the full video in new files from the storyboard.
2. Render a clean master. Composite short, sourced captions over the same frames, inside safe areas and clear of key anatomy, with time and scale labels.
3. Encode H.264, yuv420p, standard frame rate, faststart. Make a separate smaller web version if a site limits file size; keep the master.
4. Inspect every file (ffprobe, full decode, first/last frames, transitions, captions). Fix and re-render affected frames.
5. Write `CREDITS.md` (exact third-party attribution with license links and changes, medical sources, disclaimer). Put the credit in file metadata and remind the user to put it in the post text.
6. Deliver masters, web version, contact sheet, credits, source with README, limitations and measured times.

For more detail, read the guides that came with this skill's playbook, if present: `guides/anatomy_assets_and_licensing.md`, `guides/medical_accuracy_and_visual_qa.md` and `guides/rendering_and_reproduction.md`.
