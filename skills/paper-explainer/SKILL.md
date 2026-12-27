---
name: paper-collage-explainer
description: Paper explainer by Ryan Simpson (@ryanprompts). Makes a faceless, narrated 9:16 paper collage explainer in code, where every piece is a paper cut-out - pictures cut out as stickers with a white torn edge, torn paper sheets that wipe between scenes, stop motion sway on 3-frame holds under a smooth camera, typewriter titles with a script accent word, captions timed to the voice and an old TV that plays the film back at the end. Built as a HyperFrames film that runs as a layer in Subclip. Use for a paper explainer, paper cut out animation, a torn paper effect or torn paper transition, stop motion paper animation, sticker cut-outs or "like the paper explainer reel". Not for talking-head edits.
---

# Paper explainer

Ryan Simpson's paper explainer kit, copied unchanged in [ryanprompts/](ryanprompts/). His [SKILL.md](ryanprompts/SKILL.md) is the method. The worked example is the whole film: [ryanprompts/index.html](ryanprompts/index.html), 23.6 s, built from `film.css` and `film.js` by `tools/build.py`. Read it for real timings: how each cut-out lands, the torn sheet scene changes, the caption blocks and the sound cue list.

This is a 2D sticker film. For real 3D paper with thickness, curl, light and a camera that dives through holes, use [collage-animation](../collage-animation/) instead.

## The look, in short

1. **Everything is paper.** Pictures become stickers with a white torn edge. Plates are watercolour, sky and paper textures. Scene changes are torn sheets wiping across on the music's half-beats.
2. **Hand-made motion, smooth camera.** Pieces are thrown on from below with a small turn and settle with an overshoot, then sway on 3-frame holds. The camera moves on every frame.
3. **Voice first.** Everything inside a scene is timed to the narration's word times.
4. **Type.** A typewriter mono for titles and the big caption word, a script for the small accent word above it, Inter Tight for the line under it.
5. **Signature moments.** A prompt bar types the request at the open, a raw picture is revealed behind its sticker with the cut line traced, and an old TV plays the film back at the end.

## Run it

1. Write the script and make the voice. Get word times.
2. Make one picture per subject on a flat green or magenta screen (clouds on black), then cut each out as a sticker.
3. Edit the scenes in `film.js` and the markup, captions and sound cues in `tools/build.py`, then build `index.html`.
4. Add voice, music and effects you have the rights to. His kit ships with no sound.
5. Check stills at every key word and across every wipe, then render.

His tools (`cut.py`, `torn.py`, `raw.py`, `mix.py`, `blend.sh`, `tvclip.sh`, `snap.sh`, `strips.sh`) need a command line video encoder, Python with numpy and OpenCV, and `npx hyperframes`, as his SKILL.md lists. In Subclip every one of them is optional: [SUBCLIP.md](SUBCLIP.md) maps each step to a Subclip tool.

## Reference

Our own test, made in Subclip: [examples/test-paper-explainer-penny.mp4](examples/test-paper-explainer-penny.mp4), a 6.5 s scene in his style. One local voice line ("In 1840, one penny sent a letter anywhere in Britain."), two stock photos cut out as stickers with Subclip's free background removal, his cream torn sheet as the opening wipe, his blue paper plate, paper tear and paper slap sounds, all in one HyperFrames layer timed to the word times. No AI model. Notes and credits: [examples/test-paper-explainer-notes.txt](examples/test-paper-explainer-notes.txt).

## In Subclip

Read [SUBCLIP.md](SUBCLIP.md): run his film as a HyperFrames layer, make new scenes with Subclip's voice, background removal, sound library and frame checks, and export in Subclip.

The format this copies: [Ryan Simpson's paper explainer reel](https://www.instagram.com/p/DhELXmcBvvD/) and his account [@ryanprompts](https://www.instagram.com/ryanprompts/).

Original kit: the paper explainer skill by Ryan Simpson ([@ryanprompts](https://www.instagram.com/ryanprompts/)), from [his reel](https://www.instagram.com/p/DhELXmcBvvD/). License not stated, copied unchanged with credit.
