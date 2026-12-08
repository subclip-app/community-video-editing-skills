# Building an Old Problem Short in Subclip

The creator's prompt ([creator-prompt.md](creator-prompt.md)) has Claude Code install a Python venv, Playwright, Kokoro, faster-whisper, three.js and a font into the folder, then write `voice.py`, a three.js page, `render.py`, `sound.py` and an ffmpeg encode. In Subclip every one of those stages has a native owner, and the 3D object becomes a deterministic three.js HyperFrames layer, so nothing is installed and every part stays editable. The look, the structure and the gotchas of the prompt stay exactly as written.

Keep one explicit `projectId` on every project call and make one edit call at a time. Save `sources.md` and `script.json` in a working folder as the prompt asks, so a crash never costs more than one stage.

## Stage map

| The prompt's stage | In Subclip |
| --- | --- |
| Kokoro, calm male (am_liam + am_puck), speed 1.0 | `generate_local_speech` with an approved local voice (`get_voice_samples`, `set_approved_voice`) |
| Optional cloud voice with the creator's own key | `generate_speech` from Subclip's catalog (`list_ai_voices`), quoted with `estimate_ai_generation`, one take after a yes. No key is asked for. |
| faster-whisper word times, script words with whisper's times | `transcribe_project` (local), then `update_caption_words` so the captions use the script's words (digits for years) |
| `words.json`, `chunks.json` | `read_project_section` with the captions lane: each word's `text`, `startMs`, `endMs` |
| three.js page, `state(t)`, `renderFrame(f)`, `render.py` in headless Chromium | one full-frame HyperFrames runtime layer: deterministic three.js, rendered by Subclip's preview and export |
| captions drawn on the 2D canvas | native captions (`apply_dynamic_caption_preset`, `update_caption_style`, `arrange_dynamic_caption_pages`) |
| `sound.py` (numpy bed, whooshes, ticks) | `search_public_audio` + `import_public_asset_to_timeline`, or the same numpy script as a creator-run step imported with `import_external_media` |
| ffmpeg ebur128 to -14 LUFS | `normalize_audio_loudness` |
| ffmpeg encode of the 9:16 | `export_video` |
| the 7:8 cut | creator-run ffmpeg crop of the export (Subclip has no 7:8 canvas) |

## 1. Project and voice

1. `create_project` with `canvasPreset: "vertical"`, name "old problem - <thing>". `get_project_outline`.
2. Unless the creator said "default voice" and a voice is approved, `get_voice_samples` and `set_approved_voice`. Pick a calm male narrator.
3. `generate_local_speech` once per sentence, with the spoken form (years and numbers spelled out, "eighteen eighty-seven").
4. `import_generated_audio_to_timeline` for each sentence with `audioType: "voiceover"`: the first word at 0.0 s (measure the leading silence of the WAV and start the item that much earlier, never before 0), each next sentence 0.42 s after the last word of the one before. Measure with `get_audio_timeline_sheet`.
5. `set_project_duration` to the last word plus 1.2 s: that tail is where the object returns to frame 1 so the Short loops.
6. Pace: 42 to 56 s for 125 to 160 words. If a sentence is misheard later or swallows a word ("trained driver"), reword it and make that sentence again, as the prompt says.

## 2. Word times

1. `transcribe_project` with `mode: "local"`, `allTimelineClips: true`, `language: "en"`. Poll `get_transcription_status`.
2. `update_caption_words` so every caption word is the script's word with its punctuation, and years and numbers are digits ("1887"). A spoken number that became several words keeps one caption token across their time.
3. `read_project_section` with the captions lane. Keep a compact table of every word: `[text, startSeconds, endSeconds]`. This is the clock for the scene layer: every animation starts on a word from this table, so a new voice take only needs a new table.

## 3. The scene: one deterministic three.js layer

Read `read_subclip_skill` for `subclip-hyperframes-layer` (its authoring contract and the official three.js adapter) before writing any source. The layer contract decides what is allowed; where it differs from the prompt, the contract wins and you tell the creator what changed.

