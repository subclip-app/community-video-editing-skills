# Run the playbook with Subclip

Written by Subclip, not by Marina Sidorenko. Her playbook in [playbook/](playbook/) is unchanged apart from two large files left out (see below). This page explains how we ran it and how to finish the film in the Subclip AI Editor.

The playbook builds a renderer for your mechanism and renders on your computer, so the drawing happens in a coding agent that can run commands (Claude Code, Codex, Cursor). Subclip is where the film gets its hook, labels, sound checks and export. A coding agent connected to the Subclip AI Editor MCP can do both in one session.

## Steps

1. **Assets and references.** Put the 3D models you may use in `./assets` with a note of each one's source and license, and optional 3 to 5 clips you may study in `./references`. To look at the clips inside Subclip too, import them into a scratch project and use `get_media_context` and `extract_video_frames` for contact sheets. Never use their footage in your film.
2. **Phases 1 to 4 in the coding agent.** Follow [playbook/skills/mechanical-animation-builder/SKILL.md](playbook/skills/mechanical-animation-builder/SKILL.md) with its gates: two concepts and a style bible, the working mechanism assembled first (one clock, real tooth counts), the exploded view and camera flight, then review rounds on real frames with a clearance check of every frame. Read [playbook/format-guides/mechanical_exploded_view.md](playbook/format-guides/mechanical_exploded_view.md) first.
3. **Full render.** Phase 5. Keep the master clean (no text) and keep the soundtrack as its own WAV, so labels and the mix stay editable.
4. **Into Subclip.** `create_project` with `canvasPreset: "vertical"`, then `import_external_media` with the master and again with the WAV (`audioType: "sfx"`). No credits.
5. **Hook and part labels.** The film has no narration, so the labels go in as caption cues: `import_caption_cues_for_media_item` on the master with one cue per moment ("How does a mechanical watch work?", "The gear train", "The escapement", "The hairspring"), then `apply_dynamic_caption_preset` with the default preset and `arrange_dynamic_caption_pages` with `byPhrase` so each label is one page. Over polished metal, white text gets lost: dark text (for example `#153592`) on a soft white card with the shadow off reads at every moment. If a label appears word by word, set `animationTextType` to `fade` with `update_caption_style` so the whole hook shows from the first frame.
6. **Check.** `get_timeline_contact_sheet` across the film, then `view_frame` at every new layer and every macro. Look for what her guide warns about: gears that do not mesh or spin while disconnected, parts passing through each other, the camera passing through metal, a hairspring that reads as a solid disc, scenes too dark.
7. **Export.** `export_video`, local or cloud.

Inside Subclip with no command line, an editable GLB could go into a 3D layer with `add_glb_3d_layer`, but the motion, materials and sound of her film live in her source code. We did not test this route.

## The large files and the scripts

The Subclip installer takes at most 1 MB per file and 8 MB per skill. Two files of her kit are over that and are left out; everything else is here byte for byte:

