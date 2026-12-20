Original kit from [itsmarinasid.pages.dev](https://itsmarinasid.pages.dev/r/astra-anatomy-playbook) by Marina Sidorenko ([@itsmarinasid](https://x.com/itsmarinasid)), MIT

# Astra 3D medical animation playbook

<!-- cli:start -->
> Install from your terminal: `npx @subclip/community-skills install astra-3d-medical-animation`
<!-- cli:end -->

3D medical animation made with code: a beating heart animation, organs, blood flow or any process inside the body, researched from reliable medical sources and built on openly licensed anatomy. A coding agent writes a medical brief with a sourced claim for every caption, finds licensed anatomy meshes and checks their licenses, builds a short motion test, reviews it with you for looks and accuracy, then renders a clean master and a captioned version with credits. Good for anatomy animation shorts and faceless YouTube channels, with no video credits and no AI video generator.

This is Marina Sidorenko's Astra Anatomy Playbook, copied unchanged into [playbook/](playbook/). Start with [playbook/START_HERE.md](playbook/START_HERE.md).

## Three ways to use it

- **Master prompt:** paste [playbook/MASTER_PROMPT.md](playbook/MASTER_PROMPT.md) into a coding agent. It stops at each checkpoint.
- **Five steps:** the prompts in [playbook/universal-prompts/](playbook/universal-prompts/), 01 to 05.
- **As a skill:** install this skill, or her [anatomy-animation-builder](playbook/skills/anatomy-animation-builder/SKILL.md) skill on its own, then ask for an anatomy animation.

Guides: [anatomy assets and licensing](playbook/guides/anatomy_assets_and_licensing.md), [medical accuracy and visual QA](playbook/guides/medical_accuracy_and_visual_qa.md), [rendering and reproduction](playbook/guides/rendering_and_reproduction.md).

## With Subclip

[SUBCLIP.md](SUBCLIP.md) (written by Subclip) shows how to render with her workflow and then finish in the Subclip AI Editor: import the clean master, add sourced captions and labels, sound, frame checks and export. It also has our test and how close it came to her demo.

## The format this copies

- [Human Body Anatomy 3D (@HumanBodyAnatomy3D)](https://www.youtube.com/@HumanBodyAnatomy3D) on YouTube: 3D medical animation shorts. Marina's post gives "246M views. 35 videos."
- [Marina's post with her film, Your Heart During a Panic Attack](https://x.com/itsmarinasid/status/2132822820396683770).

Links only. None of their videos are hosted here.

## How it differs from nearby skills

- [anatomy](../anatomy/README.md) and [anatomy-reveal](../anatomy-reveal/README.md): despite the name, these are about objects and products (isometric technical figures, exploded product views), not the human body.
- [anime-anatomy](../anime-anatomy/README.md): muscles on a drawn anime athlete for gym reels, narrated, in 2D canvas. This playbook is realistic 3D organs from a medical atlas, with a sourced claim table.
- [threejs-3d-scenes](../threejs-3d-scenes/README.md) and the blender skills ([blender-scene-from-code](../blender-scene-from-code/README.md), [blender-explainer-shots](../blender-explainer-shots/README.md)): tools for building 3D shots. This kit adds the medical method: sources, licensed meshes, accuracy review and credits.
- [astra-3d-cutaway-animation](../astra-3d-cutaway-animation/README.md): Marina's sister playbook for 3D cutaways.
- [astra-3d-architectural-cutaway](../astra-3d-architectural-cutaway/README.md): Marina's cruise ship playbook, a cinematic cutaway where a section slides open and the camera travels through the rooms inside.
- [astra-3d-mechanical-exploded-view](../astra-3d-mechanical-exploded-view/README.md): Marina's mechanical watch playbook. A working mechanism comes apart in an exploded view, the camera flies between the layers to the gears, escapement and hairspring, and everything reassembles.

## Files

- `playbook/`: her full kit, unchanged: START_HERE, MASTER_PROMPT, five universal prompts, the anatomy-animation-builder skill, three guides, the heart demo prompt and production record, THIRD_PARTY_NOTICES and her MIT LICENSE.
- `SKILL.md`, `SUBCLIP.md`, `README.md`, `skill.yml`: ours. SKILL.md only points to her files.
- `our-test/`: our medical brief with sources and our three.js scene.
- `examples/`: our test video and its contact sheet.

## Medical disclaimer

The playbook, her film and our test are for education. They are not medical advice. If you have new chest pain or think you may be having a medical emergency, call your local emergency number.

<!-- examples:start -->

## Examples

<p align="center"><a href="examples/heart-workout-test.mp4"><img src="https://subclipweb.subclip.app/agent-skills/community-readme/astra-3d-medical-animation/heart-workout-test.gif?v=2" alt="Our run of the playbook: Your heart during a workout, 15 s, BodyParts3D heart in three.js, heartbeat made in code. No AI model." height="480"></a><br><sub>Our run of the playbook: Your heart during a workout, 15 s, BodyParts3D heart in three.js, heartbeat made in code. No AI model. <a href="examples/heart-workout-test.mp4">Play with sound</a></sub></p>

<p align="center"><img src="examples/heart-workout-test-sheet.jpg" alt="Our test, one frame per second: hook, faster beat, coronary arteries, cutaway, pulse coming down. No AI model." width="720"><br><sub>Our test, one frame per second: hook, faster beat, coronary arteries, cutaway, pulse coming down. No AI model.</sub></p>

<p align="center"><sub>Our test runs of the Astra Anatomy Playbook by Marina Sidorenko (@itsmarinasid), MIT. Anatomy: BodyParts3D, The Database Center for Life Science, CC BY 4.0, modified.</sub></p>

<!-- examples:end -->

## Credits

The playbook is by Marina Sidorenko ([@itsmarinasid](https://x.com/itsmarinasid)), MIT, from [her page](https://itsmarinasid.pages.dev/r/astra-anatomy-playbook). Her LICENSE is kept in [LICENSE](LICENSE) and in `playbook/LICENSE`. Our test, hero and cover were made by Subclip with three.js (MIT) and anatomy from BodyParts3D, © The Database Center for Life Science licensed under CC Attribution 4.0 International ([license](https://dbarchive.biosciencedbc.jp/en/bodyparts3d/lic.html)); the meshes were welded, smoothed, coloured, animated and clipped, see [our-test/MEDICAL_BRIEF.md](our-test/MEDICAL_BRIEF.md).
