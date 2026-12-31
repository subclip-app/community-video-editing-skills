---
name: collage-animation
description: Paper collage animation by Ayomide Adeji (@Aygramm_). Makes a 40 to 55 s explainer film about a true story in real 3D paper built with three.js - halftone newsprint cut-outs with scissor borders, torn edges, soft shadows and lens blur, a hand ripping the hero off the wall, a camera that dives through holes in one continuous take, ransom note letters, one voice take, paper sounds and quiet music. Use when someone wants a collage animation, an animated collage or paper collage video, cut out animation, a newspaper or ransom note style explainer, a history, crime or true-story explainer in this look, or "like the Mona Lisa collage video", 16:9 or 9:16.
---

# Paper collage animation

Ayomide Adeji's free paper collage kit, copied unchanged in [aygramm/](aygramm/):

- [aygramm/paper-collage-film/](aygramm/paper-collage-film/): his Claude skill. Its [SKILL.md](aygramm/paper-collage-film/SKILL.md) is the method, `template/` is the three.js paper engine and the Python piece tools, `references/monalisa/` holds the full Mona Lisa film code, script and picture prompts. His `assets/` (19 newsprint people seen from behind, hats and a hand) and his storyboard are in [examples/aygramm/paper-collage-film/](examples/aygramm/paper-collage-film/): install with `--with-examples`, `new.sh` copies those pictures into each film. three.js 0.160.0 loads from the jsDelivr CDN, so rendering needs a network connection.
- [examples/aygramm/Mona-Lisa-Paper-Collage-Workflow.pdf](examples/aygramm/Mona-Lisa-Paper-Collage-Workflow.pdf): his workflow PDF with the tool list, all 10 shots with their lines, the 12 picture prompts, the two-part build prompt and the "make it yours" prompt.

For flat 2D paper instead (pictures cut out as stickers, torn paper sheets that wipe between scenes, a HyperFrames film that runs as a Subclip layer), use [paper-explainer](../paper-explainer/).

## The rules that make the look

1. **One visual idea.** The story's object leaves a shape, and every scene lives in that shape. First and last shot match, with one change.
2. **One colour hero.** Black-and-white newsprint plus one red. Only the hero is in full colour.
3. **Real material first.** Public domain archive photos before generated pictures. Check every licence.
4. **Three depth layers in every shot**, one continuous camera, no cuts or fades.
5. **Every picture lands on the word that names it**, key words as ransom note letters.
6. **Never invent.** Fact-check every line; keep single-source claims out of the voice.

## Run it

1. Read [aygramm/paper-collage-film/SKILL.md](aygramm/paper-collage-film/SKILL.md) and look at `references/look.jpg` first. Follow his steps and his stop points: script, look test of the main shot, storyboard, then credits.
2. Pick a true story with one strong object in the middle. Fact-check it and show sources before writing the script.
3. The engine renders on the creator's own computer: it needs a terminal agent (Claude Code, Codex or Cursor) with ffmpeg, Python, Node.js with Playwright and Chrome or Edge. His "First time on this computer" section lists what to check, and nothing is installed without asking.
4. Pictures, voice and music: his choices are GPT Image 2.6 with a transparent background (Codex CLI image generation is the same model at no Subclip credits), ElevenLabs eleven_v4 with the voice Brian, or the free Kokoro voice. In Subclip, Nano Banana 3 plus his mask tool is the cheaper picture route. Quote the cost before spending any credits.

## Reference

Our own test, made in Subclip: [examples/test-molasses-flood.mp4](examples/test-molasses-flood.mp4), "The tank they painted brown", the Great Molasses Flood of 15 January 1919 in 47 s. The tank's round footprint is a torn hole in a newsprint wall: the crowd stares into it, the tank rises in it and gets painted brown, rivets fly out of it, the amber molasses wave (the one colour hero) comes out of it, and the camera dives through it to the aftermath, the court and the signature, then through a second hole back to the same wall today with its plaque. Real 1919 photos and front pages from Wikimedia Commons, three pieces from Nano Banana 3, voice ElevenLabs v4 Brian, rendered with his engine and mixed in Subclip. The script, the sources for every line and the picture prompts are in [examples/test-molasses-prompt.txt](examples/test-molasses-prompt.txt).

## In Subclip

Read [SUBCLIP.md](SUBCLIP.md): make the pictures and the voice with his models through Subclip, render the film with his engine, then mix, check and export in Subclip.

Original kit: [paper-collage-film and the Mona Lisa workflow PDF](https://claude.ai/artifact/6xh6WERKQCm5hH6tWtPGe8) by Ayomide Adeji ([@Aygramm_](https://x.com/Aygramm_)), from [his post](https://x.com/Aygramm_/status/2135491929932702153). License not stated, copied unchanged with credit.
