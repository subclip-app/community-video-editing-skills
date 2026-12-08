# Voice, word timing, render, captions, sound and export in Subclip

The original kit made the voice with Kokoro (`narrate.py`), timed the words with faster-whisper, mixed the sound and burned the captions in with ffmpeg (`sound.py`, `encode.py`) and checked the file (`check.py`). This adaptation makes the voice, the word times, the captions, the mix and the export in Subclip, so they stay editable. The creator's canvas renderer still draws the picture, as a creator-run step.

Keep one explicit `projectId` on every project call and make one edit call at a time. Re-read the lane after each coherent edit.

## 0. What the computer needs (creator-run steps only)

- Python 3.10 or newer with numpy, Pillow and websockets (the renderer talks to the browser over its local DevTools port).
- ffmpeg on the PATH (`import_voice.py` reads the voice WAV with it, and it joins the frames).
- Google Chrome, Microsoft Edge or Chromium. `render.py` finds it in the usual places.
- No setup script, no model downloads, no accounts and no API keys. The caption and lettering font (Nunito, SIL OFL) ships in `kit/fonts/`. The kit's `_common.py` was changed so it uses it when there is no `env.json`. Below, `PY` is that Python and `KIT` is the folder you copied [kit/](kit/) to.

## 1. Project

`create_project` with `canvasPreset: "vertical"` (1080x1920) and a name like "science - <slug>". Then `get_project_outline`.

## 2. Voice first (it is the clock)

1. `list_local_voices`. Unless the creator already chose a voice, call `get_voice_samples` and let them pick, then `set_approved_voice`. The format wants a lively, clear narrator at 165 to 180 words a minute over the whole video (style.md section 1).
2. `generate_local_speech` once per `script.json` line, with the `say` text and the `|` marks removed. Numbers are already words in `say`.
3. `import_generated_audio_to_timeline` for each line with `audioType: "voiceover"`. Place the first line (the title, said out loud) at 0.05 s and each next line about 0.36 s after the last spoken word of the line before (the original `gap`), plus that line's `pause` when it has one. If the pace comes out over 180 words a minute, widen the gaps a little; never stretch the audio. Local speech adds silence at the start of some files; measure it (for example `get_audio_timeline_sheet`) and place by the first spoken word, not the file start.
4. `set_project_duration` to the last word plus about 0.8 s (the references end 0.3 to 1.1 s after the last word).

The cloud route (`generate_speech` with a price from `estimate_ai_generation` and a yes) is optional. The creator's own recording also works: import it with `import_external_media` (`audioType: "voiceover"`) and read the lines as written.

## 3. Word times for the renderer

1. `transcribe_project` with `mode: "local"`, `allTimelineClips: true`, `language: "en"` (free). Poll `get_transcription_status` until it is done.
2. Fix misheard caption words with `update_caption_words` (they become the shown captions later).
3. `read_project_section` with the captions lane, and save the result as `build/captions.json` in the Short's folder.
4. `extract_timeline_audio` with `scope: "timeline"`, `include: ["audio"]`, `mode: "mixdown"`, from 0. Copy the WAV it returns to `build/voice_mix.wav`.
5. Run, in the Short's folder:

```text
PY KIT/scripts/captions_to_words.py build/captions.json build/words.json
PY KIT/scripts/import_voice.py --audio build/voice_mix.wav --words build/words.json
```

