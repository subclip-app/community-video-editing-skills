# Voice, timing, globe, picture, sound and export in Subclip

The original renders everything in headless Chrome: a three.js planet with NASA's Earth maps (downloaded by its setup), the 2D library `guess.js` on top, glossy three.js props, a Kokoro voice timed with faster-whisper, a synthesised band and effects, and ffmpeg for both cuts. This adaptation keeps the format, the writing rules and the 2D library, and splits the picture into Subclip layers:

| Original | In Subclip |
| --- | --- |
| The NASA planet, dives, arcs between cities (`globe.js`) | Subclip's Cesium globe: the `map-explainer` Remotion template, routes from `plan_globe_route` |
| Big misprinted text, year box, held words, colour cards, stick figures, arrows (`guess.js` 2D) | The same `guess.js` in a HyperFrames layer (`kit/build_layer.py`), transparent where a scene paints nothing |
| Glossy 3D props (`G.prop`) | Subclip 3D layers (`list_3d_models`, `add_3d_layer`) when the catalog has a fitting model, or a 2D drawing |
| Kokoro voice, faster-whisper, `timeline.py` | `generate_local_speech`, `transcribe_project`, `kit/timeline_from_captions.py` |
| Synthesised band, jingles, effects (`sound.py`) | Subclip audio: library sounds, or `generate_music` with a quote |

`PROJECT/` is the video's folder on the creator's computer and `kit/` a copy of [kit/](kit/). The kit scripts run only on the creator's computer; Subclip never runs them. Keep one explicit `projectId` on every project call and one edit call at a time.

## 1. Project, facts and script

1. `python kit/new_video.py PROJECT --topic "coffee"` makes `script.json`, `sources.md`, `sounds.json` and a starter `scenes.js`. Its cold open calls the original globe; keep the scene but expect only its 2D parts to draw.
2. Facts and places into `sources.md` (with latitude and longitude), the script into `script.json` by [style.md](style.md) sections 1 and 2. `python kit/check_script.py PROJECT` (needs numpy) and fix every FAIL.
3. `create_project` with `canvasPreset: "vertical"` and a name like "history of coffee, i guess". `get_project_outline`.

## 2. Voice first (it is the clock)

1. `list_local_voices`; unless a voice is chosen, `get_voice_samples` and `set_approved_voice`. The original's narrator is a fast, deadpan young male voice (Kokoro am_liam mixed with am_puck at speed 1.25). Local speech has no speed setting: pick the quickest voice that stays clear, keep the lines short, and keep the gaps tight.
2. `generate_local_speech` once per line with its `say` text (numbers as words). A held word is spelled out in `say` ("suuupersonic"); whether the local voice holds it depends on the voice, so listen and respell if it does not. A jingle line: voice its `sing_say` text (or `sing`) as a short shout; it is spoken, not sung, unless the creator records it.
3. `import_generated_audio_to_timeline` for each line with `audioType: "voiceover"`: the first line at about 0.15 s, then 0.05 to 0.12 s between lines (the original's `gap`). Leave a silent gap of `title_len` (about 0.9 s) after the `title_at` line for the title card.
4. `read_project_section` for the audio lane and write `PROJECT/clips.json`: each line id with its `[startTime, duration]`.
5. `set_project_duration` to the last line's end plus `tail` (1.2 s, or the loop's length).

The creator's own recording works too: import each line with `import_external_media` and continue from step 3. The cloud route (`generate_speech`) is optional, with a quote from `estimate_ai_generation` and a yes.

## 3. Word times

1. `transcribe_project` with `mode: "local"`, `allTimelineClips: true`, `language: "en"`; poll `get_transcription_status`.
2. `read_project_section` with `lane: "captions"`; save the caption words (`id`, `text`, `startMs`, `endMs`) as `PROJECT/captions.json`.
3. `python kit/timeline_from_captions.py PROJECT` writes `build/timeline.json` in the original's format (words as heard, held words, the title card time, the length) and prints the pace: 220 to 260 words a minute while speaking.
4. `python kit/check_cues.py PROJECT`: every word cue in `scenes.js` and `sounds.json` must exist as heard. Years come back as digits ("1971"); copy the words exactly as heard from `build/timeline.json`.
5. This format puts its words in the picture, not in subtitles. Remove the caption track from view after reading it (`set_caption_segment_visibility` or the captions panel), or keep it hidden; do not show both.

## 4. The globe: Subclip's Cesium globe

Read `read_subclip_skill` for `subclip-map-explainer` and `subclip-remotion-layer` first.

1. List the dives and routes from `sources.md`: each place with verified coordinates and the line it belongs to.
2. `list_motion_graphics_templates` with `query: "map"`; the globe is `map-explainer`.
3. For each globe beat (a dive to one place, or a route between two or more): `plan_globe_route` with the verified points (`origin` and `destination` as `{ latitude, longitude, label }`; for stops in between, `routeMode: "custom"` and an ordered `waypoints` list), then `add_runtime_layer` with `kind: "remotion"`, `templateId: "map-explainer"`, the returned props, the beat's start and length on the timeline, and full-frame geometry. Use `showLabels` for place names (lowercase, as the format writes them), a short `startHoldSeconds` and quick zooms: the format never waits.
4. Keep each globe item under the text layer (`set_media_layer_order` or the layer order fields) and inspect it with `view_frame` at the source hold, the route midpoint and the landing.
5. Prove the globe renders before you build on it: one short segment export (`export_video` with `startTime` and `endTime` around a globe beat). In our run on 2026-12-08 the globe did not render at all: `view_frame` and a local export stopped with "Cesium map tiles did not settle within 15 seconds", and the cloud render failed on its first chunk. When that happens, use the flat map below and tell the creator.

