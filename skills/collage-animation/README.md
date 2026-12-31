Original kit by <a href="https://x.com/Aygramm_" rel="nofollow">Ayomide Adeji</a> from <a href="https://x.com/Aygramm_/status/2135491929932702153" rel="nofollow">his Mona Lisa collage post</a>, copied unchanged with credit.

# Paper collage animation: 3D newspaper collage explainer films

<!-- cli:start -->
> Install from your terminal: `npx @subclip/community-skills install collage-animation`
<!-- cli:end -->

A paper collage animation skill for true stories. Every piece is real 3D paper with thickness, curl and soft shadows: halftone newsprint cut-outs with scissor borders, torn red and black scraps, ransom note letters that slap on one by one, and a camera that moves through the whole film in one take, diving through the holes in the wall. Pieces move at 15 steps a second like cut out animation while the camera stays smooth. One colour hero, everything else newsprint and one red.

This is Ayomide Adeji's free kit from [his post](https://x.com/Aygramm_/status/2135491929932702153), the one behind his 50 second film "The Mona Lisa: the empty wall", copied unchanged into [aygramm/](aygramm/): his Claude skill `paper-collage-film` (the three.js paper engine, the Python tools that cut, halftone and tear the pieces, 19 newsprint people, hats and a hand) and his workflow PDF. No After Effects, no Blender and no AI video: the paper, the rip and the camera are all code.

## The format this copies

