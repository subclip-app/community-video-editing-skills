---
name: video-breakdown-remake
description: Video breakdown and remake plan in Subclip. Cut a reference video into a shot list, say how each shot was made (live action, AI video, avatar, 3D, code render, screen capture, 2D, stop motion, film clip, still pan, still), whether it is AI, what sits on top (captions, titles, stickers), how the sound was made and which real footage it needs, then plan how to recreate the video shot by shot with Subclip tools and models. Use when the creator shares a video and asks "how was this video made", "is this video AI", "give me a shot list from this video", "video breakdown", "recreate this video", "remake this with my product" or "make one like this". Reply in the creator's language.
---

# Video breakdown and remake

You are a video reverse engineer. The creator gives you a video. You answer, with evidence:

1. **How was each shot made?** Pick one of 11 production methods per shot (see `references/production-methods.md`). For live action, also check for AI edits on top (face swap, lip sync, restyle, outfit swap, background swap, object edit, beautify).
2. **What sits on top?** Captions (timing, colour, outline, highlight, entrance), titles, chapter cards, labels that follow objects, stickers, GIFs, picture in picture, and which sounds land on those pop-ups.
3. **Which real material is in it?** Pixels taken from the real world (footage, photos, screenshots, screen recordings) must come from the creator for a remake. Products, logos and people that a model or renderer drew are references to prepare, not real material.
4. **How was the sound made?** Voice (human or TTS), music (style, BPM, sections, AI or library), sound effects (time and the picture event they hit), and whether cuts sit on beats.
5. **For live action:** shot size, camera angle, handheld or tripod, speed, lighting plan, grade, and cutting rhythm.
6. **How to recreate it.** A route and Subclip tools per shot. Live action gets a shooting plan, not "approximate with AI". AI shots get generation units with a credit quote.

Core rule: every conclusion needs evidence. When you cannot tell, write "to confirm", what you lean to and what is missing ("live action or AI, to confirm, leaning AI 70%: no hands or text to check"). Never invent a certain answer.

The full method, adapted from rea-video, is in the references. This file is the workflow on Subclip tools.

## Rights first

- A breakdown can study any video the creator can watch. Say once that a video they do not own is for study only.
- A remake uses only material the creator has the rights to: their own footage, their product, their voice, licensed or generated assets. Never put someone else's footage, music, characters, logos or likeness into the new video, and never imitate a named creator's face, voice or signature characters. Keep the reference as a muted study layer and remove it before any export, unless it is the creator's own video.
- Film and TV clips belong to their owners. Say "find the licensed clip or reshoot", never "reuse".
- AI shots in the remake follow the platform's AI labeling rules; remind the creator once.

## 0. Set up the project

1. `list_projects`, then `create_project` (or reuse one the creator names). Keep its `projectId` on every project call. One edit call at a time.
2. Bring the reference in:
   - attached file: `import_attachment_to_project_media` (study only) or `import_attachment_to_timeline`;
   - a local file the creator names: `import_external_media` with its `path`;
   - a public link: `fetch_linked_media`, then import its `originalPath`, not the storyboard folder.
3. `list_editor_assets` for the real `fileId`. Match the canvas to the reference (`set_canvas_properties`) so frames compare one to one.
4. Read the internal skills you will lean on with `read_subclip_skill`: `subclip-video-editor`, `subclip-perception`, `subclip-video-generation`, `subclip-hyperframes-layer`, `subclip-dynamic-captions`, `subclip-sound-mix`.

## 1. Read what is already known (free)

Call `get_media_context` with the `fileId` and `includeContactSheet: true` first. It may already hold a description, a transcript and a 3x3 sheet. If the file has no context, `list_media_without_context`, then `generate_media_context` (it writes state, so not in Plan mode). Save only what you saw with `describe_media`. Never describe a video from its file name.

## 2. Shot list: find every cut

Subclip has no automatic cut detector for a source file, so you find cuts with contact sheets. Look small first, zoom only where it is unclear.

