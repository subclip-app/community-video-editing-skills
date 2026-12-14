Adapted for Subclip from https://theoardley.orderly-oak.workers.dev/r/riddle-studio/ by theoardley, MIT

# Riddle Studio for Subclip

<!-- cli:start -->
> Install from your terminal: `npx @subclip/community-skills install riddle-studio`
<!-- cli:end -->

A brand-new logic riddle, proved in code to have exactly one answer, then animated as a 40 to 60 second vertical Short: a famous public-domain cast (the Hatter, the Cheshire Cat and the Queen of Hearts by default) in bright painted storybook scenes, hand-lettered clues that pop on their spoken word, a countdown clock, a "pause now, ANSWER IN 3-2-1" beat and the solution step by step with ticks, crosses and stamps.

The creator's prompt for the original skill:

```text
make a riddle video
```

Add a setting and how hard you want it, or say "you pick".

## What you get

- [SKILL.md](SKILL.md): the workflow from riddle to export, with the Subclip tools for voice, word timing, captions, sound and export.
- [references/style.md](references/style.md): the format (the shape of a riddle Short, the look, the sound, what makes a good new riddle).
- [references/casts.md](references/casts.md): the worlds, the public-domain rule and safe casts.
- [references/scenes.md](references/scenes.md): every drawing call of the canvas library and the shot patterns.
- [references/subclip-assembly.md](references/subclip-assembly.md): voice first, word times from Subclip's transcript, the render import, caption style, sound and export.
- [references/original-skill.md](references/original-skill.md): the creator's SKILL.md, for reference.
- [references/kit/](references/kit/): the creator's renderer (`paint.js`, `render.py`), the proof and planning scripts (`prove.py`, `check_script.py`, `plan.py`, `sound.py`, `new_short.py`, `import_voice.py`), the fonts (SIL OFL) and three worked examples with their riddle models and proofs.

## What was changed from the original

The original installs a Python venv, the Kokoro voice and faster-whisper, then voices, renders, mixes, burns captions and checks with its own scripts. In this version:

- **The renderer stays.** The painted scenes are the craft, so `paint.js` and `render.py` are kept as creator-run steps (headless Chrome, CPU only). Subclip never runs them; it receives the rendered clip.
- **The proof stays.** `prove.py`, `check_script.py` and `plan.py` are unchanged.
- **Voice:** Subclip local speech (`generate_local_speech`) instead of Kokoro. A cloud voice or the creator's own recording are options.
- **Word timing:** Subclip's local transcription. A small added script, `captions_to_words.py`, turns the caption words into the input of the creator's own `import_voice.py`, which writes the `timing.json` the plan and renderer read.
- **Captions, loudness, assembly and export:** native Subclip captions (Nunito, small, white, 78% down), ducking, loudness and export instead of `encode.py` and `check.py`. Everything stays editable.
- **Sound:** `sound.py` still synthesizes the bed and effects; it is imported as a music track and mixed in Subclip.
- **X cut:** Subclip has no 7:8 canvas, so the 1008x1152 X cut is a creator-run option.
- `_common.py` uses the shipped fonts when there is no setup file (the change is marked). `setup.py`, `narrate.py`, `encode.py` and `check.py` are not included. The original SKILL.md is kept as references/original-skill.md so the folder has one SKILL.md.

## Our reference

We ran this skill end to end in Subclip on 2026-12-08 on a new riddle: [our-queens-door-reference.mp4](examples/our-queens-door-reference.mp4), "the Queen's door riddle", 20 s, proved with `prove.py` (one answer among 12 worlds), drawn with the creator's canvas renderer, voiced with Subclip local speech, captioned from local transcription and mixed with the kit's synthesized sound. [Contact sheet](examples/our-queens-door-contact-sheet.jpg), one frame per second. 0 credits, no AI model. The silent [preview](preview.mp4) and the cover were edited in Subclip from that run. The creator's moon gem example stays below with its credit.

<!-- examples:start -->

## Examples

<p align="center"><a href="examples/our-queens-door-reference.mp4"><img src="https://subclipweb.subclip.app/agent-skills/community-readme/riddle-studio/our-queens-door-reference.gif?v=2" alt="Our example: the Queen's door riddle, 20 s, a new riddle proved first, the creator's canvas renderer, a local voice. No AI model." height="480"></a><br><sub>Our example: the Queen's door riddle, 20 s, a new riddle proved first, the creator's canvas renderer, a local voice. No AI model. <a href="examples/our-queens-door-reference.mp4">Play with sound</a></sub></p>

<p align="center"><img src="examples/our-queens-door-contact-sheet.jpg" alt="Our example as a contact sheet, one frame per second: the doors, both clues, the board, the countdown and the reveal. No AI model." width="720"><br><sub>Our example as a contact sheet, one frame per second: the doors, both clues, the board, the countdown and the reveal. No AI model.</sub></p>

<p align="center"><a href="examples/creator-example.mp4"><img src="https://subclipweb.subclip.app/agent-skills/community-readme/riddle-studio/creator-example.gif?v=2" alt="The stolen moon gem riddle, 40 s: the original skill's own test run, with a free local voice, rendered on the CPU." height="480"></a><br><sub>The stolen moon gem riddle, 40 s: the original skill's own test run, with a free local voice, rendered on the CPU. <a href="examples/creator-example.mp4">Play with sound</a></sub></p>

<p align="center"><sub>Our examples were made with this adaptation in Subclip for 0 credits. The moon gem example is by Theo (@theoardley), from the Riddle Studio page, MIT.</sub></p>

<!-- examples:end -->

## Credits

Riddle Studio by Theo, [@theoardley](https://x.com/theoardley): [creator page](https://theoardley.orderly-oak.workers.dev/r/riddle-studio/). No post link is known for this skill; see the creator on [X](https://x.com/theoardley). MIT licence, kept byte for byte in [LICENSE](LICENSE) ("Copyright (c) 2026 riddle-studio contributors"). The fonts in `references/kit/fonts/` are SIL OFL 1.1 (their licence files are next to them). Alice's Adventures in Wonderland (1865) and Tenniel's illustrations are public domain. The example video `examples/creator-example.mp4` is the creator's, from the same page. The Queen's door reference, its contact sheet, the preview and the cover are ours.

The original notes that the format follows the big animated riddle lessons, studied frame by frame, and that nothing of theirs is copied: every riddle, character, drawing, sound and line is new. Keep that rule.
