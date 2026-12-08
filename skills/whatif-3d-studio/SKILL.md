---
name: whatif-3d-studio
description: Make one finished vertical "How a hole in your yard becomes ___" 3D Short, 60 to 75 s - a house and striped lawn over a soil block cut open like a cake, rendered in Blender, while a calm narrator builds an everyday thing round by round ("But... So you... This is a ___."), with one-word captions, real engineering facts and a facts file. Use for how-it-works backyard engineering Shorts, cross-section 3D explainers, or a Blender explainer assembled in Subclip.
---

# What-if 3D studio

One everyday thing, one video, 60 to 75 s at 1080x1920. Blender (headless, EEVEE) renders the yard and the cut-open soil from a Python scene file; Subclip makes the voice, times the words, captions, mixes and exports. Every dig, drop, flow and camera cut lands on a spoken word.

The creator's prompt, which still works as the trigger:

```text
Make one video. You pick the topic.
```

Or name your own topic.

## When to use it

- An everyday thing that can be "built" in or under a backyard (a cistern, a French drain, a root cellar, a heat pump), explained by its real problems and fixes.
- The creator has (or will install) Blender 4.2 or newer and Python on the computer that runs the agent, plus the free Poly Haven assets listed in [references/blender-kit-setup.md](references/blender-kit-setup.md). This skill is for agents with a shell (Claude Code, Codex, Cursor) working beside Subclip.
- Not for: a talking-head edit, real footage, a 2D explainer, or topics the reference page already made (the list is in [references/premise-and-script.md](references/premise-and-script.md)).

Ask once if unknown: the topic (or "you pick"), full length or a short test, and the render size the computer can afford.

## Hard rules

1. One video, no series.
2. True engineering only: every "But" and every "This is a ___" is real, and every claim is in `story/facts.md` with its source. If unsure, cut it.
3. Original work: none of the reference page's videos, scripts or assets, and none of its topics.
4. Never paint over problems: fix the scene and re-render. Captions and music hide nothing.
5. Blender always headless (`-b`).

## Workflow

Folder layout: `kit/` holds the files from [references/kit](references/kit/) (copy them into the working folder), `assets/` the Poly Haven files, `story/` this video's files.

1. **Read first.** `read_subclip_skill` for `subclip-video-editor`, `subclip-tts`, `subclip-transcription` and `subclip-dynamic-captions`. Read [references/premise-and-script.md](references/premise-and-script.md), [references/scene-and-look.md](references/scene-and-look.md), [references/subclip-assembly.md](references/subclip-assembly.md) and [references/blender-kit-setup.md](references/blender-kit-setup.md).
2. **Set up and smoke test (once, creator-run).** Blender 4.2+ and the assets in place (ask before downloading anything), then the two-line smoke test: `blender -b --factory-startup --python kit/build.py -- story_test --stills 0.5`. One JPG of the yard should appear.
3. **Premise and facts.** Pitch 10, score them, keep one. Write `story/script.json` (240 to 270 words, "If you... But... So you... This is a ___... Congratulations, you have built a ___."), then the fact-check pass into `story/facts.md`.
4. **Voice in Subclip.** `create_project` (vertical), then `get_voice_samples` and `set_approved_voice` unless the voice is chosen (a calm male narrator), `generate_local_speech` in a few blocks, `import_generated_audio_to_timeline` with exact start times (first word at 0 s), `set_project_duration` to the last word plus 1.0 s.
5. **Word times.** `transcribe_project` (local), `get_transcription_status`, `read_project_section` (captions) saved as `story/captions.json`, then `python kit/timing_from_captions.py story` writes `story/timing.json`. Fix misheard part names with `update_caption_words`.
6. **Scene.** Write `story/scene.py` with the kit (read the pond example in full first): the yard, an organic or box hole dug on screen in frame 1, real materials, arrows and flows for forces, an event on every line's key word, shots of 1.5 to 2.5 s covering 0 to `T.end`.
7. **Stills loop.** `--stills` at 10 or so times, look at every still against the look rules, fix, repeat. No full render until every still is right. Then a `--preview` render, turned into a clip with `frames_to_mp4.py`, to check motion.
8. **Render.** `--final` (or the preview size as a draft), then `blender -b --factory-startup --python kit/frames_to_mp4.py -- story`.
9. **Assemble.** `import_external_media` with the absolute path of `story/render.mp4` at `startTime: 0`. Captions: `apply_dynamic_caption_preset`, `update_caption_style` (Nunito 900, white, dark outline, about 92 px, `positionY: 50`, Title Case), `arrange_dynamic_caption_pages` (one word a page), `check_text_layout`. Sound: one effect per cue in `story/sfx.json` (`search_public_audio`, `import_public_asset_to_timeline`), a gentle music bed the creator owns or licenses, `duck_audio_under_speech`, `normalize_audio_loudness` to -14 LUFS.
10. **Check.** `get_timeline_contact_sheet` every 0.5 s and `view_frame` on the first frame, after each cut and the last frame. Score the 7 rows of the creator's own sheet; any row under 7 means fix the scene and re-render those seconds.
11. **Export** when the creator asks: `get_export_configuration`, `list_render_queue`, one `export_video`, `get_export_status`.
12. **Rate.** Give a fresh agent that has not seen the work [the rater prompt](references/rater/RATER_PROMPT.md) with frames you prepared: the first frame and a feed-size thumbnail, frames at 0, 0.25, 0.5 and 0.75 s, the first 3 s, a one-frame-per-second sheet, the last 6 s, four full-size middle frames, and a short metrics note (length, words a minute, cuts per 10 s, longest still stretch, loudness from `normalize_audio_loudness`, the timed transcript). `references/rater/rate_prep.py` is the original's optional creator-run helper that makes those files with ffmpeg. The rater's look row compares against a `reference_look.jpg` the creator makes from 8 frames of the page they are matching; it is not included (those frames are not ours to share), so say when it was missing. GOOD needs every row 7 or more and 56 of 70. If not, do its top fix in `scene.py`, re-render those frames, rate again, up to 3 rounds. Look is the row the original never got above 6: work hardest there.
13. **Record** the topic, facts, render size and rater result with `update_project_director_brief` and `write_session_summary`.

