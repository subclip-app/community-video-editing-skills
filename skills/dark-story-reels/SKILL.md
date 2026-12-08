---
name: dark-story-reels
description: Make a 60 to 80 second vertical "dark story" reel in Subclip. A calm narrator tells a short, strange, made-up story about one man and one obsession that gets worse and worse, over fast-cut greyscale sketch drawings drawn in code (a new picture about every second, one accent colour, grey goo drips), with 1 to 3 word captions in the middle and a quiet dark sound bed. Use for a dark story reel, a creepy story video, a "He did X" story Short or a horror animatic.
---

# Dark Story Reels

One original, fictional story, 60 to 80 s at 1080x1920, no intro and no outro: the first word at 0.05 s, the video ends half a second after the punchline. The agent writes the story, draws every frame as SVG sketches with the creator's kit, and Subclip plays them as HyperFrames layers with the original's cut plan (push-ins, reframes and pans, a cut every 0.7 to 1 s). Subclip makes the voice, the word times, the captions, the mix and the export.

The creator's prompt, which still works as the trigger:

```text
make a dark story reel, you pick the story
```

Or describe your own: "make a dark story reel about a man who ...".

## When to use it

- A creepy "He did X" story Short: one person, one everyday object, an obsession that escalates, a grim twist.
- The agent has a shell and Python 3 on the creator's computer (Claude Code, Codex, Cursor) to run the small kit script beside Subclip.
- Not for: true crime, real people, news, or retelling another creator's story.

Ask once if unknown: the story idea (or "you pick"), and the picture route: (a) the agent draws every frame in code (default, free), or (b) pictures from an image generator.

## Hard rules

1. **Original and fictional.** No real people or names, never presented as news or a true crime case. Take the shape of the format, never another creator's content.
2. **Sentence 1 is the shocking act** ("He practiced smiling in the bathroom mirror every morning to look friendlier at work."). Then 4 to 6 escalation steps, 1 to 3 very short quotes, specific numbers written as words, and a grim or ironic twist in the last sentence. No moral, no question to the viewer, no "follow for part 2".
3. **Platform-safe.** Violence and gore are implied, never described or drawn. No sexual content, no harm to children, no self-harm methods.
4. **The look.** Greyscale ink sketches, 3 to 4 flat greys, exaggerated horror faces, at most one accent colour used sparingly, no text inside the pictures.
5. **Never use** "Little did he know", "But that's not all", "What happened next will shock you", rhetorical questions or long dashes.

## Workflow

`STORY/` is the story folder on the creator's computer, `DS` is `python kit/dark_story_subclip.py` with `kit/` a copy of [references/kit](references/kit/). The full format guide (story, title, look, characters, shot list, kit reference, voice, sound, edit specs, QA list) is the creator's [references/original-skill.md](references/original-skill.md); the Subclip steps are in [references/subclip-assembly.md](references/subclip-assembly.md). The worked example is `kit/examples/smile/` (213 words, 34 drawings, 62.7 s): read its `story.json` and `scenes.js` before writing a new one.

1. **Read first.** `read_subclip_skill` for `subclip-video-editor`, `subclip-hyperframes-layer`, `subclip-tts`, `subclip-transcription` and `subclip-dynamic-captions`.
2. **The story (checkpoint).** `DS new STORY --title "He ..."`, write the lines (one sentence each) into `story.json`, `DS check_script STORY`, fix every FAIL. Show the title, script, word count and length; on "go" or "you pick", carry on.
3. **Characters and shots.** The character sheet (age, face, hair, clothes, one distinctive feature), the `|` marks, one shot per part with a `draw` sentence and `focus` points, about 40% face close-ups, 25% hands and objects, 20% medium, 15% wide. 25 to 45 drawings, one per 3 to 6 spoken words.
4. **The drawings.** Route (a): every shot in `scenes.js` with the kit `K`, then `create_project` (vertical), `DS board STORY`, `validate_runtime_layer_source` and `add_runtime_layer` full frame, and look at it with `get_timeline_contact_sheet`. Fix and look again. Route (b): see [references/subclip-assembly.md](references/subclip-assembly.md), section 6.
5. **Voice.** `get_voice_samples` and `set_approved_voice` unless chosen, `generate_local_speech` per line (quotes in a second voice), `import_generated_audio_to_timeline` from 0.05 s with 0.14 s between lines, `set_project_duration` to the last word plus 0.5 s. About 200 words a minute.
6. **Word times and cuts.** `transcribe_project` (local), `get_transcription_status`, `read_project_section` (captions) saved as `STORY/captions.json`, `DS timing STORY`, `DS plan STORY`. Fix misheard words with `update_caption_words`.
7. **The picture.** Delete the board layer (`delete_runtime_layer`). `DS layer STORY --from <s> --to <s>` for each third, `validate_runtime_layer_source`, then `add_runtime_layer` full frame at the printed start, one at a time.
8. **Captions.** `apply_dynamic_caption_preset` (`minimalist-white`), `update_caption_style` (Open Sans 700 or EB Garamond 600, white, 92 px, soft black shadow, no outline, `positionY: 58`, no animation), `arrange_dynamic_caption_pages` with `build/caption_pages.json`, `check_text_layout`.
9. **Sound.** `DS music STORY` (creator-run, numpy) and `import_external_media` for the bed, hits and effects, or library sounds from `search_public_audio`; levels with `update_audio_item` or `duck_audio_under_speech`; `normalize_audio_loudness` to -14 LUFS.
10. **Check.** `get_timeline_contact_sheet` every 0.5 s and the QA list. Fix the drawing or the plan, never cover a problem.
11. **Export** when the creator asks: `get_export_configuration`, `list_render_queue`, one `export_video`, `get_export_status`.
12. **Deliver and record.** The video, the contact sheet and the title with its one emoji (the title is the whole post caption). Tell the creator to listen once. `update_project_director_brief` and `write_session_summary`.

