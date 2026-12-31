Original kit by <a href="https://www.instagram.com/ryanprompts/" rel="nofollow">Ryan Simpson</a> from <a href="https://www.instagram.com/p/DhELXmcBvvD/" rel="nofollow">his paper explainer reel</a>, copied unchanged with credit.

# Paper explainer: paper cut out animation with torn paper wipes, built in code

<!-- cli:start -->
> Install from your terminal: `npx @subclip/community-skills install paper-explainer`
<!-- cli:end -->

A faceless 9:16 explainer where every piece is paper. Pictures are cut out as stickers with a white torn edge, torn paper sheets wipe between scenes on the beat, and each piece is thrown onto the page and sways on 3-frame holds like stop motion paper animation, while the camera moves smoothly. Typewriter titles, a script accent word and clean captions follow the voice word by word, and an old TV plays the film back at the end.

This is Ryan Simpson's paper explainer kit, copied unchanged into [ryanprompts/](ryanprompts/): the whole 23.6 s film as a HyperFrames page (`index.html`, `film.css`, `film.js`), its cut-outs, plates and torn sheets, the word timings, and his Python and shell tools for keying, tearing, mixing and the motion blur blend. He removed the licensed sound and two commercial fonts himself; Inter Tight is included under the SIL OFL.

## The format this copies

