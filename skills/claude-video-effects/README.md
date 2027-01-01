Adapted for Subclip from the Instagram reel https://www.instagram.com/reel/Dgof1l7QWvy/ by Charlie Cumming (@charliecumming_), with no stated upstream license.

# Claude video effects

<!-- cli:start -->
> Install from your terminal: `npx @subclip/community-skills install claude-video-effects`
<!-- cli:end -->

Seventeen one-second effects for a person talking to camera, rebuilt in Subclip on a creator's own footage: orbit, couch wall, UI world, frame break, digital zoom, phone mockup, checklist, headline wall, zoom-through cut, chart grow, pull-back reveal, green screen, paper cut, doodle boil, vertigo, cover story and glass type. Then the showcase reel that plays them inside a card on the speaker's chest while effect chips light up one by one.

Each effect comes as two files an agent can read: a reference frame (`references/frames/`) to look at, and instructions (`references/shots/`) to follow. The instructions were corrected by building each shot, exporting it and comparing frames until the rebuild matched; `references/iteration-log.md` lists every correction.

## What you need

- A vertical talking head clip (or a screen recording with a camera box you can crop to 9:16).
- About 3.5 Subclip credits for the ten cloud cut-outs. Everything else is free.
- A voice track that names each effect, if you make the showcase.

## The format this copies

- Original reel: https://www.instagram.com/reel/Dgof1l7QWvy/ by Charlie Cumming (@charliecumming_), 20.9 s, "17 video effects claude can create". It is included as a credited example, and our full-frame test runs under his audio so each effect starts when he names it.

## Files

- `SKILL.md`: the workflow.
- `references/shots/`: one file per effect.
- `references/frames/`: our rebuilt frame for each effect and the showcase.
- `references/showcase-frame.md`: the outer reel.
- `references/subclip-gotchas.md`: editor behaviour to plan around.
- `references/iteration-log.md`: what changed between iterations.

Credit: format, effect names, the original reel and the voice in our test by Charlie Cumming. Instructions, reference frames and the test picture are our own.

<!-- examples:start -->

## Examples

<p align="center"><sub>Source video: <a href="https://www.youtube.com/watch?v=dnBHizki9Kw">iOS vs Web Apps: Which Should You Build in 2026?</a>, prosamik, Our own video</sub></p>

<p align="center"><a href="examples/claude-video-effects-full-frame-test.mp4"><img src="https://subclipweb.subclip.app/agent-skills/community-readme/claude-video-effects/claude-video-effects-full-frame-test.gif?v=2" alt="1. Our test: all 17 effects full frame on our own footage, each timed to the original voice naming it, 20.9 s." height="480"></a><br><sub>1. Our test: all 17 effects full frame on our own footage, each timed to the original voice naming it, 20.9 s. <a href="examples/claude-video-effects-full-frame-test.mp4">Play with sound</a></sub></p>

<p align="center"><img src="examples/claude-video-effects-full-frame-contact-sheet.jpg" alt="2. One frame per second of our test: 01 Orbit to 17 Glass type, then the outro and follow card." width="720"><br><sub>2. One frame per second of our test: 01 Orbit to 17 Glass type, then the outro and follow card.</sub></p>

<p align="center"><a href="examples/charlie-cumming-17-video-effects-original.mp4"><img src="https://subclipweb.subclip.app/agent-skills/community-readme/claude-video-effects/charlie-cumming-17-video-effects-original.gif?v=2" alt="3. The original reel by Charlie Cumming (@charliecumming_), instagram.com/reel/Dgof1l7QWvy. Credited example." height="480"></a><br><sub>3. The original reel by Charlie Cumming (@charliecumming_), instagram.com/reel/Dgof1l7QWvy. Credited example. <a href="examples/charlie-cumming-17-video-effects-original.mp4">Play with sound</a></sub></p>

<p align="center"><sub>Examples 1 and 2: built in Subclip by Claude Opus 5.5 over MCP on our own footage (youtube.com/@prosamik), audio from Charlie Cumming's reel. Example 3 is his original.</sub></p>

<!-- examples:end -->
