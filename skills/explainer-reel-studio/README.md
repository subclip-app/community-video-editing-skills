Adapted for Subclip from https://theoardley.orderly-oak.workers.dev/r/explainer-reel-studio/ by theoardley, MIT

# Explainer reel studio for Subclip

<!-- cli:start -->
> Install from your terminal: `npx @subclip/community-skills install explainer-reel-studio`
<!-- cli:end -->

One 45 to 60 second vertical explainer reel that teaches one usable thing, like a short lecture: a lip-synced cartoon teacher bottom right who points at each new step, slide-like titles, cards, a typing terminal, rolling numbers and red stamps that land on the spoken word, captions that build word by word at the top, and a last frame that matches the first so the reel loops. Facts are checked live and shown with their sources before anything is built.

The creator's prompt for the original guide:

```text
make a reel
```

Then give it a topic, or say "you pick".

## What you get

- [SKILL.md](SKILL.md): the workflow from topic to export, with the Subclip tools for voice, word timing, slides, captions, sound and export, and the rater before you post.
- [references/format-and-script.md](references/format-and-script.md): the creator's format: page, colours, type, cards, marks, the presenter, the 10 to 12 beat structure, the line rules, the `story.json` beat plan and the gotchas.
- [references/subclip-build.md](references/subclip-build.md): voice first, word times from Subclip's transcript, the HyperFrames slides, the lip-sync, captions, sound, checks and export.
- [references/kit/reel.html](references/kit/reel.html): the creator's slide engine (styles, cards, presenter SVG, mouth shapes), kept as the design source the layers are ported from. [references/kit/claude_skills_story.json](references/kit/claude_skills_story.json): the beat plan of the creator's example reel, rated GOOD 65/80.
- [references/rater/](references/rater/RATER_PROMPT.md): the original blind 8-row rater prompt and its optional prep script.

## What was changed from the original

The original is one `CLAUDE.md` that unpacks a kit, installs a Python venv and Node packages, downloads fonts, the Kokoro voice, a faster-whisper model and Mixkit sounds, renders `reel.html` in a headless browser and mixes and checks the reel with ffmpeg scripts. In this version:

- **Slides:** HyperFrames layers in Subclip, ported from `reel.html`, instead of the browser renderer. The look, the cards, the marks and the presenter stay the same; every layer stays editable.
- **Voice:** Subclip local speech (`generate_local_speech`) with an approved voice instead of Kokoro. Kokoro stays an optional creator-run alternative.
- **Word timing and lip-sync:** Subclip's local transcription instead of faster-whisper. The mouth track is built from the word times instead of Kokoro's phonemes, so the sync is rougher; check the mouth frames.
- **Captions:** native Subclip captions styled to the format, with the in-layer captions of `reel.html` as the fallback.
- **Sound:** licensed effects from Subclip's public audio search or the creator's own files instead of the downloaded Mixkit set; native ducking and loudness instead of `sound.py`.
- **Checks and export:** contact sheets, frames and the original's numeric rules checked by hand, then Subclip export, instead of `check.py` and `finish.py`.
- The setup, asset download, voice, render, sound, finish and check scripts of the original are not included.

## Reference

**Reference:** [Keep a Mac awake for one hour](examples/caffeinate-reference.mp4) (21 s, with sound) is our own run of this skill, made in Subclip: six beats about the `caffeinate` command in three HyperFrames layers, a lip-synced teacher from the transcript word times, local TTS voice, no AI model. Music: "Fuzzy Lofi Synth Song" by Seth_Makes_Sounds on [Freesound](https://freesound.org/people/Seth_Makes_Sounds/sounds/680134/), CC0. The example video in `examples/creator-example.mp4` is the creator's own, made with the original guide.

<!-- examples:start -->

## Examples

<p align="center"><a href="examples/caffeinate-reference.mp4"><img src="https://subclipweb.subclip.app/agent-skills/community-readme/explainer-reel-studio/caffeinate-reference.gif?v=2" alt="Our example: keep a Mac awake for one hour with caffeinate, 21 s, lip-synced teacher, loop ending. No AI model, local voice." height="480"></a><br><sub>Our example: keep a Mac awake for one hour with caffeinate, 21 s, lip-synced teacher, loop ending. No AI model, local voice. <a href="examples/caffeinate-reference.mp4">Play with sound</a></sub></p>

<p align="center"><img src="examples/caffeinate-reference-sheet.jpg" alt="Our example, one frame per second: hook stamp, terminal bar, step badges, 3,600 count-up, loop back to frame one. No AI model." width="720"><br><sub>Our example, one frame per second: hook stamp, terminal bar, step badges, 3,600 count-up, loop back to frame one. No AI model.</sub></p>

<p align="center"><a href="examples/creator-example.mp4"><img src="https://subclipweb.subclip.app/agent-skills/community-readme/explainer-reel-studio/creator-example.gif?v=2" alt="Claude skills, explained in 50 seconds: the creator's example, made with the original guide and rated GOOD 65/80." height="480"></a><br><sub>Claude skills, explained in 50 seconds: the creator's example, made with the original guide and rated GOOD 65/80. <a href="examples/creator-example.mp4">Play with sound</a></sub></p>

<p align="center"><sub>Our caffeinate reel was made in Subclip with a local voice; music: Fuzzy Lofi Synth Song by Seth_Makes_Sounds on Freesound (CC0). Creator example by Theo (@theoardley), from the Explainer Reel Studio page, MIT.</sub></p>

<!-- examples:end -->

## Credits

Explainer Reel Studio (`explainer-reel-studio`) by Theo, [@theoardley](https://x.com/theoardley): [creator page](https://theoardley.orderly-oak.workers.dev/r/explainer-reel-studio/) and [post on X](https://x.com/theoardley/status/2116684286837330374). The format is based on [@finnardley's public prompt](https://x.com/finnardley/status/2116010421740007894), adjusted and tested by Theo. MIT licence, kept byte for byte in [LICENSE](LICENSE) ("Copyright (c) 2026 explainer-reel-studio contributors"). `reel.html`, the example story and the rater are the creator's. The example video `examples/creator-example.mp4` is the creator's, from the same page.

Fonts named by the format (Anton, Instrument Sans, Instrument Serif, JetBrains Mono) are Google Fonts under the SIL Open Font License. The original's Mixkit sounds are not included: Mixkit's licence allows them inside videos but not as files handed on.
