Adapted for Subclip from https://theoardley.orderly-oak.workers.dev/r/science-shorts-studio/ by theoardley, MIT

# Science Shorts Studio for Subclip

<!-- cli:start -->
> Install from your terminal: `npx @subclip/community-skills install science-shorts-studio`
<!-- cli:end -->

A 45 to 80 second animated science Short in the flat-vector explainer style: the claim on a title card from the first frame, then a chain of facts where every sentence is a picture, big numbers turned into everyday things (a cloud that weighs 100 elephants), chunky labels that pop in on their word, magnifier insets, balances and counters, and a new scene every 2 to 3 seconds. Every fact is checked on the web first and kept in a sources file.

The creator's prompt for the original skill:

```text
make a science short about how heavy a cloud is
```

Or any fact or topic, or "you pick".

## What you get

- [SKILL.md](SKILL.md): the workflow from facts to export, with the Subclip tools for voice, word timing, captions, sound and export.
- [references/style.md](references/style.md): the format, measured frame by frame on four reference Shorts (length, pace, scenes a minute, title cards, labels, captions, sound) and the script shapes.
- [references/scenes.md](references/scenes.md): how to draw scenes with the library, and the patterns that make them read like the format.
- [references/subclip-assembly.md](references/subclip-assembly.md): voice first, word times from Subclip's transcript, the render import, caption style, sound and export.
- [references/original-skill.md](references/original-skill.md): the creator's SKILL.md, for reference.
- [references/kit/](references/kit/): the creator's renderer (`flat.js`, `render.py`), the planning scripts (`check_script.py`, `plan.py`, `sound.py`, `new_short.py`, `import_voice.py`), Nunito (SIL OFL) and the worked example "This Cloud Weighs 100 Elephants!" with its sources, script, shot plan and 20 scenes.

## What was changed from the original

The original installs a Python venv, the Kokoro voice, faster-whisper and the caption font, then voices, renders, mixes, burns captions and checks with its own scripts. In this version:

- **The renderer stays.** The flat-vector scenes are the craft, so `flat.js` and `render.py` are kept as creator-run steps (headless Chrome, CPU only). Subclip never runs them; it receives the rendered clip.
- **Voice:** Subclip local speech (`generate_local_speech`) instead of Kokoro. A cloud voice or the creator's own recording are options.
- **Word timing:** Subclip's local transcription. A small added script, `captions_to_words.py`, turns the caption words into the input of the creator's own `import_voice.py`, which writes the `timing.json` the plan and renderer read.
- **Captions, loudness, assembly and export:** native Subclip captions (Nunito, small, white, 78% down), ducking, loudness and export instead of `encode.py` and `check.py`. Everything stays editable.
- **Sound:** `sound.py` still synthesizes the bed and effects; it is imported as a music track and mixed in Subclip.
- **X cut:** Subclip has no 7:8 canvas, so the 1008x1152 X cut is a creator-run option.
- `_common.py` uses the shipped Nunito when there is no setup file (the change is marked). `setup.py`, `narrate.py`, `encode.py` and `check.py` are not included. The original SKILL.md is kept as references/original-skill.md so the folder has one SKILL.md.

## Examples

- `examples/our-sunlight-reference.mp4`: our example, "The Sunlight On Your Face Is 8 Minutes Old!", a 16.5 s Short made with this Subclip version (details in the Reference section of [SKILL.md](SKILL.md)), with its [one-second contact sheet](examples/our-sunlight-contact-sheet.jpg).
- `examples/creator-example.mp4`: the creator's own "This Cloud Weighs 100 Elephants!", 56 s, made end to end by the original skill with the free voice.
- `preview.mp4` and `cover.jpg` are cut from our example, not from the creator's video.

<!-- examples:start -->

## Examples

<p align="center"><a href="examples/our-sunlight-reference.mp4"><img src="https://subclipweb.subclip.app/agent-skills/community-readme/science-shorts-studio/our-sunlight-reference.gif?v=2" alt="Our example: The Sunlight On Your Face Is 8 Minutes Old!, 16.5 s, sourced facts, drawn scenes, local voice and synth sound. No AI model." height="480"></a><br><sub>Our example: The Sunlight On Your Face Is 8 Minutes Old!, 16.5 s, sourced facts, drawn scenes, local voice and synth sound. No AI model. <a href="examples/our-sunlight-reference.mp4">Play with sound</a></sub></p>

<p align="center"><img src="examples/our-sunlight-contact-sheet.jpg" alt="Our example as a contact sheet, one frame per second: title card, light speed, Sun to Earth, 8 min 20 s, the twist. No AI model." width="720"><br><sub>Our example as a contact sheet, one frame per second: title card, light speed, Sun to Earth, 8 min 20 s, the twist. No AI model.</sub></p>

<p align="center"><a href="examples/creator-example.mp4"><img src="https://subclipweb.subclip.app/agent-skills/community-readme/science-shorts-studio/creator-example.gif?v=2" alt="This Cloud Weighs 100 Elephants!, 56 s: made end to end by the original skill with the free local voice." height="480"></a><br><sub>This Cloud Weighs 100 Elephants!, 56 s: made end to end by the original skill with the free local voice. <a href="examples/creator-example.mp4">Play with sound</a></sub></p>

<p align="center"><sub>Our examples were made with this adaptation in Subclip. The cloud example is by Theo (@theoardley), from the Science Shorts Studio page, MIT.</sub></p>

<!-- examples:end -->

## Credits

Science Shorts Studio by Theo, [@theoardley](https://x.com/theoardley): [creator page](https://theoardley.orderly-oak.workers.dev/r/science-shorts-studio/). No post link is known for this skill; see the creator on [X](https://x.com/theoardley). MIT licence, kept byte for byte in [LICENSE](LICENSE) ("Copyright (c) 2026 science-shorts-studio contributors"). Nunito in `references/kit/fonts/` is SIL OFL 1.1 (its licence file is next to it). The example video `examples/creator-example.mp4` is the creator's, from the same page. Our example, the hero and the cover were made by us with this adaptation.

The original notes that the format follows the big animated science explainer channels, studied frame by frame, and that nothing of theirs is copied: every drawing, character, colour scheme, sound and line is new. Keep that rule.
