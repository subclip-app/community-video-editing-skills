# Run the playbook with Subclip

Written by Subclip, not by Marina Sidorenko. Her playbook in [playbook/](playbook/) is unchanged. This page explains how we ran it and how to finish the film in the Subclip AI Editor.

The playbook has no renderer of its own: the agent writes one for your project and renders on your computer. So the drawing happens in a coding agent that can run commands (Claude Code, Codex, Cursor). Subclip is where the film gets its titles, captions, sound, checks and export. A coding agent connected to the Subclip AI Editor MCP can do both in one session.

## Steps

1. **References.** Put 3 to 5 clips you may study in `./references`, as the playbook asks. To look at them inside Subclip as well, import them into a scratch project and use `get_media_context` and `extract_video_frames` for contact sheets. Never use their footage in your film.
2. **Phases 1 to 3 in the coding agent.** Follow [playbook/skills/animation-builder/SKILL.md](playbook/skills/animation-builder/SKILL.md) with its gates: STYLE_SPEC.md, a 5 to 10 s motion test rendered by code, then review rounds on real frames. For a cutaway, read [playbook/format-guides/3d_cutaway.md](playbook/format-guides/3d_cutaway.md) first.
3. **Full render.** Phase 4 of the playbook. Keep the master clean (no captions) if you want to add captions in Subclip.
4. **Into Subclip.** `create_project` with `canvasPreset: "portrait"` for a 9:16 short. `import_external_media` with the MP4 path (this costs no credits). For a clean master, add captions with `add_text_overlay`, or with `generate_local_speech` plus `transcribe_project` and `apply_dynamic_caption_preset` if the film is narrated.
5. **Sound.** The playbook allows sound made in code or licensed audio. In Subclip, `search_public_audio` finds CC0 and CC BY music and whooshes; place a whoosh on each camera move and a low rumble under a train or machine. Credit CC BY tracks.
6. **Check.** `get_timeline_contact_sheet` across the film, then `view_frame` at every reveal. Look for the things her format guide warns about: a subject too small or in shadow, flat holes, gaps when the camera goes inside a cut object, mirrored text.
7. **Export.** `export_video`, local or cloud.

Inside Subclip with no command line, you can also draw the scene in one HyperFrames layer (`add_runtime_layer`), as long as every frame is a pure function of time, which the playbook asks for anyway (fixed seeds, fixed time steps). We did not test this route for this kit.

## Our test

[examples/under-the-street-test.mp4](examples/under-the-street-test.mp4), 14.5 s, 1080 x 1920, 30 fps, 0 credits, no AI model.

- **Subject.** Her own demo subject, "What's under this street?", so we could compare frame by frame with her film. Scenes, models and code are ours: a street with a taxi, then a water main with a gauge and a valve, power cables, a storm drain with a paper boat, a subway train, and a wide pull back that shows every layer.
- **How.** One three.js scene ([our-test/scene.html](our-test/scene.html)) with a `renderAt(t)` function, so every frame depends only on time. A headless browser drew 435 frames in 31.5 s on a Mac; the sound (street air, water, cable hum, drips, train rumble and whooshes) was also made in code. Blender was not used.
- **Review rounds.** Round 1 found the block body hiding every hole, a shaft covering the sewer and a flat tunnel. Round 2 moved the hook to street level looking down the road with the taxi coming at the camera, like her opening, pulled the camera back on the water main so the gauge and valve show, and turned the subway into a shot down the tunnel with the train coming in.

How close it came to her demo: the same structure and shot types (street hook with a two-line yellow and white caption, one labelled layer per beat, the train in its tunnel, a wide shot of all layers at the end) and the same warm soil, blue water main and red and yellow cables. It is simpler than her film: low poly cars, trees and buildings, no tunnel fan, plainer materials and harder shadows. Her film took far longer and is not released as code; ours is a first motion test after two review rounds.

The hero video on the skill page was edited in Subclip from this test and rendered in the Subclip cloud (saver tier, 1 credit).

## The format this copies

Marina's post points at the faceless YouTube channel [You Made It (@youmadeit3d)](https://www.youtube.com/@youmadeit3d): "131M views. only 32 videos" in [her post](https://x.com/itsmarinasid/status/2132543058805744101), which also shows her own Under the Street film. Links only; none of their videos or hers are hosted here.
