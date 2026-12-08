# Voice, timing, picture, captions, sound and export in Subclip

The original kit made the voice with Kokoro, the word times with faster-whisper, the frames in headless Chrome, the sound with numpy and the captions and both cuts with ffmpeg (`narrate.py`, `render.py`, `sound.py`, `encode.py`, `check.py`). This adaptation does those steps in Subclip, so the narration, picture, captions and mix stay editable. The story, shot and drawing rules do not change.

Keep one explicit `projectId` on every project call and make one edit call at a time. Re-read the lane after each coherent edit (`get_project_outline`, then `read_project_section`).

The reel folder (`REEL/`) is a normal folder on the creator's computer: `sources.md`, `beats.md`, `script.json`, `shots.json`, `cartoon/moment.js`, `captions.json` and `build/`. `kit/` is a copy of [kit/](kit/). The kit scripts are plain Python 3 (`sound.py` also needs numpy) and run only on the creator's computer; Subclip never runs them.

## 1. Project

`create_project` with `canvasPreset: "vertical"` (1080x1920) and a name like "moment-reel - <moment>". Then `get_project_outline`.

## 2. Voice first (it is the clock)

1. `list_local_voices`. Unless the creator already chose a voice, call `get_voice_samples` and let them pick, then `set_approved_voice`. The original's narrator is a calm young American male (Kokoro am_liam mixed with am_puck); pick the closest male local voice. It reports, it never acts or imitates anyone.
2. `generate_local_speech` once per line of `script.json`, with the `say` text and the `|` marks removed. Numbers stay as hyphenated words ("nineteen-eighty-six"); the captions get digits later from `show`.
3. `import_generated_audio_to_timeline` for each line with `audioType: "voiceover"`. The first line starts at 0.05 s. Each next line starts about 0.05 to 0.3 s after the last one ends (the original's `gap`), plus any `pause` the line asks for. Local speech can add silence at the start of a file: check it with `get_audio_timeline_sheet` and move the line so the gap is right. No silent gap over 0.6 s.
4. `set_project_duration` to the last spoken word plus about 0.9 s (the original's `tail`).
5. Pace: 30 to 50 s and 150 to 180 words a minute. Too fast: add a little gap. Too long: cut words from the script, never stretch the audio.

The cloud route (`generate_speech` with a price from `estimate_ai_generation` and the creator's yes) is optional.

## 3. Word times and the shot plan

1. `transcribe_project` with `mode: "local"`, `allTimelineClips: true`, `language: "en"` (free). Poll `get_transcription_status` until it is finished.
2. `read_project_section` with `lane: "captions"`. Save the caption words, with their `id`, `text`, `startMs` and `endMs`, as `REEL/captions.json`.
3. `python kit/timing_from_captions.py REEL <project seconds>` writes `REEL/build/timing.json` (the format the original's `narrate.py` wrote) and `REEL/build/caption_pages.json`. It prints the chunks of every line: a chunk that splits a phrase badly means rephrase the line and voice it again.
4. Fix misheard caption words with `update_caption_words`, using the `show` text (digits for numbers, the right spelling of names).
5. Write `REEL/shots.json` (one shot per chunk, the format is at the top of `kit/plan.py`), then `python kit/plan.py --project REEL`. It writes `build/plan.json` (what the picture draws) and `build/sound.json` (the sound cues). Fix every WARN.

If the narration changes later, repeat steps 1 to 3 and run `plan.py` again.

## 4. The picture: the cartoon as HyperFrames layers

1. Read `read_subclip_skill` for `subclip-hyperframes-layer` first. Its rules win where they differ from this file.
2. Draw the three style board shots in `REEL/cartoon/moment.js` (the freeze, the act and one aftermath shot), then build a short layer around them: `python kit/build_layer.py REEL --from <s> --to <s> --name style-board`.
3. Read the written file and pass its whole text as `source` to `validate_runtime_layer_source` with `kind: "hyperframes"`. Fix every error. `build_layer.py` prints a CHECK line for code that Subclip's validator refuses: an `innerHTML` assignment, credential-like names, `.parent` or `.top`, and the words "process", "require" or "electron" or "top." even inside a comment.
4. `add_runtime_layer` with `kind: "hyperframes"`, that source, the start time and duration `build_layer.py` printed, and full-frame geometry (`x: 0`, `y: 0`, `width: 100`, `height: 100`): this layer is the whole picture, not an overlay.
5. Look: `seek_timeline` to the middle of each shot and `view_current_frame`, or `get_timeline_contact_sheet` across the layer. Show the creator the three style board frames. On "go" or "you pick", carry on.
6. Write the other shots. A shot that is not written yet draws as a grey card with its name.
7. Build the reel as two or three layers split at hard cuts (for a 48 s reel, for example 0 to 16 s, 16 to 32 s and 32 s to the end), each about 110 KB of source because each carries the library. Validate and add them one at a time, then delete the style board layer with `delete_runtime_layer`.
8. To fix a shot later, change `moment.js` and patch the same text in the layer with `read_layer_source` and `edit_layer_source` (use the returned source hash), or rebuild that segment and replace its source with `update_runtime_layer`. Keep `moment.js` and the layers in step.

The original drew a second 7:8 cut for X (1008x1152). Subclip projects are 16:9, 9:16 or 1:1, so there is no 7:8 canvas. For a square cut, `clone_project`, `set_canvas_properties` with `preset: "square"`, and rebuild the layers with `--size 1080x1080`: the library re-frames every shot for a wide frame (zoom 0.8, the picture 110 px up), and `window.FIT78 = { S_name: { zoom, dy, lift } }` in `moment.js` tunes single shots. This square route was not tested.

## 5. Captions: 2 to 4 words, white, heavy, 78% down

The original style: Nunito Black, white, about 64 px on a 1080 wide frame, centred at y 1500 of 1920, a soft dark drop shadow, no box, no highlight, no animation, each chunk replacing the last.

1. `apply_dynamic_caption_preset` with `minimalist-white`, `regroup: false`.
2. `update_caption_style`: `font: "Nunito"` (check it in `list_fonts`; use the heaviest weight it lists), `fontWeight: 900`, `fontSize: 64`, `textColor: "#FFFFFF"`, `shadowColor: "#000000"`, `shadowColorOpacity: 0.6`, `shadowOffsetY: 3`, `shadowBlur: 8`, `strokeWidth: 0`, no background, no highlight, `positionX: 50`, `positionY: 78`, `maxWidthPercent: 89`, `animationTextType: "noAnimation"`.
3. `arrange_dynamic_caption_pages` with the `pages` from `REEL/build/caption_pages.json`, so every caption page is one chunk and changes with the picture. If the word ids changed since the file was written (after `update_caption_words` they usually do not), read the captions lane again and run `timing_from_captions.py` again. Fallback: `byPhrase: { maxWords: 4, maxChars: 24, pauseMs: 220 }`.
4. `check_text_layout`, then look: `get_timeline_contact_sheet` with `at: "caption-pages"`. Cartoon faces may not be detected as faces, so check by eye that no caption sits on a face, a big word, the number on a back or someone's legs. Fix by re-framing that shot in `moment.js` (a `C.cam` with a smaller zoom or a higher look point), not by moving the captions.

## 6. Sound

The original synthesizes every sound: the crowd, kicks, whooshes, impacts and a light music bed, and uses no recordings.

- Synthesized, as in the original (free, creator-run): `python kit/sound.py REEL/build/sound.json REEL/build/sound_bed.wav` (needs numpy). With no `build/vo.wav` it writes only the bed, effects and music. `import_external_media` with that file's absolute path, `audioType: "music"`, `startTime: 0`.
- Or in Subclip: `search_public_audio` for crowd, whoosh, impact or riser sounds, placed at the cue times in `build/sound.json` with `import_public_asset_to_timeline` (keep the attribution). Generic library sounds are fine; never broadcast audio or a recording of the real event. `generate_music` costs credits: quote it with `estimate_ai_generation` first and wait for a yes.
- The bed sits under the voice: `duck_audio_under_speech`, or `update_audio_item` volume, about 9 dB down while the voice speaks.
- `normalize_audio_loudness` with `target: "mix"`. The original's master is about -11 LUFS for Reels, Shorts and TikTok; use -14 LUFS when the creator prefers it or posts to X. True peak at most -1 dBTP. The first sound never starts at 0.00 s (0.04 s or later).

## 7. Check and export

- `get_timeline_contact_sheet` from 0 to the end every 0.5 s, and judge every tile, one line each in `REEL/qa/tiles.md` ("4.5 s: ok, the fist on the ball, caption 'with his hand'"). Look for limbs crossing the body the wrong way, a ball hidden behind scenery, two skies meeting in a seam, the ball where the voice does not say it is, a caption over a face, a logo, anything against `sources.md`, and any stretch over 1 s where nothing moves.
- `view_current_frame` just before and after each whip, smash zoom and flash.
- Only when the creator asks for the file: `get_export_configuration`, `list_render_queue`, then one `export_video` (MP4, no range fields), and `get_export_status` until it gives the path.
- Record the moment, the sources, the voice, the loudness and open checks with `update_project_director_brief` and `write_session_summary`. Tell the creator to listen once with sound on.
