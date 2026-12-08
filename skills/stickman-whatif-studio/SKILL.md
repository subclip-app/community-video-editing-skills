---
name: stickman-whatif-studio
description: Make one finished vertical true-history or "what if" Short with flat 2D cartoon people in saturated Blender 3D sets, a camera that always moves, a cut every 1.5 to 2.5 s, a lively local narrator, 1 to 3 word captions and a sources file for every fact. Use for stick figure history Shorts, "why soldiers break step on bridges" style stories, faceless story channels, or a Blender cartoon Short assembled in Subclip.
---

# Stickman what-if studio

One story, one video, 55 to 66 s at 1080x1920. Blender (headless, EEVEE) renders the picture from a Python scene file; Subclip makes the voice, times the words, captions, mixes and exports. Every cut, face change and prop move is tied to a spoken word.

The creator's prompt, which still works as the trigger:

```text
Make one video. You pick the story.
```

## When to use it

- A true history story, a strange rule with a reason, or a "what if", told as a Short with cartoon people in 3D sets.
- The creator has (or will install) Blender 4.2 or newer and Python with Pillow on the computer that runs the agent. This skill is for agents with a shell (Claude Code, Codex, Cursor) working beside Subclip.
- Not for: a talking-head edit, a video with real footage, or a 2D-only stick figure film (see the `stickman-video-director` skill).

Ask once if unknown: the story (or "you pick"), full length (55 to 66 s) or a short test, and the render size the computer can afford.

## Hard rules

1. One video, no series.
2. Original cast and story: no other channels' characters, names or logos.
3. True facts only, every one in `story/sources.md`. If it cannot be backed, cut it.
4. Never paint over problems: fix the scene and re-render. Captions hide nothing.
5. Blender always headless (`-b`).

## Workflow

Folder layout: `kit/` holds the files from [references/kit](references/kit/) (copy them into the working folder), `story/` holds this video's files.

1. **Read first.** `read_subclip_skill` for `subclip-video-editor`, `subclip-tts`, `subclip-transcription` and `subclip-dynamic-captions`. Read [references/story-and-style.md](references/story-and-style.md) and [references/subclip-assembly.md](references/subclip-assembly.md).
2. **Smoke test the kit (once).** Copy `kit/examples/smoke` to `smoke/`, run `python kit/chars.py smoke`, give it a hand-written `timing.json` (or follow steps 5 and 6 on its two lines), and run `blender -b --factory-startup --python kit/render.py -- smoke --stills auto`. You should see a baker and a mayor on a cobbled street.
3. **Story and sources.** Pitch 8, score them, pick one, check every fact on the web, write `story/sources.md`.
4. **Script and cast.** Write `story/script.json` (198 to 238 words for a full Short) and `story/cast.json`, run `python kit/chars.py story`, open `story/cast/lineup.jpg`.
5. **Voice in Subclip.** `create_project` (vertical), then `get_voice_samples` and `set_approved_voice` unless the voice is chosen, `generate_local_speech` per block, `import_generated_audio_to_timeline` with exact start times, `set_project_duration`.
6. **Word times.** `transcribe_project` (local), `get_transcription_status`, `read_project_section` (captions) saved as `story/captions.json`, then `python kit/timing_from_captions.py story <seconds>` writes `story/timing.json`. Fix misheard caption words with `update_caption_words`.
7. **Scene.** Write `story/scene.py` with the kit (sets 1000 m apart, a detailed hero object, faces that change on key words, shots that cover 0 to `T.dur`).
8. **Stills loop.** `--stills auto`, tile the stills into one sheet, look at every tile, fix the numbers, repeat. Add exact stills just after cuts and in fast moves. No full render until every still is right.
9. **Render.** Full frames (`render.py -- story`, or `--preview` / `STUDIO_SCALE` for a draft), then `blender -b --factory-startup --python kit/frames_to_mp4.py -- story`. Look at frames around each cut while it runs.
10. **Assemble.** `import_external_media` with the absolute path of `story/render.mp4` at `startTime: 0`. Captions: `apply_dynamic_caption_preset` (`minimalist-white`), `update_caption_style` (Nunito 900, size 92, white, black stroke 30, `positionY: 70`), `arrange_dynamic_caption_pages` (`byPhrase`, at most 3 words and 14 letters; check that no page crosses a speaker), `place_captions_off_faces`, `check_text_layout`. Optional music the creator owns or a licensed track, about 18 dB under the voice; `normalize_audio_loudness` to -14 LUFS.
11. **Check.** `get_timeline_contact_sheet` every 1 s over the whole video and `view_frame` on the first frame, after each cut and the last frame. Fix the scene, not the picture.
12. **Export** when the creator asks: `get_export_configuration`, `list_render_queue`, one `export_video`, `get_export_status`.
13. **Rate.** Give a fresh agent that has not seen the work the exported file and [the rater prompt](references/rater/RATER_PROMPT.md), with frames you prepared: a one-frame-per-second sheet, the first frame, the first 3 s, the last 6 s, four full-size middle frames, and a short metrics note (length, words a minute, cuts, longest still stretch, loudness from `normalize_audio_loudness`, the timed transcript). `references/rater/rate_prep.py` is the original's optional creator-run helper that makes those files with ffmpeg. GOOD needs every row 7 or more and 60 of 80. If WEAK, do its top fix in `scene.py`, re-render those frames, rate again, up to 3 rounds.
14. **Record** the story, sources, render size and rater result with `update_project_director_brief` and `write_session_summary`.

