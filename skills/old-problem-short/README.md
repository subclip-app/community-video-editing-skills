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

## Not test-rendered

This adaptation was not test-rendered in Subclip. Only the creator's example is shown: "Why Elevators Used to Need a Driver", 50 s, made by the original prompt (the creator typed the title, "default voice", a name for the plaque and "go").

## Licence

The creator page says "Free to use. MIT licence." No LICENSE file came with the prompt, so [LICENSE](LICENSE) writes out the standard MIT text from that statement ("Copyright (c) 2026 Theo (@theoardley)") and says where it comes from.

<!-- examples:start -->

## Examples

<p align="center"><a href="examples/creator-example.mp4"><img src="https://subclipweb.subclip.app/agent-skills/community-readme/old-problem-short/creator-example.gif" alt="Why Elevators Used to Need a Driver, 50 s: made by the creator's exact prompt with the free voice." width="480"></a><br><sub>Why Elevators Used to Need a Driver, 50 s: made by the creator's exact prompt with the free voice. <a href="examples/creator-example.mp4">Play with sound</a></sub></p>

<p align="center"><sub>Example by Theo (@theoardley), from the Old Problem Shorts page, MIT.</sub></p>

<!-- examples:end -->

## Credits

Old Problem Shorts by Theo, [@theoardley](https://x.com/theoardley): [creator page](https://theoardley.orderly-oak.workers.dev/r/old-problem-short/) and [post on X](https://x.com/theoardley/status/2123417425588994423). The prompt in `references/creator-prompt.md` and the example video `examples/creator-example.mp4` are the creator's, from that page.
