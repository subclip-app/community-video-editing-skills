Adapted for Subclip from https://theoardley.orderly-oak.workers.dev/r/history-i-guess/ by theoardley, MIT

# History, I Guess for Subclip

<!-- cli:start -->
> Install from your terminal: `npx @subclip/community-skills install history-i-guess`
<!-- cli:end -->

A fast, deadpan, 20 to 90 second vertical video of the whole history of one thing: a spinning globe that dives to every place the story goes, big lowercase text with misprinted colour edges building word by word in the picture, saturated colour cards about every second, held words whose letters spread apart, a jingle word, and a small grey year box. Every fact is checked first and kept in a sources file.

The creator's prompt for the original skill:

```text
make a history of coffee, i guess video
```

Or any thing you like, or "you pick".

We ran this adaptation in Subclip on 2026-12-08 for our example, `examples/our-paper-reference.mp4`: "history of paper, i guess", 24 s, eight local-voice lines, the kit's text layer and the flat map layer, with its [one-second contact sheet](examples/our-paper-contact-sheet.jpg). Details are in the Reference section of [SKILL.md](SKILL.md). Subclip's Cesium globe did not render in that run, locally or in the cloud, so the example uses `kit/flat_map.py`. `preview.mp4` and `cover.jpg` are cut from our example. The creator's example video was made with the original skill (its voice was recorded with an outside service; the original's default is a free local voice).

## What you get

- [SKILL.md](SKILL.md): the workflow from facts to export with the Subclip tools.
- [references/style.md](references/style.md): the creator's format guide: the shape of a video, the writing, the picture, the text styles, the sound and the checks.
- [references/library.md](references/library.md): every drawing call of the creator's library, with the patterns that make it read right.
- [references/subclip-assembly.md](references/subclip-assembly.md): how the original's parts map to Subclip: the voice, word times, the Cesium globe, the text and card layers, sound and export.
- [references/original-skill.md](references/original-skill.md): the creator's original SKILL.md, without its setup step.
- [references/kit/](references/kit/): the creator's 2D library `guess.js`, `new_video.py`, `check_script.py`, `check_cues.py` and `common.py`, three helpers added for Subclip (`timeline_from_captions.py`, `build_layer.py`, `flat_map.py`), and the four worked examples (internet, coffee, space travel, the olympics) with their sources, scripts, sound cues and scenes.

## What was changed from the original

The original installs a Python environment, the Kokoro voice and faster-whisper, downloads NASA's Earth maps and turns them into 8K textures, draws every frame in headless Chrome with three.js r128, synthesises the band and effects, and makes both cuts with ffmpeg. In this version:

- **The globe:** Subclip's own Cesium globe (the `map-explainer` template, routes from `plan_globe_route`) instead of the three.js planet with NASA maps. It dives and draws routes and labels, but it does not have the original's toon map colours, city lights, sea cables or gags standing on the planet; those jokes move to the text layer or a colour card. When the globe does not render (it failed in our 2026-12-08 run, locally and in the cloud), `kit/flat_map.py` makes a flat world map layer with the same dives and routes; our example uses it. `globe.js`, the NASA map download and the bundled three.js are not included.
- **Text, cards and gags:** the creator's `guess.js` runs inside Subclip HyperFrames layers (`build_layer.py`), drawn from the time alone, transparent where a scene paints nothing so the globe shows through. Its three.js props are left out of the layer (Subclip 3D layers or a 2D drawing instead). Two small renames in `guess.js` for Subclip's layer checks are marked in the file.
- **Voice and timing:** Subclip local speech and local transcription; `timeline_from_captions.py` writes the original's `timeline.json`, so scenes keep their word cues. Local speech has no speed setting, and a held word or a sung jingle depends on how the voice reads it.
- **Sound:** the original's synthesiser needs its own voice files and is not included; effects come from Subclip's public audio library at the `sounds.json` cues, and jingle stings or a bed from the library or `generate_music` with a quote.
- **Fonts:** Arimo, Comic Neue and VT323 are not included; the layer falls back to Arial, Comic Sans MS and Courier New.
- **The 7:8 X cut** has no Subclip canvas; the safe band rule is kept.
- Not included: `setup.py`, `narrate.py`, `import_voice.py`, `timeline.py`, `textures.py`, `sound.py`, `encode.py`, `check.py`, `render.py`, `globe.js`, `three.min.js` and the fonts.