## Cost

- Free route (default): Blender, CC0 assets, local speech, local transcription, licensed or owned sounds. 0 Subclip credits.
- Optional paid steps: a cloud voice (`generate_speech`) or `generate_music`. Quote with `estimate_ai_generation`, say the total, and wait for a yes. Never generate images or video for the yard or the build: the kit makes them.
- Time: the original measured about 2.5 to 3 hours on an RTX 3070, mostly unattended: 45 to 90 min of scene work with stills, 60 to 90 min for about 2,200 full-size frames (1.5 to 2.5 s each). Slower GPUs and Apple Silicon take longer: plan a draft size and say which one you used.

## Verification

- `story/facts.md` backs every claim; every fix solves its own problem; at least 4 named parts; one "huh" fact.
- Every still and the frame sheet were looked at: no untextured or flat-colour objects on the subject, no water plane poking through the cut face, no pipe ending in mid-soil, no floating parts, frame 1 shows dirt flying.
- Captions are one word at a time, readable, off the key detail, in sync.
- Voice from 0 s to within 3 s of the end, no gap over 0.8 s, about -14 LUFS.
- The rater's table and verdict are reported as they came, with the fixes done or still open. Never claim a check you did not run.

## Reference

- [examples/cistern-reference.mp4](examples/cistern-reference.mp4): our own output of this skill, "How a Hole in Your Yard Becomes a Rainwater Cistern", 18.6 s, a short test with the kit, a 540x960 draft render (8 samples) scaled up in Subclip, local voice `marius`, one-word captions, CC0 effects and a CC BY music bed. No AI model, 0 credits.
- [examples/cistern-reference-sheet.jpg](examples/cistern-reference-sheet.jpg): the same video, one frame per second.
- [preview.mp4](preview.mp4): the silent 16:9 preview, edited in Subclip from that output.
- [examples/creator-example.mp4](examples/creator-example.mp4): the creator's own pond example, made with the original guide.

Music in our reference: "gentleguitarwithpad" by luckylittleraven (Freesound, CC BY 3.0). Effects: "shoveling-dirt" by JeffPearson, "pouring_water_5" by vibe_crc and "Low Thud" by Qvantor (Freesound, CC0).

Adapted for Subclip from https://theoardley.orderly-oak.workers.dev/r/whatif-3d-studio/ by theoardley, MIT
