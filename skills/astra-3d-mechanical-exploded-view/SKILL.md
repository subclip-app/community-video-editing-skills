---
name: astra-3d-mechanical-exploded-view
description: Make an original 3D exploded view animation of a working mechanism with code, such as "how a mechanical watch works", by following Marina Sidorenko's Mechanical Watch, Exploded View playbook. Use when someone wants an exploded view animation, a look inside a watch, a gear animation or mechanical animation of a gearbox, lock or camera shutter, or a 3D product animation where the parts come apart in mid-air, the camera flies between them while the mechanism keeps moving with real gear ratios, and everything reassembles, rendered by code (Metal, WebGL, Blender Python) instead of an AI video generator.
---

# Astra mechanical watch exploded view

This skill is Marina Sidorenko's Mechanical Watch, Exploded View playbook (v1.0), kept unchanged in [playbook/](playbook/) apart from two large files (see step 6). Follow her workflow and her gates exactly. This page only tells you where to start and how to finish the work in Subclip.

## Start here

1. Read [playbook/START_HERE.md](playbook/START_HERE.md) and [playbook/QUICK_START.md](playbook/QUICK_START.md).
2. As an agent, follow [playbook/skills/mechanical-animation-builder/SKILL.md](playbook/skills/mechanical-animation-builder/SKILL.md) phase by phase: assets, references and direction, build the working mechanism, choreograph the exploded view, review and improve, render, verify and document. Stop at every gate and wait for the person. Never choose the mechanism for them.
3. Read [playbook/format-guides/mechanical_exploded_view.md](playbook/format-guides/mechanical_exploded_view.md): make it work before you take it apart, a payoff in the first second, parts separating where they were built, the train held at a sensible phase while it is apart, a camera that moves through real 3D space, and a check of every frame for clipping.
4. Use only 3D models with a clear license, and record each one's source, author, license and changes. The agent can also build parts with code.
5. A person who does not use skills can paste [playbook/MASTER_PROMPT.md](playbook/MASTER_PROMPT.md), or the five prompts in [playbook/universal-prompts/](playbook/universal-prompts/) one by one.
6. [playbook/examples/inside-the-watch/](playbook/examples/inside-the-watch/) holds the two prompts behind her demo and the film's full source. It is a record and a reference for technique, not a template. Its scripts are reading material here; Subclip never runs them. Two of its files are not in this folder because they are too large to install: the editable model `source/v2/movement_v2.glb` (19.7 MB), which her `v2/export.py` writes again, and the third-party model `source/assets/watch/skeleton-watch.glb` (1.6 MB, "Skeleton Watch" by vinish.dev, CC BY 4.0), which her build reads and her scripts do not create. Both are in her original zip on [her page](https://itsmarinasid.pages.dev/r/mechanical-watch-playbook).

## Finish in Subclip

Read [SUBCLIP.md](SUBCLIP.md). In short: render the clean master and the code-made soundtrack as the playbook says, bring both into a vertical Subclip project with `import_external_media`, add the hook and part labels as captions, check frames with `get_timeline_contact_sheet` and `view_frame`, and export with `export_video`. The playbook's rules still apply: licensed assets only, mechanically coherent motion, code only, no AI video generation, judge real frames, report measured times honestly.

## Reference

- `examples/mechanical-watch-test.mp4`: our own 14 s run in three.js with sound made in code and labels added in Subclip, no AI model. Scene and sound source: [our-test/scene.html](our-test/scene.html) and [our-test/sound.mjs](our-test/sound.mjs).
- `examples/mechanical-watch-test-sheet.jpg`: our test, one frame per second.
- `examples/marina-inside-the-watch.mp4`: the video from her post, shared with credit. Her kit's film is the right half.
- `examples/side-by-side.jpg`: her frames above ours at the same moments.

Original kit: [Mechanical Watch, Exploded View](https://itsmarinasid.pages.dev/r/mechanical-watch-playbook) by Marina Sidorenko ([@itsmarinasid](https://x.com/itsmarinasid)), MIT
