# Run the playbook with Subclip

Written by Subclip, not by Marina Sidorenko. Her playbook in [playbook/](playbook/) is unchanged. This page explains how we ran it and how to finish the film in the Subclip AI Editor.

The playbook has no renderer and no anatomy files: the agent downloads licensed meshes, builds a renderer for your computer and renders there. So the drawing happens in a coding agent that can run commands (Claude Code, Codex, Cursor). Subclip is where the film gets its captions, labels, sound, checks and export. A coding agent connected to the Subclip AI Editor MCP can do both in one session.

## Steps

1. **Medical brief.** Phase 1 of [playbook/skills/anatomy-animation-builder/SKILL.md](playbook/skills/anatomy-animation-builder/SKILL.md): a claim table where every caption has a named source. Optional style references can be imported into a scratch Subclip project and read with `get_media_context` and `extract_video_frames`; never use their footage.
2. **Anatomy.** Phase 2 and [playbook/guides/anatomy_assets_and_licensing.md](playbook/guides/anatomy_assets_and_licensing.md). Her rule is to ask before a download over about 50 MB. BodyParts3D ships one 143 MB archive, but the server allows range requests, so a script can read the zip index and pull only the parts you need. Our test read 113 heart parts, about 8 MB.
3. **Motion test, review, full render.** Phases 3 to 5. Render a clean master without text, as her guide on rendering says, so caption changes never need a new 3D render.
4. **Into Subclip.** `create_project` with `canvasPreset: "portrait"`, then `import_external_media` with the master (no credits). Add each caption from the claim table with `add_text_overlay`, below the anatomy, and small labels such as SLOW MOTION, MAGNIFIED VIEW or CUTAWAY VIEW where time or scale changes. For a narrated version: `generate_local_speech`, `transcribe_project`, then `apply_dynamic_caption_preset`.
5. **Sound.** Her demo is silent. If you want sound, `search_public_audio` finds CC0 and CC BY beds and heartbeat effects; credit CC BY tracks.
6. **Check.** `get_timeline_contact_sheet`, then `view_frame` at each caption and each cut. Read every caption against the claim table one more time.
7. **Export and credit.** `export_video`, local or cloud. Put the anatomy credit and the disclaimer in the post text, as her THIRD_PARTY_NOTICES asks.

Inside Subclip with no command line, a GLB of the prepared meshes could go into a 3D layer with `add_glb_3d_layer`. We did not test this route for this kit.

## Our test

[examples/heart-workout-test.mp4](examples/heart-workout-test.mp4), "Your heart during a workout", 15 s, 1080 x 1920, 30 fps, 0 credits, no AI model.

- **Brief.** [our-test/MEDICAL_BRIEF.md](our-test/MEDICAL_BRIEF.md): five captions, each tied to an NHLBI or AHA page. The last caption (the pulse coming back down) has the weakest source and is marked for clinician review.
- **Anatomy.** BodyParts3D (CC BY 4.0, license page checked on the day): ventricle and atrium walls, aorta, pulmonary trunk, superior vena cava, aortic valve cusps, coronary arteries and cardiac veins. Vertices welded and normals smoothed; nothing reshaped.
- **Render.** One three.js scene ([our-test/scene.html](our-test/scene.html)) with a `renderAt(t)` function: wet tissue material with a code-made bump texture, warm key light, cool rim, red bounce, a beat that speeds up from 72 to about 130 per minute and back, a clip-plane cutaway, captions under the heart. A headless browser drew 450 frames in 27.5 s on a Mac. The heartbeat sound was made in code from the same rate curve.
- **Review rounds.** Round 1 found the captions covering the heart and a cutaway interior that read as a black hole. Round 2 framed the heart in the top two thirds, moved the captions below it like her film, lit the inner wall and pulled the camera back on the coronary and cutaway shots.

How close it came to her demo: very close in look and pacing. Same dark blue-black studio, deep red glossy heart with yellow-orange coronary vessels, slow push-ins, a cutaway with a small spaced label above the caption, two-line captions with a salmon accent line, a calm wide ending. Hers is richer: subsurface-like tissue, a chest and lung reveal, a valve close-up and red blood cells, and a heart cut that spares the great vessels. Ours has no chest, no blood cells and a simple scale beat rather than a real contraction order.

The hero video on the skill page was edited in Subclip from this test and rendered in the Subclip cloud (saver tier, 1 credit).

## The format this copies

Marina's post points at the faceless YouTube channel [Human Body Anatomy 3D (@HumanBodyAnatomy3D)](https://www.youtube.com/@HumanBodyAnatomy3D): "246M views. 35 videos." in [her post](https://x.com/itsmarinasid/status/2132822820396683770), which also shows her own film, "Your Heart During a Panic Attack". Links only; none of their videos or hers are hosted here.
