Adapted for Subclip from https://theoardley.orderly-oak.workers.dev/r/dark-story-reels/ by theoardley, MIT

# Dark Story Reels for Subclip

<!-- cli:start -->
> Install from your terminal: `npx @subclip/community-skills install dark-story-reels`
<!-- cli:end -->

A 60 to 80 second creepy "He did X" story: a calm narrator tells a strange, made-up story about one man and one obsession that gets worse and worse, over greyscale sketch drawings that change about every second, with grey goo dripping from the top edge, 1 to 3 word captions in the middle and a quiet dark sound bed. The agent writes the story by fixed rules (the act first, 4 to 6 escalation steps, short quotes, a grim twist) and draws every frame in code with the creator's sketch kit.

The creator's prompt for the original skill:

```text
make a dark story reel, you pick the story
```

Or describe your own: "make a dark story reel about a man who ...".

## Our test

"He Counted The Basement Stairs Every Night", 21.5 s, a short test of the format on a new story: 16 drawings made with the kit, cut by `DS plan` and played as one HyperFrames layer, voiced with local speech, captioned from Subclip's local transcript and mixed with a CC0 drone and door creak: [watch it with sound](examples/basement-stairs-reference.mp4) or see [one frame per second](examples/basement-stairs-reference-sheet.jpg). The [silent preview](preview.mp4) was edited in Subclip from it. The example `examples/creator-example.mp4` is the creator's own, made with the original skill and its free local voice.

## What you get

- [SKILL.md](SKILL.md): the workflow from story to export with the Subclip tools.
- [references/original-skill.md](references/original-skill.md): the creator's full format guide (story and title rules, the look, characters, shot list, the drawing kit's calls, voice, sound, edit specs, QA list), without its setup steps.
- [references/subclip-assembly.md](references/subclip-assembly.md): the drawings as HyperFrames layers, voice first, word times from Subclip's transcript, caption style, the creator's-pictures route, sound and export.
- [references/kit/](references/kit/): the creator's drawing kit `sketch.js`, the story templates, the full "He Practiced Smiling In The Mirror Every Morning" example (`story.json` and `scenes.js`), and `dark_story_subclip.py`, the creator's pipeline cut down for Subclip.

## What was changed from the original

The original installs a Python environment, the Kokoro voice, faster-whisper, two fonts and a browser, draws the scenes to PNGs in headless Chrome, and renders the cuts, drips and captions with Pillow and ffmpeg into a 9:16 master and a 7:8 X cut. In this version:

- **Picture:** the same kit and the same cut plan, played inside Subclip as HyperFrames layers. `dark_story_subclip.py layer` writes one layer source per part of the reel: it draws each cut's scene, frames it with the framing logic of the original (rect_for) and drift, and draws the goo drips as SVG from each cut's seed (a close port of the original's Pillow drips, not pixel-identical). `board` shows every drawing for a second, in place of the drawing contact sheet.
- **Voice:** Subclip local speech, quotes in a second local voice. Local speech has no speed setting, so the pace is set with gaps and word count instead of re-reading faster.
- **Word timing:** Subclip's local transcription instead of faster-whisper (`timing`), matched back to the script words as the original did.
- **Captions:** native Subclip captions in the original style (white, soft shadow, no outline, 58% down, Open Sans Bold or EB Garamond SemiBold), with caption pages from the original's chunker.
- **Sound:** the original's code-made bed, heartbeat, hits and word effects (`music`, needs numpy) are kept as a creator-run step and imported as editable audio; levels and loudness in Subclip.
- **Route (b):** prompts and greyscale prep are kept; pictures come from the creator's Codex CLI, Subclip's `generate_ai_media` with a quote, or any tool the creator has, and are placed in the layers as project media.
- **The 7:8 X cut** has no Subclip canvas; a square cut is described but untested.
- Not included: `setup.py`, `draw.py`, `_common.py`, and the original's voice, render, encode, sheet and check steps.

<!-- examples:start -->

## Examples

<p align="center"><a href="examples/basement-stairs-reference.mp4"><img src="https://subclipweb.subclip.app/agent-skills/community-readme/dark-story-reels/basement-stairs-reference.gif?v=2" alt="Our example: He Counted The Basement Stairs Every Night, 21.5 s, kit sketches, local voice and captions in Subclip. No AI model." height="480"></a><br><sub>Our example: He Counted The Basement Stairs Every Night, 21.5 s, kit sketches, local voice and captions in Subclip. No AI model. <a href="examples/basement-stairs-reference.mp4">Play with sound</a></sub></p>

<p align="center"><img src="examples/basement-stairs-reference-sheet.jpg" alt="Our example, one frame per second: the counting, the stairwell, the flashlight, the red eyes and the door opening from inside." width="720"><br><sub>Our example, one frame per second: the counting, the stairwell, the flashlight, the red eyes and the door opening from inside.</sub></p>

<p align="center"><a href="examples/creator-example.mp4"><img src="https://subclipweb.subclip.app/agent-skills/community-readme/dark-story-reels/creator-example.gif?v=2" alt="He Practiced Smiling In The Mirror Every Morning, 63 s: the creator's example, drawn and built by the original skill." height="480"></a><br><sub>He Practiced Smiling In The Mirror Every Morning, 63 s: the creator's example, drawn and built by the original skill. <a href="examples/creator-example.mp4">Play with sound</a></sub></p>

<p align="center"><img src="examples/creator-contact-sheet.jpg" alt="The creator's contact sheet of the same reel: the greyscale sketches, the red accent and the goo drips." width="720"><br><sub>The creator's contact sheet of the same reel: the greyscale sketches, the red accent and the goo drips.</sub></p>

<p align="center"><img src="examples/creator-cover-7x8.jpg" alt="The creator's 7:8 cover for the same reel, from the original download." height="480"><br><sub>The creator's 7:8 cover for the same reel, from the original download.</sub></p>

<p align="center"><sub>Our examples were made with this adaptation in Subclip with no AI model; sounds: CC0 drone by kkenny101 and CC0 door creak by kyles (Freesound). The other examples are by Theo (@theoardley), from the Dark Story Reels page and download, MIT.</sub></p>

<!-- examples:end -->

## Credits

Dark Story Reels (`dark-story-reels`) by Theo, [@theoardley](https://x.com/theoardley): [creator page](https://theoardley.orderly-oak.workers.dev/r/dark-story-reels/) and [post on X](https://x.com/theoardley/status/2117697667451208143). MIT licence, kept byte for byte in [LICENSE](LICENSE) ("Copyright (c) 2026 dark-story-reels contributors"). The kit, templates, example story and the pipeline code are the creator's, with the changes listed above. The example video `examples/creator-example.mp4`, the cover `examples/creator-cover-7x8.jpg` and the contact sheet `examples/creator-contact-sheet.jpg` are the creator's, from the same page and download. Our basement stairs reference uses "Dark Atmospheric Drone" by kkenny101 and "door wood creak open slow" by kyles (both Freesound, CC0).

The original's stories are original and fictional; keep them that way. Its voice model, timing model and fonts keep their own licences and are not part of this folder.
