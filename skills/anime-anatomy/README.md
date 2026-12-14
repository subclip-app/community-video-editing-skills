Original kit from [dsrx.vercel.app/r/anime-anatomy-skill](https://dsrx.vercel.app/r/anime-anatomy-skill) by Deser ([@Deserclaude](https://x.com/Deserclaude)), license not stated

# Anime anatomy muscle videos

<!-- cli:start -->
> Install from your terminal: `npx @subclip/community-skills install anime-anatomy`
<!-- cli:end -->

Anime anatomy videos made in code: a shirtless anime athlete on a dark studio background, each muscle lit in its own color the moment the narrator names it, leader lines with labels, exercise poses (curl, lateral raise, press, squat), word by word Impact captions and camera pushes. Good for gym and fitness explainers, "every muscle" series and anime muscle anatomy reels.

This is Deser's original kit, copied unchanged. Read [SKILL.md](SKILL.md) for how it works. It renders on your own computer with Node, Chrome, FFmpeg and the computer's own voice, for $0 and with no API keys.

## Inside Subclip, without Node

[SUBCLIP.md](SUBCLIP.md) (written by Subclip, not by Deser) shows how to run the same drawing engine inside the Subclip AI Editor, where an agent cannot run Node: his `anatomy.js` and `film.js` go into one HyperFrames layer with a small adapter from [subclip/](subclip/), Subclip local speech makes the voice, local transcription gives the word times, and Subclip renders and exports the video. It also lists the known limits.

## Our tests

Both are our own runs of his `examples/shoulders.json`:

- [Node renderer on a Mac](examples/shoulders-node-render.mp4): 29 s, free, rendered in 1.5 minutes with the Mac voice and his own sound.
- [Inside Subclip, no Node](examples/shoulders-subclip-route.mp4): 24 s, local voice marius, cloud render 6 credits, music "INTO THE UMBRA (LOOP)" by MadGravityStudio (Freesound, CC BY 4.0).

## Files

- `SKILL.md`: the creator's instructions, plan format and format rules.
- `scripts/`: the renderer (plan reader, canvas drawing, local speech and sound).
- `examples/shoulders.json`, `examples/arms.json`: two finished episodes.
- `assets/fonts/`: the Bebas Neue caption fallback font and its SIL Open Font License.
- `SUBCLIP.md`, `subclip/adapter.js`, `subclip/layer-shell.html`: ours, for running it inside Subclip.

## The format

Deser on X about anatomy videos and why they work: [this post](https://x.com/Deserclaude/status/2114424126400073746). Link only; none of his videos are hosted here.

<!-- examples:start -->

## Examples

<p align="center"><a href="examples/shoulders-node-render.mp4"><img src="https://subclipweb.subclip.app/agent-skills/community-readme/anime-anatomy/shoulders-node-render.gif?v=2" alt="Our run of his Node renderer on a Mac: shoulders example, 29 s, free, 1.5 min render, Mac voice, his own sound. No AI model." width="480"></a><br><sub>Our run of his Node renderer on a Mac: shoulders example, 29 s, free, 1.5 min render, Mac voice, his own sound. No AI model. <a href="examples/shoulders-node-render.mp4">Play with sound</a></sub></p>

<p align="center"><a href="examples/shoulders-subclip-route.mp4"><img src="https://subclipweb.subclip.app/agent-skills/community-readme/anime-anatomy/shoulders-subclip-route.gif?v=2" alt="Our run inside Subclip, no Node: his engine in one HyperFrames layer, local voice marius, cloud render 6 credits. No AI model." width="480"></a><br><sub>Our run inside Subclip, no Node: his engine in one HyperFrames layer, local voice marius, cloud render 6 credits. No AI model. <a href="examples/shoulders-subclip-route.mp4">Play with sound</a></sub></p>

<p align="center"><sub>Both videos are our test runs of Deser's examples/shoulders.json. Drawing engine and episode by Deser (@Deserclaude). Subclip route music: INTO THE UMBRA (LOOP) by MadGravityStudio (Freesound, CC BY 4.0), Subclip whooshes and riser.</sub></p>

<!-- examples:end -->

## Credits

Everything except this README, skill.yml, LICENSE, SUBCLIP.md, the subclip/ folder and our test media is by Deser, [@Deserclaude](https://x.com/Deserclaude), from [his page](https://dsrx.vercel.app/r/anime-anatomy-skill). The kit states no license; see [LICENSE](LICENSE).
