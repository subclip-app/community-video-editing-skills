---
name: bean-head-2-5d-shorts
description: Make one vertical 2.5D animation story Short in Subclip: flat bean-head character cards acting inside an inked, painted three.js world, filmed as one continuous camera flight, with a local narrator and 1 to 2 word captions. Use for history shorts, AI history videos, "the trick nobody saw coming" story shorts, loophole and money stories, or a three.js animation of 2D cartoon people in a detailed 3D town. Built as editable HyperFrames layers, no AI images or video.
---

# Bean-head 2.5D story shorts

One true story, one Short, 40 to 65 s at 1080x1920 (a 15 to 20 s test is fine). Flat 2D bean-head people (white round heads, thick brown brush outline, pear bodies, chunky limbs) are drawn in code on cards and stand inside a real 3D world built from simple shapes with painted textures, a black ink outline on every edge, depth of field and a bright grade. The camera never parks and never hard-cuts: it flies from one composition to the next while the narrator speaks. Subclip makes the voice, times the words, captions, mixes and exports.

The creator calls this look "2.5D stickman animation". The people are bean-head cards, not stick figures.

## How this differs from the nearby skills

- [stickman-whatif-studio](../stickman-whatif-studio/SKILL.md) makes the same kind of true "clever trick" Short, but renders Blender sets on your computer and cuts every 1.5 to 2.5 s. Here everything is a three.js layer inside Subclip, with ONE continuous camera flight (0 to 2 hard cuts), an ink, depth of field and grade pass on the world, the locked bean-head renderer, the triple hook and the measured motion targets below.
- [story-video-studio](../story-video-studio/SKILL.md) uses the same three.js HyperFrames route with flat stick people, for second-person survival thrillers with rule stickers and a vote. Reuse its build notes for voices, word times and sound; this skill keeps its own ink look and story formula.
- Also close: `whatif-3d-studio`, `old-problem-short`, `stickman-video-director` (2D stick figures), `threejs-3d-scenes` (device and product shots).

## When to use it

- A true story with a person, a trick or loophole, and a twist: cons, bets, lotteries, heists, odd rules, clever old tech, history.
- The creator wants a 2D-characters-in-3D look made fully in code, edited and exported in Subclip.
- Not for: a plain explainer with no person (rewrite it as a story first), real footage, or glossy 3D characters.

Ask once if unknown: the story (or "you pick"), the length (full 40 to 65 s, or a 15 to 20 s test) and the voice.

## Hard rules

1. A story, never a school lesson: a person, a trick, a twist. Write 3 titles and keep the most impossible-sounding one.
2. Our own story, script and cast. Copy the style only: no other channel's characters, scripts, shots or titles.
3. True facts only. Use numbers you can back up, and say "dozens" instead of a number you cannot.
4. Only the characters are 2D cards. Every prop, particle, sign and effect is real 3D geometry that gets the ink outline.
5. Faces stay pure white: cards are rendered unlit, so scene light and grade never tint them.
6. Every frame is a pure function of time. No wall clock, no unseeded random, no animation loop.
7. Ask before anything paid.

## Workflow

1. **Read first.** `read_subclip_skill` for `subclip-video-editor`, `subclip-hyperframes-layer` (its authoring contract and the official Three.js adapter), `subclip-tts`, `subclip-transcription` and `subclip-dynamic-captions`. Then read [references/style-and-motion.md](references/style-and-motion.md), [references/script-and-hooks.md](references/script-and-hooks.md) and [references/subclip-build.md](references/subclip-build.md).
2. **Story (checkpoint 1).** Pitch 3 stories with a title each, pick one, check every fact. Write the script with the triple hook and the story skeleton: 145 to 250 words at about 3.7 words per second for a full Short, 50 to 70 words for a test. Every clause must be actable. Show the script and a beat list (clause, story action, camera move) to the creator.
3. **Voice first, it is the clock.** `create_project` (`canvasPreset: "vertical"`), `get_project_outline`. Unless the voice is chosen, `get_voice_samples` and `set_approved_voice`. `generate_local_speech` (free), `import_generated_audio_to_timeline`, then `set_project_duration` to about 0.3 s after the last word.
4. **Word times.** `transcribe_project` (local), `get_transcription_status`, `read_project_section` for the caption words. Pick one word per beat and write the beat times in seconds.
5. **Cast (checkpoint 2).** Design a new cast with the outfit and face options in the layer's renderer. Show a lineup still to the creator before building the whole film.
6. **The world layer.** Start from [assets/bean-world-layer.html](assets/bean-world-layer.html). Keep the ENGINE and CHARACTER RENDERER blocks. Rewrite the STORY block: the set, the cast, the beats, the actions on each word and the camera keys. Set `data-duration` and the `duration` variable to the layer length and pass the word times in the `beats` variable. One layer per set or per 8 to 15 s of film, full frame (the world is the background), butting against its neighbours. `validate_runtime_layer_source`, then `add_runtime_layer` with `kind: "hyperframes"`.
7. **Stills (checkpoint 3).** `seek_timeline` and `view_current_frame` in the middle of every composition, then `get_timeline_contact_sheet` across the film. No empty set, no hat-only or cropped face, no camera inside a wall, every shot has a face or a named story object doing something. Fix with `read_layer_source` and `edit_layer_source`, and look again.
8. **Captions.** `apply_dynamic_caption_preset`, `update_caption_style` (1 to 2 words, bold, `fontStyle: "normal"`, white with a thick black outline, centred at about 65% of the height), `arrange_dynamic_caption_pages`, then check faces by eye on a contact sheet (`check_text_layout` cannot see cartoon faces).
9. **Sound.** Real effects on actions and camera moves, about 8 per 10 s, about 12 dB under the voice, from `search_public_audio` and `import_public_asset_to_timeline` (keep the attribution). A light playful music bed about 20 dB under the voice, new for every video. `duck_audio_under_speech`, `normalize_audio_loudness` to -14 LUFS.
10. **Export** only when asked: `get_export_configuration`, `list_render_queue`, one `export_video`, `get_export_status`.
11. **Record** the story, sources, cast, beats and checks with `update_project_director_brief` and `write_session_summary`.

