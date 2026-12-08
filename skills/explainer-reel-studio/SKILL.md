---
name: explainer-reel-studio
description: Make one finished 45 to 60 second vertical lecture-style explainer reel that teaches one usable thing - a lip-synced cartoon teacher bottom right, slide-like titles, cards, a typing terminal, rolling numbers and red stamps landing on the spoken word, captions that build word by word, and a last frame that loops to the first. Facts checked live with sources. Use for "make a reel", tech or AI tool explainers, how-to Shorts, Reels and TikToks, or any one-tip teaching reel built in Subclip.
---

# Explainer reel studio

One topic, one reel, 45 to 60 s at 1080x1920. A short lecture: a cartoon teacher stands bottom right and talks the viewer through one usable thing, while the "slide" acts out each point on the exact word that is said. Subclip makes the voice, times the words, builds the slides as HyperFrames layers, captions, mixes and exports. Every frame is built in code: no AI images, no AI video, no cloned voices.

The format is by Theo (@theoardley), based on @finnardley's public prompt (https://x.com/finnardley/status/2116010421740007894), adjusted and tested.

The creator's prompt, which still works as the trigger:

```text
make a reel
```

Then give it a topic, or say "you pick".

## When to use it

- One usable thing the viewer can do today: a tool feature, a command, a setting, a workflow, explained in 10 to 12 short beats.
- A faceless explainer with a presenter character, for Reels, Shorts, TikTok and X.
- Not for: a talking-head edit of real footage, a long tutorial, or trivia with nothing to do afterwards (the rater scores a "topic, not a lesson" at 4).

Ask once if unknown: the topic (or "you pick"), the length (45 to 60 s), the voice.

## Hard rules

1. One reel.
2. Every number and fact comes from a primary source opened today, listed in `story.json` sources and shown to the creator before anything is built.
3. An original presenter: never draw a real person. Never draw a real app's logo or copy its interface.
4. Never clone or imitate a real voice.
5. A terminal bar only for a real command. Never invent one.
6. Never paint over problems: fix the layer, not the picture.

## Workflow

