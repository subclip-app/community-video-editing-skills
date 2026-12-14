Adapted for Subclip from https://theoardley.orderly-oak.workers.dev/r/stickman-whatif-studio/ by theoardley, MIT

# Stickman what-if studio for Subclip

<!-- cli:start -->
> Install from your terminal: `npx @subclip/community-skills install stickman-whatif-studio`
<!-- cli:end -->

One true history story or one "what if", told fast as a vertical Short: flat 2D cartoon people (big white round heads, bean bodies, hats) standing in saturated 3D Blender sets, a camera that never stops moving, a cut every 1.5 to 2.5 seconds, a lively narrator and 1 to 3 words of caption at a time. Every fact is checked on the web and written into a sources file.

The creator's one-line prompt for the original guide:

```text
Make one video. You pick the story.
```

Or name your own story.

## What you get

- [SKILL.md](SKILL.md): the workflow from story pick to export, with the Subclip tools for voice, word timing, captions, sound and export, and the rater before you post.
- [references/story-and-style.md](references/story-and-style.md): the hard rules, how to pick and write the story, the cast options, sets, people, timing, camera and look rules.
- [references/subclip-assembly.md](references/subclip-assembly.md): voice first, word times from Subclip's transcript, the render import, caption style, sound and export.
- [references/kit/](references/kit/): the original Blender kit (`studio.py`, `chars.py`, `render.py`), two helpers added for Subclip (`timing_from_captions.py`, `frames_to_mp4.py`), and three example stories: the smoke test, the 64 s "Why Soldiers Break Step on Bridges" and our 17 s Big Ben test.
- [references/rater/](references/rater/RATER_PROMPT.md): the original blind 8-row rater prompt and its optional prep script.

## What was changed from the original

The original is one `CLAUDE.md` that unpacks a kit, installs a Python venv, Blender, the Kokoro voice, faster-whisper and a font, then renders and finishes the video with ffmpeg scripts. In this version:

- **Blender stays.** The scene kit is the craft, so the Blender scripts are kept as creator-run steps, as in the `blender-scene-from-code` skill: headless `blender -b`, stills first, then frames. Subclip never runs them; it receives the rendered clip.
- **Voice:** Subclip local speech (`generate_local_speech`) instead of installing Kokoro. Kokoro stays an optional creator-run alternative.
- **Word timing:** Subclip's local transcription instead of faster-whisper. `timing_from_captions.py` turns the caption words into the `timing.json` the kit reads, so cuts and faces still land on the spoken words.
- **Captions, loudness, assembly and export:** native Subclip captions (Nunito, white, black outline, 1 to 3 words, about 70% down), loudness and export instead of `finish.py` and `check.py`. Everything stays editable.
- **Draft size:** `STUDIO_SCALE` lets a busy computer render 720x1280 or smaller; `--preview` renders 540x960. The change is marked in `studio.py`.
- Setup, voice, finish and check scripts of the original are not included.

## Our test

"Big Ben Runs on Pennies", 17.4 s, two sets (the clock room with the pendulum and its penny stack, a golden street under the tower), 11 shots, built and rendered by following this skill: [watch it with sound](examples/big-ben-reference.mp4) or see [one frame per second](examples/big-ben-reference-sheet.jpg). The [silent preview](preview.mp4) was edited in Subclip from it. Details, timings and the rater scores are at the end of [SKILL.md](SKILL.md).

<!-- examples:start -->

## Examples

<p align="center"><a href="examples/big-ben-reference.mp4"><img src="https://subclipweb.subclip.app/agent-skills/community-readme/stickman-whatif-studio/big-ben-reference.gif?v=2" alt="Our example: Big Ben Runs on Pennies, 17 s, Blender draft render, local voice and captions in Subclip. No AI model." height="480"></a><br><sub>Our example: Big Ben Runs on Pennies, 17 s, Blender draft render, local voice and captions in Subclip. No AI model. <a href="examples/big-ben-reference.mp4">Play with sound</a></sub></p>

<p align="center"><img src="examples/big-ben-reference-sheet.jpg" alt="Our example, one frame per second: the clock room, the penny stack, the tourist, the clock face and the tower." width="720"><br><sub>Our example, one frame per second: the clock room, the penny stack, the tourist, the clock face and the tower.</sub></p>

<p align="center"><a href="examples/creator-example.mp4"><img src="https://subclipweb.subclip.app/agent-skills/community-readme/stickman-whatif-studio/creator-example.gif?v=2" alt="The Shoemaker Who Robbed a Town Hall, 62.7 s: the creator's example, made by a fresh Claude Code run of the original guide." height="480"></a><br><sub>The Shoemaker Who Robbed a Town Hall, 62.7 s: the creator's example, made by a fresh Claude Code run of the original guide. <a href="examples/creator-example.mp4">Play with sound</a></sub></p>

<p align="center"><sub>Our examples were made with this adaptation in Subclip for 0 credits. The last example is by Theo (@theoardley), from the Stickman Story Studio page, MIT.</sub></p>

<!-- examples:end -->

## Credits

Stickman Story Studio (`stickman-whatif-studio`) by Theo, [@theoardley](https://x.com/theoardley): [creator page](https://theoardley.orderly-oak.workers.dev/r/stickman-whatif-studio/) and [post on X](https://x.com/theoardley/status/2129264097585689054). MIT licence, kept byte for byte in [LICENSE](LICENSE) ("Copyright (c) 2026 stickman-whatif-studio contributors"). The kit files in `references/kit/` and the rater are the creator's, with the small changes listed above. The example video `examples/creator-example.mp4` is the creator's, from the same page.

The original notes that the style comes from stick-figure story Shorts on YouTube and that its characters, stories, scripts and code are its own. This adaptation keeps that rule: draw your own cast, write your own story, use no other channel's characters or logos.
