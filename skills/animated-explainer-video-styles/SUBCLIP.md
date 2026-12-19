# Run explainer-video with Subclip

Written by Subclip, not by the doorlessai team. Their skill in [explainer-video/](explainer-video/) is unchanged. This page explains how we ran it and how to finish the film in the Subclip AI Editor.

The skill draws every frame in a browser with Three.js and Canvas, so the scene code and the render run in a coding agent that can run commands (Claude Code, Codex, Cursor, Antigravity). Subclip is where the film gets its voice, captions, music, sound effects, checks and export. A coding agent connected to the Subclip AI Editor MCP does both in one session.

## Steps

1. **Engine.** Follow step 1 of [the author's SKILL.md](explainer-video/skills/explainer-video/SKILL.md): clone the repository to `$HOME/.cache/doorlessai/explainer-video` and run `npm install`. It needs Node, a local browser the engine can launch, and the video encoder its README lists.
2. **Style and script.** Pick a style in [styles/INDEX.md](explainer-video/styles/INDEX.md), read its `STYLE.md`, open its demo. Write the script with the hook rules in [retention-hooks.md](explainer-video/skills/explainer-video/references/retention-hooks.md): a visual paradox or a stark number in the first 3.5 s, a new focal state every 3.5 to 5 s.
3. **Voice first, in Subclip.** `create_project` with `canvasPreset: "vertical"` (or landscape), then `generate_local_speech` (no credits) and `import_external_media` with `audioType: "voiceover"`. Run `transcribe_project` (local) and read the word times from the captions lane. The author does the same with `tts_align.py`; in Subclip the voice and the captions stay editable.
4. **Scene.** Write one `index.html` that imports `/core/runtime/stage.js` and the other runtime modules, like the style demos do. Set each shot window from the word times (a part appears on the word that names it). Keep the master clean: labels and numbers that belong to the picture go in the scene, the spoken words go in as Subclip captions, so leave room for them (we kept the lower quarter free).
5. **Gate and render.** `node core/render/readcheck.mjs <scene> --aspect 9:16` until `passed: true`, then `node core/render/render-video.mjs <scene> --aspect 9:16 --out master.mp4`. Look at frames, fix, render again. Our test took three rounds.
6. **Into Subclip.** `import_external_media` with the master at 0 s, `set_project_duration` to the master's length. Fix any misheard caption words with `update_caption_words`, set readable pages with `arrange_dynamic_caption_pages`.
7. **Captions.** Keep Subclip's default caption preset. The reference look is white bold words on a dark box low in the frame; `update_caption_style` with `houseStyle: "dark"` gives that. Place them clear of the scene's own labels.
8. **Sound.** A music bed and a few effects on the camera moves and reveals: `search_public_audio` for a suspense bed, a whoosh, a riser, then `import_public_asset_to_timeline`. Keep the music low under the voice and trim it to the film's end. The author's engine can also make procedural Foley from the scene's `events` list (`build-film.mjs`); in Subclip the sounds stay as separate items you can move.
9. **Check and export.** `get_timeline_contact_sheet` across the film, `view_frame` at every reveal, then `export_video` (local, or cloud for heavy projects). Exports are mastered to -14 LUFS, the same target the author uses.

The author's SKILL.md also recommends two partner services, one for studio voices and one for AI video when code cannot match a reference. In Subclip you can use the local voice, Subclip's cloud voices or Subclip's video models instead; nothing in this skill needs an outside key.

Inside Subclip with no command line, a single self-contained Three.js scene can also go in as a HyperFrames layer (`add_runtime_layer`, check with `validate_runtime_layer_source`), but the author's runtime modules are loaded from the repository's local server, so their demos do not run as a layer unchanged. We did not test that route.

## Our test

[examples/jet-engine-explainer-test.mp4](examples/jet-engine-explainer-test.mp4), "Why can one jet engine cost 35 million dollars?", 20.5 s, 1080 x 1920 master (720 x 1280 in the repo), 30 fps.

- **Matching the reference.** Avery's video in [his post](https://x.com/AveryRunsAI/status/2133965509108301944) is a Branch Education style Short: a hero object on a plinth in a pale blue studio over a dark blue grid floor, a stack of cash growing under a mint green price, a cutaway with the parts named, a magnifier bubble on one part, word captions on a dark box. We kept that look, pacing and shot types with our own subject and our own code.
- **How.** One scene, [our-test/index.html](our-test/index.html), on the author's runtime (`ExplainerStage`, `createPhysicalWorld`, `motion.js`), with the `frame()` camera helper and the leader-line labels from the `branch-hardware-3d` demo. A procedural turbofan (lathe nacelle and core, instanced fan, compressor and turbine blades, a burning combustor ring), a clipping plane for the cutaway, instanced banknote bricks for the cash, a second camera drawn into a ring for the magnifier. Readcheck passed; the 615 frames rendered in about a minute on a Mac.
- **Review rounds.** Round 1: the cash pile stayed lower than the engine, the magnifier showed a blur of turbine blades, labels were too small. Round 2: a taller pile, a dedicated single blade (fir-tree root, cooling holes) for the magnifier, larger labels. Round 3: moved two labels out of the caption area, eased the final pull-back.
- **In Subclip.** Local voice (marius) 17.9 s, local transcription with three words corrected, 17 caption pages, dark house caption style at 74 %, a suspense bed ("Tense Cinematic Background" by ViraMiller, CC BY 4.0, Freesound) and four effects from Subclip's catalog (short whoosh, riser into the cut, cinematic whoosh into the turbine, whoosh on the pull-back). Cloud export, saver tier.

How close it came: the same palette, studio, floor grid, price styling, cutaway with labels, bubble callout and caption look as the reference, and the same rhythm of a new shot every 3 to 6 s. The reference is far richer: photoreal machines, many more objects per shot, dense detail inside the cutaway. Ours is low poly and has five shots in 20 s against the reference's dozens in 60 s. [examples/side-by-side.jpg](examples/side-by-side.jpg) shows both.

The hero video on the skill page was edited in Subclip from this test and rendered in the Subclip cloud (saver tier).

## The format this copies

- [Branch Education](https://www.youtube.com/@BranchEducation): 3D engineering explainers. Avery's post calls it "Branchedu's 2.7M channel" (2.78M subscribers in the repo's catalogue).
- [Kurzgesagt, In a Nutshell](https://www.youtube.com/@kurzgesagt): flat vector science storytelling, 25.9M subscribers in the repo's catalogue.
- [Vox](https://www.youtube.com/@Vox): editorial explainers, 12.7M.
- [fern](https://www.youtube.com/@fern-tv): 3D documentaries, 5.77M.
- [3Blue1Brown](https://www.youtube.com/@3blue1brown): math animation, 8.83M.

The post says the styles together come from channels "with 128.6M combined views and 2M+ subs". Links only; none of their videos are hosted here.
