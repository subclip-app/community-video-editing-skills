---
name: moment-reel
description: Make a 30 to 50 second vertical cartoon story reel of one famous sports moment (a goal, a buzzer beater, a knockout) with every fact checked first. Flat 2D cartoon with bold colours, thick outlines and expressive faces, comic freezes on the key instant, a TV replay with an arrow, a local voice-over and 2 to 4 word captions, drawn as HyperFrames layers in Subclip. Use when the creator asks to rebuild, recreate, animate, cartoon or "make a moment reel of" a famous sports moment, goal, play, shot or fight.
---

# Moment Reel

One famous sports moment, told as a story in 30 to 50 s at 1080x1920: the act first, then the chain that led to it, the context, the reveal and the consequence. The picture is the original's flat 2D cartoon library (SVG drawn from the frame number alone), placed in Subclip as HyperFrames layers. Subclip makes the voice, times the words, captions, mixes and exports. A new picture every 2 to 4 spoken words, and every fact from a source read today.

The creator's prompt, which still works as the trigger:

```text
make a moment reel of the Hand of God
```

Or name any famous moment, or say "you pick".

## When to use it

- A famous, well documented sports moment with a story in it (a trick, a mistake, a reveal), told as a cartoon Short.
- The agent has a shell and Python 3 on the creator's computer (Claude Code, Codex, Cursor) to run the small kit scripts beside Subclip.
- Not for: real match footage or highlights, a talking-head edit, or a moment with too few sources to check.

Ask once, in one message, if unknown: which moment and anything they want in it. On "you pick", choose a famous, well documented moment, say which in one line, and do not wait at the checkpoints below.

## Hard rules

1. **Facts first.** Every fact in the voice, the captions or the picture comes from a source opened today, listed in `sources.md` with its read date. Anything not verified, or where sources disagree, stays out and goes under "Left out".
2. **No real media.** No match footage, photos, broadcast commentary, crowd recordings of the event or music downloads. The picture is drawn; the sound is synthesized or a generic licensed effect.
3. **Caricature, never likeness.** The famous player is recognisable by what is public and generic: hair, build, kit colours, shirt number. Never trace or copy a photo, never draw a realistic face. Everyone else gets a generic cartoon face. Never imitate a real person's voice; a quote is the narrator reporting it.
4. **No logos.** No league, tournament, club crest, kit maker, sponsor or broadcaster marks, and no trophy designs. Plain kits in the right colours, plain boards.
5. **No gore.** English only.

## Workflow

`REEL/` is the reel's folder on the creator's computer, `kit/` a copy of [references/kit](references/kit/). Read [references/story_formula.md](references/story_formula.md), [references/shots.md](references/shots.md), [references/cartoon-library.md](references/cartoon-library.md) and [references/subclip-assembly.md](references/subclip-assembly.md) before writing anything. The worked example is `kit/examples/hand_of_god/` (46 shots, a TV replay with an arrow, a press room, freezes and a top-down route).

1. **Read first.** `read_subclip_skill` for `subclip-video-editor`, `subclip-hyperframes-layer`, `subclip-tts`, `subclip-transcription` and `subclip-dynamic-captions`.
2. **Start the folder.** `python kit/new_reel.py REEL --sport football|basketball|tennis|boxing|athletics --slug <name>` makes `sources.md`, `beats.md`, `script.json`, `shots.json` and a starter `cartoon/moment.js` with that sport's set piece, a cast template and three shots to copy. Another sport: start from the closest one and draw its venue from the basic shapes.
3. **Facts to `sources.md`.** Search the web and open the pages. The facts and real sizes to get for each sport are in [references/sports.md](references/sports.md). A table of fact, used where, source with its read date; then the kits; then "Left out".
4. **The story to `beats.md` (checkpoint 1).** 8 to 12 lines, 90 to 140 words, in the story formula: line 1 is the act and opens with "He"; a chain on hinge words; the context after "You see,"; the reveal; the consequence, no call to action. Under each line, the pictures it gets (one per 2 to 4 spoken words) and the sounds. Build the key instant as a freeze and give the aftermath room. Show the creator the lines with the key sources.
5. **Script.** Write `script.json` (numbers in `say` as hyphenated words, digits in `show`, `|` where the picture should change), then `python kit/check_script.py --project REEL` and fix every FAIL.
6. **Voice in Subclip.** `create_project` (vertical), `get_voice_samples` and `set_approved_voice` unless the voice is chosen, `generate_local_speech` per line, `import_generated_audio_to_timeline` with exact start times, `set_project_duration`.
7. **Word times.** `transcribe_project` (local), `get_transcription_status`, `read_project_section` (captions) saved as `REEL/captions.json`, then `python kit/timing_from_captions.py REEL <seconds>`. It writes `build/timing.json` and `build/caption_pages.json` and prints the chunks. Fix misheard words with `update_caption_words`.
8. **Shot plan.** Write `shots.json` (one shot per chunk, each with its `fn`, `type`, `what`, `camera`, `move`, `transition`), then `python kit/plan.py --project REEL`. Fix every WARN.
9. **Style board (checkpoint 2).** Draw the freeze, the act and one aftermath shot in `moment.js`, `python kit/build_layer.py REEL --from <s> --to <s> --name style-board`, `validate_runtime_layer_source` with the file's text, `add_runtime_layer` full frame, then `view_current_frame` on the three shots. Show the creator the look, the caricature and the colours.
10. **Every shot.** Write the other shot functions. Build the reel as 2 or 3 layers split at hard cuts, validate and add them one at a time, and delete the style board layer. Look at the middle of every shot with `get_timeline_contact_sheet` and fix `moment.js` before going on (patch the layers with `edit_layer_source`).
11. **Captions.** `apply_dynamic_caption_preset` (`minimalist-white`), `update_caption_style` (Nunito 900, white, 64 px, soft dark shadow, `positionY: 78`, no animation), `arrange_dynamic_caption_pages` with the pages from `caption_pages.json`, `check_text_layout`.
12. **Sound.** The synthesized bed from `kit/sound.py` imported with `import_external_media`, or generic effects from `search_public_audio` at the cue times; `duck_audio_under_speech`; `normalize_audio_loudness`.
13. **Check.** A contact sheet every 0.5 s, every tile judged in `REEL/qa/tiles.md`; `view_current_frame` around every whip, smash zoom and flash. Fix every bad tile in `moment.js`, never by covering it.
14. **Export** when the creator asks: `get_export_configuration`, `list_render_queue`, one `export_video`, `get_export_status`.
15. **Deliver and record.** The video, the fact table with what was left out, `qa/tiles.md`, and how long the run took. Tell the creator to listen once with sound on. `update_project_director_brief` and `write_session_summary`.

