Adapted for Subclip from https://theoardley.orderly-oak.workers.dev/r/moment-reel/ by theoardley, MIT

# Moment Reel for Subclip

<!-- cli:start -->
> Install from your terminal: `npx @subclip/community-skills install moment-reel`
<!-- cli:end -->

One famous sports moment, told as a 30 to 50 second vertical cartoon story: the act first ("He punched the ball into the net with his hand..."), then the chain that led to it, the context, the reveal and the consequence. Flat 2D cartoon people with bold colours, thick outlines and expressive faces, comic freezes on the key instant, a TV replay with an arrow, the crowd and the press room, a new picture every one or two seconds, a local voice-over and 2 to 4 word captions. Every fact is checked on the web first and kept in a sources file.

The creator's prompt for the original skill:

```text
make a moment reel of the Hand of God
```

Or name any famous moment, or say "you pick".

Our own run of this adaptation is the first example below: Panenka's chipped penalty in the Euro 1976 final, 33 s, made in Subclip with a local voice, the kit's cartoon library in a HyperFrames layer and CC0 sounds (0 credits, no AI model). The creator's Hand of God reel follows it; it was made with the original skill (its voice is an outside service).

## What you get

- [SKILL.md](SKILL.md): the workflow from facts to export, with the Subclip tools for voice, word timing, the cartoon layers, captions, sound and export.
- [references/story_formula.md](references/story_formula.md), [references/shots.md](references/shots.md), [references/sports.md](references/sports.md): the creator's story formula, shot types and transitions, and the facts and real sizes to get for each sport.
- [references/cartoon-library.md](references/cartoon-library.md): how to write a reel's `moment.js` with the cartoon library, and what the creator learned on Hand of God.
- [references/subclip-assembly.md](references/subclip-assembly.md): voice first, word times from Subclip's transcript, the cartoon as HyperFrames layers, caption style, sound and export.
- [references/kit/](references/kit/): the creator's cartoon library (`cartoon.js`), `new_reel.py`, `check_script.py`, `plan.py`, `sound.py` and `_common.py`, two helpers added for Subclip (`timing_from_captions.py`, `build_layer.py`), and the full Hand of God example (sources, beats, script, shot plan and all 46 shots).
- [references/original-skill.md](references/original-skill.md): the creator's original SKILL.md, without its setup and key steps.

## What was changed from the original

The original installs a Python environment, the Kokoro voice, faster-whisper and a font, finds or installs a browser, draws every frame in headless Chrome and makes both cuts with ffmpeg. In this version:

- **Picture:** the same cartoon library, but drawn inside Subclip as HyperFrames layers. `build_layer.py` puts the shot plan, `cartoon.js` and the reel's `moment.js` into one layer source, so each frame is still drawn from its frame number alone. Two names in `cartoon.js` changed for Subclip's layer checks (the top-down player marker is `C.piece`, and `C.paperCanvas()` returns the paper texture as a canvas); both changes are marked in the file.
- **Voice:** Subclip local speech instead of Kokoro, and no outside voice service.
- **Word timing:** Subclip's local transcription instead of faster-whisper. `timing_from_captions.py` (built from the original's `import_voice.py` and the chunker in `narrate.py`) writes the same `timing.json`, so `plan.py` works unchanged, and the caption pages that match each picture.
- **Captions, loudness and export:** native Subclip captions in the original style (white Nunito Black, soft shadow, 78% down) and Subclip export instead of `encode.py`.
- **Sound:** the original's `sound.py` stays as an optional creator-run step that synthesizes the crowd, effects and music bed; Subclip's public audio library is the other route.
- **The 7:8 X cut** is not available as a Subclip canvas; a square cut through the library's wide-frame re-framing is described but untested.
- **Checks:** Subclip contact sheets and frames instead of `check.py`.
- Not included: `setup.py`, `narrate.py`, `import_voice.py`, `encode.py`, `check.py`, the Chrome renderer and the animatic renderer.

<!-- examples:start -->

## Examples

<p align="center"><a href="examples/panenka-reference.mp4"><img src="https://subclipweb.subclip.app/agent-skills/community-readme/moment-reel/panenka-reference.gif?v=2" alt="Our example: Panenka's chipped penalty, Euro 1976 final, 33 s, facts checked first. No AI model, local voice, CC0 sounds." height="480"></a><br><sub>Our example: Panenka's chipped penalty, Euro 1976 final, 33 s, facts checked first. No AI model, local voice, CC0 sounds. <a href="examples/panenka-reference.mp4">Play with sound</a></sub></p>

<p align="center"><img src="examples/panenka-reference-sheet.jpg" alt="Our example, one frame per second: the chip freeze, the keeper's dive, 2-2, the miss over the bar, beer and chocolate, PANENKA." width="720"><br><sub>Our example, one frame per second: the chip freeze, the keeper's dive, 2-2, the miss over the bar, beer and chocolate, PANENKA.</sub></p>

<p align="center"><a href="examples/creator-example.mp4"><img src="https://subclipweb.subclip.app/agent-skills/community-readme/moment-reel/creator-example.gif?v=2" alt="The Hand of God, 1986, 48 s: the creator's example made with the original skill (its voice is an outside service)." height="480"></a><br><sub>The Hand of God, 1986, 48 s: the creator's example made with the original skill (its voice is an outside service). <a href="examples/creator-example.mp4">Play with sound</a></sub></p>

<p align="center"><img src="examples/creator-cover-7x8.jpg" alt="The creator's 7:8 cover for the same reel, from the original download." height="480"><br><sub>The creator's 7:8 cover for the same reel, from the original download.</sub></p>

<p align="center"><sub>Our Panenka reel was made in Subclip with a local voice and the kit's cartoon library in a HyperFrames layer; sounds are CC0 from Freesound (Vogyik, bittermelonheart, Krizin, bigcat_smauls) and the Subclip SFX library. Creator example by Theo (@theoardley), from the Moment Reel page, MIT.</sub></p>

<!-- examples:end -->

## Credits

Moment Reel (`moment-reel`) by Theo, [@theoardley](https://x.com/theoardley): [creator page](https://theoardley.orderly-oak.workers.dev/r/moment-reel/) and [post on X](https://x.com/theoardley/status/2117521287153160216). MIT licence, kept byte for byte in [LICENSE](LICENSE) ("Copyright (c) 2026 moment-reel contributors"). The kit files, the Hand of God example and the reference notes are the creator's, with the changes listed above. The example video `examples/creator-example.mp4` and the cover `examples/creator-cover-7x8.jpg` are the creator's, from the same page and download.

The original notes that its flat cartoon look is in the spirit of the history-as-a-cartoon channels (OverSimplified and others), that its story formula and caption style follow Zack D. Films (youtube.com/@zackdfilms), studied frame by frame, and that nothing of theirs is copied. Its first version used an era TV look made in code, an idea from lemo-opuscar (github.com/lemomo-ai/lemo-opuscar). Famous players stay caricatures: hair, build, kit and number, never a traced or realistic face.