`captions_to_words.py` was added for this adaptation. `import_voice.py` is the creator's own "use a recorded voice" script: it matches the caption words to the script's own words (a misheard word keeps the script's spelling, a missed word gets a time between its neighbours), keeps your `|` caption chunks and writes `build/timing.json` and `build/vo.wav`, the files `plan.py` and the renderer read. If you change the narration later, repeat sections 3 and 4.

## 4. Plan, stills, frames

```text
PY KIT/scripts/plan.py                                         build/plan.json + build/sound.json, fix every WARN
PY KIT/renderer/render.py stills                               build/stills/sheet.jpg, one frame per scene
PY KIT/renderer/render.py frames --workers 6                   build/frames/f00000.png ...
ffmpeg -framerate 30 -i build/frames/f%05d.png -c:v libx264 -pix_fmt yuv420p -crf 16 build/picture_9x16.mp4
```

- Look at every still sheet (the Read tool on the JPG) and fix `scenes/scenes.js` before the full render. No full render until every label is readable and people's feet, labels and numbers sit above the caption line (78% down). An unwritten scene renders as a purple card with its name.
- Frames are kept while `scenes.js`, the plan and the renderer are unchanged; any change renders again.
- A 6-core CPU renders 56 s in about 5 minutes with 6 workers (the creator's measure). Our check on a busy Apple M2 drew 2 stills in about 40 s, most of it browser start-up. Use fewer workers on a laptop.
- `render.py` never draws captions; Subclip does that.

## 5. The picture into Subclip

`import_external_media` with the absolute path of `build/picture_9x16.mp4`, `startTime: 0` and the `projectId`. It is silent. Check with `view_frame` at 0, on a few scene starts and on the last frame that it fills the 1080x1920 canvas and lines up with the voice (a label must pop on its word).

## 6. Captions: small, white, 2 to 4 words, 78% down

The original burned in Nunito ExtraBold at 50 px on a 1080 px frame, white, a thin dark outline and a soft shadow, centred at 78% down, sentence case with punctuation, no box, no highlight, no animation, one 2 to 4 word chunk at a time.

1. `apply_dynamic_caption_preset` with `minimalist-white`, `regroup: false`.
2. `update_caption_style`: `font: "Nunito"`, `fontWeight: 800`, `fontSize: 50`, `textColor: "#FFFFFF"`, `strokeColor: "#1A1238"`, `strokeWidth: 3`, `shadowColor: "#000000"`, `shadowColorOpacity: 45`, `shadowBlur: 8`, `highlightMode: "none"`, `positionX: 50`, `positionY: 78`, `maxWidthPercent: 84`, `animationTextType: "noAnimation"`, `textTransform: "none"`.
3. Pages: either `arrange_dynamic_caption_pages` with `byPhrase: { maxWords: 4, maxChars: 24, pauseMs: 300 }`, or, to match the script's hand-cut `|` chunks exactly, `pages` built from `build/timing.json` `chunks` (each chunk's words, in order, mapped to the caption word IDs from `read_project_section`).
4. Line 1 (the title, said out loud) is said over the title card, which already letters it: hide those words with `set_caption_segment_visibility` (`visible: false`, the line's `startMs` and `endMs`).
5. `check_text_layout`, then `get_timeline_contact_sheet` with `at: "caption-pages"`: no caption on a face, a number, a label or a person's feet.

## 7. Sound

The format's sound is synthesized: a warm synth bed that stays present (only a few dB under the voice in the pauses), a pop on every label, a whoosh on transitions, a bloop on a drop, rain or wind where the scene needs it. Two routes:

- **Synthesized, as the original (free, default).** `sound.py` mixes the voice in when it finds `vo.wav` next to `sound.json`, so run it from a folder without one and import only the music and effects:

```text
mkdir build/fx
cp build/sound.json build/fx/sound.json
PY KIT/scripts/sound.py build/fx/sound.json build/fx/music_and_fx.wav
```

  Then `import_external_media` with that WAV, `audioType: "music"`, `startTime: 0`.
- **Library or generated.** `search_public_audio` and `import_public_asset_to_timeline` (keep the attribution), or `generate_music` after a quote from `estimate_ai_generation` and a yes. The original's rule is "every sound synthesized", so say when you leave it.

Then `duck_audio_under_speech` (about 5 dB, `duckDb: 5`: the bed stays present in the pauses), `normalize_audio_loudness` with `target: "mix"` and `targetLufs: -12` (the original master; use -14 for an X cut), and listen to the pops: each must land on its label.

## 8. Check and export

- `get_timeline_contact_sheet` from 0 to the end every 0.5 s, and `view_frame` on the title card, every big number and the last line. Look for: a label popping before its word, a caption over a face, a number or a person's feet, a double exposure in a transition, something cut off at the frame edge, a scene where nothing moves, anything that contradicts `sources.md`. Write one line per tile in `qa/tiles.md`. Fix the scene, render again.
- Only when the creator asks for the file: `get_export_configuration`, `list_render_queue`, one `export_video` (MP4, no range fields), `get_export_status` until it gives the path.
- X cut: the original also drew a 1008x1152 (7:8) cut for X. Subclip canvases are vertical, landscape or square (`set_canvas_properties`), so there is no native 7:8 export. Post the 9:16 export on X too, or, if the creator wants the 7:8 file, render `--size 1008x1152 --out frames_x` and join those frames with the exported audio outside Subclip as a creator-run step. Say which you did.
- Record the fact, the sources, what was left out and open checks with `update_project_director_brief` and `write_session_summary`. Tell the creator to listen once with sound on.