## Cost

- Free route (default): Blender, local speech, local transcription, no music or the creator's own track. 0 Subclip credits.
- Optional paid steps: a cloud voice (`generate_speech`) or `generate_music`. Quote with `estimate_ai_generation`, say the total, and wait for a yes. Never generate images or video for the cast or sets: the kit draws them.
- Time: a full 64 s Short is about 1,900 frames. The original measured about 1.5 s a frame on an RTX 3070 (about 50 min). Our busy Apple M2 test needed about 7 s a frame at 540x960 and about 40 s a frame at full size: plan a draft size and say which one you used.

## Verification

- `story/sources.md` backs every claim, and the script stops on the punch line.
- Every still and the frame sheet were looked at, not assumed: no single-colour frames, no people inside props, the hook frame shows the strange act and a face.
- Captions are 1 to 3 words, readable, clear of heads and the hero object, in sync with the voice.
- Voice from the first 0.5 s to the end, no gap over 0.6 s, about -14 LUFS.
- The rater's table and verdict are reported as they came, with the fixes done or still open. Never claim a check you did not run.

## Reference

- [examples/big-ben-reference.mp4](examples/big-ben-reference.mp4): our own output of this skill, "Big Ben Runs on Pennies", 17.4 s, 720x1280, with the local voice. No AI model, 0 credits.
- [examples/big-ben-reference-sheet.jpg](examples/big-ben-reference-sheet.jpg): the same video, one frame per second.
- [preview.mp4](preview.mp4): the silent 16:9 preview, edited in Subclip from that output.

## Test run

We followed this skill in Subclip on 2026-12-08 for a short test (17 s instead of 55 to 66 s), on a busy Apple M2 with Blender 5.3. 0 credits.

- **Story:** "Big Ben Runs on Pennies": the clock's pendulum is set with a stack of old pennies, one penny is 0.4 s a day. Sources in `references/kit/examples/big-ben-test/sources.md`.
- **Voice:** local speech, narrator `marius` in two blocks and the tourist's line in `javert`, placed so no gap is over 0.6 s. 68 words, 244 words a minute.
- **Timing:** local transcription (5 min on the busy Mac), `timing_from_captions.py` (Whisper missed "Yes"; it was timed between its neighbours).
- **Picture:** 2 sets, 3 cast members plus a crowd of 6, 11 shots cut on words. Stills loop: 4 rounds (the hook framed the coins without the keeper, a repeated "So" needed `after=`, a close-up lost the swinging stack, the tourist's head sat on the caption). Full render with `--preview` (540x960, 8 samples, no motion blur): 522 frames in 55 min (about 6 to 7 s a frame), plus 3 partial re-renders of 39 to 104 frames. A full-size still took about 40 s, so a full-size render would have taken about 6 hours on this machine.
- **Subclip:** the silent render imported and scaled to 1080x1920, Clean preset with Nunito 900 captions at 70%, export 17.4 s, -14.2 LUFS, true peak -1.4 dBFS. After the rater we made the captions larger (size 92) with a thicker outline (stroke 30) and set explicit pages of 1 to 3 words and at most 14 letters (one page has 15), then exported again.
- **Checks:** a one-frame-per-second sheet, a sheet of every caption page, and frames at 0, after each cut and at the end. `check_text_layout` was clean but found a face in only 1 of 29 frames, so the caption check was done by eye.
- **Blind rater:** a fresh agent with only the rater folder scored it **45 of 80, WEAK**: hook 7, story 6, sets 3, people 7, motion 7, captions 6, voice and sound 5, pacing 4. Its main faults: the pendulum bob rendered as a flat black disc, gear discs on the wall that read as coins stuck in it, simple outdoor sets, a 17 s length (scored by the 54 to 66 s rule), a thin caption outline and pages over 14 letters, and a 244 wpm pace. We did not run the fix rounds; the rules above were changed so the next video avoids them.

Adapted for Subclip from https://theoardley.orderly-oak.workers.dev/r/stickman-whatif-studio/ by theoardley, MIT
