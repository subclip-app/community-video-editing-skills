---
name: astra-3d-cutaway-animation
description: Make an original 3D cutaway animation with code, in the style of reference clips, by following Marina Sidorenko's Astra Animation Playbook. Use when someone wants a "what's under the street" or "what's inside" cross section video, a how things work 3D short for a faceless YouTube channel, or any code-generated animation built from reference clips (Blender Python, three.js, canvas) instead of an AI video generator.
---

# Astra 3D cutaway animation

This skill is Marina Sidorenko's Astra Animation Playbook, kept unchanged in [playbook/](playbook/). Follow her workflow and her gates exactly. This page only tells you where to start and how to finish the work in Subclip.

## Start here

1. Read [playbook/START_HERE.md](playbook/START_HERE.md) and [playbook/QUICK_START.md](playbook/QUICK_START.md).
2. As an agent, follow [playbook/skills/animation-builder/SKILL.md](playbook/skills/animation-builder/SKILL.md) phase by phase: analyze the references, build a 5 to 10 s motion test, review and improve, render the full video, and only when asked, make it reusable. Stop at every gate and wait for the person.
3. For a cutaway, also read [playbook/format-guides/3d_cutaway.md](playbook/format-guides/3d_cutaway.md): start from a question, open on something familiar, give every new part an action, let one small detail travel, end on a wide view.
4. A person who does not use skills can paste [playbook/MASTER_PROMPT.md](playbook/MASTER_PROMPT.md), or the five prompts in [playbook/universal-prompts/](playbook/universal-prompts/) one by one.
5. [playbook/examples/under_the_street/](playbook/examples/under_the_street/) holds the two prompts behind her demo. They are a record, not a template.

## Finish in Subclip

Read [SUBCLIP.md](SUBCLIP.md). In short: render the motion test and the film with code as the playbook says, then bring the MP4 into a Subclip project with `import_external_media`, add titles, captions and sound there, check frames with `get_timeline_contact_sheet` and `view_frame`, and export with `export_video`. The playbook's rules still apply: no AI video generation, judge real frames, keep approved versions.

## Our test

`examples/under-the-street-test.mp4`: our own 14.5 s run of the playbook in three.js, sound made in code, 0 credits. The scene source is in [our-test/scene.html](our-test/scene.html). SUBCLIP.md has the details and how close it came to her demo.

Original kit: [Astra Animation Playbook](https://itsmarinasid.pages.dev/follow/astra-animation-playbook?post=2132543058805744101) by Marina Sidorenko ([@itsmarinasid](https://x.com/itsmarinasid)), MIT