## Drawing with the kit (from the original)

- Faces first: most shots are a `K.person` or `K.head` close-up with the right `expr`, `look` and sweat. Change the expression every shot.
- Extreme close-ups are a big `s`: one eye fills the frame at `s: 5.4` with the head shifted so the eye sits in the middle.
- Doubles and reflections: the same head with `flip: 1` inside `K.mirror({inner})`, the real person as `K.backHead` in front.
- Keep every shape inside `K.scene(...)`, which adds the ink filters. Keep faces away from the very edges: the cuts crop 9:16 frames out of the 2:3 drawing.
- Subclip only: in `scenes.js` avoid `innerHTML`, credential-like names, and the words "process", "require", "electron" or "top." even in comments. `DS layer` and `DS board` list any they find.

## Cost

- Free route (default): route (a) drawings, local speech, local transcription, the HyperFrames layers and the code-made sound. 0 Subclip credits.
- Optional paid steps: route (b) pictures with `generate_ai_media` (25 to 45 images plus retries), a cloud voice with `generate_speech`, or `generate_music`. Quote each with `estimate_ai_generation` for the exact count and settings, say the total, and wait for a yes. The creator's own Codex CLI uses no Subclip credits.
- Time: the original measured about an hour, mostly writing the story and drawing it.

## Verification

- The script passes `DS check_script` and the story rules; the title is "He ..." in Title Case, 4 to 8 words, one emoji.
- 60 to 80 s, 190 to 215 words a minute, every script word matched or placed (`DS timing` prints it).
- 63 to 93 cuts a minute; no cut under 0.4 s; at most one hold over 1.6 s (the ending).
- Every tile of the contact sheet shows what its caption says, faces stay in frame, the accent appears only in its planned shots, no text inside the drawings, the characters look the same in every shot.
- -14 LUFS and true peak under -1 dBTP after `normalize_audio_loudness`. Never claim a listen or a check that was not done.

## Reference

- [He Counted The Basement Stairs Every Night](examples/basement-stairs-reference.mp4) (21.5 s, 1080x1920, with sound) and its [one frame per second sheet](examples/basement-stairs-reference-sheet.jpg): our own short run of this skill in Subclip, route (a). 67 words in 8 lines, 16 drawings made with the kit, 30 cuts from `DS plan` in one HyperFrames layer, local voices for the narrator and the quote, local transcription for the word times, native captions, a CC0 drone ("Dark Atmospheric Drone" by kkenny101 on [Freesound](https://freesound.org/people/kkenny101/sounds/865550/)) and a CC0 door creak ("door wood creak open slow" by kyles on [Freesound](https://freesound.org/people/kyles/sounds/637484/)). No AI model. It is shorter than the 60 to 80 s format on purpose.
- Notes from that run: the layer validator only loads GSAP, Lottie and HyperFrames from a CDN, so the kit stays inline (minify it if the layer source is too big to send). Local transcription can drop a one-word quote such as "Hello?"; give that word its time in `build/timing.json` before `DS plan`, and fix the caption word with `update_caption_words`. On extreme close-ups a caption at 58% lands on the mouth, so we moved it to 80% for this run. The Subclip cloud render timed out on this ink-filter layer, so this reference was exported on the computer.

## Credits

Dark Story Reels (`dark-story-reels`) by Theo, @theoardley: creator page https://theoardley.orderly-oak.workers.dev/r/dark-story-reels/ and post https://x.com/theoardley/status/2117697667451208143. MIT, see [LICENSE](LICENSE). The drawing kit, the "smile" example and the pipeline code kept in `kit/dark_story_subclip.py` are the creator's, with the changes listed in [README.md](README.md).

Adapted for Subclip from https://theoardley.orderly-oak.workers.dev/r/dark-story-reels/ by theoardley, MIT
