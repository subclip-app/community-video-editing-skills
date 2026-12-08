Adapted for Subclip from https://theoardley.orderly-oak.workers.dev/r/story-video-studio/ by theoardley, MIT

# Story video studio for Subclip

<!-- cli:start -->
> Install from your terminal: `npx @subclip/community-skills install story-video-studio`
<!-- cli:end -->

One vertical second-person survival thriller of 60 to 90 seconds: flat 2D stickmen acting in real 3D low-poly sets with real light and shadow, a HUD with the day and a moving clock, 3 to 4 rules on tilted stickers that pay off on screen, a twist that breaks one rule, and a two-choice ending people argue about in the comments. Every frame is built in code: no AI images and no AI video.

The creator's prompt for the original guide: answer the start gate (your idea, the setting, the length, the voice), or just say:

```text
you pick
```

## What you get

- [SKILL.md](SKILL.md): the workflow from the start gate to export, with the Subclip tools for voices, word timing, 3D scenes, captions, sound and export, and the rater before you post.
- [references/story-and-look.md](references/story-and-look.md): the creator's start gate, format, story rules and checklist, look, shot library and gotchas.
- [references/subclip-build.md](references/subclip-build.md): voices first, word times from Subclip's transcript, the three.js HyperFrames scenes, captions by meaning, sound, checks, export, cover, post kit and Part 2.
- [references/engine/stage.js](references/engine/stage.js): the creator's scene library (stage, lens, set pieces, lights, the `Stickman` with IK walks, recorded physics, HUD, rule stickers, phone, end card, caption chunking), kept as the source the layers are ported from.
- [references/rater/](references/rater/RATER_PROMPT.md): the original blind AI animation rater prompt (STORY and CRAFT, out of 120) and its optional prep script.

## What was changed from the original

The original is one prompt that installs Python packages, Playwright and Chrome, downloads three.js, cannon-es, the Kokoro voice, a faster-whisper model and Mixkit sounds, then renders `film.html` in a headless browser and voices, mixes, encodes and checks the episode with Python and ffmpeg. In this version:

- **Scenes:** three.js HyperFrames layers in Subclip, ported from `stage.js` and Subclip's pinned three.js, instead of the headless browser renderer. Physics uses cannon-es only if the layer validator accepts it; otherwise motion is keyed by hand.
- **Voices:** Subclip local speech with an approved narrator and a different voice per character, instead of Kokoro. A cloud voice is optional and needs a price and a yes.
- **Word timing:** Subclip's local transcription instead of faster-whisper; the caption words are set to the written forms ("11:58 PM") with `update_caption_words`.
- **Captions:** native Subclip captions with the original's rules (1 to 3 words by meaning, never ending on a function word, Oswald, upper case, key word in an accent colour) instead of captions drawn into the frames.
- **Sound:** licensed effects and beds from Subclip's public audio search or the creator's own files, native ducking and loudness, instead of `sound.py`'s Mixkit downloads and code-made music.
- **Checks and export:** frames, contact sheets and pacing analysis, then Subclip export, instead of `encode.py` and `render.py`'s checks.
- The setup, vendor download, voice, render, sound and encode scripts of the original are not included.

## Not tested

This adaptation was not test-rendered in Subclip. The example video in `examples/creator-example.mp4` is the creator's own, made with the original prompt ("you pick" at every gate; the creator notes its voices are ElevenLabs, while the default narrator is a free local voice).

<!-- examples:start -->

## Examples

<p align="center"><a href="examples/creator-example.mp4"><img src="https://subclipweb.subclip.app/agent-skills/community-readme/story-video-studio/creator-example.gif" alt="UNDER THE RIVER, Day 1, 70 s: the creator's example, made with you pick at every gate, voiced by the creator with ElevenLabs." width="480"></a><br><sub>UNDER THE RIVER, Day 1, 70 s: the creator's example, made with you pick at every gate, voiced by the creator with ElevenLabs. <a href="examples/creator-example.mp4">Play with sound</a></sub></p>

<p align="center"><sub>Example by Theo (@theoardley), from the Story Video Studio page, MIT.</sub></p>

<!-- examples:end -->

## Credits

Story Video Studio (`story-video-studio`) by Theo, [@theoardley](https://x.com/theoardley): [creator page](https://theoardley.orderly-oak.workers.dev/r/story-video-studio/) and [post on X](https://x.com/theoardley/status/2116136448038511028). MIT licence, kept byte for byte in [LICENSE](LICENSE) ("Copyright (c) 2026 story-video-studio contributors"). `stage.js` and the rater are the creator's. The example video `examples/creator-example.mp4` is the creator's, from the same page.

The original uses three.js (MIT) and cannon-es (MIT), and Oswald and JetBrains Mono from Google Fonts (SIL Open Font License). Its Mixkit sounds are not included: Mixkit's licence allows them inside videos but not as files handed on.
