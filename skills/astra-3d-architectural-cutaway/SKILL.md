---
name: astra-3d-architectural-cutaway
description: Make an original cinematic 3D cutaway film with code, such as "what's inside a cruise ship", by following Marina Sidorenko's Cinematic 3D Cutaways playbook. Use when someone wants a cruise ship animation, an inside a cruise ship video, or a cutaway view of a skyscraper, airliner, submarine or stadium where an architectural section slides open, the camera travels through the rooms inside and the section closes again, rendered by code (Metal, WebGL, Blender Python) instead of an AI video generator.
---

# Astra cinematic 3D cutaway

This skill is Marina Sidorenko's Cinematic 3D Cutaways playbook (Cruise Ship, v1.0), kept unchanged in [playbook/](playbook/). Follow her workflow and her gates exactly. This page only tells you where to start and how to finish the work in Subclip.

## Start here

1. Read [playbook/START_HERE.md](playbook/START_HERE.md) and [playbook/QUICK_START.md](playbook/QUICK_START.md).
2. As an agent, follow [playbook/skills/cutaway-animation-builder/SKILL.md](playbook/skills/cutaway-animation-builder/SKILL.md) phase by phase: references and direction, build the subject and its world, choreograph the cutaway, review and improve, render, verify and document. Stop at every gate and wait for the person. Never choose the subject for them.
3. Read [playbook/format-guides/architectural_cutaway.md](playbook/format-guides/architectural_cutaway.md): readable subject in the first second, the section opened as architecture with a finished cut edge, one level grid, warm spaces above and machinery below, a closing shot that matches the opening.
4. A person who does not use skills can paste [playbook/MASTER_PROMPT.md](playbook/MASTER_PROMPT.md), or the five prompts in [playbook/universal-prompts/](playbook/universal-prompts/) one by one.
5. [playbook/examples/whats-inside-a-cruise-ship/](playbook/examples/whats-inside-a-cruise-ship/) holds the prompt behind her demo and the film's full source. It is a record and a reference for technique, not a template. Its scripts are reading material here; Subclip never runs them.
6. The demo's editable model `source/scene/Voyage.glb` (41 MB) is not in this folder. Her `export.sh` writes it again from the source, or take it from her original zip on [her page](https://itsmarinasid.pages.dev/r/cruise-ship-playbook).

## Finish in Subclip

Read [SUBCLIP.md](SUBCLIP.md). In short: render the clean master and the code-made soundtrack as the playbook says, bring both into a vertical Subclip project with `import_external_media`, add the hook and room labels as captions, check frames with `get_timeline_contact_sheet` and `view_frame`, and export with `export_video`. The playbook's rules still apply: original fictional subject, code only, no AI video generation, judge real frames, report measured times honestly.

## Reference

- `examples/cruise-ship-test.mp4`: our own 24 s run in three.js with sound made in code and captions added in Subclip, 0 credits. Scene and sound source: [our-test/scene.html](our-test/scene.html) and [our-test/sound.mjs](our-test/sound.mjs).
- `examples/cruise-ship-test-sheet.jpg`: our test, one frame per second.
- `examples/marina-whats-inside-a-cruise-ship.mp4`: her demo film, shared with credit.
- `examples/side-by-side.jpg`: her frames above ours at the same moments.

Original kit: [Cinematic 3D Cutaways, Cruise Ship](https://itsmarinasid.pages.dev/r/cruise-ship-playbook) by Marina Sidorenko ([@itsmarinasid](https://x.com/itsmarinasid)), MIT
