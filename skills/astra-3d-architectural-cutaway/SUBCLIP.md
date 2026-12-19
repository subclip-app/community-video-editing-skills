# Run the playbook with Subclip

Written by Subclip, not by Marina Sidorenko. Her playbook in [playbook/](playbook/) is unchanged apart from one large file left out (see below). This page explains how we ran it and how to finish the film in the Subclip AI Editor.

The playbook builds a renderer for your project and renders on your computer, so the drawing happens in a coding agent that can run commands (Claude Code, Codex, Cursor). Subclip is where the film gets its hook, labels, sound checks and export. A coding agent connected to the Subclip AI Editor MCP can do both in one session.

## Steps

1. **References.** Optional 3 to 5 clips you may study, in `./references`. To look at them inside Subclip too, import them into a scratch project and use `get_media_context` and `extract_video_frames` for contact sheets. Never use their footage in your film.
2. **Phases 1 to 4 in the coding agent.** Follow [playbook/skills/cutaway-animation-builder/SKILL.md](playbook/skills/cutaway-animation-builder/SKILL.md) with its gates: two concepts and a style bible, stills of the exterior, the open section and every room, the full cutaway preview, then review rounds on real frames. Read [playbook/format-guides/architectural_cutaway.md](playbook/format-guides/architectural_cutaway.md) first.
3. **Full render.** Phase 5. Keep the master clean (no text) and keep the soundtrack as its own WAV, so labels and the mix stay editable.
4. **Into Subclip.** `create_project` with `canvasPreset: "vertical"`, then `import_external_media` with the master and again with the WAV (`audioType: "sfx"`). No credits.
5. **Hook and room labels.** The film has no narration, so the labels go in as caption cues: `import_caption_cues_for_media_item` on the master with one cue per room ("What's inside a cruise ship?", "The atrium", "The engine room"), then `apply_dynamic_caption_preset` with the default preset and `arrange_dynamic_caption_pages` with `byPhrase` so each label is one page. Over sky and light interiors use a dark text colour (for example `#153592`) with the shadow off; where the background gets busy, a soft white card behind the words keeps them readable.
6. **Check.** `get_timeline_contact_sheet` across the film, then `view_frame` at every reveal. Look for what her guide warns about: decks that do not line up, a section opening through solid geometry, pop-ins, rooms too dark, the camera passing through a slab.
7. **Export.** `export_video`, local or cloud. Export masters loudness to -14 LUFS by default.

Inside Subclip with no command line, the editable model could go into a 3D layer with `add_glb_3d_layer`, but the motion, lighting, ocean and sound live only in her source code. We did not test this route.

## The large model and the scripts

Her kit ships `examples/whats-inside-a-cruise-ship/source/scene/Voyage.glb`, 41 MB. The Subclip installer takes at most 1 MB per file and 8 MB per skill, so that one file is left out; everything else in her kit is here byte for byte. Her `export.sh` writes the model again from the source, and her [original zip](https://itsmarinasid.pages.dev/r/cruise-ship-playbook) still has it. The `.sh`, `.py`, `.mm`, `.h`, `.cpp` and `.metal` files are her film's source. Subclip keeps them as reading material and never runs them.

## We rebuilt her film

On an Apple silicon Mac we ran her `movie.sh` from a copy of the source with the model removed. It took 3 min 11 s. The rebuilt `Voyage.glb` matched hers byte for byte (same SHA-256). The opening frame matched her `poster.jpg` pixel for pixel; the JPEG bytes differ, which is expected from a different encoder version. Her full-size master is not in the kit, so the film itself could only be compared with her X upload, which X re-encodes: about 36 dB PSNR over all 720 frames, the same film. So her "byte for byte" claim holds for the model, and the picture matches as far as we could check.

## Our test

[examples/cruise-ship-test.mp4](examples/cruise-ship-test.mp4), "What's inside a cruise ship?", 24 s, 1080 x 1920 master (720 x 1280 in the repo), 30 fps, 0 credits, no AI model.

- **Subject.** Her subject, so we could compare frame by frame with her film. The ship, rooms and code are ours: a fictional 200 m ship on a 4 m level grid, a two-part facade that pulls out and slides to bow and stern, a pool deck, an atrium with glass lifts and a spiral chandelier, a dining room with ocean windows, suites, a galley and an engine hall, then the facade closes for a wide shot astern.
- **How.** One three.js scene ([our-test/scene.html](our-test/scene.html)) with a `renderAt(t)` function, so every frame depends only on time: procedural hull with clipping planes for the opening, a shader ocean with wake and foam, a sky with clouds, a time-based camera path. A headless browser drew 720 frames in 42.6 s on a Mac. The sound (sea and wind, the facade's rumble, whooshes on camera moves, atrium chimes, dining clinks, galley sizzle, engine hum) was made in code by [our-test/sound.mjs](our-test/sound.mjs). Blender was not used.
- **Review rounds.** Round 1 found every interior washed out and a deck slab running through the dining room and the atrium. Round 2 found the camera path overshooting into the engines and a flat, too-close atrium; we moved to a time-aware camera curve, gave the atrium dark glass walls with brass and pulled the camera back. Round 3 fixed floors flickering against the ceilings below them and reframed the suites, galley and engine shots.
- **In Subclip.** Imported the master and the WAV, added eight caption cues (hook, "A whole city" and one label per room), applied the default caption preset, dark blue text with no shadow and a soft white card, checked frames, exported locally at 1080p.

How close it came to her demo: the same structure, timing and shot order (bow aerial already moving, the facade pulling clear and sliding to the ends, pool, atrium, dining room, suites, galley, engine hall, closing wide astern) and the same palette (white hull, turquoise sea, teak, brass, green upholstery, teal engines with red pipes). Hers is far richer: real hull lofting with balconies and lifeboats in the opening, ambient occlusion, reflections, 12 samples per frame, dense furniture, a chandelier of glass drops, a two-level engine hall with catwalks and gauges. Ours is low poly and flatly lit, the ocean is softer, and the room shots are simpler. [examples/side-by-side.jpg](examples/side-by-side.jpg) shows both at the same moments. Hers has no on-screen text; ours adds labels in Subclip.

The hero video on the skill page was edited in Subclip from this test and rendered in the Subclip cloud (saver tier).

## The format this copies

Her kit credits the YouTube channel [Mildly Elsewhere](https://www.youtube.com/@MildlyElsewhere) as the inspiration for the vertical cutaway format. [Her post](https://x.com/itsmarinasid/status/2134054515670184331) with her film says "286 MILLION views in just 3 months" (about 246K views on the post when we checked). Links only; their videos are not hosted here.
