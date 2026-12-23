Original skills by <a href="https://x.com/debayo_xx" rel="nofollow">Debayo (@debayo_xx)</a> from his <a href="https://claude.ai/artifact/9bCCBMHrpoZHvwuzfrmPB7" rel="nofollow">AI film skills hub</a>, copied unchanged with credit.

# AI filmmaking skills: make AI films that look directed

<!-- cli:start -->
> Install from your terminal: `npx @subclip/community-skills install ai-filmmaking-skills`
<!-- cli:end -->

Eight AI filmmaking skills that take an AI short film from one line of an idea to a final cut: a script you can really generate, characters and sets that stay the same from shot to shot, a shot list planned before you spend credits, AI actors with something to do, an honest check for AI slop, the sound and the edit. They work with any AI video model and run inside Subclip with Seedance 2.5, Kling 4.5, HappyWan and Veo 3.1.

These are Debayo's skills from his free hub, copied unchanged into [debayo/](debayo/). The [original post](https://x.com/debayo_xx/status/2135299326226124868) has his notes on how he uses them.

## Skills in this pack

- **Film Writer**: turns one line of an idea into a short film you can really generate: story spine, filmable scenes, a shot budget and the film sheet every later skill reads.
- **Cast Lock**: keeps the same face, body and clothes in every shot, with a prompt for each reference image.
- **Set Builder**: builds places that stay put when the camera turns round: a floor plan, a set lock and master, reverse, side and detail plates.
- **Shot Director**: plans the coverage before you spend a credit: a shot table, one full prompt per shot and a spending order.
- **Acting Coach**: gives characters something to do so the eyes stop looking dead, with a performance block to paste into the prompt.
- **Slop Check**: catches broken continuity and AI tells in your stills or clips, ranked by damage, with the cheapest fix for each.
- **Sound Room**: voice locks, a timed sound list, a music prompt and the moment to go quiet.
- **Final Cut**: turns a folder of clips into a film: best takes, a cut list and ways to hide glitches.

## Install

In Subclip: **Skills > Add skill**, paste `https://github.com/subclip-app/community-video-editing-skills/tree/main/skills/ai-filmmaking-skills`. In Claude Code, Codex or Cursor: `npx @subclip/community-skills install ai-filmmaking-skills`.

## Try it

- "Use Film Writer. A boy finds his late father's radio. 60 seconds."
- "Use Cast Lock on this film sheet. Make the lead look real."
- "Use Shot Director. Turn this scene into six shots for Seedance 2.5."
- "Use Slop Check on these clips. Be harsh."

## Our test run

We ran Film Writer, Shot Director and Acting Coach on a new idea, an old clockmaker listening to the last clock he will fix, and sent the shot prompt unchanged to Seedance 2.6 Flash in Subclip. Every step is in [TEST-RUN.md](TEST-RUN.md); the result is [examples/test-shot-director-last-tick.mp4](examples/test-shot-director-last-tick.mp4).

## What is inside

- `SKILL.md`: picks the right skill for the job and explains how to run it in Subclip.
- `SUBCLIP.md`: written by Subclip, the steps to generate, cut and export with the models the skills name.
- `TEST-RUN.md`: written by Subclip, our test run with the spine, locks, shot table and prompt.
- `debayo/`: the eight skills, unchanged.

No API keys are needed inside Subclip, and the agent quotes credits before any generation.

<!-- examples:start -->

## Examples

<p align="center"><a href="examples/test-shot-director-last-tick.mp4"><img src="https://subclipweb.subclip.app/agent-skills/community-readme/ai-filmmaking-skills/test-shot-director-last-tick.gif?v=2" alt="Test output: a new idea through Film Writer, Shot Director and Acting Coach, the prompt on screen, then the Seedance 2.6 Flash shot." width="480"></a><br><sub>Test output: a new idea through Film Writer, Shot Director and Acting Coach, the prompt on screen, then the Seedance 2.6 Flash shot. <a href="examples/test-shot-director-last-tick.mp4">Play with sound</a></sub></p>

<p align="center"><img src="examples/test-shot-director-contact-sheet.jpg" alt="Test output: one frame a second, from the spine and shot prompt to the clock at his ear. Model: Seedance 2.6 Flash." width="720"><br><sub>Test output: one frame a second, from the spine and shot prompt to the clock at his ear. Model: Seedance 2.6 Flash.</sub></p>

<p align="center"><sub>Our own test of Debayo's Film Writer, Shot Director and Acting Coach on a new idea: one 720p shot from Seedance 2.6 Flash, edited in Subclip with a Subclip typing sound.</sub></p>

<!-- examples:end -->
