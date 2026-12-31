# The film into Subclip: import, sound, review and export

The creator's engine draws and checks the whole film: the table, the book, the page turns, the paper plane, the synthesized sound, the encode and the frame checks. That is the craft, so it stays a creator-run step. Subclip takes the finished picture and its sound as separate, editable items, lets you add what the original has no tool for (an optional narrator, a title or end card), and makes the export.

Keep one explicit `projectId` on every project call and make one edit call at a time.

## 0. What the computer needs (creator-run steps only)

- Python 3.10 or newer with numpy, Pillow, imageio-ffmpeg and Playwright (the Python package; its own browser download is not needed when Chrome or Edge is installed).
- ffmpeg (imageio-ffmpeg brings one, or one on the PATH).
- Google Chrome or Microsoft Edge that draws WebGL2. The engine's `common.py` was changed to find it without the original's `tools.json`; set `POPUP_BROWSER` to its path if it sits somewhere unusual.
- No setup script, no accounts, no API keys. three.js 0.187.0 loads from the jsDelivr CDN (MIT licence in `kit/engine/vendor/`), so the renderer needs a network connection.
- Disk: a render holds every frame as a PNG, about 5 to 7 GB. `make.py clean` deletes them once the creator is happy.

Below, `PY` is that Python and every command runs from the book folder made by `new_book.py`.

## 1. Render the film (after the creator's go)

```text
PY engine/make.py all        render both cuts, sound, encode, check (25 to 60 minutes of CPU)
```

Run it in the background and wait; it prints progress every 15 s and keeps finished frames, so a crash only needs the same command again. One render at a time: it uses most of the CPU. Then read `check/report.md` (every line PASS) and open the sheets it names, as the original asks.

The outputs Subclip uses: `out/<slug>_9x16.mp4` (picture with sound), `out/<slug>_audio.wav` (the music box, swishes and pops, mastered to -14 LUFS) and `out/timeline.json` (`spreads[i].t` is when spread i lands, `open` and `close` are the cover moves). The 7:8 X cut `out/<slug>_x_7x8.mp4` stays the engine's file: Subclip has no 7:8 canvas.

## 2. Import

1. `create_project` with `canvasPreset: "vertical"` and a name like "popup - <slug>". `get_project_outline`.
2. `import_external_media` with the absolute path of `out/<slug>_9x16.mp4`, `startTime: 0`.
3. `set_all_video_audio` with `muted: true`, then `import_external_media` with `out/<slug>_audio.wav`, `audioType: "music"`, `startTime: 0`. Now the sound is its own item and can be mixed.
4. `set_project_duration` to the film's length (0.05 + 4.8 x spreads + 2.35 s).
5. `view_frame` at 0, on one spread with its tag up and on the last frame: the film fills the 1080x1920 canvas.

## 3. Optional: a narrator

The original has no voice; the tag carries the fact. If the creator asks for narration:

1. `get_voice_samples` and `set_approved_voice` unless a voice is chosen.
2. One short line per spread from the tag's own words (the fact exactly as `sources.md` gives it), `generate_local_speech` per line.
3. `import_generated_audio_to_timeline` with `audioType: "voiceover"`, each line starting about 0.4 s after `spreads[i].t` so it lands as the scene locks open and ends before the next page lifts (4.8 s per spread).
4. `transcribe_project` (local) for captions if the creator wants them: small, white, at 70% down so they clear the tag; `check_text_layout`.
5. `duck_audio_under_speech` so the music box drops under the voice.

A cloud voice (`generate_speech`) costs credits: quote it with `estimate_ai_generation` and wait for a yes.

## 4. Optional: a title or end card

`add_text_overlay` for a short follow line or a question on the last 2 s, placed clear of the closing book (`get_timeline_contact_sheet` over that range first). Keep it static unless the creator wants motion.

## 5. Loudness

`normalize_audio_loudness` with `target: "mix"` and `targetLufs: -14` (the engine's master level). Nobody has listened yet: say so.

## 6. Check and export

- `get_timeline_contact_sheet` from 0 to the end every 0.5 s: every landmark reads, every tag is readable, nothing is clipped, the book opens in the first 2 s and closes on the back cover. `view_frame` on each spread with its tag up.
- Only when the creator asks for the file: `get_export_configuration`, `list_render_queue`, one `export_video`, `get_export_status` until it gives the path.
- Record the theme, spreads, facts with their sources, the check verdict and open points with `update_project_director_brief` and `write_session_summary`.
