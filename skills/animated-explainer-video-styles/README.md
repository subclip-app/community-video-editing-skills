Original skill: [doorlessai/explainer-video](https://github.com/doorlessai/explainer-video) by Crazy Mei ([@CrazyKaomei](https://github.com/kaomei)) and doorlessai, shared by Avery ([@AveryRunsAI](https://x.com/AveryRunsAI)), MIT

# Animated explainer video styles (Branch Education, Kurzgesagt, Vox in code)

<!-- cli:start -->
> Install from your terminal: `npx @subclip/community-skills install animated-explainer-video-styles`
<!-- cli:end -->

Make an animated explainer video in the look of a famous YouTube channel, drawn entirely in code. Pick one of 132 styles (Branch Education 3D cutaways, Kurzgesagt flat vector science, Vox editorial, fern 3D documentary, 3Blue1Brown math, maps, data stories, developer launches, Shorts) or mix several in one film, for example Branch Education's 3D animation with Kurzgesagt's storytelling. A coding agent writes one Three.js and Canvas scene per film, checks every frame for clipped or colliding text and renders a 1080p video in 16:9 or 9:16. No AI video generator and no video credits: a good fit for a faceless YouTube channel, educational animation, 3D animation videos and Shorts.

This is the doorlessai explainer-video skill, copied unchanged into [explainer-video/](explainer-video/): the method, the director playbook, the engine source and the style catalogue. Start with [explainer-video/skills/explainer-video/SKILL.md](explainer-video/skills/explainer-video/SKILL.md).

## How it works

1. **Pick a style.** [explainer-video/styles/INDEX.md](explainer-video/styles/INDEX.md) lists all 132 templates in 8 groups; each style has a `STYLE.md` with its palette, light, type and shot plan.
2. **Write the hook and shot plan.** A visual paradox or a stark number in the first 3.5 s, a new focal state every 3.5 to 5 s ([retention-hooks.md](explainer-video/skills/explainer-video/references/retention-hooks.md), [director-playbook.md](explainer-video/skills/explainer-video/references/director-playbook.md)).
3. **Write the scene in code.** One HTML file on the engine's runtime: real 3D light and shadows, every frame a function of time.
4. **Readcheck, then render.** The engine checks text at frame edges and overlaps in both aspects, then renders the MP4.

## With Subclip

[SUBCLIP.md](SUBCLIP.md) (written by Subclip) shows the whole run with the Subclip AI Editor: the voice first (local, no credits), word times from a local transcription, shot windows set from those times, a clean master rendered by the author's engine, then captions, a suspense bed and whooshes, frame checks and export in Subclip. It also has our test and how close it came to the video in Avery's post.

## The format this copies

- [Avery's post](https://x.com/AveryRunsAI/status/2133965509108301944): "I just recreated Branchedu's 2.7M channel and signature style entirely with CODE", 132 animation styles, 3.5K GitHub stars, no paid APIs, styles mixed in one video (about 22K views when we checked). His earlier article on the skill: [Video Generation now Costs $0](https://x.com/AveryRunsAI/status/2129862667384897708).
- [doorlessai/explainer-video on GitHub](https://github.com/doorlessai/explainer-video) (about 3.9K stars) and its [live style gallery](https://doorlessai.github.io/explainer-video/).
- The channels the post names, with subscriber counts from the repo's catalogue: [Branch Education](https://www.youtube.com/@BranchEducation) (2.7M in the post, 2.78M in the catalogue), [Kurzgesagt](https://www.youtube.com/@kurzgesagt) (25.9M), [Vox](https://www.youtube.com/@Vox) (12.7M), [fern](https://www.youtube.com/@fern-tv) (5.77M) and [3Blue1Brown](https://www.youtube.com/@3blue1brown) (8.83M).

Links only. None of the channels' videos are hosted here; the one creator video in examples/ is the clip from Avery's post, shared with credit.

## How it differs from nearby skills

- [vox-explainer](../vox-explainer/README.md), [vox-director](../vox-director/README.md) and [vox-map-animation](../vox-map-animation/README.md): one look each (Vox paper collage and maps). This skill is a catalogue of 132 channel looks on one engine, with Branch Education style 3D as its headline.
- [fern-animation-3d-documentary](../fern-animation-3d-documentary/README.md) and [zack-d-films-ai-video](../zack-d-films-ai-video/README.md): 3D documentary looks made from AI stills and clips. Here every frame is drawn by code.
- [video-explainer](../video-explainer/README.md), [explainer-reel-studio](../explainer-reel-studio/README.md) and [science-shorts-studio](../science-shorts-studio/README.md): one explainer format each, built from Subclip layers. This skill renders its own film from a Three.js scene, then finishes in Subclip.
- [threejs-3d-scenes](../threejs-3d-scenes/README.md), [blender-explainer-shots](../blender-explainer-shots/README.md) and the other blender skills: tools for 3D shots. This one adds channel styles, a retention playbook and an automatic text check on top.
- [astra-3d-architectural-cutaway](../astra-3d-architectural-cutaway/README.md) and [paper-cut-motion](../paper-cut-motion/README.md): a single cutaway format and a single paper look.
- [stickman-video-director](../stickman-video-director/README.md): an earlier skill by the same author, for stick figure films.

## Files

- `explainer-video/`: the author's files, unchanged: AGENTS.md, README, LICENSE, package files, the agent plugin and MCP config, docs/ARCHITECTURE, CHANGELOG and CONTRIBUTING, the whole `core/` engine (runtime, render, readcheck, audio, MCP studio), the `skills/explainer-video/` skill with its references and script, `styles/INDEX.md` and the `STYLE.md` of all 132 styles, and the full demo (`style.json` and `demo/index.html`) of the four styles the post names: branch-hardware-3d, kurzgesagt-cosmos, fern-3d-crime-room and llm-transformer-3d (3Blue1Brown).
- Left upstream: the other 128 style demos (the Vox demo alone is 1.6 MB, over the 1 MB install limit) and `docs/` with its cards, trailer and gallery (about 200 MB in all). The installer allows 400 files and 8 MB per skill. The author's own SKILL.md clones the full repository into `$HOME/.cache/doorlessai/explainer-video` the first time it runs, so nothing is missing when the skill is used.
- `SKILL.md`, `SUBCLIP.md`, `README.md`, `skill.yml`: ours. SKILL.md only points to the author's files.
- `our-test/index.html`: our jet engine scene on the author's runtime.
- `examples/`: our test video and contact sheet, the video from Avery's post, and a side by side of both.

<!-- examples:start -->

## Examples

<p align="center"><a href="examples/jet-engine-explainer-test.mp4"><img src="https://subclipweb.subclip.app/agent-skills/community-readme/animated-explainer-video-styles/jet-engine-explainer-test.gif?v=2" alt="Our run of the skill: why a jet engine costs 35 million dollars, Branch Education style, 20 s, three.js, local voice. No AI video model." height="480"></a><br><sub>Our run of the skill: why a jet engine costs 35 million dollars, Branch Education style, 20 s, three.js, local voice. No AI video model. <a href="examples/jet-engine-explainer-test.mp4">Play with sound</a></sub></p>

<p align="center"><img src="examples/jet-engine-explainer-test-sheet.jpg" alt="Our test, one frame per second: hook, cash pile, cutaway with labels, hot turbine, single crystal blade, pull back. No AI model." width="720"><br><sub>Our test, one frame per second: hook, cash pile, cutaway with labels, hot turbine, single crystal blade, pull back. No AI model.</sub></p>

<p align="center"><a href="examples/avery-branch-education-style-post-example.mp4"><img src="https://subclipweb.subclip.app/agent-skills/community-readme/animated-explainer-video-styles/avery-branch-education-style-post-example.gif?v=2" alt="The video in Avery's post about the skill (22K views): the most expensive machine, Branch Education style, with captions." height="480"></a><br><sub>The video in Avery's post about the skill (22K views): the most expensive machine, Branch Education style, with captions. <a href="examples/avery-branch-education-style-post-example.mp4">Play with sound</a></sub></p>

<p align="center"><img src="examples/side-by-side.jpg" alt="The video from Avery's post on top, our test below: hook object, price over cash, cutaway, labels and bubble, closing wide." width="720"><br><sub>The video from Avery's post on top, our test below: hook object, price over cash, cutaway, labels and bubble, closing wide.</sub></p>

<p align="center"><sub>Our test, hero and cover were made by Subclip with the explainer-video runtime (three.js, MIT) and a local voice. The video from Avery's post is by Avery (@AveryRunsAI) and doorlessai, shared with credit.</sub></p>

<!-- examples:end -->

## Credits

The skill, engine and styles are by Crazy Mei ([@CrazyKaomei](https://github.com/kaomei)) and doorlessai, MIT; the post and its video are by Avery ([@AveryRunsAI](https://x.com/AveryRunsAI)). The LICENSE is kept in [LICENSE](LICENSE) and in `explainer-video/LICENSE`. Our test, hero and cover were made by Subclip with the explainer-video runtime and three.js (MIT). Music in our test: "Tense Cinematic Background" by ViraMiller, CC BY 4.0, from Freesound.