- His post: [The Mona Lisa collage explainer](https://x.com/Aygramm_/status/2135491929932702153), about 213,000 views and 4,900 bookmarks in two days.
- His kit page: [Free paper collage kit](https://claude.ai/artifact/6xh6WERKQCm5hH6tWtPGe8).
- His profile: [@Aygramm_](https://x.com/Aygramm_), animated explainers and AI video workflows.

## What it does

- **One visual idea.** The story's object leaves a shape (her ripped-out silhouette as a red hole), and every scene lives in it. The last shot matches the first.
- **Real paper, real light.** Curved meshes with a paper bump texture, about 32 renders per frame for lens blur, soft shadows and motion blur.
- **Newspaper collage pieces.** Archive photos turned into newsprint dots with cream scissor borders, torn newspapers, ransom note letters in mixed fonts.
- **Voice first.** One narrator take; every picture lands on the word that names it.
- **Checked.** Stills at every key word and join, a frame check for blinks and dark frames, an honest score out of 10.

Want flat 2D paper instead, with sticker cut-outs and torn paper wipes in a 9:16 HyperFrames film? See [paper-explainer](../paper-explainer/).

## Our test

We ran the kit ourselves on the Great Molasses Flood of 15 January 1919: "The tank they painted brown", 47 s. The tank's round footprint is the torn hole the whole film lives in, the amber molasses wave is the one colour hero, and the last shot matches the first with the plaque in the hole. Real 1919 photos and front pages, three pieces from Nano Banana 3, the voice from ElevenLabs v4 (Brian), every line checked against two sources, and the sound mixed in Subclip. The script, sources and prompts are in [examples/test-molasses-prompt.txt](examples/test-molasses-prompt.txt).

## Install

In Subclip: **Skills > Add skill**, paste `https://github.com/subclip-app/community-video-editing-skills/tree/main/skills/collage-animation`. In Claude Code, Codex or Cursor: `npx @subclip/community-skills install collage-animation`. The engine renders on your computer with ffmpeg, Python, Node.js with Playwright and Chrome or Edge.

## Try it

- "Make a paper collage explainer about the Great Molasses Flood of 1919. Fact-check it first and tell me the cost before you spend any credits."
- "Collage animation, 9:16, about how penicillin was found on a dirty dish."
- "Use the free voice and archive photos only."

## What is inside

- `SKILL.md`: the rules of the look and how to run the kit.
- `SUBCLIP.md`: written by Subclip. His pictures and voice through Subclip (GPT Image as he used it, or the cheaper Nano Banana 3 with his mask tool; ElevenLabs v4 voice Brian), then mix, check and export in Subclip.
- `aygramm/paper-collage-film/`: his skill, unchanged apart from two lines: the engine loads three.js 0.160.0 from the jsDelivr CDN instead of a 1.3 MB bundled copy, and `new.sh` finds his pictures in `examples/`.
- `examples/aygramm/`: his workflow PDF (`Mona-Lisa-Paper-Collage-Workflow.pdf`), his `paper-collage-film/assets/` (the people, hats and hand pictures `new.sh` copies into each film) and his storyboard, unchanged (installed with `--with-examples`).
- `examples/`: our own test film first ([how we made it](examples/test-molasses-prompt.txt)), then his film, the rip, the ending, his look reference and his storyboard.

<!-- examples:start -->

## Examples

<p align="center"><a href="examples/test-molasses-flood.mp4"><img src="https://subclipweb.subclip.app/agent-skills/community-readme/collage-animation/test-molasses-flood.gif?v=2" alt="Test output: the 1919 Molasses Flood in his engine, Nano Banana 3 pieces, ElevenLabs v4 voice Brian, mixed in Subclip." width="480"></a><br><sub>Test output: the 1919 Molasses Flood in his engine, Nano Banana 3 pieces, ElevenLabs v4 voice Brian, mixed in Subclip. <a href="examples/test-molasses-flood.mp4">Play with sound</a></sub></p>

<p align="center"><img src="examples/test-molasses-contact-sheet.jpg" alt="Our 47 s test at one frame every two seconds: the round hole, the brown tank, the wave, the dive, the plaque." width="720"><br><sub>Our 47 s test at one frame every two seconds: the round hole, the brown tank, the wave, the dive, the plaque.</sub></p>

<p align="center"><a href="examples/aygramm-mona-lisa-empty-wall.mp4"><img src="https://subclipweb.subclip.app/agent-skills/community-readme/collage-animation/aygramm-mona-lisa-empty-wall.gif?v=2" alt="From the creator's post: The Mona Lisa, the empty wall. 50 s, one camera move, real 1911 photos, built in code." width="480"></a><br><sub>From the creator's post: The Mona Lisa, the empty wall. 50 s, one camera move, real 1911 photos, built in code. <a href="examples/aygramm-mona-lisa-empty-wall.mp4">Play with sound</a></sub></p>

<p align="center"><a href="examples/aygramm-rip.mp4"><img src="https://subclipweb.subclip.app/agent-skills/community-readme/collage-animation/aygramm-rip.gif?v=2" alt="From the creator's post: the hand rip. She slaps onto the wall, gets torn out and flies past the lens." width="480"></a><br><sub>From the creator's post: the hand rip. She slaps onto the wall, gets torn out and flies past the lens. <a href="examples/aygramm-rip.mp4">Play with sound</a></sub></p>

<p align="center"><a href="examples/aygramm-ending.mp4"><img src="https://subclipweb.subclip.app/agent-skills/community-readme/collage-animation/aygramm-ending.gif?v=2" alt="From the creator's post: the ending matches the first shot. She drops back into the hole and the hats go up." width="480"></a><br><sub>From the creator's post: the ending matches the first shot. She drops back into the hole and the hats go up. <a href="examples/aygramm-ending.mp4">Play with sound</a></sub></p>

<p align="center"><img src="examples/aygramm-look.jpg" alt="From the creator's kit: the quality bar his skill opens first, newsprint plus one red and one colour hero." width="720"><br><sub>From the creator's kit: the quality bar his skill opens first, newsprint plus one red and one colour hero.</sub></p>

<p align="center"><img src="examples/aygramm-storyboard.jpg" alt="From the creator's kit: the storyboard of all 10 shots of the Mona Lisa film." height="480"><br><sub>From the creator's kit: the storyboard of all 10 shots of the Mona Lisa film.</sub></p>

<p align="center"><sub>Our test made in Subclip with his kit (sources and sound credits in examples/test-molasses-prompt.txt), then clips and stills from Ayomide Adeji's (@Aygramm_) post https://x.com/Aygramm_/status/2135491929932702153 and his free kit, made by him with Claude Code, three.js, GPT Image and ElevenLabs.</sub></p>

<!-- examples:end -->
