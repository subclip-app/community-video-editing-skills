# Make a paper explainer in Subclip

Written by Subclip, not by Ryan Simpson. His kit in [ryanprompts/](ryanprompts/) is unchanged. In Subclip you do not need his shell or Python steps: each one has a native tool, and his tools stay available as an option on your own computer.

## His tools and the Subclip tool for each step

| His step | In Subclip | His tool, optional |
| --- | --- | --- |
| Voice take and word times (`vo/tr/transcript.json`) | `generate_local_speech` (free) or `generate_speech`, then `import_generated_audio_to_timeline`, then `transcribe_project` with `purpose: "reference"` for the word times | any recording you own |
| Key the green or magenta screen, cut each picture out as a sticker | Put the picture on the timeline, then `remove_media_background` (local and free for images). Use the cut-out file in the layer and draw the white torn edge in CSS (stacked `drop-shadow` on the image) | `tools/cut.py`: chroma key, spill removal, sheet split and a hand-cut white border |
| Torn paper sheets for scene changes | Reuse his sheets (`assets/img/sheet_cream.webp`, `sheet_blue.webp`, `black_top.webp`, `black_bot.webp`) after `import_external_media` | `tools/torn.py` makes new seeded sheets |
| The raw picture behind a sticker, with the cut line traced | Import both files and move them in the layer as his `film.js` does | `tools/raw.py` lines them up and traces the line |
| Scenes and captions (`film.js`, `build.py`, `index.html`) | One HyperFrames layer per scene with `add_runtime_layer`, edited with `read_layer_source` and `edit_layer_source`. Keep his `render(t)` structure: the picture is a pure function of time | `tools/build.py` writes `index.html` |
| Voice placement, music bed, ducking (`mix.py`) | Native audio items: `search_public_audio` for paper tears, slaps and whooshes, `generate_music` or a licensed track for the bed, `duck_audio_under_speech`, `update_audio_item` for fades | `tools/mix.py` |
| The finale TV clip (`tvclip.sh`) | `export_video` with `startTime` and `endTime` for each moment, join them on the timeline, export that, then `import_external_media` and use it as the TV's video | `tools/tvclip.sh` |
| Stills and strips for checking (`snap.sh`, `strips.sh`) | `get_timeline_contact_sheet` at every key word and across every wipe, `view_frame` for a close look | `tools/snap.sh`, `tools/strips.sh` |
| 240 fps render blended down for motion blur (`blend.sh`) | Not in Subclip. `export_video` renders at the project rate without the blend | `tools/blend.sh` on his own render |

## Run his whole film as a layer

1. `create_project` with a vertical canvas, then import every file his `index.html` uses with `import_external_media` (`addToTimeline: false`): the pictures in `assets/img/` and `assets/v/tv.mp4` (his finished TV clip ships in `examples/ryanprompts/assets/v/tv.mp4`, installed with `--with-examples`; import it from there, or run `tools/tvclip.sh` to make it again). Subclip takes PNG, JPEG and WebP, not SVG: turn `claude.svg` into a PNG first.
2. `list_editor_assets` and replace each path that starts with `assets/` in a copy of `index.html` with the URL Subclip returns, including the TV mask in the CSS.
3. Fonts: a layer cannot read `assets/fonts/` (the Inter Tight file ships in `examples/ryanprompts/assets/fonts/`; his CSS already falls back to Inter Tight on the jsDelivr CDN). Load Inter Tight from a public font URL (it is SIL OFL) or use a system font. The two commercial fonts are not in his kit; Courier New and a script font stand in, as his CSS already says.
4. `add_runtime_layer` with `kind: "hyperframes"`, the full 1080x1920 frame and his duration (23.6236 s). Then `get_timeline_contact_sheet` across the film.

Known issue (2026-12-28): Subclip's script check refused his film as it is. It reads the prompt bar text in `film.js`, "Fly up to the top.", as access to the host page. We reported it. Until it is fixed, word that one line differently in your own copy, or render his film with his own HyperFrames setup.

## Make a new scene

1. Write one line per scene and make the voice. Read the word times.
2. Pictures: offer the creator's own Codex CLI image generation first (subject on a flat green screen, the whole object visible, wide margins). Otherwise use a real photo or `generate_ai_media` with an image model from `list_ai_models` after `estimate_ai_generation` and a yes. His kit does not name a model.
3. Put each picture on the timeline and run `remove_media_background`, then remove the timeline item and keep the cut-out file.
4. Build the scene as one HyperFrames layer: a plate behind, the stickers thrown on from below with an overshoot on the word that names them, sway on 3-frame holds, the caption lockup (script word, mono key word, Inter Tight line) under a dark foot gradient, and a torn sheet wipe on the beat.
5. Add paper sounds on every landing and wipe. Check frames, then `export_video` when the creator asks.

Never put a CSS `filter` on text or on a box that holds text: it can drop the text from exports. Filters on the sticker images are fine.
