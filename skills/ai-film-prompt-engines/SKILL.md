---
name: ai-film-prompt-engines
description: Prompt engines for AI film by JOEY: Story Bible Builder, Castkit, Scenecraft, Shotcaller v2 for Seedance 2.5, Happydirector for HappyWan, Magicut for MAGI-2, Voicesheet and Motiondojo. Use when someone wants a story bible, a character sheet or consistent character prompts, location plates, Seedance prompts, HappyWan or MAGI-2 prompts for action, VFX, crowds or b-roll, a consistent character voice, or motion transfer from a reference video.
---

# AI film prompt engines

JOEY's eight prompt engines, copied unchanged in [joey/](joey/). Each one is built for one model or one job, so pick by the model you will render with.

## Pick a skill

- **Story Bible Builder** ([joey/story-bible-builder/SKILL.md](joey/story-bible-builder/SKILL.md)): interviews you about your story world and writes one canon document (a story bible) that every later prompt follows.
- **Castkit v1** ([joey/castkit-v1/SKILL.md](joey/castkit-v1/SKILL.md)): character prompt engine: locked faces, outfits and full character sheets for image models.
- **Scenecraft v1** ([joey/scenecraft-v1/SKILL.md](joey/scenecraft-v1/SKILL.md)): scene plate prompt engine: photoreal locations, matching angles and edits to a plate.
- **Shotcaller v2** ([joey/shotcaller-v2/SKILL.md](joey/shotcaller-v2/SKILL.md)): Seedance prompt engine: timed actions, lens and camera settings, and dialogue for Seedance 2.0 and 2.5.
- **Happydirector v1** ([joey/happydirector-v1/SKILL.md](joey/happydirector-v1/SKILL.md)): HappyWan prompt engine for action, VFX and camera work: hard locks, timed shots and a list of what must not happen.
- **Magicut v1** ([joey/magicut-v1/SKILL.md](joey/magicut-v1/SKILL.md)): MAGI-2 prompt engine for multi-shot prompts, establishing shots, crowds and b-roll.
- **Voicesheet v1** ([joey/voicesheet-v1/SKILL.md](joey/voicesheet-v1/SKILL.md)): voice consistency: a voice and face reference clip so a character keeps the same voice.
- **Motiondojo v1** ([joey/motiondojo-v1/SKILL.md](joey/motiondojo-v1/SKILL.md)): motion transfer prompts that move the motion of a reference video onto new characters in a new world.

Open the skill that fits the job and follow it exactly. Ask the creator for anything it needs before you spend credits.

## In Subclip

Read [SUBCLIP.md](SUBCLIP.md). Subclip runs Seedance 2.5, HappyWan and MAGI-2 directly, so the prompts these engines write can be generated in the same project. Motiondojo writes for Higgsfield Genjutsu, which Subclip does not offer: use its prompts with a video model that takes a motion reference video, and say so.

## Reference

Our own test run of Shotcaller v2 on a new story (a street cook tossing noodles through a flame in the rain): the story, pre-prompt check and full prompt are in [TEST-RUN.md](TEST-RUN.md); the edited result with the prompt on screen and the 5 s Seedance 2.6 Flash shot is [examples/test-shotcaller-rain-wok.mp4](examples/test-shotcaller-rain-wok.mp4). Use it as a model of the output, not as a story to copy.

Original skills: [All My Claude Skills for Better Prompting](https://higgsfield.ai/@joeysnoisygroup/blogs/all-my-claude-skills-for-better-prompting) by JOEY ([@joeysnoisygroup](https://higgsfield.ai/@joeysnoisygroup)), license not stated, copied unchanged with credit.
