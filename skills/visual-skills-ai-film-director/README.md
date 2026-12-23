Original skills by <a href="https://github.com/smixs" rel="nofollow">Serge Shima (smixs)</a>: <a href="https://github.com/smixs/visual-skills" rel="nofollow">smixs/visual-skills</a>, CC BY 4.0, copied unchanged with credit.

# AI film director skills: cinematic prompts for every model

<!-- cli:start -->
> Install from your terminal: `npx @subclip/community-skills install visual-skills-ai-film-director`
<!-- cli:end -->

Two skills that make AI video look directed: the video skill plans the drama first (blocking, eyelines, montage in the tradition of Walter Murch) and then writes the prompt in the exact syntax each model expects, for Seedance 2.5, Kling, Veo 3.1 and more; the image skill art directs stills, character continuity and storyboard keyframes for Nano Banana and GPT Image. Subclip runs all of these models.

This is Serge Shima's visual-skills repository, copied unchanged into [visual-skills/](visual-skills/) under CC BY 4.0. Our fork: [subclip-app/visual-skills](https://github.com/subclip-app/visual-skills).

## Skills in this pack

- **Visual Skills Video**: plans the drama, then writes the prompt in the exact format of Seedance 2.5, Kling, Veo 3.1 and other video models.
- **Visual Skills Image**: art directs still images: character continuity and storyboard keyframes for Nano Banana and GPT Image.

## Install

In Subclip: **Skills > Add skill**, paste `https://github.com/subclip-app/community-video-editing-skills/tree/main/skills/visual-skills-ai-film-director`. In Claude Code, Codex or Cursor: `npx @subclip/community-skills install visual-skills-ai-film-director`.

## Try it

- "Direct this scene for Seedance 2.5: she reads the letter and decides to leave."
- "Make six storyboard keyframes with the same lead in each."

## What is inside

- `SKILL.md`: picks the right skill for the job and explains how to run it in Subclip.
- `SUBCLIP.md`: written by Subclip, the steps to generate, cut and export with the models the skills name.
- `visual-skills/`: the original repository files, unchanged.
- `our-test/`: the direction and full prompt from our test run, written with the video skill.

No API keys are needed inside Subclip, and the agent quotes credits before any generation.

<!-- examples:start -->

## Examples

<p align="center"><a href="examples/night-market-last-order-test.mp4"><img src="https://subclipweb.subclip.app/agent-skills/community-readme/visual-skills-ai-film-director/night-market-last-order-test.gif?v=2" alt="Test output: the video skill plans five anchors and a 3-shot timeline, then Seedance 2.6 Flash makes the 5 s clip with sound, 720p." width="480"></a><br><sub>Test output: the video skill plans five anchors and a 3-shot timeline, then Seedance 2.6 Flash makes the 5 s clip with sound, 720p. <a href="examples/night-market-last-order-test.mp4">Play with sound</a></sub></p>

<p align="center"><img src="examples/night-market-last-order-test-sheet.jpg" alt="Our test, one frame per second: the direction typing in, then the wok, the flame burst on his visor and the hand-off." width="720"><br><sub>Our test, one frame per second: the direction typing in, then the wok, the flame burst on his visor and the hand-off.</sub></p>

<p align="center"><sub>Our test, hero and cover were made by Subclip: direction and prompt written with Serge Shima's Visual Skills Video, clip by Seedance 2.6 Flash. Typing sound: grcekh on Freesound, CC0.</sub></p>

<!-- examples:end -->