- His reel: [From storyboard to final: the paper explainer](https://www.instagram.com/p/DhELXmcBvvD/), the hand drawn storyboard beside the finished film.
- His account: [@ryanprompts](https://www.instagram.com/ryanprompts/), Claude prompts and AI video.

## What it does

- **Sticker cut-outs.** Pictures made on a green or magenta screen are keyed and cut out with a white paper edge.
- **Torn paper effect.** Torn cream, blue and black sheets cover the frame, the scene changes under them, and they leave.
- **Stop motion feel.** Pieces land from below with an overshoot and sway on 3-frame holds. The camera stays smooth.
- **Voice first.** Every piece lands on the word that names it.
- **Runs in Subclip.** The film is HyperFrames, the engine of Subclip's motion layers. [SUBCLIP.md](SUBCLIP.md) maps each of his tools to a Subclip tool, so his Python and shell steps are optional.

Want real 3D paper instead, with curl, light and a camera that dives through holes? See [collage-animation](../collage-animation/).

## Our test

A 6.5 s scene in his style, made in Subclip with no AI model: a local voice line about the penny post of 1840, two stock photos cut out with Subclip's free background removal and given a white paper edge, his cream torn sheet as the opening wipe on his blue paper plate, and paper tear and slap sounds. Notes and credits: [examples/test-paper-explainer-notes.txt](examples/test-paper-explainer-notes.txt).

## Install

In Subclip: **Skills > Add skill**, paste `https://github.com/subclip-app/community-video-editing-skills/tree/main/skills/paper-explainer`. In Claude Code, Codex or Cursor: `npx @subclip/community-skills install paper-explainer`.

## Try it

- "Use the paper explainer skill. Make a 20 second paper explainer about how a paper plane flies, 9:16, local voice."
- "Cut these three product photos out as paper stickers and throw them on one by one as I say their names."
- "Add his torn paper wipe between my two scenes."

## What is inside

- `SKILL.md`: the look and how to run the kit.
- `SUBCLIP.md`: written by Subclip. Each of his tools mapped to a Subclip tool, how to run his film as a layer, and how to make a new scene.
- `ryanprompts/`: his kit, unchanged apart from three things that keep the npx install under its size limits: his finished 7 MB TV clip `assets/v/tv.mp4` and the Inter Tight font `assets/fonts/InterTight-Variable.ttf` are in `examples/ryanprompts/assets/` (installed with `--with-examples`), and the CSS falls back to Inter Tight from the jsDelivr CDN when the font file is not there. Copy the TV clip back to `ryanprompts/assets/v/` or run `tools/tvclip.sh` to make it again before rendering his film.
- `OFL-InterTight.txt`: the font licence for Inter Tight in his kit.
- `examples/`: our test scene first, then his full reel and each of its seven beats.

<!-- examples:start -->

## Examples

<p align="center"><a href="examples/test-paper-explainer-penny.mp4"><img src="https://subclipweb.subclip.app/agent-skills/community-readme/paper-explainer/test-paper-explainer-penny.gif?v=2" alt="Test output: our 6.5 s scene in his style in Subclip, local voice, two photos cut out as stickers, his torn sheet wipe, no AI model." height="480"></a><br><sub>Test output: our 6.5 s scene in his style in Subclip, local voice, two photos cut out as stickers, his torn sheet wipe, no AI model. <a href="examples/test-paper-explainer-penny.mp4">Play with sound</a></sub></p>

<p align="center"><img src="examples/test-paper-explainer-contact-sheet.jpg" alt="Our test scene at one frame a second: the torn sheet leaves, 1840 types on, the penny and the letter land as stickers." width="720"><br><sub>Our test scene at one frame a second: the torn sheet leaves, 1840 types on, the penny and the letter land as stickers.</sub></p>

<p align="center"><a href="examples/ryanprompts-paper-explainer-full-reel.mp4"><img src="https://subclipweb.subclip.app/agent-skills/community-readme/paper-explainer/ryanprompts-paper-explainer-full-reel.gif?v=2" alt="From the creator's reel: the full storyboard to final reel, the hand drawn plan on the left and the finished film on the right." height="480"></a><br><sub>From the creator's reel: the full storyboard to final reel, the hand drawn plan on the left and the finished film on the right. <a href="examples/ryanprompts-paper-explainer-full-reel.mp4">Play with sound</a></sub></p>

<p align="center"><a href="examples/ryanprompts-1-intro-hook.mp4"><img src="https://subclipweb.subclip.app/agent-skills/community-readme/paper-explainer/ryanprompts-1-intro-hook.gif?v=2" alt="From the creator's reel: beat 1, the intro hook. CUT OUT types on over a clock tower in a torn black frame." height="480"></a><br><sub>From the creator's reel: beat 1, the intro hook. CUT OUT types on over a clock tower in a torn black frame. <a href="examples/ryanprompts-1-intro-hook.mp4">Play with sound</a></sub></p>

<p align="center"><a href="examples/ryanprompts-2-torn-paper-transition.mp4"><img src="https://subclipweb.subclip.app/agent-skills/community-readme/paper-explainer/ryanprompts-2-torn-paper-transition.gif?v=2" alt="From the creator's reel: beat 2, torn paper. A cream sheet wipes the frame: this looks like paper, but it moves in code." height="480"></a><br><sub>From the creator's reel: beat 2, torn paper. A cream sheet wipes the frame: this looks like paper, but it moves in code. <a href="examples/ryanprompts-2-torn-paper-transition.mp4">Play with sound</a></sub></p>

<p align="center"><a href="examples/ryanprompts-3-green-screen-cutout.mp4"><img src="https://subclipweb.subclip.app/agent-skills/community-readme/paper-explainer/ryanprompts-3-green-screen-cutout.gif?v=2" alt="From the creator's reel: beat 3, a picture on a green screen is cut out like a sticker while the scissors trace it." height="480"></a><br><sub>From the creator's reel: beat 3, a picture on a green screen is cut out like a sticker while the scissors trace it. <a href="examples/ryanprompts-3-green-screen-cutout.mp4">Play with sound</a></sub></p>

<p align="center"><a href="examples/ryanprompts-4-code-logic.mp4"><img src="https://subclipweb.subclip.app/agent-skills/community-readme/paper-explainer/ryanprompts-4-code-logic.gif?v=2" alt="From the creator's reel: beat 4, every piece moves on its own, with a live readout of each value." height="480"></a><br><sub>From the creator's reel: beat 4, every piece moves on its own, with a live readout of each value. <a href="examples/ryanprompts-4-code-logic.mp4">Play with sound</a></sub></p>

<p align="center"><a href="examples/ryanprompts-5-parallax-skyscraper-pan.mp4"><img src="https://subclipweb.subclip.app/agent-skills/community-readme/paper-explainer/ryanprompts-5-parallax-skyscraper-pan.gif?v=2" alt="From the creator's reel: beat 5, one long camera move from the street to the sky with paper clouds. No cuts." height="480"></a><br><sub>From the creator's reel: beat 5, one long camera move from the street to the sky with paper clouds. No cuts. <a href="examples/ryanprompts-5-parallax-skyscraper-pan.mp4">Play with sound</a></sub></p>

<p align="center"><a href="examples/ryanprompts-6-typewriter-problem.mp4"><img src="https://subclipweb.subclip.app/agent-skills/community-readme/paper-explainer/ryanprompts-6-typewriter-problem.gif?v=2" alt="From the creator's reel: beat 6, the typewriter types AI CAN'T EDIT on a newspaper and a red line strikes it out." height="480"></a><br><sub>From the creator's reel: beat 6, the typewriter types AI CAN'T EDIT on a newspaper and a red line strikes it out. <a href="examples/ryanprompts-6-typewriter-problem.mp4">Play with sound</a></sub></p>

<p align="center"><a href="examples/ryanprompts-7-laptop-reveal-cta.mp4"><img src="https://subclipweb.subclip.app/agent-skills/community-readme/paper-explainer/ryanprompts-7-laptop-reveal-cta.gif?v=2" alt="From the creator's reel: beat 7, the laptop renders the file, then an old TV plays the film back before his PAPER card." height="480"></a><br><sub>From the creator's reel: beat 7, the laptop renders the file, then an old TV plays the film back before his PAPER card. <a href="examples/ryanprompts-7-laptop-reveal-cta.mp4">Play with sound</a></sub></p>

<p align="center"><sub>Our test made in Subclip (photo and sound credits in examples/test-paper-explainer-notes.txt), then clips from Ryan Simpson's reel https://www.instagram.com/p/DhELXmcBvvD/, made by him with Claude Code and HyperFrames.</sub></p>

<!-- examples:end -->
