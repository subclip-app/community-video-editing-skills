Adapted for Subclip from https://theoardley.orderly-oak.workers.dev/r/old-problem-short/ by theoardley, MIT

# Old Problem Shorts for Subclip

<!-- cli:start -->
> Install from your terminal: `npx @subclip/community-skills install old-problem-short`
<!-- cli:end -->

Name an everyday thing and get a finished Short of about 50 seconds on why it used to fail, like "Why Elevators Used to Need a Driver". One glossy desk model of the thing stands on a wooden plinth with a brass plaque, lit like a product shot in front of a tiled wall. The old problem happens on frame 1, each "But" is a real failure the model acts out, each "So" bolts the real fix onto the same model, and the last line ends in the viewer's own life. Every fact is checked on two sources, and the Short loops back to its first frame.

The creator's prompt is one long text, kept word for word in [references/creator-prompt.md](references/creator-prompt.md). Its first lines, which still start the skill:

```text
Ask me 3 things, then wait:
1. The everyday thing ("elevators", "matches", "zippers") or a finished title in this formula: Why + an everyday thing + "Used to" or "Old" + what went wrong ("Why Elevators Used to Need a Driver"). If I say "you pick", pitch 3 true ones with each old problem in one line (skip soda bottles, vending machines and car starters: those Shorts exist) and take the first unless I choose.
```

## What you get

- [SKILL.md](SKILL.md): the workflow from the three questions to export, with the Subclip tools for voice, word timing, the 3D layer, captions, sound and export.
- [references/creator-prompt.md](references/creator-prompt.md): the creator's full prompt, word for word, in a text block: the look, the structure, the build steps and the gotchas.
- [references/subclip-build.md](references/subclip-build.md): what replaces each stage of the prompt in Subclip, the rules for the deterministic three.js layer, caption style, sound and the optional 7:8 crop.

## What was changed from the original

The original is a prompt for Claude Code that installs a Python venv, Playwright with Chromium, the Kokoro voice, faster-whisper, three.js and a font into the folder, then writes its own voice, render, sound and encode scripts. In this version:

- **The method stays word for word:** the three questions, the look, the 42 to 56 s structure, the two-source rule, the loop and every gotcha.
- **Voice:** Subclip local speech instead of Kokoro. The prompt's optional paid cloud voice with the creator's own key becomes Subclip's `generate_speech`, quoted in credits first; no key is ever asked for.
- **Word timing:** Subclip's local transcription, with the caption words set to the script's words.
- **The model:** a deterministic three.js HyperFrames layer inside Subclip instead of a three.js page rendered by Playwright. Where Subclip's layer contract refuses something the prompt asks for (post-processing depth of field may be one), the skill says how to get close and tells the creator.
- **Captions, sound, loudness and export:** native Subclip captions, library or synthesized sound, `normalize_audio_loudness` and `export_video`. The 7:8 X cut is an optional ffmpeg crop of the export, because Subclip has no 7:8 canvas.

## Our test

"Why Toasters Used to Burn", 20.4 s, a short test of the format: the toast burns on frame 1, the slice is flipped by hand, the 1921 spring pops it up and the same spring still throws toast today. One three.js layer, a local voice, captions and CC0 sound, all made in Subclip: [watch it with sound](examples/toaster-reference.mp4) or see [one frame per second](examples/toaster-reference-sheet.jpg). The [silent preview](preview.mp4) was edited in Subclip from it. The creator's example, "Why Elevators Used to Need a Driver", 50 s, was made by the original prompt (the creator typed the title, "default voice", a name for the plaque and "go").

## Licence

The creator page says "Free to use. MIT licence." No LICENSE file came with the prompt, so [LICENSE](LICENSE) writes out the standard MIT text from that statement ("Copyright (c) 2026 Theo (@theoardley)") and says where it comes from.

<!-- examples:start -->

## Examples

<p align="center"><a href="examples/toaster-reference.mp4"><img src="https://subclipweb.subclip.app/agent-skills/community-readme/old-problem-short/toaster-reference.gif?v=2" alt="Our example: Why Toasters Used to Burn, 20.4 s, a three.js desk model, local voice and captions in Subclip. No AI model." height="480"></a><br><sub>Our example: Why Toasters Used to Burn, 20.4 s, a three.js desk model, local voice and captions in Subclip. No AI model. <a href="examples/toaster-reference.mp4">Play with sound</a></sub></p>

<p align="center"><img src="examples/toaster-reference-sheet.jpg" alt="Our example, one frame per second: burnt toast, the flip by hand, the 1921 spring pop-up, the Toastmaster and the toaster today." width="720"><br><sub>Our example, one frame per second: burnt toast, the flip by hand, the 1921 spring pop-up, the Toastmaster and the toaster today.</sub></p>

<p align="center"><a href="examples/creator-example.mp4"><img src="https://subclipweb.subclip.app/agent-skills/community-readme/old-problem-short/creator-example.gif?v=2" alt="Why Elevators Used to Need a Driver, 50 s: made by the creator's exact prompt with the free voice." height="480"></a><br><sub>Why Elevators Used to Need a Driver, 50 s: made by the creator's exact prompt with the free voice. <a href="examples/creator-example.mp4">Play with sound</a></sub></p>

<p align="center"><sub>Our examples were made with this adaptation in Subclip. The last example is by Theo (@theoardley), from the Old Problem Shorts page, MIT.</sub></p>

<!-- examples:end -->

## Credits

Old Problem Shorts by Theo, [@theoardley](https://x.com/theoardley): [creator page](https://theoardley.orderly-oak.workers.dev/r/old-problem-short/) and [post on X](https://x.com/theoardley/status/2123417425588994423). The prompt in `references/creator-prompt.md` and the example video `examples/creator-example.mp4` are the creator's, from that page. Our toaster reference uses "Slow Bass Percussion Loop 04" by kkenny101 and "Toaster pop" 2 and 4 (Freesound, CC0).