- **One layer, the whole film.** `add_runtime_layer` from 0 to the project end, full frame (the creator asked for a full-frame scene, so the opaque table and wall are allowed). Validate first with `validate_runtime_layer_source`. Revise in place with `read_layer_source` and `edit_layer_source` (or `update_runtime_layer` for a full replacement), never a second copy.
- **three.js:** the pinned version and import map from the contract (`three` and `three/addons/`). Use the official addons the prompt names: `RoundedBoxGeometry`, `RoomEnvironment` through `PMREMGenerator`. No `requestAnimationFrame`, `setAnimationLoop`, `THREE.Clock` or wall-clock time: render only from the seek time, with seeded random.
- **`state(t)`** sets every part and the camera from the time alone, as the prompt says. Paste the word table from section 2 into the source as a constant (`WORDS`), with a lookup `at("So", 2)` for the second "So", so each "But" makes the failing part move, break or pulse red on its word and each "So" drops, slides or screws in the new part on the word that names the fix.
- **The stage and light** exactly as the prompt: wood table and metro tile wall as small canvas textures drawn in code, the plinth with the brass plaque carrying the creator's name (or none), ACES filmic at exposure 0.85, the warm spot, cool fill and hemisphere light, PCF soft shadows.
- **Depth of field:** the prompt uses `BokehPass` through an `EffectComposer`. If the layer contract or `validate_runtime_layer_source` refuses post-processing, keep the wall soft another way (a slightly blurred tile texture and a lower-contrast grout line) and the object sharp, and tell the creator. Never leave the grout lines doubling.
- **Size:** render at the canvas size with pixel ratio 1 (the contract's rule). The prompt's 2x render and scale-down is not used.
- **Vignette:** a soft dark radial gradient as a CSS layer over the canvas inside the same layer.
- **No captions in the layer.** Subclip draws them (section 5).
- **Camera:** a 30 degree lens, one slow push or drift per shot, a hard cut every 3 to 6 s on a sentence's first word (from `WORDS`), medium and close-up alternating, the named part and the caption inside the middle 64% of the height (the 7:8 band, y from 18% to 82%).
- **The loop:** frame 1 already shows the failure; in the 1.2 s after the last word the new parts lift away and the object returns to its frame-1 state.

## 4. Stills before the full look

- `get_timeline_contact_sheet` with `every: 2` over the whole film (`detail: "balanced"` for the plaque and small parts). Look at every tile: the object reads as the real thing, every close-up shows what it is a close-up of, wood fills the frame under a medium shot, nothing black at the bottom of a close-up.
- Then every "But" and "So" at 0.5 s steps (`times`), and `view_frame` at 0, 0.5, 1.0 and 2.0 s (the failure is under way on frame 1 and complete by 2 s) and on the last frame (the first object is back).
- A heavy three.js layer can be slow to render. Before the full export, export a 5 s segment (`export_video` with a start and end) and time it; tell the creator the estimate for the whole film and offer a lighter scene (fewer shadows, simpler glass) if it is long.

## 5. Captions

1. `apply_dynamic_caption_preset` with `minimalist-white`, `regroup: false`.
2. `update_caption_style`: `font: "Jost"` (if `list_fonts` has it; else the closest clean geometric sans the list has, and say which), `fontWeight: 500`, `fontSize: 60`, `textColor: "#FFFFFF"`, `strokeWidth: 0`, `shadowColor: "#000000"`, `shadowColorOpacity: 55`, `shadowBlur: 12`, `highlightMode: "none"`, `positionX: 50`, `positionY: 68`, `maxWidthPercent: 62` (about 22 characters a line), `animationTextType: "noAnimation"`, `textTransform: "none"`.
3. `arrange_dynamic_caption_pages` with `byPhrase: { maxWords: 4, maxChars: 44, pauseMs: 250 }`: pages end after every comma, colon and full stop, so "Finally," stands alone; at most 2 lines.
4. `check_text_layout`, then `get_timeline_contact_sheet` with `at: "caption-pages"`: no caption over the part being named.

## 6. Sound

The prompt's sound: a soft low pulse as the bed, a short whoosh on every cut, a small tick, pop or thud on every part that moves, all at least 12 dB under the voice.

- **Library:** `search_public_audio` for a soft pulse bed, a whoosh, ticks and thuds; place them with `import_public_asset_to_timeline` on each cut and each part move (keep the attribution). Use `audioType` music for the bed and sfx for the rest.
- **Synthesized (as the prompt):** the agent writes the numpy `sound.py` the prompt describes as a creator-run step that writes only the bed and effects (no voice) to a WAV, timed from the word table; import it with `import_external_media`, `audioType: "music"`.
- `generate_music` costs credits: quote with `estimate_ai_generation` and wait for a yes.
- Mix: `duck_audio_under_speech` (bed under the voice), `update_audio_item` volumes so effects stay 12 dB under the voice, then `normalize_audio_loudness` with `target: "mix"`, `targetLufs: -14`, `peakLimitDb: -1`. `get_audio_analysis` shows the levels.

## 7. Check, export and the 7:8 cut

- `get_timeline_contact_sheet` every 0.5 s over the finished film; look at every tile. Compare the caption words with `script.json`: every word is there.
- Only when the creator asks: `get_export_configuration`, `list_render_queue`, one `export_video` (MP4, no range fields), `get_export_status`.
- 7:8 cut for X (creator-run, optional): crop the middle 1234 px of the exported 1080x1920 file and scale it to 1008x1152, about 1,100 kb/s so it stays under 10 MB:

```text
ffmpeg -i export.mp4 -vf "crop=1080:1234:0:343,scale=1008:1152,setparams=color_primaries=bt709:color_trc=bt709:colorspace=bt709" -c:v libx264 -b:v 1100k -pix_fmt yuv420p -c:a aac -b:a 128k out/<slug>_7x8.mp4
```

- Cover: `export_current_frame` on a medium shot of the finished object without a caption (hide the page with `set_caption_segment_visibility` first, then show it again).
- Record the title, sources, script and open checks with `update_project_director_brief` and `write_session_summary`. Tell the creator what you could not check (the sound by ear, for one).
