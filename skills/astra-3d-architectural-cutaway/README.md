Original kit from [itsmarinasid.pages.dev](https://itsmarinasid.pages.dev/r/cruise-ship-playbook) by Marina Sidorenko ([@itsmarinasid](https://x.com/itsmarinasid)), MIT

# Astra cinematic 3D cutaway playbook

<!-- cli:start -->
> Install from your terminal: `npx @subclip/community-skills install astra-3d-architectural-cutaway`
<!-- cli:end -->

Cruise ship animation made with code: what's inside a cruise ship, shown as a cinematic 3D cutaway. The film opens on the whole ship at sea, an architectural section of the hull slides open, the camera travels through the pool deck, atrium, dining room, cabins, galley and engine room, and the section closes again. Give a coding agent a subject (a cruise ship, a skyscraper, an airliner, a submarine, a stadium) and the spaces you want to see; it builds the subject and every room on one level grid, choreographs the cutaway view, reviews real frames with you and renders the film, the soundtrack and an editable model. Good for architectural animation shorts and faceless YouTube channels, with no video credits and no AI video generator.

This is Marina Sidorenko's Cinematic 3D Cutaways playbook (Cruise Ship, v1.0), copied unchanged into [playbook/](playbook/), including the complete source of her demo film. Start with [playbook/START_HERE.md](playbook/START_HERE.md).

## Three ways to use it

- **Master prompt:** paste [playbook/MASTER_PROMPT.md](playbook/MASTER_PROMPT.md) into a coding agent. It stops at each checkpoint.
- **Five steps:** the prompts in [playbook/universal-prompts/](playbook/universal-prompts/), 01 to 05.
- **As a skill:** install this skill, or her [cutaway-animation-builder](playbook/skills/cutaway-animation-builder/SKILL.md) skill on its own, then ask for a cutaway animation.

Format notes: [playbook/format-guides/architectural_cutaway.md](playbook/format-guides/architectural_cutaway.md). Her film's prompt and source: [playbook/examples/whats-inside-a-cruise-ship/](playbook/examples/whats-inside-a-cruise-ship/).

## With Subclip

[SUBCLIP.md](SUBCLIP.md) (written by Subclip) shows how to render with her workflow and then finish in the Subclip AI Editor: import the clean master and the soundtrack, add the hook and room labels as captions, check frames and export. It also has our rebuild of her film, our own test and how close it came to her demo.

## The format this copies

- [Mildly Elsewhere](https://www.youtube.com/@MildlyElsewhere) on YouTube: the vertical cutaway channel her kit credits as its inspiration.
- [Marina's post with her film, What's Inside a Cruise Ship?](https://x.com/itsmarinasid/status/2134054515670184331): "286 MILLION views in just 3 months".

Links only. None of the channel's videos are hosted here.

## How it differs from nearby skills

- [astra-3d-cutaway-animation](../astra-3d-cutaway-animation/README.md): Marina's earlier playbook peels a street or object open layer by layer with a fixed side view. This one is an architectural section: a facade slides open on a large building or vehicle, the camera flies through the rooms inside on one level grid, and the section closes again. It also ships a full film's source.
- [whatif-3d-studio](../whatif-3d-studio/README.md): a narrated Blender Short with a house over a cut-open soil block and a fixed story shape. No sliding section or interior journey.
- [threejs-3d-scenes](../threejs-3d-scenes/README.md) and the blender skills ([blender-scene-from-code](../blender-scene-from-code/README.md), [blender-procedural-shot](../blender-procedural-shot/README.md)): tools for building 3D shots. This kit is a method on top: concepts, a level grid, section choreography, review gates and an honest record of what was tested.
- [zack-d-films-ai-video](../zack-d-films-ai-video/README.md) and [fern-animation-3d-documentary](../fern-animation-3d-documentary/README.md): cutaway shots made from AI stills and clips. This playbook draws every frame with code.
- [astra-3d-medical-animation](../astra-3d-medical-animation/README.md): Marina's playbook for 3D medical animation.
- [astra-3d-mechanical-exploded-view](../astra-3d-mechanical-exploded-view/README.md): Marina's mechanical watch playbook. A working mechanism comes apart in an exploded view, the camera flies between the layers to the gears, escapement and hairspring, and everything reassembles.

## Files

- `playbook/`: her full kit, unchanged: START_HERE, QUICK_START, MASTER_PROMPT, five universal prompts, the cutaway-animation-builder skill, the architectural cutaway guide, CREDITS, her MIT LICENSE, and her film's prompt, poster and full source (Objective-C++ and Metal renderer, C++ sound, build scripts).
- Left out: `playbook/examples/whats-inside-a-cruise-ship/source/scene/Voyage.glb`, her 41 MB editable model, too large for an install. Her `export.sh` writes it again byte for byte (we checked), or get it from her [original zip](https://itsmarinasid.pages.dev/r/cruise-ship-playbook).
- `SKILL.md`, `SUBCLIP.md`, `README.md`, `skill.yml`: ours. SKILL.md only points to her files.
- `our-test/`: our three.js scene and our sound script for the test.
- `examples/`: our test video and contact sheet, her demo film, and a side by side of both.

<!-- examples:start -->

## Examples

<p align="center"><a href="examples/cruise-ship-test.mp4"><img src="https://subclipweb.subclip.app/agent-skills/community-readme/astra-3d-architectural-cutaway/cruise-ship-test.gif?v=2" alt="Our run of the playbook: What's inside a cruise ship, 24 s, three.js, sound made in code, captions in Subclip. No AI model." height="480"></a><br><sub>Our run of the playbook: What's inside a cruise ship, 24 s, three.js, sound made in code, captions in Subclip. No AI model. <a href="examples/cruise-ship-test.mp4">Play with sound</a></sub></p>

<p align="center"><img src="examples/cruise-ship-test-sheet.jpg" alt="Our test, one frame per second: bow hook, facade slides open, pool, atrium, dining, suites, galley, engine room, closing. No AI model." width="720"><br><sub>Our test, one frame per second: bow hook, facade slides open, pool, atrium, dining, suites, galley, engine room, closing. No AI model.</sub></p>

<p align="center"><a href="examples/marina-whats-inside-a-cruise-ship.mp4"><img src="https://subclipweb.subclip.app/agent-skills/community-readme/astra-3d-architectural-cutaway/marina-whats-inside-a-cruise-ship.gif?v=2" alt="Marina Sidorenko's own film from this playbook, What's Inside a Cruise Ship?, Metal renderer from her source/ folder. No AI video model." height="480"></a><br><sub>Marina Sidorenko's own film from this playbook, What's Inside a Cruise Ship?, Metal renderer from her source/ folder. No AI video model. <a href="examples/marina-whats-inside-a-cruise-ship.mp4">Play with sound</a></sub></p>

<p align="center"><img src="examples/side-by-side.jpg" alt="Same moments, her film on top and our test below: hook, open section, atrium, dining room, engine room, ending. No AI model." width="720"><br><sub>Same moments, her film on top and our test below: hook, open section, atrium, dining room, engine room, ending. No AI model.</sub></p>

<p align="center"><sub>Our test run of the Cinematic 3D Cutaways playbook by Marina Sidorenko (@itsmarinasid), MIT, made by Subclip in three.js, and her own demo film, shared with credit from her post.</sub></p>

<!-- examples:end -->

## Credits

The playbook and the demo film are by Marina Sidorenko ([@itsmarinasid](https://x.com/itsmarinasid)), MIT, from [her page](https://itsmarinasid.pages.dev/r/cruise-ship-playbook). Her LICENSE is kept in [LICENSE](LICENSE) and in `playbook/LICENSE`. Our test, hero and cover were made by Subclip with three.js (MIT).
