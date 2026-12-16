---
name: astra-3d-medical-animation
description: Make an original 3D medical animation with code (a beating heart, organs, blood flow, a body process) by following Marina Sidorenko's Astra Anatomy Playbook. Use when someone wants a heart animation, an anatomy animation or a medical explainer short for a faceless YouTube channel, researched from reliable medical sources, built on openly licensed anatomy meshes and rendered by code instead of an AI video generator.
---

# Astra 3D medical animation

This skill is Marina Sidorenko's Astra Anatomy Playbook, kept unchanged in [playbook/](playbook/). Follow her workflow and her gates exactly. This page only tells you where to start and how to finish the work in Subclip.

## Start here

1. Read [playbook/START_HERE.md](playbook/START_HERE.md) and [playbook/README.md](playbook/README.md).
2. As an agent, follow [playbook/skills/anatomy-animation-builder/SKILL.md](playbook/skills/anatomy-animation-builder/SKILL.md) phase by phase: medical brief, anatomy assets, motion test, review loop, render and deliver. Stop at every gate and wait for the person. Never choose the topic for them.
3. Read the three guides in [playbook/guides/](playbook/guides/): anatomy assets and licensing, medical accuracy and visual QA, rendering and reproduction.
4. A person who does not use skills can paste [playbook/MASTER_PROMPT.md](playbook/MASTER_PROMPT.md), or the five prompts in [playbook/universal-prompts/](playbook/universal-prompts/) one by one.
5. [playbook/examples/heart_panic_attack/](playbook/examples/heart_panic_attack/) is the record of her demo film. It is not a template.
6. Credit third-party anatomy as its license requires. For BodyParts3D, see [playbook/THIRD_PARTY_NOTICES.md](playbook/THIRD_PARTY_NOTICES.md).

## Finish in Subclip

Read [SUBCLIP.md](SUBCLIP.md). In short: render a clean master with code as the playbook says, bring it into a Subclip project with `import_external_media`, add the sourced captions, time and scale labels and sound there, check frames with `get_timeline_contact_sheet` and `view_frame`, and export with `export_video`. The playbook's rules still apply: every caption maps to a sourced claim, no AI video generation, judge real frames.

## Our test

`examples/heart-workout-test.mp4`: our own 15 s run, "Your heart during a workout", a beating BodyParts3D heart in three.js, 0 credits. The brief with sources is in [our-test/MEDICAL_BRIEF.md](our-test/MEDICAL_BRIEF.md) and the scene in [our-test/scene.html](our-test/scene.html).

Original kit: [Astra Anatomy Playbook](https://itsmarinasid.pages.dev/r/astra-anatomy-playbook) by Marina Sidorenko ([@itsmarinasid](https://x.com/itsmarinasid)), MIT
