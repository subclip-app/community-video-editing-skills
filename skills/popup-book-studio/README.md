Adapted for Subclip from https://theoardley.orderly-oak.workers.dev/r/popup-book-studio/ by theoardley, MIT

# Pop-up Book Studio for Subclip

<!-- cli:start -->
> Install from your terminal: `npx @subclip/community-skills install popup-book-studio`
<!-- cli:end -->

A paper pop-up book Short about any subject: a book lies on a wooden table, the cover opens, and 5 to 8 places or things fan open out of the spine as cut-paper layers with each page turn, the way a real pop-up book does. Every spread has 8 to 14 paper layers with real depth (clouds sway on wires, a sun turns, water slides, flags flutter) and one checked fact on a hand-lettered tag. A paper plane flies through every spread, and a music box, page swishes and pops play under it, all computed. 26 to 41 seconds at 1080x1920.

The creator's prompt for the original skill:

```text
make a pop-up book about the solar system
```

Any subject with 5 to 8 places or things, or "you pick".

## What you get

- [SKILL.md](SKILL.md): the workflow from the two questions to export: facts, `book.json`, the art, stills, the render, then import, mix, review and export in Subclip.
- [references/look.md](references/look.md) with stills in [references/look/](references/look/): the look in words and pictures.
- [references/art_guide.md](references/art_guide.md): `book.json` and the paper drawing toolkit.
- [references/gotchas.md](references/gotchas.md): what the creator's test runs got wrong first and how each is fixed.
- [references/subclip-assembly.md](references/subclip-assembly.md): the film into Subclip, an optional narrator, loudness and export.
- [references/original-skill.md](references/original-skill.md): the creator's SKILL.md with every engine command.
- [references/kit/](references/kit/): the creator's engine (`engine/`: the book, the page turns, the camera, the plane, the paper toolkit, render, sound, encode and checks, with three.js 0.187.0), `scripts/new_book.py`, the tested 7 Wonders starter book and the "Extreme Earth" example book.

## What was changed from the original

- **The engine stays.** The book, the page turns and the checks are the craft and are tested by the creator, so the engine is kept whole as a creator-run step. Subclip never runs it; it receives the finished film.
- **No installer.** `setup.py` and its WebGL test are not included. The creator's Python needs numpy, Pillow, imageio-ffmpeg and Playwright, and an installed Chrome or Edge. `engine/common.py` was changed (marked) to find that browser without the installer's `tools.json`.
- **Subclip does the last mile:** the 9:16 film is imported with its sound as a separate music track, so the mix stays editable; loudness, review and export are native. An optional local narrator per spread and a closing text card are added options the original does not have.
- **X cut:** Subclip has no 7:8 canvas, so the engine's own 1008x1152 file is the X cut.
- The original SKILL.md is kept as references/original-skill.md so the folder has one SKILL.md.

**Install note:** `kit/engine/vendor/three.core.js` is about 1.5 MB. Subclip's in-app skill install leaves out files over 1 MB, so take the kit from this folder on GitHub (or the npx installer) when you want to render.

## Not test-rendered

This adaptation was not test-rendered as a full film in Subclip. Only the creator's example is shown: "Extreme Earth", 31 s, the original skill's own test run with six places, every fact checked against two sources.

We tried the engine's own `make.py doctor` check with the changed browser lookup: it found and started the installed Chrome, but on our heavily loaded test Mac the first page did not finish building within the engine's 240 s limit, so this check is not done. Run `make.py doctor` once before a first book.

<!-- examples:start -->

## Examples

<p align="center"><a href="examples/creator-example.mp4"><img src="https://subclipweb.subclip.app/agent-skills/community-readme/popup-book-studio/creator-example.gif" alt="Extreme Earth, 31 s: the original skill's own test run, six places, every fact checked against two sources, rendered on the CPU." width="480"></a><br><sub>Extreme Earth, 31 s: the original skill's own test run, six places, every fact checked against two sources, rendered on the CPU. <a href="examples/creator-example.mp4">Play with sound</a></sub></p>

<p align="center"><sub>Example by Theo (@theoardley), from the Pop-up Book Studio page, MIT.</sub></p>

<!-- examples:end -->

## Credits

Pop-up Book Studio by Theo, [@theoardley](https://x.com/theoardley): [creator page](https://theoardley.orderly-oak.workers.dev/r/popup-book-studio/) and [post on X](https://x.com/theoardley/status/2120561850802929711). MIT licence, kept byte for byte in [LICENSE](LICENSE) ("Copyright (c) 2026 popup-book-studio contributors"). three.js (`references/kit/engine/vendor/`, version 0.187.0) is included unchanged under its own MIT licence (`THREE_LICENSE.txt`). The look stills, starter and example books and the example video `examples/creator-example.mp4` are the creator's, from the same kit and page.
