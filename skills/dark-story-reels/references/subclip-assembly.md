# Voice, timing, picture, captions, sound and export in Subclip

The original pipeline (`dark_story.py`) made the voice with Kokoro, the word times with faster-whisper, the drawings in a headless browser and the cuts, goo drips, captions and both cuts with Pillow and ffmpeg. This adaptation keeps the story, the drawing kit, the cut plan and the sound design, and does the voice, timing, picture, captions and export in Subclip, so every part stays editable.

`STORY/` is the story folder on the creator's computer (`story.json`, `scenes.js`, `captions.json`, `build/`). `DS` means `python kit/dark_story_subclip.py`, with `kit/` a copy of [kit/](kit/). Its commands run only on the creator's computer; Subclip never runs them. Keep one explicit `projectId` on every project call and one edit call at a time.

## 1. Story, shots and drawings (before any voice)

1. `DS new STORY --title "He ..."`, write the story into `story.json` by the rules in [original-skill.md](original-skill.md), `DS check_script STORY` and fix every FAIL. Show the title, the script, the word count and the length; wait for "go" or notes.
2. Write the character sheet and the shot list: the `|` marks in each line, one shot per part with a `draw` sentence and `focus` points, the accent colour and the shots that get it.
3. Route (a), the default: draw every shot in `STORY/scenes.js` with the kit (`K`).
4. `create_project` with `canvasPreset: "vertical"` and a name like "dark-story - <title>". `DS board STORY` writes `build/layers/drawing-board.html`: every drawing for one second, wide. Pass the file's text to `validate_runtime_layer_source` (`kind: "hyperframes"`), then `add_runtime_layer` at `startTime: 0`, full frame (`x: 0`, `y: 0`, `width: 100`, `height: 100`). `get_timeline_contact_sheet` across it is the original's drawing sheet: check every tile against its `draw` sentence, fix `scenes.js`, and patch the layer (`read_layer_source`, `edit_layer_source`) or rebuild it and `update_runtime_layer`. Three rounds are normal. Delete the board with `delete_runtime_layer` before the real layers go in.

Route (b), the creator's pictures: see section 6.

## 2. Voice first (it is the clock)