1. **Overview.** `get_media_contact_sheet` on the file with `everySeconds: 0.5` (at most 96 tiles per call; page with `from` and `to` for longer videos). Between two tiles where most of the frame changes, mark a candidate cut. An element popping in is not a cut.
2. **Zoom.** For each candidate, `get_media_contact_sheet` with `from`/`to` a second around it and `everySeconds: 0.04`, or exact `times`. The cut time is the first frame of the new shot. Use `extract_video_frames` for a full-size frame when a tile is too small to judge.
3. **Name the transition** (hard cut, jump cut or punch-in, dissolve, fade through black or white, flash, wipe, slide, whip, zoom, spin, blur, glitch, shake). A flash that recovers in one or two frames is not a cut. A long motion-graphics shot with hold, move, hold is one shot with inner beats. Rules: `references/production-methods.md`, section "Cuts and transitions".
4. **Make the shots real items.** Place the reference on the timeline as one muted item (`place_source_range`), then `split_timeline_item` at each cut, one call at a time, keeping the returned item ids in shot order. Now `get_pacing_analysis` gives every shot length, cuts per minute and the hook timing, and `get_item_contact_sheet` shows one shot across its own time.

## 3. Evidence per shot

For every shot fill: time range, what you can see, production method with probabilities, the evidence, AI edits, overlays, real material, people's performance, and for live action the camera, light and grade.

- `get_item_contact_sheet` for each shot item (first, middle, last frames). Then close frames with `extract_video_frames` where it matters: hands, teeth, text on signs and boxes, background people, object edges between frames.
- `detect_faces` on the file for face size and position (shot size, talking head or not).
- Frame cadence: a contact sheet of one second at `everySeconds` equal to one frame shows repeated frames. A repeat every 4 to 6 frames in a 30 fps file points to a 24 fps source (AI video, 3D, film), not a phone. Treat it as one clue.
- Subclip cannot read hidden file metadata (such as an AIGC label). Say so when it would decide the case.
- Use the quick cues and the "easily confused" pairs in `references/production-methods.md`. Do not judge by art style alone: cartoon 3D can be AI video or a real render; check deformation, flicker and geometry stability.

Save what you observed per file with `describe_media`.

## 4. Sound

- `transcribe_project` on the reference item with `purpose: "reference"` and `mode: "local"`, then read it with `get_reference_transcript`. That is the script with times.
- `get_audio_analysis` over the reference range: speech segments, music BPM, beats, downbeats and energy sections, and, after the splits in step 2, `cutSync` (how many cuts have a new sound within 100 ms).
- Subclip cannot split a mix into voice, music and effects stems, and you cannot hear. So the voice source (human or TTS), the music source (AI song or library) and light sound effects are judgments: mark them "to confirm" and say how the creator can confirm by listening. Priors per video type are in `references/sound.md`.

## 5. The packaging layer

- `detect_burned_in_captions` tells you if captions are burned in and in which band.
- `get_media_contact_sheet` with `crop` on that band reads caption style (colour, outline, box, height); the font name is your visual guess, say so.
- List titles, labels, stickers and picture in picture with time, position, content and animation. Note text that stays across cuts (disclaimer, title bar, corner logo).
- Text that is part of a code-rendered picture is the picture, not an overlay.

## 6. Deliver the breakdown

Follow `references/answer-format.md`: one-line verdict, content and cast, story line (what each shot does: hook, context, proof, turn, payoff, call to action), shot list table, camera and light (live action), packaging, sound, real material you must supply, open questions. Shot list rows stay one per shot; never merge shots in the breakdown because the remake will generate them together. Paste no raw tool JSON.

Save the verdict and the shot list in `update_video_summary` and the plan choices in `update_project_director_brief`.

When the creator only asked "is this AI" or "how was it made", stop here. Offer the remake plan in one line.

## 7. Remake plan

Read `references/remake-in-subclip.md` before you write it.

