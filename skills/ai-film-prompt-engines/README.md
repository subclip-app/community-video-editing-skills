Original skills by <a href="https://higgsfield.ai/@joeysnoisygroup" rel="nofollow">JOEY (@joeysnoisygroup)</a> from <a href="https://higgsfield.ai/@joeysnoisygroup/blogs/all-my-claude-skills-for-better-prompting" rel="nofollow">All My Claude Skills for Better Prompting</a>, copied unchanged with credit.

# AI film prompt engines: story bible, characters, Seedance, HappyWan and MAGI-2

<!-- cli:start -->
> Install from your terminal: `npx @subclip/community-skills install ai-film-prompt-engines`
<!-- cli:end -->

Eight prompt engines from a working filmmaker that turn plain story notes into prompts AI video models follow: a story bible that keeps your world consistent, character sheets and location plates, Seedance 2.5 prompts with timed actions and dialogue, HappyWan prompts for blockbuster action and VFX, MAGI-2 prompts for crowds and b-roll, a consistent character voice and motion transfer. Subclip runs Seedance 2.5, HappyWan and MAGI-2, so the prompts can be generated and cut in one project.

These are JOEY's skills from his Higgsfield post, copied unchanged into [joey/](joey/). His post explains when he uses each one.

## Skills in this pack

- **Story Bible Builder**: interviews you about your story world and writes one canon document (a story bible) that every later prompt follows.
- **Castkit v1**: character prompt engine: locked faces, outfits and full character sheets for image models.
- **Scenecraft v1**: scene plate prompt engine: photoreal locations, matching angles and edits to a plate.
- **Shotcaller v2**: Seedance prompt engine: timed actions, lens and camera settings, and dialogue for Seedance 2.0 and 2.5.
- **Happydirector v1**: HappyWan prompt engine for action, VFX and camera work: hard locks, timed shots and a list of what must not happen.
- **Magicut v1**: MAGI-2 prompt engine for multi-shot prompts, establishing shots, crowds and b-roll.
- **Voicesheet v1**: voice consistency: a voice and face reference clip so a character keeps the same voice.
- **Motiondojo v1**: motion transfer prompts that move the motion of a reference video onto new characters in a new world.

## Install

In Subclip: **Skills > Add skill**, paste `https://github.com/subclip-app/community-video-editing-skills/tree/main/skills/ai-film-prompt-engines`. In Claude Code, Codex or Cursor: `npx @subclip/community-skills install ai-film-prompt-engines`.

## Try it

- "Use Story Bible Builder. My world is a flooded city run by kids."
- "Use Shotcaller. Two strangers meet on a night train, 15 seconds, Seedance 2.5."
- "Use Happydirector. A car chase through a red sandstorm ends at a cliff."
- "Use Castkit. Build a character sheet for the lead from this photo."

## Our test run

We ran Shotcaller v2 on a new story, a street cook tossing noodles through a flame in the rain, and sent its prompt unchanged to Seedance 2.6 Flash in Subclip. The story, pre-prompt check and full prompt are in [TEST-RUN.md](TEST-RUN.md); the result is [examples/test-shotcaller-rain-wok.mp4](examples/test-shotcaller-rain-wok.mp4).

## What is inside

- `SKILL.md`: picks the right skill for the job and explains how to run it in Subclip.
- `SUBCLIP.md`: written by Subclip, the steps to generate, cut and export with the models the skills name.
- `TEST-RUN.md`: written by Subclip, our Shotcaller v2 test run with the full prompt.
- `joey/`: the eight skills, unchanged. Motiondojo came as a single SKILL.md file and sits in its own folder.

No API keys are needed inside Subclip, and the agent quotes credits before any generation.

<!-- examples:start -->

## Examples

<p align="center"><a href="examples/test-shotcaller-rain-wok.mp4"><img src="https://subclipweb.subclip.app/agent-skills/community-readme/ai-film-prompt-engines/test-shotcaller-rain-wok.gif?v=2" alt="Test output: a fresh story run through Shotcaller v2, its prompt on screen, then the 5 s shot from Seedance 2.6 Flash with its own sound." width="480"></a><br><sub>Test output: a fresh story run through Shotcaller v2, its prompt on screen, then the 5 s shot from Seedance 2.6 Flash with its own sound. <a href="examples/test-shotcaller-rain-wok.mp4">Play with sound</a></sub></p>

<p align="center"><img src="examples/test-shotcaller-contact-sheet.jpg" alt="Test output: one frame a second, from the story and pre-prompt check to the flame toss. Model: Seedance 2.6 Flash." width="720"><br><sub>Test output: one frame a second, from the story and pre-prompt check to the flame toss. Model: Seedance 2.6 Flash.</sub></p>

<p align="center"><sub>Our own test of JOEY's Shotcaller v2 on a new story: prompt written by the skill, one 720p shot from Seedance 2.6 Flash, edited in Subclip with a Subclip typing sound.</sub></p>

<!-- examples:end -->