Keep one explicit `projectId` on every project call and make one edit call at a time.

## Cost

- Default: local voice, local transcription, HyperFrames three.js layers, licensed or owned sounds. 0 Subclip credits.
- Optional paid steps: a cloud voice (`generate_speech`) or `generate_music`. Quote with `estimate_ai_generation`, say the total, wait for a yes. Never generate images or video: every frame is drawn in code.
- The original used a paid cloud voice (one take, cost stated first). Subclip local speech replaces it by default.
- Export time grows with the ink and depth of field passes. Renderers without a GPU, including Subclip's cloud export, take about 6 s per frame at full quality, and a full-quality cloud export stalled in the test. Before a cloud export set `lite: true` (half resolution, no blur, about 15 times faster) with `update_runtime_layer`; keep it off while you build on a Mac with a GPU.

## Verification

- Frame 0 shows the hook happening with the camera already moving, and a second visual beat lands by 2.5 s.
- The camera moves on almost every frame, a new composition arrives at least every 2.2 s, and there are at most 2 hard cuts.
- Every shot stacks at least 4 of the 7 motion layers, always story action or reactors, plus living environment and parallax.
- Faces are pure white in every light; only the characters are flat.
- Captions are 1 to 2 words and never cover a face; the voice is never clipped.
- Never claim a check you did not run. Say what still needs a listen.

## Reference

Our test in Subclip on 2026-12-10, made by following this skill: [dancing-plague-reference.mp4](examples/dancing-plague-reference.mp4), "The Dancing Plague", 19.3 s at 1080x1920. Strasbourg, July 1518: a woman starts dancing in the street and does not stop, dozens join her, and the city council hires a band and builds a stage to cure it.

- Picture: one HyperFrames layer from [assets/bean-world-layer.html](assets/bean-world-layer.html), word times passed in the `beats` variable. One cobbled street with half-timbered houses, a well, a racing town clock, bunting, pigeons, chimney smoke, a stage that rises on "build a stage", a 3D "!" over the councilman, and one camera flight from her face to a high wide of the square.
- Voice: Subclip local speech (voice Jean), word times from local transcription, three misheard words fixed with `update_caption_words`.
- Captions: the default preset changed to Archivo Black 78 px, normal style (the preset had italic words), white text, a dark outline, letter spacing 1, pages of 2 words (a few keep 3 short words), lowered to 80% of the height so no page sits on a face.
- Export: Subclip cloud, saver tier, 720p, with `lite: true` on the layer, 4 credits. The first full-quality cloud export stalled at frame 268 of 579 and failed (not charged).
- Found after the first export: during the fast move on "council" (about 12.4 s) the camera passed through the well's roof for about 0.2 s. The straight line between two camera keys crossed the well. We moved the keys in the asset and exported the test again, so the example above is clean. Check every fast move at 0.1 s steps and keep each straight key-to-key path clear of roofs, walls and the well.
- No music or sound effects in this short test. No AI model.
- The [stills sheet](examples/our-layer-stills-sheet.jpg) shows the layer at 1 s steps.

Adapted for Subclip from [Ricks Clips Style Kit](https://stickstyle.pages.dev/) by caesar ([@caesarscales](https://x.com/caesarscales)), MIT