### The flat map (when the globe does not render)

`python kit/flat_map.py PROJECT` writes `PROJECT/build/layers/flat-map.html`, one HyperFrames layer for every globe beat: an equirectangular world map (Natural Earth 110m land, loaded from a public CDN), a dive from the whole world to a place, a yellow arc drawn from place to place under a moving camera, white pins and lowercase labels. Write `PROJECT/map.json` first: `places` as `[latitude, longitude]` from `sources.md`, and `beats` as `[start, end, from, to]` with `to` set to `null` for a dive. Pass the file's text as `source` to `add_runtime_layer` (`kind: "hyperframes"`, start 0, the printed duration, full frame) with a `zIndex` below the text layer. It is blank outside the beats, so the colour cards above it are unchanged. Labels sit under the pins in the lower half, so keep gags and stick figures in the upper half during a map beat.

What the original globe did that the Subclip globe and the flat map do not: the bright toon map colours, city lights coming on, sea cables, stick figures and gags standing on the planet, and labels the scenes place by latitude. Put those jokes in the text layer at screen positions instead, or on a colour card. Say so to the creator when a script depends on them.

## 5. The picture: guess.js as HyperFrames layers

1. Read `read_subclip_skill` for `subclip-hyperframes-layer`; its rules win where they differ.
2. Write `scenes.js` with [library.md](library.md): plain lines as big `edges` text one phrase at a time, phrases building word by word (`G.build`), held words spreading their letters (`G.stretch`), the year box (`G.stamp`), a colour card (`G.card`) every time the joke turns, about 25 a minute, the title card, and `G.flash` last. Over a globe beat, draw only the text and gags (no background), so the globe shows through.
3. The style board: write the cold open and two other scenes, `python kit/build_layer.py PROJECT --from <s> --to <s> --name style-board`, pass the file's text to `validate_runtime_layer_source` (`kind: "hyperframes"`), then `add_runtime_layer` full frame above the globe items. `view_current_frame` at each scene. Show the creator; on "go" or "you pick", carry on.
4. The whole video as two or three layers split at scene starts (about 60 KB each), added one at a time; delete the style board layer. `build_layer.py` prints CHECK lines for code Subclip refuses (an `innerHTML` assignment, credential-like names, and the words "process", "require", "electron" or "top." even inside a comment); fix them in `scenes.js` first.
5. Fixes: change `scenes.js`, rebuild that part and replace it with `update_runtime_layer` (same item), or patch small changes with `read_layer_source` and `edit_layer_source`.
6. A 3D object the story needs (a computer, a phone, a bubble): `list_3d_models`; if one fits, `add_3d_layer` for that beat and `verify_3d_layer_setup`. If none fits, draw it in 2D in the scene.

Fonts: the layer asks for Arimo, Comic Neue and VT323 and falls back to Arial, Comic Sans MS and Courier New, which is what it uses unless those fonts are available to the layer. Check the title card and the LED text in a frame.

The original also made a 7:8 cut for X by keeping every scene inside the band y 343 to 1577. Subclip has no 7:8 canvas; the band rule still keeps the picture safe for a square crop. For Shorts, keep text out of the bottom 20%, the top 140 px and the button column on the right (x 930 to 1080, y 880 to 1520).

## 6. Sound

The original synthesises everything: a tiny band under each jingle, effects on cue words (`sounds.json`: sting, blip, crash, thud, pop, swish, modem, ding, tick, ticks, disconnect, boing, shimmer, whoosh, cheer, beep, launch), and an optional ducked music bed. That synthesiser needs the original's voice files, so it is not included.

- Effects: for each cue in `sounds.json`, find the cue's time in `build/timeline.json`, `search_public_audio` for that kind of sound, and place it with `import_public_asset_to_timeline` at that time (keep the attribution). Use a sound only where something happens.
- Jingles: a short band sting under each sung word, from `search_public_audio`, or `generate_music` (2 to 4 s each, instrumental) after a quote with `estimate_ai_generation` and a yes.
- The optional music bed (`"music": "bed"` in the original): a light library track or `generate_music` with a quote, about 10 dB under the voice with `duck_audio_under_speech`, faded under the jingles.
- `normalize_audio_loudness` with `target: "mix"` and `targetLufs: -14`, true peak under -1 dBTP.

## 7. Check, export and record

- `get_timeline_contact_sheet` every 0.5 s, plus the first 6 s frame by frame with `view_current_frame`. Judge every tile, one line each in `PROJECT/qa/tiles.md`. Look for a word on screen before it is said, text cut off or over the year box, a flat stretch with no globe or card, a scene where nothing moves, the same text style twice in a row, and anything against `sources.md`.
- Only when the creator asks for the file: `get_export_configuration`, `list_render_queue`, one `export_video` (MP4, no range fields), `get_export_status`.
- Deliver the video, the fact table with what was left out, `qa/tiles.md`, and how long it took. Tell the creator to listen once.
- `update_project_director_brief` and `write_session_summary` with the topic, the sources, the voice, the globe beats and any open checks.