<!-- examples:start -->

## Examples

<p align="center"><a href="examples/our-paper-reference.mp4"><img src="https://subclipweb.subclip.app/agent-skills/community-readme/history-i-guess/our-paper-reference.gif?v=2" alt="Our example: history of paper, i guess, 24 s, from China to Mainz on a flat map, local voice, sourced facts. No AI model." height="480"></a><br><sub>Our example: history of paper, i guess, 24 s, from China to Mainz on a flat map, local voice, sourced facts. No AI model. <a href="examples/our-paper-reference.mp4">Play with sound</a></sub></p>

<p align="center"><img src="examples/our-paper-contact-sheet.jpg" alt="Our example as a contact sheet, one frame per second: map dives, colour cards, held words and the end card. No AI model." width="720"><br><sub>Our example as a contact sheet, one frame per second: map dives, colour cards, held words and the end card. No AI model.</sub></p>

<p align="center"><a href="examples/creator-example.mp4"><img src="https://subclipweb.subclip.app/agent-skills/community-readme/history-i-guess/creator-example.gif?v=2" alt="1. History of the internet, i guess, 70 s: the creator's example made with the original skill (its voice is an outside service)." height="480"></a><br><sub>1. History of the internet, i guess, 70 s: the creator's example made with the original skill (its voice is an outside service). <a href="examples/creator-example.mp4">Play with sound</a></sub></p>

<p align="center"><img src="examples/creator-internet-cover.jpg" alt="2. The creator's cover for the same internet video, from the original download." height="480"><br><sub>2. The creator's cover for the same internet video, from the original download.</sub></p>

<p align="center"><img src="examples/creator-olympics-cover.jpg" alt="3. History of the olympics, i guess: the creator's cover for the colour-card style example." height="480"><br><sub>3. History of the olympics, i guess: the creator's cover for the colour-card style example.</sub></p>

<p align="center"><img src="examples/creator-coffee-cover-7x8.jpg" alt="4. History of coffee, i guess: the creator's 7:8 cover from the original skill's test run." height="480"><br><sub>4. History of coffee, i guess: the creator's 7:8 cover from the original skill's test run.</sub></p>

<p align="center"><sub>Our examples were made with this adaptation in Subclip; map land from Natural Earth, public domain. The other examples are by Theo (@theoardley), from the History, I Guess page and download, MIT. Globe imagery: NASA Earth Observatory, public domain.</sub></p>

<!-- examples:end -->

## Credits

History, I Guess (`history-i-guess`) by Theo, [@theoardley](https://x.com/theoardley): [creator page](https://theoardley.orderly-oak.workers.dev/r/history-i-guess/) and [post on X](https://x.com/theoardley/status/2118107664874177009). MIT licence, kept byte for byte in [LICENSE](LICENSE) ("Copyright (c) 2026 history-i-guess contributors"). The library, scripts, examples and references are the creator's, with the changes listed above. The example video `examples/creator-example.mp4` and the covers `examples/creator-internet-cover.jpg`, `examples/creator-olympics-cover.jpg` and `examples/creator-coffee-cover-7x8.jpg` are the creator's, from the same page and download; their globe imagery is NASA Earth Observatory (Blue Marble and Black Marble, public domain).

The original describes the format as a genre of internet history video (a deadpan, very fast history over a spinning planet with big misprinted text and sung jingles) and rebuilds the style from scratch: every line, drawing, melody and sound in it is new. Keep it that way.
