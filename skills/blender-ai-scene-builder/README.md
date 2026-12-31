Original skill by <a href="https://www.lunchbox3d.com/" rel="nofollow">Brandon Lerry</a> from <a href="https://brandonlerry.beehiiv.com/products/free-blender-bedroom-scene-prompts" rel="nofollow">Free Blender bedroom scene and prompts</a>, copied unchanged with credit.

# Blender AI scene builder: a guided Claude and Codex skill for Blender scenes

<!-- cli:start -->
> Install from your terminal: `npx @subclip/community-skills install blender-ai-scene-builder`
<!-- cli:end -->

A Blender AI skill for building a real, editable 3D scene with an agent instead of one prompt and a lucky render. It works in reviewed stages: a gray blockout and one camera, props at real scale, materials, daylight and night lighting, a slow camera push-in, then levitation or a full tornado vortex. Claude in Blender, Codex or any agent that can run Blender follows the same steps.

This is Brandon Lerry's AI Scene Builder, the skill he used in his video [I Tested GPT-6 Astra in Blender](https://www.youtube.com/watch?v=ZhdPQUFc2Ts) to build a late 1990s bedroom and turn it into a tornado. His skill, master prompt and stage prompts are copied unchanged into [lerry/](lerry/).

## What it does

- **Asks first, then builds small.** Three creative questions, then a blockout, one wide camera and one low resolution still before any detail work.
- **Props that hold up.** Models precise objects in Blender, uses Tripo or another image to 3D service only for organic props, and checks every asset at real scale.
- **Lighting you can trust.** Motivated window light, fixed exposure, separate day and night states that share one scene.
- **Animation with rules.** Staggered levitation with lift, float, fall and settle, and a layered vortex with hero objects, debris and particles.
- **Honest delivery.** Benchmarks a frame before a long render, writes resumable image sequences and hands over an editable scene.

## Install

In Subclip: **Skills > Add skill**, paste `https://github.com/subclip-app/community-video-editing-skills/tree/main/skills/blender-ai-scene-builder`. In Claude Code, Codex or Cursor: `npx @subclip/community-skills install blender-ai-scene-builder`. You need Blender installed.

## Try it

- "Use the Blender AI scene builder. Build the nostalgic bedroom, start with a blockout and one preview still."
- "Keep this scene and camera, but soften the daylight on the bed."
- "Add a slow doorway push-in, 6 seconds at 24 fps."
- "Build a vortex test with paper, smoke and a soccer ball."

## What is inside

- `SKILL.md`: the entry point. Points to his skill and explains the Subclip side.
- `SUBCLIP.md`: written by Subclip. Record the Blender viewport with the Subclip recorder, then cut, title and export in Subclip.
- `lerry/ai-scene-builder/`: his skill, unchanged: SKILL.md, five guides and two Blender helper scripts (blockout and scene audit). His bedroom reference render is in `examples/lerry/ai-scene-builder/assets/` (installed with `--with-examples`).
- `lerry/prompts/`: his master prompt and nine stage prompts, unchanged.
- `examples/`: his reference room and prop images, and our own test outputs.

The finished Blender and Unreal scenes (3 to 4 GB) are not included. Get them from his [resource page](https://brandonlerry.beehiiv.com/products/free-blender-bedroom-scene-prompts).

<!-- examples:start -->

## Examples

<p align="center"><img src="examples/lerry-reference-bedroom.jpg" alt="From the creator's kit: the finished bedroom render his skill uses as its visual target." width="720"><br><sub>From the creator's kit: the finished bedroom render his skill uses as its visual target.</sub></p>

<p align="center"><img src="examples/lerry-prop-soccer-ball.jpg" alt="From the creator's kit: a worn soccer ball prop image, made to turn into a 3D model with Tripo." width="720"><br><sub>From the creator's kit: a worn soccer ball prop image, made to turn into a 3D model with Tripo.</sub></p>

<p align="center"><img src="examples/lerry-prop-nightstand.jpg" alt="From the creator's kit: a nightstand prop image for image to 3D." width="720"><br><sub>From the creator's kit: a nightstand prop image for image to 3D.</sub></p>

<p align="center"><img src="examples/lerry-prop-mouse.jpg" alt="From the creator's kit: a beige computer mouse prop image for image to 3D." width="720"><br><sub>From the creator's kit: a beige computer mouse prop image for image to 3D.</sub></p>

<p align="center"><img src="examples/lerry-prop-baseball-trophy.jpg" alt="From the creator's kit: a baseball trophy prop image for image to 3D." height="480"><br><sub>From the creator's kit: a baseball trophy prop image for image to 3D.</sub></p>

<p align="center"><img src="examples/test-blockout.jpg" alt="Test output: the blockout from his create_blockout.py helper, run unchanged on Blender 5.3." width="720"><br><sub>Test output: the blockout from his create_blockout.py helper, run unchanged on Blender 5.3.</sub></p>

<p align="center"><img src="examples/test-furnished.jpg" alt="Test output: the bedroom furnished and lit with his guides, one Cycles preview still, generic posters." width="720"><br><sub>Test output: the bedroom furnished and lit with his guides, one Cycles preview still, generic posters.</sub></p>

<p align="center"><a href="examples/test-pushin.mp4"><img src="https://subclipweb.subclip.app/agent-skills/community-readme/blender-ai-scene-builder/test-pushin.gif?v=2" alt="Test output: slow doorway push-in with a glance toward the desk and TV, captured from the Blender viewport." width="480"></a><br><sub>Test output: slow doorway push-in with a glance toward the desk and TV, captured from the Blender viewport. <a href="examples/test-pushin.mp4">Play with sound</a></sub></p>

<p align="center"><a href="examples/test-vortex.mp4"><img src="https://subclipweb.subclip.app/agent-skills/community-readme/blender-ai-scene-builder/test-vortex.gif?v=2" alt="Test output: the vortex on his 10 s timing: form, orbit, freeze, release, settle. Keyed motion, not physics." width="480"></a><br><sub>Test output: the vortex on his 10 s timing: form, orbit, freeze, release, settle. Keyed motion, not physics. <a href="examples/test-vortex.mp4">Play with sound</a></sub></p>

<p align="center"><a href="examples/test-steps.mp4"><img src="https://subclipweb.subclip.app/agent-skills/community-readme/blender-ai-scene-builder/test-steps.gif?v=2" alt="Test output: the four stages in order, blockout to vortex, edited in Subclip." width="480"></a><br><sub>Test output: the four stages in order, blockout to vortex, edited in Subclip. <a href="examples/test-steps.mp4">Play with sound</a></sub></p>

<p align="center"><sub>Images named lerry- are from Brandon Lerry's free Blender bedroom kit. Our own test outputs made with his skill in Blender 5.3: viewport captures at 1280x720 and 24 fps, no rendered animation frames, edited in Subclip; silent.</sub></p>

<!-- examples:end -->
