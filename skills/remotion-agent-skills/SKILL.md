---
name: remotion-agent-skills
description: Official Remotion skills for Claude Code and other agents: best practices, create, captions, maps, elements, multimedia, markup, render, studio, interactivity, SaaS, docs, upgrade and license. Use when someone makes videos with React and Remotion: animation, captions, motion graphics, maps or rendering in code.
---

# Remotion skills: video in React for Claude Code

The official Remotion skills for agents: best practices, creating a project, captions, maps, elements, multimedia, markup, rendering, Remotion Studio, interactivity, SaaS templates, docs lookup, upgrades and Remotion's license rules. Subclip's Remotion layers run the same React code inside the editor.

## Pick a skill

- **Best Practices** ([remotion/skills/remotion-best-practices/SKILL.md](remotion/skills/remotion-best-practices/SKILL.md)): rules for writing Remotion code that renders the same on every frame.
- **Create** ([remotion/skills/remotion-create/SKILL.md](remotion/skills/remotion-create/SKILL.md)): start a new Remotion video project.
- **Captions** ([remotion/skills/remotion-captions/SKILL.md](remotion/skills/remotion-captions/SKILL.md)): captions and subtitles in Remotion.
- **Maps** ([remotion/skills/remotion-maps/SKILL.md](remotion/skills/remotion-maps/SKILL.md)): animated maps.
- **Elements** ([remotion/skills/remotion-elements/SKILL.md](remotion/skills/remotion-elements/SKILL.md)): reusable elements.
- **Multimedia** ([remotion/skills/remotion-multimedia/SKILL.md](remotion/skills/remotion-multimedia/SKILL.md)): video, audio and images inside compositions.
- **Markup** ([remotion/skills/remotion-markup/SKILL.md](remotion/skills/remotion-markup/SKILL.md)): markup and layout.
- **Render** ([remotion/skills/remotion-render/SKILL.md](remotion/skills/remotion-render/SKILL.md)): rendering videos.
- **Studio** ([remotion/skills/remotion-studio/SKILL.md](remotion/skills/remotion-studio/SKILL.md)): Remotion Studio.
- **Interactivity** ([remotion/skills/remotion-interactivity/SKILL.md](remotion/skills/remotion-interactivity/SKILL.md)): interactive player features.
- **Saas** ([remotion/skills/remotion-saas/SKILL.md](remotion/skills/remotion-saas/SKILL.md)): SaaS video templates.
- **Docs** ([remotion/skills/remotion-docs/SKILL.md](remotion/skills/remotion-docs/SKILL.md)): look up the Remotion docs.
- **Upgrade** ([remotion/skills/remotion-upgrade/SKILL.md](remotion/skills/remotion-upgrade/SKILL.md)): upgrade Remotion versions.
- **License** ([remotion/skills/remotion-license/SKILL.md](remotion/skills/remotion-license/SKILL.md)): when a company needs a Remotion license.

Open the skill that fits the job and follow it exactly. Ask the creator for anything it needs before you spend credits.

## In Subclip

Read [SUBCLIP.md](SUBCLIP.md). Inside the Subclip AI Editor, put Remotion code in a Remotion layer with `add_runtime_layer` and revise it with `read_layer_source` and `edit_layer_source`, following Subclip's `subclip-remotion-layer` skill. Use the Remotion CLI render steps only outside Subclip, with the creator's yes.

## Reference

Our test of these skills in Subclip: [one spoonful of honey takes 12 bees](examples/honey-bees-reference.mp4), 18 s with sound. Four Remotion layers written with the Best Practices rules (frame-driven springs, `interpolate` with bezier easing, no CSS animation): a spring title over a honeycomb, a 1/12 teaspoon count-up, 12 bees flying in beside a 2,000 km counter and route line, and a highlight sweep. Voice by Subclip local TTS, music by sonically_sound (CC BY 4.0). No AI model; 1 credit for the cloud render on the saver tier. [Contact sheet](examples/honey-bees-contact-sheet.jpg), [silent hero](preview.mp4).

Original skills: [remotion-dev/skills](https://github.com/remotion-dev/skills) by Remotion, license not stated, copied unchanged with credit.
