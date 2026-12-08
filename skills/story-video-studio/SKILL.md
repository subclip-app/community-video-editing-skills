---
name: story-video-studio
description: Make one finished 60 to 90 second vertical second-person survival thriller ("Imagine you...") with flat 2D stickmen acting in real 3D low-poly sets with light and shadow, a DAY and clock HUD, 3 to 4 rule stickers that pay off, a twist that breaks one rule, and a two-choice ending people argue about. Use for stickman survival stories, "rules" horror Shorts, POV thriller episodes, animated story series for Reels, Shorts and TikTok, or a Part 2 that answers the vote, built in Subclip.
---

# Story video studio

One episode, 60 to 90 s at 1080x1920 (60 to 75 s works best), a new shot every 1.5 to 3 s. The scenes are three.js HyperFrames layers ported from the creator's scene library: real low-poly sets with real lights and shadows, and flat stickmen on camera-facing planes. Subclip makes the narrator and character voices, times the words, captions, mixes and exports. Every frame is built in code: no AI images, no AI video.

The creator's prompt: answer the start gate (your idea, the setting, the length, the voice), or just say:

```text
you pick
```

## When to use it

- A second-person survival story in an everyday place made deadly (apartment, subway, school at night, hospital, cabin, plane, office, motel), with rules, a twist and a vote.
- A Part 2 that answers how the vote went.
- Not for: a true story or a documentary, real footage, or a single explainer (see `explainer-reel-studio`).

## The start gate (ask once, in one message, defaults filled in)

- **The idea:** one line, or pitch 10 premises and recommend the best.
- **The setting.** Rotate between episodes; fit the threat to the setting.
- **The length:** 60 to 90 s, default 70.
- **The narrator:** a free Subclip local voice by default; a cloud voice only after a price and a yes.

Then show the beat sheet and the full script, and later 6 stills of the key shots, before the full build. "You pick" at a gate means choose and keep going.

## Hard rules

1. Make it the creator's story: never copy the guide's examples (a tower block, water, a cat) or the reference series' setting, names or lines.
2. Use only facts you are sure of; the one fact with a number pays off on screen.
3. Banned: AI frames, glossy 3D characters, emojis, music with vocals, captions longer than 3 words.
4. Every frame is a pure function of time.
5. Ask before anything paid.

## Workflow

