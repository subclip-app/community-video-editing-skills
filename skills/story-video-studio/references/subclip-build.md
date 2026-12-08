# Voices, word timing, 3D layers, captions, sound and export in Subclip

The original installed Python packages, Playwright and Chrome, downloaded three.js, cannon-es, the Kokoro voice, a faster-whisper model and Mixkit sounds, then rendered `film.html` frame by frame in a headless browser and mixed, encoded and checked the episode with Python and ffmpeg (`fetch_vendor.py`, `voice.py`, `render.py`, `sound.py`, `encode.py`). This adaptation does all of it inside Subclip, so the voices, the scenes, the captions and the mix stay editable. The original's scene library, [engine/stage.js](engine/stage.js), is kept as the source the layers are ported from; it is not run as it is.

Keep one explicit `projectId` on every project call and make one edit call at a time. Re-read the lane after each coherent edit.

## 1. Project and plan

`create_project` with `canvasPreset: "vertical"` (1080x1920) and a name like "story-video - <title> part 1". Then `get_project_outline`. Keep the plan files in a work folder: `story.md` (the 10 premises and their scores, the beat sheet, the story checklist table), `lines.json` (20 to 30 lines: `text`, optional `say`, `pause`, `key`, `voice`) and later `sfx.json` and `post.md`.

## 2. Voices first (they are the clock)

1. `list_local_voices`. Unless the creator already chose, call `get_voice_samples` (`source: "local"`, a real line as `text`) and let them pick the narrator: a male storyteller like the original's Kokoro `am_michael`. Pick one clearly different voice per character (the original used other Kokoro voices for them), then `set_approved_voice` for the narrator.
2. `generate_local_speech` for each line, speaking `say` when it is set (numbers and times in spoken form), with the line's own voice. Free, no confirmation.
3. `import_generated_audio_to_timeline` (`audioType: "voiceover"`) for each line at an exact `startTime`: the first line at 0 s, then each line after the last one ends plus its `pause`. Local speech can add silence at the start of a file: measure where the speech starts (`get_audio_timeline_sheet` or `get_audio_analysis`) and shift the item. No hole inside a spoken line.
4. The voice should run 58 to 85 s (60 to 75 s works best). Outside that, cut or add lines; never stretch audio.
5. `set_project_duration` to the last word plus 3.5 s: the end card takes the last 3.5 s, after the voice.

The cloud route (`generate_speech`, after a price from `estimate_ai_generation` and a yes) is optional and never required. A voice the creator made elsewhere can be imported with `import_external_media`.

## 3. Word times

1. `transcribe_project` with `mode: "local"`, `allTimelineClips: true`, `language: "en"` (free). Poll `get_transcription_status` until it finishes.
2. `read_project_section` with `lane: "captions"`: every word with `startMs` and `endMs`.
3. `update_caption_words` so the captions show the `text` form ("11:58 PM", "150 liters") where the voice said the `say` form, and fix misheard words (the original once got "bitten" back as "busy").
4. Build the shot table from these times: every shot starts on a word (`w(line, "word")` in the original), a new shot every 1.5 to 3 s.

## 4. The scenes: HyperFrames layers with three.js

Read `read_subclip_skill` for `subclip-hyperframes-layer` (its authoring contract and the official Three.js adapter) before the first layer.