The kit's own messages still name the original's `narrate.py`; in Subclip that step is the voice and `timing_from_captions.py` above.

## Drawing gotchas (from the original)

- Poses are written from the front: the first limb of a pair is his left (screen right when he faces you), positive angles turn it outward. `facing: "back"` mirrors it. Get the sign wrong and the arms cross the body.
- Draw the world as a function (`C.frame(cam, () => [...])`) so lines get this camera's width.
- Order is depth: what is drawn later is in front. A ball in the goal goes between the pitch and the net.
- One sky per scene: `noSky: true` on `C.stadium` when the scene draws its own sky.
- Nothing holds still: every shot drifts, pushes or turns to its last frame. A freeze is a moving camera on a still moment.
- Crowds wave at `bob: t`; faster flickers.
- Subclip only: in `moment.js` avoid `innerHTML`, the names the layer checks refuse (see [references/subclip-assembly.md](references/subclip-assembly.md)), and the words "process", "require", "electron" or "top." even in comments. `build_layer.py` lists any it finds.

## Cost

- Free route (default): kit scripts, local speech, local transcription, the HyperFrames layers and the synthesized or library sound. 0 Subclip credits.
- Optional paid steps: a cloud voice (`generate_speech`) or `generate_music`. Quote with `estimate_ai_generation`, say the total, and wait for a yes. Never generate images or video for the cast or the sets: the library draws them, and generated pictures would break the caricature rule.
- Time: the original measured about 2.5 to 3.5 hours for a new moment, almost all of it the agent drawing and fixing shots; a new sport adds 20 to 30 minutes for its venue.

## Verification

- `sources.md` backs every claim, with read dates and a "Left out" list.
- `beats.md` follows the formula: line 1 opens on "He", context after "You see,", it ends on the consequence.
- 30 to 50 s, 150 to 180 words a minute, the voice from about 0.05 s to the end.
- Every caption page is 2 to 4 words, held at most 2 s, clear of faces, big words and numbers on backs, in sync with the voice.
- Every tile of the 0.5 s contact sheet was looked at and judged in `qa/tiles.md`: no frozen stretch over 1 s, no logo, no realistic face, nothing against the sources.
- Never claim a check that was not run, and say what still needs a listen.

## Reference

A finished example made with this adaptation: [panenka-reference.mp4](examples/panenka-reference.mp4), 33 s. Panenka's chipped penalty that won the Euro 1976 final for Czechoslovakia: facts read first (Wikipedia, UEFA and Panenka's own interviews), a 102-word script in the story formula, Subclip's local voice, the kit's cartoon library and a new `moment.js` of 36 shots drawn in one HyperFrames layer, 2 to 4 word captions in the original style, and a CC0 crowd, kick, whoosh and guitar mix. 0 credits, no AI model. The [contact sheet](examples/panenka-reference-sheet.jpg) shows one frame per second.

## Credits

Moment Reel (`moment-reel`) by Theo, @theoardley: creator page https://theoardley.orderly-oak.workers.dev/r/moment-reel/ and post https://x.com/theoardley/status/2117521287153160216. MIT, see [LICENSE](LICENSE). The cartoon library, the example reel and the kit scripts are the creator's, with the small changes listed in [README.md](README.md). The original credits the flat cartoon look to the history-as-a-cartoon channels (OverSimplified and others) and the story formula and caption style to Zack D. Films, studied frame by frame; nothing of theirs is copied.

Adapted for Subclip from https://theoardley.orderly-oak.workers.dev/r/moment-reel/ by theoardley, MIT
