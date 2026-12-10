# Build it in Subclip

The original kit wrote a script, made a cloud voiceover, tightened it, timed every word with a local speech-to-text model, drew the cast on an HTML canvas, planned the camera in three.js, built and rendered the sets in Blender on the creator's GPU, then joined frames, glow, captions and sound with command-line tools from a one-click batch file. This adaptation keeps the three.js world and the character renderer and does everything else with Subclip tools, so the voice, scenes, captions and mix stay editable. The Blender stage is left out (see README).

Keep one explicit `projectId` on every project call and make one edit call at a time. Re-read after each coherent edit.

## 1. Project and voice

1. `create_project` with `canvasPreset: "vertical"` (1080x1920), then `get_project_outline`.
2. `list_local_voices`. Unless the creator already chose, `get_voice_samples` with a real line, let them pick a lively mid-range storyteller, then `set_approved_voice`.
3. `generate_local_speech` with the whole script (or one call per paragraph), then `import_generated_audio_to_timeline` at 0 s (next paragraphs right after, no holes). Free, no confirmation.
4. Never clip a word and never time-stretch. If the voice runs long, shorten the script.
5. `set_project_duration` to about 0.3 s after the last word.

A cloud voice (`generate_speech`) is optional: quote it with `estimate_ai_generation` and wait for a yes. A voice the creator recorded can be imported with `import_external_media`.

## 2. Word times and beats

1. `transcribe_project` with `mode: "local"`, then `get_transcription_status` until done.
2. `read_project_section` with `lane: "captions"` gives every word with its start time.
3. `update_caption_words` for misheard words and numbers shown as digits.
4. Pick one word per beat (the word the action lands on) and write the beats as `name:seconds` pairs, for example `stop:3.4,hours:4.9,days:5.9`. Times are seconds from the start of the layer that shows them.

## 3. The world layer

Read `subclip-hyperframes-layer` first. The template [../assets/bean-world-layer.html](../assets/bean-world-layer.html) already follows its Three.js contract: three.js 0.181.2 from Subclip's pinned jsDelivr URL, a root with `data-duration`, a paused GSAP timeline as the HyperFrames clock, every frame drawn from the `hf-seek` time, pixel ratio 1, no animation loop, and disposal on `pagehide`.

The template has four blocks:

| Block | Keep or rewrite | What it holds |
| --- | --- | --- |
| CHARACTER RENDERER | Keep | The locked bean-head drawing code. `BEAN.draw(ctx, look, opts)`. |
| ENGINE | Keep | Renderer, painted textures (`PAINT.planks`, `cobbles`, `plaster`, `roof`, `sandstone`, `beam`, `sign`, `clockFace`, `cloud`), toon materials, sky, sun and fog, unlit character cards with soft ground shadows, the normal and depth pass, ink outlines on the world, saturation, gain, vignette, white flash and depth of field. Helpers: `camFromKeys`, `idle`, `blinkAt`, `rng`, `q2`, `E.smooth`, `E.out`, `E.back`. |
| STORY | Rewrite per video | `BEAT_DEFAULTS`, `LIGHTS`, the set, `CAST`, the camera keys `K()`, and `STORY.frame(t)`. |
| Seek protocol | Keep | `hf-seek` listener and cleanup. |

`STORY.frame(t)` returns `{ cam, light, actors, blur, flash }`:

- `cam`: from `camFromKeys(keys, t)`. Each key is `{ t, pos: [x, y, z], look: [x, y, z], fov, roll, ease }` with `ease` set to `"out"` for the fast arrival into a composition and `"smooth"` for drifts. Anchor key times to beats (`B.council + 0.45`), never to typed seconds.
- `light`: one of `LIGHTS` or a blend with `mixLight(a, b, k)`.
- `actors`: cards for this frame, each `{ look, opts, x, y, z, s, yaw, roll, flip, ground }`. Units are metres; a standing card is 2.25 m tall with the face near 1.6 to 1.9 m.
- `blur`: depth of field strength in pixels (0 to 8, 5 is a good default). `flash`: 0 to 1 for a literal light flash.

