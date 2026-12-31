Original guide by <a href="https://www.instagram.com/siddhantt.ai/" rel="nofollow">Siddhant Agrawal</a> from <a href="https://www.instagram.com/p/DhZ4kyPTQWU/" rel="nofollow">his speech edit reel</a>, copied unchanged with credit.

# Speech motion edit: turn a speech into a kinetic typography reel

<!-- cli:start -->
> Install from your terminal: `npx @subclip/community-skills install speech-motion-edit`
<!-- cli:end -->

Take 30 good seconds of a real speech and let every line act itself out. Black and white photos are cut out so the object moves by itself: a game console snaps together on "Make one.", the 't falls off "can't". Exactly one thing in each shot is red. Set-up words are small, the key word is twice as big, and every word lands on the frame it is spoken. The speaker stays cut out on screen for at least half of the reel.

This is Siddhant Agrawal's free guide "How to turn a speech into this edit, with Claude", copied unchanged into [siddhantt/](siddhantt/) (its text) and [examples/siddhantt/](examples/siddhantt/) (the PDF): six style rules, five examples of how a line became a picture, four copy-paste prompts from picking the speech to the final render, rules for editing a real person, and a troubleshooting list.

## The format this copies

- His reel: [the speech edit, made with Claude](https://www.instagram.com/p/DhZ4kyPTQWU/), a 2013 White House speech cut into a 9:16 edit.
- His account: [@siddhantt.ai](https://www.instagram.com/siddhantt.ai/), AI and tech.
- His guide links to his paid Motion Graphics Toolkit. It is not part of this skill.

## What it does

- **Act it out.** One picture and one action per line, a new picture every 1 to 2 seconds.
- **One red thing.** Cream, near-black and white, and exactly one red object in each shot.
- **Type on the voice.** Small set-up words, a big key word, each on its word time.
- **Real person rules.** No voice cloning, no changed face, no changed meaning, and an end card that says it is shortened.
- **In Subclip.** Transcript cuts, free background removal for the cut-outs, HyperFrames layers for the shots, sound and a transcript check of the final mix. See [SUBCLIP.md](SUBCLIP.md).

## Our test

Two shots in one HyperFrames layer, made in Subclip with no AI model and no real person: a local voice says "Make one. And don't let anyone tell you, you can't." A handheld console photo, cut out with Subclip's free background removal, flies in as two halves, snaps on "one" and turns red. A red circle wipes to a bronze statue cut out the same way, the small words land as they are spoken, CAN'T lands with a deep hit and its red 'T falls off. Credits: [examples/test-speech-motion-notes.txt](examples/test-speech-motion-notes.txt).

## Install

In Subclip: **Skills > Add skill**, paste `https://github.com/subclip-app/community-video-editing-skills/tree/main/skills/speech-motion-edit`. In Claude Code, Codex or Cursor: `npx @subclip/community-skills install speech-motion-edit`.

## Try it

- "Use the speech motion edit skill on my own keynote recording. Suggest three 30 second cuts first."
- "Plan the shot list for this speech: one red thing per shot, free photos only, and wait for my OK."
- "Make the line 'build it yourself' act itself out with a cut-out photo."

## What is inside

- `SKILL.md`: the rules, the four steps and the real person rules.
- `SUBCLIP.md`: written by Subclip. Each step with Subclip tools.
- `siddhantt/`: his guide, unchanged: its text. The PDF is in `examples/siddhantt/` (installed with `--with-examples`).
- `examples/`: our two-shot test, its contact sheet, then his reel in full.

<!-- examples:start -->

## Examples

<p align="center"><a href="examples/test-speech-motion-make-one-cant.mp4"><img src="https://subclipweb.subclip.app/agent-skills/community-readme/speech-motion-edit/test-speech-motion-make-one-cant.gif?v=2" alt="Test output: our two shots in one HyperFrames layer, Make one. and You can't., local voice, free background removal, no AI model." height="480"></a><br><sub>Test output: our two shots in one HyperFrames layer, Make one. and You can't., local voice, free background removal, no AI model. <a href="examples/test-speech-motion-make-one-cant.mp4">Play with sound</a></sub></p>

<p align="center"><img src="examples/test-speech-motion-contact-sheet.jpg" alt="Our test at a frame every half second: the console snaps together and turns red, the red circle wipe, the 'T falls off CAN'T." width="720"><br><sub>Our test at a frame every half second: the console snaps together and turns red, the red circle wipe, the 'T falls off CAN'T.</sub></p>

<p align="center"><a href="examples/siddhantt-speech-edit-full-reel.mp4"><img src="https://subclipweb.subclip.app/agent-skills/community-readme/speech-motion-edit/siddhantt-speech-edit-full-reel.gif?v=2" alt="From the creator's reel: his edit of a 2013 White House speech playing in the editor, with Claude Code beside it. Full reel." height="480"></a><br><sub>From the creator's reel: his edit of a 2013 White House speech playing in the editor, with Claude Code beside it. Full reel. <a href="examples/siddhantt-speech-edit-full-reel.mp4">Play with sound</a></sub></p>

<p align="center"><sub>Our test made in Subclip (credits in examples/test-speech-motion-notes.txt), then Siddhant Agrawal's reel https://www.instagram.com/p/DhZ4kyPTQWU/ in full (guide: https://drive.google.com/file/d/1eiTWpzyZI6jZDjku2r1DUfPLU8-YOruS/view), made by him with Claude Code.</sub></p>

<!-- examples:end -->