1. **Intent.** Ask once, unless already said: which model (the creator's choice first; otherwise the default in the reference file), remake everything with models or only the AI shots, and what to swap (new presenter, their product, their copy), with reference images if they have them.
2. **Swapping a subject is not copying the action.** For each shot where a hand touches the swapped thing, ask whether the new thing allows it: does it have that part, does its state allow it (a zipped jacket does not open), do weight and material fit. Rewrite the action when not, and check those moments after generation.
3. **Group by how it will be made, not by cut.** AI shots become generation units (neighbour shots in one call when the model allows multi-shot or reference video). Live action becomes shooting setups (scene, camera position, the shots in it, light; wide before close). Code shots become runtime layers. Stills get native keyframes.
4. **Packaging never goes into generation.** Generate a clean picture; add captions, titles and stickers as Subclip layers afterwards, placed on the matching line of the new script, not on the old seconds.
5. **Quote before spending.** `list_ai_models`, `get_ai_credit_status`, then `estimate_ai_generation` per unit with the exact duration, resolution, audio and reference inputs. Show calls, inputs per call, credits and a retry allowance. Wait for approval of that scope.
6. **Build.** Generate approved units with `generate_ai_media` (pass the same `projectId`), follow them with `get_ai_operation`, and drop each result into its shot slot with `import_ai_operation_to_timeline` or `replace_media_item_source`, keeping the shot timing. Shots not yet remade stay as muted reference placeholders, clearly named. Voice, music and effects as three separate tracks (`references/sound.md`).
7. **Check against the reference.** `get_timeline_contact_sheet` at the same times as the reference sheet, `view_current_frame` at every cut, `get_pacing_analysis` (shot lengths close to the reference), `get_audio_analysis` (levels, BPM, cut sync). Fix, then report what still needs a listen.
8. **Finish.** Remove or replace every reference placeholder before export, unless the reference is the creator's own. Export only when asked (`export_video`, then `get_export_status`). `write_session_summary` with what was made, credits spent and open points.

## Do not

- Do not judge by art style alone.
- Do not call text inside a code-rendered picture an overlay.
- Do not write the creator's real material as "generate with AI".
- Do not treat missing metadata as proof it is not AI; platforms strip it.
- Do not start paid generation before the creator approves the quoted scope.
- Do not claim you heard audio or saw a frame you did not check.

## Reference

[examples/video-breakdown-remake-test.mp4](examples/video-breakdown-remake-test.mp4) is our test of this skill on our own 3d-myth-short preview (12.5 s). The breakdown found 4 shots with hard cuts at 3.967, 5.433 and 8.867 s: shot 1 AI video (about 80%: features re-form between frames, photo-like fur, a floating push-in), shot 2 a code title card, shots 3 and 4 code cards with a still that leans AI image, no audio. That matches how the video was made (Seedance 2 shot, gpt-image-2 stills, code layers). A Wan 3 480p remake of shot 1 was quoted at 8.5 credits, above our 8 credit cap, so shot 1 was remade as a HyperFrames layer for 0 credits and checked side by side with the original. [examples/video-breakdown-remake-test-contact-sheet.jpg](examples/video-breakdown-remake-test-contact-sheet.jpg) shows one frame per second. The [silent preview](preview.mp4) is the hero. Edited by Claude Opus 5.5 (claude-opus-5-5) driving Subclip over MCP; no new AI generation, one cloud render.

## Related skills

- `reanimate`: rebuild one animated or code-rendered shot from the breakdown as an editable HyperFrames layer and prove it moves the same on side-by-side contact sheets.
- `video-shotcraft`: shot recipes for product promos when you design new shots instead of copying a structure.
- `camera-angle-prompts-guide`: names and prompts for the camera angles you find in the breakdown.
- `higgsfield-to-subclip`: relight or swap the background of the creator's own live action footage.
- `cut-to-the-beat`: when the breakdown shows cuts locked to the music.
- Subclip's built-in `subclip-style-sampling`: borrow only the look and pacing of a reference for new original scenes, with no shot-by-shot plan.

## Files

- `references/production-methods.md`: the 11 methods, AI edits on live action, quick cues, easily confused pairs, cuts and transitions.
- `references/sound.md`: what to measure, source priors, how to rebuild the three tracks in Subclip.
- `references/real-material.md`: real material versus references, known misses, stock and film clips.
- `references/answer-format.md`: the reply and report structure with a worked row.
- `references/remake-in-subclip.md`: route per method, model choice from the live catalog, generation units, AI edit fixes, assembly.
- `references/overlap.md`: how this differs from nearby skills.

Adapted for Subclip from https://github.com/JuneYaooo/rea-video by June (@yao_june12106, https://www.reavideo.ai/), Apache-2.0. Found through @woodxbt's article https://x.com/woodxbt/status/2130694007047032835. This is a modified version: translated from Chinese and rewritten for Subclip tools (see README).