- `examples/inside-the-watch/source/v2/movement_v2.glb`, her editable model, 19.7 MB. Her `v2/export.py` writes it again from the source: our rebuild matched it byte for byte (same SHA-256 as her `v2/SHA256SUMS`).
- `examples/inside-the-watch/source/assets/watch/skeleton-watch.glb`, 1.6 MB: "Skeleton Watch" by [vinish.dev](https://vinish.dev/free-3d-models/), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Her build reads its palette, balance size, strap, crown and hands, and her scripts do not create it, so her source does not build without it. Get it from her [original zip](https://itsmarinasid.pages.dev/r/mechanical-watch-playbook) or from vinish.dev, and keep the credit in her CREDITS.md.

Her CREDITS.md, her LICENSE and the MIT license of the one included watch-simulator file are kept. The `.sh`, `.py`, `.mjs`, `.mm`, `.h`, `.cpp` and `.metal` files are her film's source. Subclip keeps them as reading material and never runs them.

## We rebuilt her film

On an Apple silicon Mac we ran her v2 steps from a copy of the source taken from her original zip, with `movement_v2.glb` removed: `v2/build.sh`, `v2/test.sh`, `v2/stills.sh`, `v2/render.sh preview`, `v2/render.sh final`, `v2/export.py` and `v2/verify.py`. They only compile and render on the computer. All of it took 2 min 8 s: 2 s to build, 30 s for the clearance test, 3 s for the stills, 9 s for the preview, 78 s for the final render, 2 s for the GLB and 3 s for her checks, which passed (420 frames, 1080 x 1920, 30 fps, 24 tick windows, matching loop ends).

- The rebuilt `movement_v2.glb` matched hers byte for byte (same SHA-256). The rebuilt film's file differs from her recorded checksum, as her own README says it will (GPU rounding).
- Her `poster.jpg` is the 79th frame of the film (2.6 s), not the first. Our rebuilt 79th frame matched it at 39 dB PSNR; hers is a JPEG, so not bit for bit.
- Her full-size master is not in the kit. The film in her post is the right half of a side by side, re-encoded by X. Against that panel our rebuild averaged 30 dB PSNR over all 420 frames, and dropped to 17.5 dB when shifted by one frame, so it is the same film, frame for frame.

So her "identical model" claim holds, and the picture matches as far as we could check.

## Our test

[examples/mechanical-watch-test.mp4](examples/mechanical-watch-test.mp4), "How does a mechanical watch work?", 14 s, 1080 x 1920 master (720 x 1280 in the repo), 30 fps, no AI model.

- **Subject.** Her subject, so we could compare frame by frame with her film. The watch and the code are ours: a fictional round watch with an open blue dial, a steel case with a gold line, a navy strap and a skeleton movement on a dark woven plate. The Skeleton Watch model was not used.
- **Mechanism.** One clock drives everything through real tooth counts: barrel 60 to centre pinion 10, centre wheel 64 to third pinion 8, third wheel 60 to fourth pinion 8, fourth wheel 60 to escape pinion 7, and a 15-tooth escape wheel that advances half a tooth on each beat of the balance (1.5 Hz, 200 degrees either side). Meshing wheels turn in opposite directions. A pallet fork follows the balance, and the hairspring is rebuilt every frame from the balance angle with its outer end fixed. The train stops at an extreme of the swing from 2.0 to 6.4 s while the parts are apart, and starts again once the wheels are back on the plate.
- **How.** One three.js scene ([our-test/scene.html](our-test/scene.html)) with a `renderAt(t)` function, so every frame depends only on time: procedural gears with cut-out spokes, bridges with jewels and blued screws that unscrew with three real turns, a lathed case, crystal, bezel, dial and hands, the same shot order as her film and a time-keyed camera path. A headless browser drew the 420 frames in 23.7 s on a Mac. A clearance pass sampled all 421 frame times and found the camera never closer than 1.13 mm to any part's bounding box (at 9.0 s); we did not check part-to-part contact. The film is not built as a seamless loop. The sound (escapement ticks on every beat while the train runs, a glass ring as the crystal lifts, a click every quarter turn of each screw, the wheels re-engaging, seating taps, air on the camera moves and a low tone) was made in code by [our-test/sound.mjs](our-test/sound.mjs). Blender was not used.
- **Review rounds.** Round 1 (stills) found the camera far too close in the opening and the exploded stack, a plate that read light grey, an off-centre dial finish, a hairspring that looked like a solid disc and a shot that drove into the balance. Round 2 found the lifted crystal rendering as an opaque grey disc and the camera within millimetres of the balance collet; we added the per-frame clearance check. Round 3 compared the moving render with hers second by second: ours held on the hairspring from 6 to 8 s where hers shows gear teeth, so we re-aimed the macro pass, added ruby cap jewels in blue rings on the wheels, darkened the dial, strap and plate and thinned the hairspring. Round 4 reframed the shot under the dial and fixed a strap that looked translucent and a blown highlight on the plate.
- **In Subclip.** Project "How a mechanical watch works (QA)": imported the master and the WAV, added seven caption cues (hook, "Every part comes apart", "Under the dial", "The gear train", "The escapement", "The hairspring", "Back together"), applied the default caption preset, then dark blue text on a white card with a fade, because the first contact sheet showed the hook appearing word by word and white text lost over the metal. Checked frames with `get_timeline_contact_sheet` and `view_frame` and exported in the Subclip cloud (saver tier, 1080p, 1 credit). The export measured -19.5 LUFS integrated with a -1.0 dBFS peak.

How close it came to her demo: the same 14 s length, structure and shot order (closed watch at three quarters with the crystal lifting, the stack separating on staggered paths, the camera going down past the layers to the balance, a pass along the gear teeth, the escape wheel and pallets, the hairspring, then everything seating back to the opening view) and the same palette (dark navy studio, polished steel, blue dial, gold wheels, rubies, blued screws, a dark woven plate). Hers is far richer: a Metal renderer with 8 samples per pixel, indirect light, depth of field, brushed and scratched finishes, involute teeth, a crisp escapement with legible pallets and a dense hairspring. Ours is low poly and more flatly lit, the tooth profiles are blocky in the macros, there is no depth of field, and the pallets are small in the escapement shot. [examples/side-by-side.jpg](examples/side-by-side.jpg) shows both at the same moments. Hers has no on-screen text; ours adds labels in Subclip.

The hero video on the skill page was edited in Subclip from this test and rendered in the Subclip cloud (saver tier).

## The format this copies

Her kit credits the YouTube channel [Simple Motions](https://www.youtube.com/@Simple.Motions) as the inspiration for the short mechanism format. [Her post](https://x.com/itsmarinasid/status/2134442008374550762) shows her film next to a run of the same prompts by a second model and says "you can literally start a 3d animation channel without buying any video credits now" (about 4.6K views when we checked). Links only; their videos are not hosted here.
