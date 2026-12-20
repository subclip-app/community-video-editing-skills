Original kit from [itsmarinasid.pages.dev](https://itsmarinasid.pages.dev/r/mechanical-watch-playbook) by Marina Sidorenko ([@itsmarinasid](https://x.com/itsmarinasid)), MIT

# Astra mechanical watch exploded view playbook

<!-- cli:start -->
> Install from your terminal: `npx @subclip/community-skills install astra-3d-mechanical-exploded-view`
<!-- cli:end -->

How does a mechanical watch work? This kit answers it with an exploded view animation made with code: the watch comes apart in mid-air, the camera flies inside a watch past the gear train, the escapement and the hairspring while they keep moving with real gear ratios, and everything reassembles. Give a coding agent a mechanism (a watch, a gearbox, a lock, a camera shutter) and the 3D models you are allowed to use; it builds the working mechanism first, choreographs the exploded view and the camera flight, checks every frame for clipping, reviews real frames with you and renders the film, the soundtrack and an editable model. Good for gear animation, mechanical animation and 3D product animation shorts, with no video credits and no AI video generator.

This is Marina Sidorenko's Mechanical Watch, Exploded View playbook (v1.0), copied unchanged into [playbook/](playbook/), including the source of her demo film. Two large files are left out (see Files). Start with [playbook/START_HERE.md](playbook/START_HERE.md).

## Three ways to use it

- **Master prompt:** paste [playbook/MASTER_PROMPT.md](playbook/MASTER_PROMPT.md) into a coding agent. It stops at each checkpoint.
- **Five steps:** the prompts in [playbook/universal-prompts/](playbook/universal-prompts/), 01 to 05.
- **As a skill:** install this skill, or her [mechanical-animation-builder](playbook/skills/mechanical-animation-builder/SKILL.md) skill on its own, then ask for a mechanical animation.

Format notes: [playbook/format-guides/mechanical_exploded_view.md](playbook/format-guides/mechanical_exploded_view.md). Her film's prompts and source: [playbook/examples/inside-the-watch/](playbook/examples/inside-the-watch/).

## With Subclip

[SUBCLIP.md](SUBCLIP.md) (written by Subclip) shows how to render with her workflow and then finish in the Subclip AI Editor: import the clean master and the soundtrack, add the hook and part labels as captions, check frames and export. It also has our rebuild of her film, our own test and how close it came to her demo.

## The format this copies

- [Simple Motions](https://www.youtube.com/@Simple.Motions) on YouTube: the short mechanism channel her kit credits as its inspiration.
- [Marina's post with her film](https://x.com/itsmarinasid/status/2134442008374550762): her film next to a second model's run of the same prompts, "you can literally start a 3d animation channel without buying any video credits now".

Links only. None of the channel's videos are hosted here.

## How it differs from nearby skills

- [astra-3d-architectural-cutaway](../astra-3d-architectural-cutaway/README.md): Marina's cruise ship playbook. A section of a building or vehicle slides open and the camera travels through rooms. This one takes a working mechanism apart into layers, keeps it moving with real gear ratios and reassembles it.
- [astra-3d-cutaway-animation](../astra-3d-cutaway-animation/README.md): Marina's earlier playbook peels a street or object open layer by layer from a fixed side view. No working mechanism or camera flight inside.
- [astra-3d-medical-animation](../astra-3d-medical-animation/README.md): Marina's playbook for 3D medical animation.
- [anatomy](../anatomy/README.md) and [anatomy-reveal](../anatomy-reveal/README.md): isometric technical figures and exploded product views as drawings. This kit is a 3D film with a camera that flies through the parts while they move.
- [threejs-3d-scenes](../threejs-3d-scenes/README.md) and the blender skills ([blender-scene-from-code](../blender-scene-from-code/README.md), [blender-procedural-shot](../blender-procedural-shot/README.md)): tools for building 3D shots. This kit is a method on top: licensed assets, couplings and ratios, exploded-view choreography, a clearance check, review gates and an honest record of what was tested.

## Files

- `playbook/`: her kit, unchanged: START_HERE, QUICK_START, MASTER_PROMPT, five universal prompts, the mechanical-animation-builder skill, the mechanical exploded view guide, CREDITS, her LICENSE, and her film's prompts, poster, contact sheet and source (Objective-C++, C++ and Metal renderer, Python sound, build scripts), with one MIT file from OlegG90/watch-simulator and its license.
- Left out, too large for an install:
  - `playbook/examples/inside-the-watch/source/v2/movement_v2.glb`, her 19.7 MB editable model. Her `v2/export.py` writes it again byte for byte (we checked), or get it from her [original zip](https://itsmarinasid.pages.dev/r/mechanical-watch-playbook).
  - `playbook/examples/inside-the-watch/source/assets/watch/skeleton-watch.glb`, 1.6 MB, "Skeleton Watch" by [vinish.dev](https://vinish.dev/free-3d-models/), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Her build reads it and her scripts do not create it; get it from her original zip or vinish.dev. Her film and her model contain adapted parts of it, so share them with that credit.
- `SKILL.md`, `SUBCLIP.md`, `README.md`, `skill.yml`: ours. SKILL.md only points to her files.
- `our-test/`: our three.js scene and our sound script for the test.
- `examples/`: our test video and contact sheet, the video from her post, and a side by side of both.

<!-- examples:start -->

## Examples

<p align="center"><a href="examples/mechanical-watch-test.mp4"><img src="https://subclipweb.subclip.app/agent-skills/community-readme/astra-3d-mechanical-exploded-view/mechanical-watch-test.gif?v=2" alt="Our run of the playbook: how a mechanical watch works, 14 s exploded view, three.js, sound made in code, labels in Subclip. No AI model." height="480"></a><br><sub>Our run of the playbook: how a mechanical watch works, 14 s exploded view, three.js, sound made in code, labels in Subclip. No AI model. <a href="examples/mechanical-watch-test.mp4">Play with sound</a></sub></p>

<p align="center"><img src="examples/mechanical-watch-test-sheet.jpg" alt="Our test, one frame per second: closed watch, crystal lifts, exploded stack, gear train, escapement, hairspring, reassembly. No AI model." width="720"><br><sub>Our test, one frame per second: closed watch, crystal lifts, exploded stack, gear train, escapement, hairspring, reassembly. No AI model.</sub></p>

<p align="center"><a href="examples/marina-inside-the-watch.mp4"><img src="https://subclipweb.subclip.app/agent-skills/community-readme/astra-3d-mechanical-exploded-view/marina-inside-the-watch.gif?v=2" alt="Marina Sidorenko's post: her kit's film by GPT-6.3 Astra (right) beside a Claude Fable 5.2 run of the same prompts. No AI video model." width="480"></a><br><sub>Marina Sidorenko's post: her kit's film by GPT-6.3 Astra (right) beside a Claude Fable 5.2 run of the same prompts. No AI video model. <a href="examples/marina-inside-the-watch.mp4">Play with sound</a></sub></p>

<p align="center"><img src="examples/side-by-side.jpg" alt="Same moments, her film on top and our test below: hook, exploded stack, balance, gear train, escapement, hairspring, ending. No AI model." width="720"><br><sub>Same moments, her film on top and our test below: hook, exploded stack, balance, gear train, escapement, hairspring, ending. No AI model.</sub></p>

<p align="center"><sub>Our test run of the Mechanical Watch, Exploded View playbook by Marina Sidorenko (@itsmarinasid), MIT, made by Subclip in three.js, and her own post video, shared with credit.</sub></p>

<!-- examples:end -->

## Credits

The playbook and the demo film are by Marina Sidorenko ([@itsmarinasid](https://x.com/itsmarinasid)), MIT, from [her page](https://itsmarinasid.pages.dev/r/mechanical-watch-playbook). Her LICENSE is kept in [LICENSE](LICENSE) and in `playbook/LICENSE`. Her film uses "Skeleton Watch" by vinish.dev (https://vinish.dev/free-3d-models/), CC BY 4.0, modified, and one file of OlegG90/watch-simulator, MIT. Our test, hero and cover were made by Subclip with three.js (MIT) and do not use the Skeleton Watch model.
