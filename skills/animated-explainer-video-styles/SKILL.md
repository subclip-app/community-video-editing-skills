---
name: animated-explainer-video-styles
description: Make an animated explainer video in the look of a famous YouTube channel (Branch Education 3D cutaways, Kurzgesagt, Vox, Fern, 3Blue1Brown and about 130 more) drawn entirely in Three.js and Canvas code, by following the doorlessai explainer-video skill. Use when someone wants a 3D animation video, a Branch Education or Kurzgesagt style explainer, a Vox style video, an educational animation or a faceless YouTube channel Short made with code instead of an AI video generator, then voiced, captioned and exported in Subclip.
---

# Animated explainer video styles

This skill is the doorlessai explainer-video skill (MIT, by Crazy Mei and the doorlessai team, shared by Avery, @AveryRunsAI), kept unchanged in [explainer-video/](explainer-video/). Follow its workflow exactly. This page only says where to start and how to finish the film in Subclip.

## Start here

1. Read [explainer-video/skills/explainer-video/SKILL.md](explainer-video/skills/explainer-video/SKILL.md). It is the method: pick a style and aspect, write a retention-first script and shot plan, author one deterministic scene in code, pass the readcheck gate, render.
2. Get the engine. The author's SKILL.md step 1 clones the full repository into `$HOME/.cache/doorlessai/explainer-video` and runs `npm install` there. Use that clone as `$EXPLAINER_ROOT`: it holds the demo scene of every style and the render tools. This folder keeps the text of the method, the engine source and four demos (see README), not the full 200 MB repository.
3. Pick the look in [explainer-video/styles/INDEX.md](explainer-video/styles/INDEX.md), then read that style's `STYLE.md` and open its `demo/index.html` in `$EXPLAINER_ROOT` as the quality bar. Styles can be mixed in one film, for example Branch Education 3D shots with Kurzgesagt storytelling.
4. Read [explainer-video/skills/explainer-video/references/director-playbook.md](explainer-video/skills/explainer-video/references/director-playbook.md) and [retention-hooks.md](explainer-video/skills/explainer-video/references/retention-hooks.md) before writing the script.
5. Keep the author's rules: every frame depends only on time `t`, no `Math.random()`, text through `st.drawText` so readcheck can see it, `readcheck.mjs --aspect both` (or the aspect you deliver) must pass before the render.

## Finish in Subclip

Read [SUBCLIP.md](SUBCLIP.md). In short: write the script, make the voice in Subclip (local voice, no credits), read the word times, set the shot windows of the scene from them, render a clean master with the author's `render-video.mjs` (no text baked in that captions will cover), bring the master into a Subclip project with `import_external_media`, add captions, music and sound effects, check frames, export.

## Reference

- `examples/jet-engine-explainer-test.mp4`: our own 20 s run, a Branch Education style 3D explainer of a jet engine, built on the author's runtime, finished in Subclip. Scene source: [our-test/index.html](our-test/index.html).
- `examples/jet-engine-explainer-test-sheet.jpg`: our test, one frame per second.
- `examples/avery-branch-education-style-post-example.mp4`: the video from Avery's post, shared with credit.
- `examples/side-by-side.jpg`: the video from Avery's post above, our test below.

Original skill: [doorlessai/explainer-video](https://github.com/doorlessai/explainer-video) (MIT). Post: [x.com/AveryRunsAI/status/2133965509108301944](https://x.com/AveryRunsAI/status/2133965509108301944)
