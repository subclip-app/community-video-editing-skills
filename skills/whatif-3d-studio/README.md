Adapted for Subclip from https://theoardley.orderly-oak.workers.dev/r/whatif-3d-studio/ by theoardley, MIT

# What-if 3D studio for Subclip

<!-- cli:start -->
> Install from your terminal: `npx @subclip/community-skills install whatif-3d-studio`
<!-- cli:end -->

One "How a hole in your yard becomes ___" 3D Short, 60 to 75 seconds: a suburban house and a striped lawn over a block of soil cut open like a cake, so we see underground in cross-section, while a calm narrator builds an everyday thing step by step: "If you dig a hole in your yard and fill it with a hose, you have a pond. But... So you... This is a liner." Blender renders the picture from code with free CC0 textures and models; Subclip voices, captions, mixes and exports it. Every fact is checked and written into a facts file.

The creator's one-line prompt for the original guide:

```text
Make one video. You pick the topic.
```

Or name your own topic.

## What you get

- [SKILL.md](SKILL.md): the workflow from premise to export, with the Subclip tools for voice, word timing, captions, sound and export, and the rater before you post.
- [references/premise-and-script.md](references/premise-and-script.md): the format, the hard rules, how to pick the premise, the script engine, the fact-check pass and the creator's own score sheet.
- [references/scene-and-look.md](references/scene-and-look.md): the kit's world, animation verbs, camera and the look rules learned from blind ratings, then the stills loop and the smoke test.
- [references/subclip-assembly.md](references/subclip-assembly.md): voice first, word times from Subclip's transcript, the render import, one-word captions, sound and export.
- [references/blender-kit-setup.md](references/blender-kit-setup.md): what the creator installs once (Blender, the Poly Haven CC0 assets and where they go) and every creator-run command.
- [references/kit/](references/kit/): the original Blender kit (`world.py`, `build.py`), the worked pond example (`script.json`, `scene.py`), the smoke test, and two helpers added for Subclip (`timing_from_captions.py`, `frames_to_mp4.py`).
- [references/rater/](references/rater/RATER_PROMPT.md): the original blind 7-row rater prompt and its optional prep script.

## What was changed from the original

The original is one `CLAUDE.md` that unpacks a kit, creates a Python venv, installs packages, finds or downloads Blender, downloads about 570 MB of Poly Haven assets, the Nunito font and the Kokoro voice, then voices, mixes, captions and checks the video with Python and ffmpeg scripts. In this version:

- **Blender stays.** The scene kit is the craft, so `world.py` and `build.py` are kept as creator-run steps, as in the `stickman-whatif-studio` and `blender-scene-from-code` skills: headless `blender -b`, stills first, then frames. Subclip never runs them; it receives the rendered clip.
- **Assets:** the creator gets the CC0 files from Poly Haven themselves (the list and folder layout are in `blender-kit-setup.md`); the download scripts (`blender_path.py`, `fetch_assets.py`) are not included.
- **Voice:** Subclip local speech (`generate_local_speech`) with an approved calm male voice instead of Kokoro `am_michael`. The original failed any other voice; that check is replaced by the creator choosing the voice from samples and listening once. Kokoro stays an optional creator-run alternative.
- **Word timing:** Subclip's local transcription instead of faster-whisper. `timing_from_captions.py` turns the caption words into the `timing.json` that `build.py` reads, so digs, drops and cuts still land on the spoken words.
- **Captions, sound and finish:** native Subclip one-word captions (Nunito Black, white, dark outline, mid-screen), sound effects placed from the kit's `sfx.json` cues with licensed or owned sounds, a licensed or owned music bed, native ducking and loudness, and Subclip export, instead of `sound.py`, `finish.py` and `check.py`. The original synthesized its music and effects in code; that synthesizer is not included.
- `frames_to_mp4.py` turns the rendered frames into one silent clip inside Blender, with no ffmpeg.

## Our test

"How a Hole in Your Yard Becomes a Rainwater Cistern", 18.6 s, a short test of the format: the dig, the leak into the soil, the concrete tank, the dirty first rain and the first flush diverter, rendered with the kit as a 540x960 draft and voiced, captioned and mixed in Subclip: [watch it with sound](examples/cistern-reference.mp4) or see [one frame per second](examples/cistern-reference-sheet.jpg). The [silent preview](preview.mp4) was edited in Subclip from it. The example `examples/creator-example.mp4` is the creator's own pond example, made with the original guide (the creator notes that this copy was re-voiced with ElevenLabs; the guide itself uses a free local voice).

<!-- examples:start -->

## Examples

<p align="center"><a href="examples/cistern-reference.mp4"><img src="https://subclipweb.subclip.app/agent-skills/community-readme/whatif-3d-studio/cistern-reference.gif?v=2" alt="Our example: How a Hole Becomes a Rainwater Cistern, 18.6 s, Blender draft render, local voice and captions in Subclip. No AI model." height="480"></a><br><sub>Our example: How a Hole Becomes a Rainwater Cistern, 18.6 s, Blender draft render, local voice and captions in Subclip. No AI model. <a href="examples/cistern-reference.mp4">Play with sound</a></sub></p>

<p align="center"><img src="examples/cistern-reference-sheet.jpg" alt="Our example, one frame per second: the dig, the leak, the concrete tank, the dirty first rain and the first flush diverter." width="720"><br><sub>Our example, one frame per second: the dig, the leak, the concrete tank, the dirty first rain and the first flush diverter.</sub></p>

<p align="center"><a href="examples/creator-example.mp4"><img src="https://subclipweb.subclip.app/agent-skills/community-readme/whatif-3d-studio/creator-example.gif?v=2" alt="How a Hole in Your Yard Becomes a Pond, 66 s: the creator's worked example, blind-rated 59/70, re-voiced by the creator with ElevenLabs." height="480"></a><br><sub>How a Hole in Your Yard Becomes a Pond, 66 s: the creator's worked example, blind-rated 59/70, re-voiced by the creator with ElevenLabs. <a href="examples/creator-example.mp4">Play with sound</a></sub></p>

<p align="center"><sub>Our examples were made with this adaptation in Subclip for 0 credits. The last example is by Theo (@theoardley), from the What-if 3D Studio page, MIT.</sub></p>

<!-- examples:end -->

## Credits

What-if 3D Studio (`whatif-3d-studio`) by Theo, [@theoardley](https://x.com/theoardley): [creator page](https://theoardley.orderly-oak.workers.dev/r/whatif-3d-studio/) and [post on X](https://x.com/theoardley/status/2116684286837330374). MIT licence, kept byte for byte in [LICENSE](LICENSE) ("Copyright (c) 2026 whatif-3d-studio contributors"). The kit files in `references/kit/` (except the two Subclip helpers), the pond example and the rater are the creator's. The example video `examples/creator-example.mp4` is the creator's, from the same page. Our cistern reference uses "gentleguitarwithpad" by luckylittleraven (Freesound, CC BY 3.0) and CC0 effects from Freesound.

The original notes that the format comes from the "You Built It" page (TikTok, YouTube, Instagram) and that the guide is an independent rebuild with free tools; none of that page's videos or assets are included, and this adaptation keeps that rule. Textures, models and the sky are Poly Haven assets (CC0), fetched by the creator.
