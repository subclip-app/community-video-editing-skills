# Voice, timing, captions, sound and export in Subclip

The original kit made the voice with Kokoro, word times with faster-whisper, and burned captions and loudness in with ffmpeg (`voice.py`, `finish.py`, `check.py`). This adaptation does those steps in Subclip, so the narration, captions and mix stay editable. Blender still renders the picture.

Keep one explicit `projectId` on every project call and make one edit call at a time. Re-read the lane after each coherent edit.

## 1. Project

`create_project` with `canvasPreset: "vertical"` (1080x1920) and a name like "stickman-whatif - <story>". Then `get_project_outline`.

## 2. Voice first (it is the clock)

1. `list_local_voices`. Unless the creator already chose a voice, call `get_voice_samples` and let them pick, then `set_approved_voice`. The source wants a young, lively male narrator; with Subclip's English local model, `marius` and `jean` are male voices, and `javert` works for a quoted line.
2. `generate_local_speech` once per block: the narration before the quote, the quoted line in its own voice, the narration after it. Long blocks keep the narrator's rhythm; one call per line adds pauses.
3. Local speech adds silence at the start of some files and after a question word. Measure where the speech starts in each WAV (for example with an audio sheet from `get_audio_timeline_sheet` after import, or any level meter) and place each block so the next voice starts about 0.1 s after the last one ends. No silent gap over 0.6 s while the picture runs. If a short quoted line comes out with a long pause inside ("Wait, pennies, seriously?" did), rephrase it ("You fix it with pennies?" did not).
4. `import_generated_audio_to_timeline` for each block with `audioType: "voiceover"` and an exact `startTime`. Then `set_project_duration` to the last spoken word plus about 0.35 s.
5. Pace: the format runs at 200 to 225 words a minute. The local voice ran at 244 in our test and the rater marked it down. Generate one block per sentence and leave about 0.15 s between them, or add a word or two; never stretch the audio. Start the first word by 0.3 s.

The cloud route (`generate_speech` with a quoted price from `estimate_ai_generation`) is optional. Kokoro, the original's voice, can still be used as a creator-run step outside Subclip: import its WAV with `import_external_media` and continue from step 3.

## 3. Word times for Blender

1. `transcribe_project` with `mode: "local"`, `allTimelineClips: true`, `language: "en"` (free, no credits). Poll `get_transcription_status` until it is finished.
2. `read_project_section` with `lane: "captions"` and save the caption word list (each `text`, `startMs`, `endMs`) as `story/captions.json`.
3. `python kit/timing_from_captions.py story <project seconds>` writes `story/timing.json`. It lines the transcript up with the script's own words, so a misheard word keeps the script's spelling and a word Whisper missed (our test lost "Yes") gets a time between its neighbours. It prints the words it had to place.
4. Fix the caption words themselves with `update_caption_words` (in our test "four-tenths" came back as "four" and "-tenths", and "of a second" as "of the second").

If you change the narration later, repeat steps 1 to 3 and re-render only the frames that moved.

## 4. Render and import the picture

```text
BLENDER -b --factory-startup --python kit/render.py -- story --stills auto     look at every still first
BLENDER -b --factory-startup --python kit/render.py -- story                  full frames, 1080x1920, 24 samples
BLENDER -b --factory-startup --python kit/frames_to_mp4.py -- story           STORY/render.mp4, silent
```

- `--preview` renders every frame at 540x960, 8 samples, no motion blur: a fast draft. `STUDIO_SCALE=67` (720x1280) and `STUDIO_SAMPLES=12` are in between. On a busy Apple M2 our test took about 7 s a frame with `--preview`; full size took about 40 s a frame. Tell the creator the size you chose.
- The render is resume-safe: delete the JPGs of a range in `story/frames/` before re-rendering it with `--frames a-b`, or nothing changes.
- `frames_to_mp4.py` uses only Blender, no ffmpeg.
- `import_external_media` with the absolute path of `render.mp4`, `startTime: 0` and the `projectId`. A smaller draft is scaled to fill the 1080x1920 canvas; check it with `view_frame`. Keep the video's own audio off (it has none).

## 5. Captions: 1 to 3 words, white, heavy, outlined, about 70% down

1. `apply_dynamic_caption_preset` with `minimalist-white` (Clean, 3 words a page), `regroup: false`.
2. `update_caption_style`: `font: "Nunito"` (the original's caption font, open licence, in `list_fonts`), `fontWeight: 900`, `fontSize: 92`, `textColor: "#FFFFFF"`, `strokeColor: "#000000"`, `strokeWidth: 30` (10 read as a thin outline to the rater in our test, and 16 still looked thin in the export), no shadow, no highlight, `positionX: 50`, `positionY: 70`, `maxWidthPercent: 80`, `animationTextType: "noAnimation"`.
3. `arrange_dynamic_caption_pages` with `byPhrase: { maxWords: 3, maxChars: 14, pauseMs: 250 }` (the rater wants at most 14 letters a page).
4. `arrange_dynamic_caption_pages` `byPhrase` can join the end of one speaker's line and the start of the next when the pause is short (our test got "pendulum You fix"). Check the pages and, if needed, pass explicit `pages` (word ids from `read_project_section`) so no page crosses a line or a speaker.
5. `place_captions_off_faces`, then `check_text_layout` until it reports no error. The face detector found a face in only 1 of 29 sampled frames of our cartoon test, so a clean result proves little here. Always look: `get_timeline_contact_sheet` with `at: "caption-pages"`, and check no page sits on a head or on the hero object. If one does, fix the shot in `scene.py` (aim lower so the head sits higher) and re-render those frames; do not move the captions.

## 6. Sound

- No music is generated by default. If the creator gives a track they may use, import it with `import_external_media` (`audioType: "music"`), or find one with `search_public_audio` and place it with `import_public_asset_to_timeline` (keep its attribution). `generate_music` costs credits: quote it with `estimate_ai_generation` first and wait for a yes.
- Music sits about 18 dB under the voice: `duck_audio_under_speech`, or `update_audio_item` volume, then a fade at the end.
- `normalize_audio_loudness` with `target: "mix"` and `targetLufs: -14` (true peak at most -1 dBTP). Local speech has sharp peaks, so it may stop short (our test: -20.7 LUFS, limited by true peak); `export_video` masters to -14 LUFS with a limiter by default, and our export measured -14.6 LUFS, true peak -1.4 dBFS.

## 7. Check and export

- `get_timeline_contact_sheet` from 0 to the end every 1 s, plus `view_frame` at the first frame, just after every cut and on the last frame. Look for: a frame that is one flat colour (camera in a wall), a person inside a prop, a face too small to read, a caption over a face.
- Only when the creator asks for the file: `get_export_configuration`, `list_render_queue`, then one `export_video` (MP4, no range fields), and `get_export_status` until it gives the path.
- Then rate it with [the rater](rater/RATER_PROMPT.md); see SKILL.md.
- Record decisions and open checks with `update_project_director_brief` and `write_session_summary`.