1. `list_local_voices`; unless a voice is chosen, `get_voice_samples` and `set_approved_voice`. The original's narrator is a relaxed male storyteller (Kokoro am_liam mixed with am_puck); quoted lines use a second, slightly different voice. Pick two male local voices that sound related.
2. `generate_local_speech` per line with the narrator voice. A line with a quote: generate the narration parts and the quote (with its quote marks removed) as separate clips, the quote in the second voice.
3. `import_generated_audio_to_timeline` with `audioType: "voiceover"`: the first word at 0.05 s, about 0.14 s between lines (the original's `gap`), parts of one line back to back. Local speech can add silence at the start of a file: check with `get_audio_timeline_sheet` and move clips so no pause inside a line is over 0.3 s.
4. Pace: the format runs at about 200 words a minute (190 to 215), 60 to 80 s for 210 to 260 words. Local speech has no speed setting: tighten gaps, or cut or add words to the script.
5. `set_project_duration` to the last word plus 0.5 s (the original's `tail`). No title card, no end card.

The cloud route (`generate_speech`, quoted with `estimate_ai_generation`, after the creator's yes) is optional.

## 3. Word times, cut plan and caption pages

1. `transcribe_project` with `mode: "local"`, `allTimelineClips: true`, `language: "en"`; poll `get_transcription_status`.
2. `read_project_section` with `lane: "captions"`; save the caption words with `id`, `text`, `startMs` and `endMs` as `STORY/captions.json`.
3. `DS timing STORY` matches them to the script's words (each with its shot and line) and writes `build/timing.json`. It prints how many words it matched: if a word is missing, a quote is too short or a spelling is odd; change the wording and voice that line again.
4. `DS plan STORY` writes `build/plan.json` (each drawing becomes 1 to 4 cuts of about 0.75 s with wide, mid and close framings and a slow drift, cut where a caption changes; grey goo drips on about 60% of the cuts) and `build/caption_pages.json` (1 to 3 words a page). It prints the cuts a minute: aim for 63 to 93.
5. Fix misheard caption words with `update_caption_words` (numbers stay as words in the script; the caption shows what is said).

## 4. The picture: HyperFrames layers

1. Read `read_subclip_skill` for `subclip-hyperframes-layer` first; its rules win where they differ.
2. `DS layer STORY --from 0 --to 22 --name part-1`, then `--from 22 --to 44`, then `--from 44` (split at a cut near each third). Each layer is about 50 KB: the kit, `scenes.js`, its part of the cut plan and the drips.
3. For each: `validate_runtime_layer_source` with the file's text, fix every error, then `add_runtime_layer` with `startTime` and duration as printed, full frame. The command prints CHECK lines for code Subclip refuses (an `innerHTML` assignment, credential-like names, and the words "process", "require", "electron", or "top." even in a comment); fix them in `scenes.js` first.
4. Look: `get_timeline_contact_sheet` every 0.5 s, and `view_current_frame` at a few cuts. Faces stay in frame on every cut; nothing important hides under the caption band at 58%.
5. A fix in `scenes.js` or `story.json`: run `DS plan STORY` again if the shots changed, rebuild the affected part and replace it with `update_runtime_layer` (same item), or patch small changes with `edit_layer_source`.

The original also made a 7:8 cut for X (1008x1152). Subclip projects are 16:9, 9:16 or 1:1, so there is no 7:8 canvas. For a square cut: `clone_project`, `set_canvas_properties` with `preset: "square"`, and rebuild the layers with `--size 1080x1080` (the framing logic keeps the main face in a shorter frame). Untested.

## 5. Captions: 1 to 3 words, white, soft shadow, 58% down

The original style: white, a soft black drop shadow, no outline, no box, centred at 58% of the height, about 92 px on a 1080 wide frame; Open Sans Bold, or EB Garamond SemiBold for a serif look (one per video). Quoted lines keep their quote marks.

1. `apply_dynamic_caption_preset` with `minimalist-white`, `regroup: false`.
2. `update_caption_style`: `font` "Open Sans" (or "EB Garamond"; check both in `list_fonts`, and use the closest heavy sans or serif if missing), `fontWeight: 700` (600 for the serif), `fontSize: 92`, `textColor: "#FFFFFF"`, `strokeWidth: 0`, `shadowColor: "#000000"`, `shadowColorOpacity: 0.8`, `shadowOffsetY: 5`, `shadowBlur: 10`, no background, no highlight, `positionX: 50`, `positionY: 58`, `maxWidthPercent: 86`, `animationTextType: "noAnimation"`.
3. `arrange_dynamic_caption_pages` with the `pages` from `build/caption_pages.json`. Fallback: `byPhrase: { maxWords: 3, maxChars: 15, pauseMs: 200 }`.
4. `check_text_layout`, then a contact sheet with `at: "caption-pages"`: the caption must not cover the key detail of the final shot.

## 6. Route (b): the creator's own pictures

1. `DS prompts STORY` writes `out/prompts.md`: the style block, the character sheet and one full prompt per drawing.
2. Make the pictures. Ask once which generator: the creator's own signed-in Codex CLI is the first choice for images; otherwise Subclip's `generate_ai_media` with an image model from `list_ai_models` (the original names no model, so pick the best match for greyscale ink sketches and say which and why), quoted with `estimate_ai_generation` for the whole set and the retries, and only after a yes. Give the model the first good picture of each character as a reference. Or the creator's own image tool. Save them as `STORY/drawings/d01.png` and so on.
3. Check every picture for garbled text, broken hands, colour where there should be none and a face that changed; redo those.
4. `DS prep STORY` (needs numpy and Pillow) makes greyscale copies in `build/img/` with only the accent colour kept, guesses focus points and writes each picture's size. Set `focus` in `story.json` by eye where the guess lands on hair or hands.
5. `import_external_media` for each `build/img/<id>.png` with `addToTimeline: false`, then `list_editor_assets`, and write `STORY/images.json`: `{"d01": "subclip-media://asset/<id>", ...}` with the exact URLs it returns.
6. Build the layers with `--images STORY/images.json` (and the board the same way). The URLs change when the app restarts: if a picture fails to load, read `list_editor_assets` again, update `images.json` and rebuild.

## 7. Music and sound

The original makes every sound in code: a drone, a slow minor pad, a heartbeat that starts at the middle line and speeds up, low hits on 3 or 4 turning lines (`music.hits`), and effects on words (`music.sfx`: taps on glass, a scrape, a whoosh, a thud).

- Free and as the original (creator-run, needs numpy): `DS music STORY` writes `build/music.wav` (the bed and heartbeat), `build/hits.wav` and `build/sfx.wav`. `import_external_media` each at `startTime: 0` with `audioType: "music"` (bed) or `"sfx"` (hits, effects).
- Levels: the bed about 19 dB under the voice, the hits about 8 dB and the effects about 9 dB under the voice's peaks. Use `update_audio_item` volume, or `duck_audio_under_speech` for the bed. Listen where possible.
- Or Subclip's library: `search_public_audio` for a dark drone and the effects, placed with `import_public_asset_to_timeline` (keep the attribution). `generate_music` costs credits: quote it with `estimate_ai_generation` and wait for a yes.
- `normalize_audio_loudness` with `target: "mix"` and `targetLufs: -14`, true peak under -1 dBTP.

## 8. Check, export and record

- The original's QA list in [original-skill.md](original-skill.md): 60 to 80 s, 190 to 215 words a minute, 63 to 93 cuts a minute with no cut under 0.4 s, -14 LUFS, every tile shows what its caption says, faces in frame, the accent only in the planned shots, no text inside the drawings, the first sentence is the act and the last the twist, characters the same in every shot.
- Only when the creator asks for the file: `get_export_configuration`, `list_render_queue`, one `export_video` (MP4, no range fields), `get_export_status`.
- Deliver the video, the contact sheet and the title to post with (the title is the whole post caption). Tell the creator to listen once: the quotes must be clear, the effects on their words, the music never over the voice.
- `update_project_director_brief` and `write_session_summary` with the story, the voices, the route and any open checks.