1. **Read first.** `read_subclip_skill` for `subclip-video-editor`, `subclip-hyperframes-layer`, `subclip-tts`, `subclip-transcription` and `subclip-dynamic-captions`. Read [references/format-and-script.md](references/format-and-script.md) and [references/subclip-build.md](references/subclip-build.md).
2. **Facts and script (checkpoint 1).** Research the topic live. Write `story.json` in the shape of [references/kit/claude_skills_story.json](references/kit/claude_skills_story.json): 10 to 12 beats, 140 to 170 words, a hook with a number in the first second, a loop line at the end. Show the creator a table (beat, what is said, what is on screen) and the sources. Wait for an OK unless they said "you pick" or "go".
3. **Voice.** `create_project` (vertical), `get_project_outline`, then `get_voice_samples` and `set_approved_voice` unless the voice is chosen. `generate_local_speech` per beat, `import_generated_audio_to_timeline` at exact start times with the planned gaps, `set_project_duration` to the last word plus 0.8 s. Aim for 165 to 185 words a minute.
4. **Word times.** `transcribe_project` (local), `get_transcription_status`, `read_project_section` (captions). Fix words with `update_caption_words`. Build the cue table: every cue word's time.
5. **Slides.** One HyperFrames layer per 2 to 4 beats, ported from [references/kit/reel.html](references/kit/reel.html): `validate_runtime_layer_source`, `add_runtime_layer`. Paper, titles with swash, labels and stat, cards, terminal bar, badges, stamps, rings, strikes, halftone wipes, count-ups on the spoken number, and the lip-synced presenter. The last layer snaps back to frame 0 on the loop word.
6. **Stills (checkpoint 2).** `get_timeline_contact_sheet` every 0.5 s and `view_frame` on key moments. Titles fit, no card cut off, nothing over the presenter, numbers on their words. Show the creator the sheet; fix with `edit_layer_source` and look again.
7. **Captions.** `apply_dynamic_caption_preset`, `update_caption_style` (Instrument Sans 58 px, ink, top left under the label), `arrange_dynamic_caption_pages` (one line, 2 to 5 words), `check_text_layout`.
8. **Sound.** One quiet effect per on-screen event (`search_public_audio`, `import_public_asset_to_timeline`, or the creator's own files with `import_external_media`), a quiet music bed about 18 dB under the voice, `duck_audio_under_speech`, `normalize_audio_loudness` to -14.5 LUFS.
9. **Check.** The original's checks, by looking: 30 to 75 s, something new every 1.8 s, numbers within 0.3 s of the word and held 1.2 s, no black frames, a hook on frame 0, last frame equals first, loudness and pace in range. Ask the creator to listen to the first 10 seconds.
10. **Export** when the creator asks: `get_export_configuration`, `list_render_queue`, one `export_video`, `get_export_status`. A 7:8 copy for X and a cover only on request.
11. **Rate.** Give a fresh agent that has not seen the work [the rater prompt](references/rater/RATER_PROMPT.md) with frames you prepared: the first frame and a feed-size thumbnail, the first 3 s, a sheet with a frame every 0.5 s, the last 4 s, the presenter's mouth at 10 frames a second, and a metrics note (length, words a minute, still stretches, loudness from `normalize_audio_loudness`, the timed transcript). `references/rater/rate_prep.py` is the original's optional creator-run helper that makes those files with ffmpeg. GOOD needs every row 7 or more and 60 of 80. If not, do its top fix and rate again, up to 3 rounds.
12. **Record** the topic, sources, voice, fonts used and rater result with `update_project_director_brief` and `write_session_summary`.

## Cost

- Free route (default): local speech, local transcription, HyperFrames layers, licensed or owned sounds. 0 Subclip credits.
- Optional paid steps: a cloud voice (`generate_speech`) or `generate_music`. Quote with `estimate_ai_generation`, say the total, and wait for a yes. Never generate images or video: every frame is drawn in code.
- Time: the original took about 20 to 35 minutes from an empty folder. In Subclip most of the time goes into the layers and the stills loop.

## Verification

- Sources back every number, and the creator saw the script and sources first.
- Every number on screen lands within 0.3 s of its spoken word and stays at least 1.2 s; nothing sits still more than about 2 s.
- Captions are one line of 2 to 5 words, readable, clear of titles, cards and the presenter, in sync.
- The presenter's mouth closes on m, b, p and opens on vowels; the presenter is an original character.
- The last frame matches the first.
- Voice from the start to the tail, no gap over 0.4 s, about -14.5 LUFS.
- The rater's table and verdict are reported as they came. Never claim a check you did not run.

## Reference

- [Keep a Mac awake for one hour](examples/caffeinate-reference.mp4) (21 s, 1080x1920, with sound) and its [one frame per second sheet](examples/caffeinate-reference-sheet.jpg): our own run of this skill in Subclip, on the `caffeinate` command (facts from its macOS manual page). Six beats in three HyperFrames layers ported from `reel.html`, captions drawn in the layers, mouth track built from the local transcript word times, voice by local TTS, CC0 music ("Fuzzy Lofi Synth Song" by Seth_Makes_Sounds on [Freesound](https://freesound.org/people/Seth_Makes_Sounds/sounds/680134/)) and Subclip library effects. No AI model, 0 credits.
- Porting notes from that run: the layer validator refuses `innerHTML` assignments and any `.top` member, so build markup with `DOMParser` and set positions with `style.setProperty('top', ...)`. Register one paused GSAP timeline that calls the engine's `seek(t + offset)`, and reuse the same source in each segment with its own offset.

The example `examples/creator-example.mp4` is the creator's, made with the original guide.

Adapted for Subclip from https://theoardley.orderly-oak.workers.dev/r/explainer-reel-studio/ by theoardley, MIT
