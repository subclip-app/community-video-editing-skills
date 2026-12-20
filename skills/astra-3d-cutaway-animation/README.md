Original kit from [itsmarinasid.pages.dev](https://itsmarinasid.pages.dev/follow/astra-animation-playbook?post=2132543058805744101) by Marina Sidorenko ([@itsmarinasid](https://x.com/itsmarinasid)), MIT

# Astra 3D cutaway animation playbook

<!-- cli:start -->
> Install from your terminal: `npx @subclip/community-skills install astra-3d-cutaway-animation`
<!-- cli:end -->

3D cutaway animation made with code: open an ordinary thing (a street, a building, a machine, an animal) and reveal what is inside, one layer at a time. Give a coding agent a few reference clips and a subject; it studies the style, writes a spec, builds a short motion test in code, improves it with you and renders the full cross section video. Good for how things work shorts and faceless YouTube channels, with no video credits and no AI video generator: every frame is drawn by code you can edit (Blender Python, three.js animation, canvas or SVG).

This is Marina Sidorenko's Astra Animation Playbook, copied unchanged into [playbook/](playbook/). Start with [playbook/START_HERE.md](playbook/START_HERE.md).

## Three ways to use it

- **Master prompt:** paste [playbook/MASTER_PROMPT.md](playbook/MASTER_PROMPT.md) into a coding agent. It stops at each checkpoint.
- **Five steps:** the prompts in [playbook/universal-prompts/](playbook/universal-prompts/), 01 to 05.
- **As a skill:** install this skill, or her [animation-builder](playbook/skills/animation-builder/SKILL.md) skill on its own, then ask for an animation.

Format tips for cutaways: [playbook/format-guides/3d_cutaway.md](playbook/format-guides/3d_cutaway.md).

## With Subclip

[SUBCLIP.md](SUBCLIP.md) (written by Subclip) shows how to render with her workflow and then finish in the Subclip AI Editor: import the render, add titles, captions and sound, check frames and export. It also has our test and how close it came to her demo.

## The format this copies

- [You Made It (@youmadeit3d)](https://www.youtube.com/@youmadeit3d) on YouTube: everyday things cut open in 3D. Marina's post gives "131M views. only 32 videos".
- [Marina's post with her Under the Street demo](https://x.com/itsmarinasid/status/2132543058805744101).

Links only. None of their videos are hosted here.

## How it differs from nearby skills

- [whatif-3d-studio](../whatif-3d-studio/README.md): a narrated 60 to 75 s Blender Short with a house over a cut-open soil block and a fixed story shape. This playbook has no fixed story or renderer; it learns the look from your reference clips and lets the agent pick the tool.
- [zack-d-films-ai-video](../zack-d-films-ai-video/README.md) and [fern-animation-3d-documentary](../fern-animation-3d-documentary/README.md): also show cutaway shots, but from AI stills and clips, or inside a documentary format.
- [threejs-3d-scenes](../threejs-3d-scenes/README.md) and the blender skills ([blender-scene-from-code](../blender-scene-from-code/README.md), [blender-procedural-shot](../blender-procedural-shot/README.md)): tools for building 3D shots. This kit is a method on top: reference analysis, a motion test, review rounds with gates and an honest record of what was tested.
- [astra-3d-medical-animation](../astra-3d-medical-animation/README.md): Marina's sister playbook for 3D medical animation.
- [astra-3d-architectural-cutaway](../astra-3d-architectural-cutaway/README.md): Marina's cruise ship playbook. A facade slides open on a large building or vehicle and the camera flies through the rooms inside, instead of peeling layers from a side view.
- [astra-3d-mechanical-exploded-view](../astra-3d-mechanical-exploded-view/README.md): Marina's mechanical watch playbook. A working mechanism comes apart in an exploded view, the camera flies between the layers to the gears, escapement and hairspring, and everything reassembles.

## Files

- `playbook/`: her full kit, unchanged: START_HERE, QUICK_START, MASTER_PROMPT, five universal prompts, the animation-builder skill, the 3D cutaway format guide, the Under the Street prompts and her MIT LICENSE.
- `SKILL.md`, `SUBCLIP.md`, `README.md`, `skill.yml`: ours. SKILL.md only points to her files.
- `our-test/scene.html`: our three.js scene for the test.
- `examples/`: our test video and its contact sheet.

<!-- examples:start -->

## Examples

<p align="center"><a href="examples/under-the-street-test.mp4"><img src="https://subclipweb.subclip.app/agent-skills/community-readme/astra-3d-cutaway-animation/under-the-street-test.gif?v=2" alt="Our run of the playbook: What's under this street, 14.5 s, three.js, sound made in code, two review rounds. No AI model." height="480"></a><br><sub>Our run of the playbook: What's under this street, 14.5 s, three.js, sound made in code, two review rounds. No AI model. <a href="examples/under-the-street-test.mp4">Play with sound</a></sub></p>

<p align="center"><img src="examples/under-the-street-test-sheet.jpg" alt="Our test, one frame per second: street hook, water main, cables, storm drain, subway, wide view. No AI model." width="720"><br><sub>Our test, one frame per second: street hook, water main, cables, storm drain, subway, wide view. No AI model.</sub></p>

<p align="center"><sub>Our test runs of the Astra Animation Playbook by Marina Sidorenko (@itsmarinasid), MIT. Scene and sound made by Subclip in three.js.</sub></p>

<!-- examples:end -->

## Credits

The playbook is by Marina Sidorenko ([@itsmarinasid](https://x.com/itsmarinasid)), MIT, from [her page](https://itsmarinasid.pages.dev/follow/astra-animation-playbook?post=2132543058805744101). Her LICENSE is kept in [LICENSE](LICENSE) and in `playbook/LICENSE`. Our test, hero and cover were made by Subclip with three.js (MIT).