1. **Read first.** `read_subclip_skill` for `subclip-video-editor`, `subclip-hyperframes-layer`, `subclip-tts`, `subclip-transcription` and `subclip-dynamic-captions`. Read [references/story-and-look.md](references/story-and-look.md) and [references/subclip-build.md](references/subclip-build.md).
2. **Story (checkpoint 1).** Pitch 10 premises, score them, keep one (table in `story.md`). Write the beat sheet and `lines.json` (20 to 30 lines, `text` and spoken `say`, `pause`, `key`, `voice`), print the 10-row story checklist, rewrite until every row is filled. Show the creator.
3. **Voices.** `create_project` (vertical), `get_project_outline`, `get_voice_samples` and `set_approved_voice` for the narrator, a different voice per character. `generate_local_speech` per line, `import_generated_audio_to_timeline` at exact start times with each line's pause, `set_project_duration` to the last word plus 3.5 s for the end card.
4. **Word times.** `transcribe_project` (local), `get_transcription_status`, `read_project_section` (captions), `update_caption_words` to the `text` forms. Build the shot table on the words.
5. **Scenes.** One HyperFrames layer per 2 to 4 shots or per set, ported from [references/engine/stage.js](references/engine/stage.js) with Subclip's pinned three.js: sets with a warm practical, a cold fill and an accent light; the hero's mark; walks with planted feet; the HUD, rule stickers, phone screens; the end card as the last layer. `validate_runtime_layer_source`, `add_runtime_layer`.
6. **Stills (checkpoint 2).** `view_frame` on the 6 key shots; check them and show the creator. Then the motion check: frames 0.1 s apart over 2 s around every cut. Fix with `edit_layer_source` and look again.
7. **Captions.** `apply_dynamic_caption_preset`, `update_caption_style` (Oswald 700, upper case, white, dark outline, lower third), `arrange_dynamic_caption_pages` (1 to 3 words by meaning, never ending on a function word), key words in their accent colour, `check_text_layout`.
8. **Sound.** One effect per event keyed to words (`search_public_audio`, `import_public_asset_to_timeline`, or the creator's own files with `import_external_media`), a dark bed and room tone about 13 dB under the voice, a dip before the big moment, `duck_audio_under_speech`, `normalize_audio_loudness` to -14 LUFS.
9. **Check.** `get_pacing_analysis` and a frame sheet: 3.3+ cuts per 10 s, nothing frozen over 2.5 s; counters land on their words; frame 0 shows you and the threat with a caption. Ask the creator to listen once.
10. **Export** when the creator asks: `get_export_configuration`, `list_render_queue`, one `export_video`, `get_export_status`. Then the cover (`export_current_frame`) and `post.md`.
11. **Rate.** Give a fresh agent that has not seen the work [the rater prompt](references/rater/RATER_PROMPT.md) with frames you prepared: the first frame and a feed-size thumbnail, the first 3 s, a sheet with one frame every 2 s, the last 6 s, the previous part's sheet for a Part 2, and a metrics note (length, cuts per 10 s, still stretches, loudness from `normalize_audio_loudness`, the timed transcript). `references/rater/rate_prep.py` is the original's optional creator-run helper that makes those files with ffmpeg. GOOD needs 84 of 120, STORY and CRAFT at 40 or more each, and no point under 4; the original aims for no point under 7. If not, do its top 3 fixes and rate again, up to 3 rounds.
12. **Record** the premise, rules, voices, fonts and rater result with `update_project_director_brief` and `write_session_summary`.

## Cost

- Free route (default): local voices, local transcription, HyperFrames layers, licensed or owned sounds. 0 Subclip credits.
- Optional paid steps: cloud voices (`generate_speech`) or `generate_music`. Quote with `estimate_ai_generation`, say the total, and wait for a yes. Never generate images or video: every frame is drawn in code.
- Time: the original took about 1 to 2 hours of agent work, mostly the CPU frame render. In Subclip the layers preview live; export time depends on the 3D layers (heavy on a computer without a GPU).

## Verification

- The story checklist has all 10 rows filled; the choice splits about 50/50 and both options cost something.
- Frame 0 shows you and the threat, with the first caption on screen.
- Every caption page is 1 to 3 words, reads as a phrase, sits within 120 ms of its voice and never ends on a function word.
- 3.3 or more cuts per 10 s, no frozen stretch over 2.5 s; counters reach their value by the spoken word.
- Voice from the first second, no hole inside a line, about -14 LUFS; the creator listened once.
- The rater's table and verdict are reported as they came. Never claim a check you did not run.

## Reference

Our example, made by following this skill in Subclip on 2026-12-08: [our-room-9-reference.mp4](examples/our-room-9-reference.mp4), "Room 9, Day 1", a short 27 s cut of the 60 to 90 s format (1080x1920). You wake in room 9 of a roadside motel, a card with three rules slides under the door at 2:14 AM, the lamp dies at 2:40 AM, three knocks, and through the peephole the faceless night manager offers to fix the lamp. Keeping rule 2 (lamp on) means breaking rule 1 (never open the door), and the end card asks OPEN IT or STAY IN THE DARK. The [contact sheet](examples/our-room-9-contact-sheet.jpg) shows one frame per second.

- Picture: five three.js HyperFrames layers sharing one shot table (motel room, the door and the card, the lamp, the walkway seen through a fisheye peephole, the end card), flat stickmen on camera-facing planes, a DAY and clock HUD and three rule stickers.
- Voices: 10 lines in Subclip local speech, the narrator in one voice and the night manager in another; word times from local transcription, captions from the default preset with key words in red.
- Sound: a CC0 dark drone bed ducked under the voice, a card slide, a lamp click and three door knocks from Freesound (CC0).
- 0 credits, no AI model.

The creator's example in `examples/` was made with the original prompt.

Adapted for Subclip from https://theoardley.orderly-oak.workers.dev/r/story-video-studio/ by theoardley, MIT
