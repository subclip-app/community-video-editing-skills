Adapted for Subclip from https://theoardley.orderly-oak.workers.dev/r/perfect-loop/ by theoardley, MIT

# Perfect loop for Subclip

<!-- cli:start -->
> Install from your terminal: `npx @subclip/community-skills install perfect-loop`
<!-- cli:end -->

A 7-second vertical Short whose last frame flows straight into its first, so it replays forever and people watch it 3 or 4 times before they notice. One cute character does one action that undoes itself: a blob drinks a potion and pops back, a cactus sneezes its petals off and they float home, a toaster flips its toast and catches it. Chunky, toy-like shapes with soft shadows, no words on screen, a pop, a tick and a whoosh, and a seam check that proves the join is invisible.

The creator's prompt for the original skill:

```text
make me a perfect loop
```

Add a one-line story ("a toaster pops toast that flips and lands back in the slot") or say "you pick".

## What you get

- [SKILL.md](SKILL.md): the workflow from story to export in Subclip, the hard rules, the seam check and our test.
- [references/rules.md](references/rules.md): the creator's rules (story shape, the look, loop-safe animation tools, sound, what the tests taught), unchanged.
- [references/subclip-loop-layer.md](references/subclip-loop-layer.md): how the original `draw(t)` canvas runs as one HyperFrames layer, the sound from Subclip's catalog, export and the seam check.
- [references/original-skill.md](references/original-skill.md): the original SKILL.md text, without its install section.
- [references/examples/](references/examples/): the creator's blob, cactus and snail (drawing code, beats, seam reports) and our toaster test (the HyperFrames source and its beats).
- [references/kit/seam_check_mp4.py](references/kit/seam_check_mp4.py): an optional creator-run seam check of the exported MP4 (numpy, Pillow, ffmpeg).

## What was changed from the original

The original installs a Python venv, Playwright and a browser, renders `loop.html` frame by frame in headless Chrome, synthesizes the sound with numpy and encodes every cut with ffmpeg. In this version:

- **Picture:** the same canvas and pure `draw(t)`, wrapped in one HyperFrames layer whose paused GSAP timeline calls `draw` at the seek time. Subclip previews, renders and exports it; nothing is installed.
- **Frame checks:** `get_timeline_contact_sheet` across the loop, with 0, 0.033, 6.933 and 6.967 on one sheet for the seam, instead of opening PNG files.
- **Sound:** short pop, click and whoosh effects from Subclip's free catalog (`search_public_audio`, `import_public_asset_to_timeline`), placed on the cue frames, first and last 0.2 s silent. The creator can still import their own synthesized WAV.
- **Seam check:** the original's rule, applied to the exported MP4 by an optional helper instead of to rendered PNGs. The purity test (draw(7) equals draw(0)) becomes the contact-sheet look plus that number.
- **Outputs:** one 7 s 1080x1920 MP4 from `export_video`. The 3x loop and the 7:8 cut for X are made only when asked.
- The setup, new_loop, make and seam_check scripts are not included; the template is the creator's blob example.

## Examples

- `examples/our-frog-fly-loop.mp4`: our example, a frog snaps a fly, puffs up and hiccups it back out, the 7 s loop played 3 times (details in the Reference section of [SKILL.md](SKILL.md)), with its [one-second contact sheet](examples/our-frog-fly-loop-contact-sheet.jpg).
- `examples/our-test-toaster-flip.mp4`: our first test, Toaster Flip, made with this Subclip version.
- `examples/creator-example.mp4`: the creator's sneezing cactus, played 3 times, from the Perfect Loop page.
- `preview.mp4` and `cover.jpg` are cut from our two loops, not from the creator's video.

<!-- examples:start -->

## Examples

<p align="center"><a href="examples/our-frog-fly-loop.mp4"><img src="https://subclipweb.subclip.app/agent-skills/community-readme/perfect-loop/our-frog-fly-loop.gif?v=2" alt="Our example: a frog snaps a fly, puffs up and hiccups it back out, a 7 s loop played 3 times with catalog sounds. No AI model." height="480"></a><br><sub>Our example: a frog snaps a fly, puffs up and hiccups it back out, a 7 s loop played 3 times with catalog sounds. No AI model. <a href="examples/our-frog-fly-loop.mp4">Play with sound</a></sub></p>

<p align="center"><img src="examples/our-frog-fly-loop-contact-sheet.jpg" alt="Our example as a contact sheet, one frame per second: the loop repeats with no visible restart. No AI model." width="720"><br><sub>Our example as a contact sheet, one frame per second: the loop repeats with no visible restart. No AI model.</sub></p>

<p align="center"><a href="examples/our-test-toaster-flip.mp4"><img src="https://subclipweb.subclip.app/agent-skills/community-readme/perfect-loop/our-test-toaster-flip.gif?v=2" alt="Our first test: Toaster Flip, 7 s, one HyperFrames layer and catalog sounds. Seam check PASS. No AI model." height="480"></a><br><sub>Our first test: Toaster Flip, 7 s, one HyperFrames layer and catalog sounds. Seam check PASS. No AI model. <a href="examples/our-test-toaster-flip.mp4">Play with sound</a></sub></p>

<p align="center"><a href="examples/creator-example.mp4"><img src="https://subclipweb.subclip.app/agent-skills/community-readme/perfect-loop/creator-example.gif?v=2" alt="The sneezing cactus, played 3 times: the creator's example from the Perfect Loop page." height="480"></a><br><sub>The sneezing cactus, played 3 times: the creator's example from the Perfect Loop page. <a href="examples/creator-example.mp4">Play with sound</a></sub></p>

<p align="center"><sub>Our examples were made with this adaptation in Subclip for 0 credits. The cactus example is by Theo (@theoardley), from the Perfect Loop page, MIT.</sub></p>

<!-- examples:end -->

## Credits

Perfect Loop by Theo, [@theoardley](https://x.com/theoardley): [creator page](https://theoardley.orderly-oak.workers.dev/r/perfect-loop/) and [post on X](https://x.com/theoardley/status/2118348027593121817). MIT licence, kept byte for byte in [LICENSE](LICENSE) ("Copyright (c) 2026 perfect-loop contributors"). The rules, the original skill text, the blob, cactus and snail examples and the seam rule are the creator's; `seam_check_mp4.py` is adapted from the creator's `seam_check.py`. The example video `examples/creator-example.mp4` is the creator's, from the same page.