- **Segments:** one layer per stretch of 2 to 4 shots or per set (about 6 to 12 s), never one layer for the whole episode. Each is a full-frame scene (`x: 0, y: 0, width: 100, height: 100`, allowed here because the 3D set is the background), placed at the exact start and duration from the shot table, butting against its neighbours.
- **Port from [engine/stage.js](engine/stage.js):** the stage (renderer, shadows, bloom and the lens shader with vignette, grain, fisheye and fringing), the set pieces (`room`, `door`, `box`, `tower`, `wallWithHoles`), the lights (`practical`, `coldFill`, `accent`), the `Stickman` class with its poses, walk and 2-bone IK, and the 2D overlay (`hud`, `ruleSticker`, `phone`, `endCard`). Rewrite the imports to Subclip's pinned import map: `three` to `three@0.181.2/build/three.module.js` and `three/addons/` to `three@0.181.2/examples/jsm/` (the original pinned 0.160.0; check the post-processing passes still behave the same). Pixel ratio 1.
- **Pure function of time:** every frame is computed from the seek time: the visible set, the stickmen's poses and positions, the camera (`stage.aim(pos, target, fov)`), the lens. No `Date.now()`, no unseeded random (use the kit's `rng(seed)`), no animation loop. Keep each segment's time local, and pass the shot table and word times (seconds from the segment start) as variables.
- **Physics:** the original recorded cannon-es physics once (`recordPhysics`) and sampled it by time. Use a pinned cannon-es module only if `validate_runtime_layer_source` accepts it; otherwise key the falling debris or vehicles by hand with seeded motion and say so.
- **Overlay:** the HUD (DAY n and a clock that moves forward on the story's clock times, top left, JetBrains Mono), the tilted rule stickers, the phone screens and the end card are drawn in the layer on a 2D canvas over the 3D canvas, in Oswald and JetBrains Mono (check `list_fonts`, else load them from Google Fonts over HTTPS, and confirm them in a rendered frame). Do not draw the captions in the layer: they are native (step 5). Never use `ctx.filter` blur, and no CSS `filter` on anything with text.
- **The end card** is its own last layer: the question, a green and a red option (both bad), COMMENT BELOW and FOLLOW FOR DAY n+1, over the last 3.5 s.
- On `pagehide`, dispose the renderer, geometries, materials and textures.
- `validate_runtime_layer_source`, then `add_runtime_layer`. Revise with `read_layer_source` and `edit_layer_source`, or `update_runtime_layer`.

## 5. Captions: 1 to 3 chunky words, by meaning

The original: Oswald 700, about 74 px, upper case, white with a thick dark outline, the line's `key` word in its accent colour (red `#ff5a4f`, yellow `#ffcc4d`, green `#4fe08a`, blue `#5ab4ff`), centred at about 68% of the height, in the lower third.

1. `apply_dynamic_caption_preset` with a bold, clean preset from `list_dynamic_caption_presets` (`regroup: false`).
2. `update_caption_style`: `font: "Oswald"` (or the closest in `list_fonts`), `fontWeight: 700`, `fontSize: 74`, `textTransform: "uppercase"`, `textColor: "#FFFFFF"`, `strokeColor: "#0B0C0F"`, `strokeWidth: 6`, no background, `positionX: 50`, `positionY: 66`, `maxWidthPercent: 80`.
3. `arrange_dynamic_caption_pages` with `byPhrase: { maxWords: 3, maxChars: 18, pauseMs: 250 }`. Then read the pages: none may end on a function word (of, the, your, to...), and a time ("2:14 AM") or a number with its unit stays on one page. Fix any that break the rule.
4. Colour each line's key word as the emphasised word (accent colour).
5. `check_text_layout` until it reports no error, and `get_timeline_contact_sheet` with `at: "caption-pages"`: no caption over a rule sticker, the phone, the HUD or a face.

## 6. Sound

The original mixed: the voice on top; a dark music bed made in code (a low drone, a slow minor-key pad, a soft pulse that quickens near the end, low booms on every hit) about 13 dB under the voice and ducking under every line; a looped dark room tone; one effect per event keyed to words; a dip in the bed before the big moment.

- **Effects:** write `sfx.json` with one sound per event, keyed to words (`{"at": "knocks@12", "type": "knock"}`): knock, slam, creak, floorcreak, lock, thud, hit, boom, whoosh, heartbeat, swell, meow, catangry, glass, tick, click, hiss, growl, sting, rumble, drip, alarm. For each, find a sound with `search_public_audio` and place it at the word's time with `import_public_asset_to_timeline` (keep the attribution), or import sounds the creator owns with `import_external_media`. The original's Mixkit effects are free to use inside videos but may not be handed on as files.
- **Bed and room tone:** a dark instrumental bed with no vocals and a dark room tone: the creator's own files (`import_external_media`, `audioType: "music"`), licensed ones from `search_public_audio`, or `generate_music` after a quote from `estimate_ai_generation` and a yes.
- **Mix:** `duck_audio_under_speech` so the bed sits about 13 dB under the voice; lower it before the big moment with `update_audio_item` (split the item with `split_timeline_item` if one stretch needs its own level). `normalize_audio_loudness` with `target: "mix"` and `targetLufs: -14`.

## 7. Check

Look, do not assume. Saved state is not proof.

- **Six stills (checkpoint 2):** `view_frame` on the 6 key shots and show them to the creator. For each: is the subject close to the aim point, is there light on every figure, are the set's light and shadow readable, is there text over text, does every counter show its spoken number. Frame 0 shows you and the threat, with the first caption on screen.
- **Motion at full rate:** `get_frames` (or `get_timeline_contact_sheet` with times 0.1 s apart) over 2 s around every cut, looked at in order.
- **Pacing:** `get_pacing_analysis` and the sheet: 3.3 or more cuts per 10 s, nothing frozen for more than 2.5 s, no stretch over 5 s without a cut.
- **Counters land:** every counter reaches its value no later than the word that says it and stays at least 0.5 s after.
- Ask the creator to listen once before posting: you cannot hear the voices or the mix.

## 8. Export, cover and post kit

- Only when the creator asks: `get_export_configuration`, `list_render_queue`, one `export_video` (MP4, no range fields), and `get_export_status` until it gives the path. The original delivered a phone copy under 10 MB and a high-quality master; pick the settings for that from `get_export_configuration`.
- **Cover:** the strongest picture, a red pill with the story title, and a 2-line title of 2 to 4 words in the top third. Build it as a short layer at the end of the timeline (or on a copy of the strongest frame), `export_current_frame`, then remove it before the video export.
- **Post kit:** write `post.md`: the title, a caption (what happened, the rules, the fact, "comment A or B"), 5 hashtags and a pinned comment. A rule's catch goes in the caption.
- Then rate it with [the rater](rater/RATER_PROMPT.md); see SKILL.md.
- Record the premise, rules, voices, fonts and rater result with `update_project_director_brief` and `write_session_summary`.

## Part 2 (only when the creator asks, with the vote result)

`clone_project` the episode, or start a new project with the same layer sources. Answer the vote in the first 8 s. Keep every set, stickman and number. The rules carry over; add one. End on a new choice. Rate it with the previous part's frame sheet as `prev_sheet.jpg`.