Character `look` (outfit object): `outfit` (`suit`, `trench`, `lab`, `toga`, `hoodie`, `vest`, `school`, `tee`, `overalls`, `dress`), `coat` (the main clothing colour; the kit calls it `top`, renamed because Subclip's layer validator blocks any `.top` property access), `pants`, `shoes`, `tie`, `shirt`, `trim`, `hat` (`cap`, `fedora`, `hardhat`, `straw`, `pilot`, `beanie`, `tophat`), `hatCol`, `hairStyle` (`hair`, `bald`, `bun`, `long`, `pigtails`, `curly`, `spiky`), `hair`, `glasses` (`round`, `aviator`, `goggles`), `beard`, `moustache`, `goatee`, `kid`.

Character `opts`: `expr` (`neutral`, `grin`, `beam`, `smile`, `smugsmile`, `smirk`, `sly`, `bored`, `sleepy`, `stern`, `angry`, `shock`, `nervous`, `think`, `laugh`, `wink`), arm poses `L` and `R` (`hang`, `hip`, `wave`, `up`, `point`, `hold`, `holdUp`, `staff`, `chin`, `mouth`, `cross`, `thumb`, or a blend `{ a, b, t }`), `propL` and `propR` (`clipboard`, `flask`, `pitchfork`, `wrench`, `briefcase`, `scroll`, `phone`, `book`, `magnifier`, `coffee`, `coin`, `pipe`), `look` (-1 to 1), `headTilt`, `blink`, `talk` (0 to 1 mouth flap on quoted lines), `walk` (0 to 1 leg phase), `squash`, `pose` (`stand` or `sit`). Check that hats never hide the brows; the `beanie` does on a front face, so prefer another hat for a main character.

Steps for each layer:

1. Copy the template source. Rewrite the STORY block for the set and the beats it shows. Keep sets dense and alive (see style-and-motion.md).
2. Set `data-duration` on `#world` to the layer length in seconds.
3. `validate_runtime_layer_source` with the full source and variables `{ "duration": <seconds>, "beats": "<name:seconds,...>", "dof": true, "lite": false }`. Fix every error.
4. `add_runtime_layer` with `kind: "hyperframes"`, the source, the variables, `startTime`, `endTime`, and full-frame geometry `x: 50, y: 50, width: 100, height: 100` (allowed here: the 3D world is the whole picture).
5. One layer per set or per 8 to 15 s. Each layer's clock starts at 0 at its own start. When one camera flight crosses two layers, end the first and start the second on the same camera key so the move reads as one.
6. Revise with `read_layer_source` and `edit_layer_source` (pass the source hash), or `update_runtime_layer` with the full source and ALL variables (it replaces them).

If `add_runtime_layer` or `validate_runtime_layer_source` answers "HyperFrames scripts cannot access the Subclip host or Node runtime", the source uses a name the layer sandbox blocks. That was our first failed attempt in the test: the kit's renderer used the outfit field `top` as an object (`o.top...`), and the check matches any `top`, `parent` or `opener` followed by `.` or `[`, plus the words `process`, `require` and `electron` anywhere in the script, in any case, even inside a comment or a string. Rename or wrap those uses and validate again. Layer validator rules met in the test (Subclip 2026-12-10): no `top`, `parent` or `opener` directly followed by `.` or `[` (use `Object.assign(camera, { top: ... })` for a shadow camera, and `obj.removeFromParent()` style calls instead of `obj.parent.remove`), no `process`, `require` or `electron` anywhere, no `navigator`, `location` or `history` identifiers, no dynamic imports, and only `three@0.181.2` from jsDelivr as a module import. The template already follows them. The full source (about 70 KB) is sent in the `source` field of `add_runtime_layer`: copy it whole and check that the returned `sourceBytes` matches.

Export time grows with the ink and blur passes, the number of cards that change pose every frame, and the shadow map. Renderers without a GPU (Subclip's cloud export, Linux without a GPU) draw this layer at about 6 s per frame at full quality (measured in a software WebGL browser). In the test, a full-quality cloud export of the 19.3 s layer stopped at frame 268 of 579 twice ("no new frame for 300 s") and failed; failed cloud renders are not charged. Pass `lite: true` for every cloud export: it renders at half resolution with a smaller shadow map and no blur or multisampling, about 0.4 s per frame in the same software browser, and the cloud export then finished (about 25 minutes on the saver tier, 4 credits). The picture is a little softer; at 720p it is hard to see. `dof: false` alone turns off the blur only. On a Mac with a GPU a full-quality frame takes about 0.1 s, so keep `lite: false` while you build and check frames, and switch it on with `update_runtime_layer` (all variables) just before a cloud export.

## 4. Look before you go on

Saved source is not proof. For every composition: `seek_timeline` to its middle and `view_current_frame`. Then `get_timeline_contact_sheet` across the whole film and again at 0.1 s steps around each fast move. Check:

- frame 0 is the hook happening, a second visual beat by 2.5 s;
- a face or a named object doing something in every frame, nothing cropped at the hat or the feet;
- the camera never inside a wall or a roof;
- faces pure white in every light;
- signs readable and inside their boards.

`check_text_layout` treats the full-frame world layer as a text graphic, so it reports a text collision with every caption page, and it does not detect cartoon faces. Check caption placement against the faces by eye on the contact sheet instead (in the test, captions at `positionY` 80 stayed clear of every face).

## 5. Captions

The original: 1 to 2 words, Lilita One, white with a black outline, centred at about 65% of the height, a small pop.

1. `list_dynamic_caption_presets`, then `apply_dynamic_caption_preset` with a bold clean preset.
2. `update_caption_style`: a heavy display font from `list_fonts` (Lilita One is not in Subclip's list; Archivo Black at about 78 px reads well), `fontStyle: "normal"` (the default preset sets italic on some words), white text, a thick dark outline, no background, `letterSpacing` 1 (with the preset's "pop" animation the word gaps of a heavy font look closed; another batch test found that the "fade" animation keeps normal gaps), `positionY` about 65 (move it lower, about 80, when the faces sit in the middle of the frame).
3. `arrange_dynamic_caption_pages` with `byPhrase: { maxWords: 2 }`. It never ends a page on a leaning word such as "a" or "the", so a few pages keep 3 short words; that is fine.
4. `check_text_layout` until clean: no caption over a face or the key prop.

## 6. Sound

- **Effects:** about 8 per 10 s, about 12 dB under the voice. Whooshes on camera moves, chimes on reveals, cartoon foley on actions (squeaks, thuds, dings, scrapes). About one in three scene changes gets a hit. Find them with `search_public_audio` and place them with `import_public_asset_to_timeline` (keep the attribution), or use the creator's own files with `import_external_media`.
- **Music:** a light playful bed (ukulele, pizzicato, acoustic, light jazz), new for every video, mood shift at the twist, about 20 dB under the voice. From `search_public_audio`, the creator's files, or `generate_music` after a quote and a yes. Keep a music log so no bed repeats.
- **Mix:** `duck_audio_under_speech`, then `normalize_audio_loudness` with `targetLufs: -14`.

## 7. Export and record

- Only when the creator asks: `get_export_configuration`, `list_render_queue`, one `export_video` without range fields, then `get_export_status`.
- `update_project_director_brief` and `write_session_summary` with the story, sources, cast, beats, music log and every check you ran or skipped.

## What replaced what

| Original | In Subclip |
| --- | --- |
| Cloud voice script with a key | `generate_local_speech` (free) or `generate_speech` after a quote |
| Silence trimming script | Write tight lines; trim silence at the ends of the audio item only |
| Speech-to-text word timing script | `transcribe_project` and `read_project_section` |
| Caption script and burned subtitles | Native dynamic captions |
| three.js camera plan plus Blender sets rendered on the GPU | One or more HyperFrames three.js layers drawn by Subclip at export |
| Glow, captions and mix joined by a batch file | Ink, grade and blur inside the layer; captions and audio as native items; `export_video` |
| Motion QA script on a preview | Contact sheets and frames at short steps |
