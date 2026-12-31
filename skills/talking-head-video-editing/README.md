Adapted for Subclip from [blotato/contentskills](https://github.com/blotato/contentskills) by Blotato, MIT.

# Talking head video editing

<!-- cli:start -->
> Install from your terminal: `npx @subclip/community-skills install talking-head-video-editing`
<!-- cli:end -->

Turn a talking head video into vertical shorts in Subclip. The skill picks the moments that stand on their own, cuts mistakes, repeats, filler, breaths and pauses by measuring the sound (not by trusting the transcript), frames the face 9:16, punches in on every jump cut, keeps captions off the face and inside the app safe zone, adds motion graphics from Subclip's template library on the beats you explain, and runs a pass or fail check before export.

Example request: "Here is my 12 minute YouTube video. Find the three best moments for Shorts and edit them: tight cuts, punch-ins, captions under my chin."

What changed from the original: ContentSkills runs its own web app, Python pipeline, local Whisper and ffmpeg, and Borumi's editor. Here everything runs on Subclip's own tools: script and idle cuts, audio analysis, face detection and framing, dynamic captions placed off faces, and frame checks. A new first step picks the moments of a long video that fit short form. Blotato's four talking head playbooks (`make-video`, `edit-first-draft`, `quality-check`, `sound-design`) are kept unchanged in `blotato/`. Their faceless videos, themes library, social posting and writing skills were left out.

## The format this copies

- [Blotato ContentSkills](https://github.com/blotato/contentskills): "One raw take, edited by Claude", the talking head example in the README.

<!-- examples:start -->

## Examples

<p align="center"><sub>Source video: <a href="https://www.youtube.com/watch?v=dnBHizki9Kw">iOS vs Web Apps: Which Should You Build in 2026?</a>, prosamik, Our own video</sub></p>

<p align="center"><a href="examples/people-trust-local-apps.mp4"><img src="https://subclipweb.subclip.app/agent-skills/community-readme/talking-head-video-editing/people-trust-local-apps.gif?v=2" alt="1. People trust local apps, 32 s: sound-first cuts, punch-ins, four Subclip motion templates above a big face card. No AI model." height="480"></a><br><sub>1. People trust local apps, 32 s: sound-first cuts, punch-ins, four Subclip motion templates above a big face card. No AI model. <a href="examples/people-trust-local-apps.mp4">Play with sound</a></sub></p>

<p align="center"><a href="examples/web-apps-ship-fixes-fast.mp4"><img src="https://subclipweb.subclip.app/agent-skills/community-readme/talking-head-video-editing/web-apps-ship-fixes-fast.gif?v=2" alt="2. Web apps ship fixes fast, 29 s: hard punch-ins on jump cuts, highlight, status and hour count templates. No AI model." height="480"></a><br><sub>2. Web apps ship fixes fast, 29 s: hard punch-ins on jump cuts, highlight, status and hour count templates. No AI model. <a href="examples/web-apps-ship-fixes-fast.mp4">Play with sound</a></sub></p>

<p align="center"><img src="examples/people-trust-local-apps-contact-sheet.jpg" alt="3. One frame per second of short 1: the hook card, full face shots and graphic beats with captions under the chin." height="480"><br><sub>3. One frame per second of short 1: the hook card, full face shots and graphic beats with captions under the chin.</sub></p>

<p align="center"><a href="examples/blotato-one-raw-take-edited-by-claude.mp4"><img src="https://subclipweb.subclip.app/agent-skills/community-readme/talking-head-video-editing/blotato-one-raw-take-edited-by-claude.gif?v=2" alt="4. By Blotato: one raw take, edited by Claude with their original ContentSkills pipeline (from the upstream README)." height="480"></a><br><sub>4. By Blotato: one raw take, edited by Claude with their original ContentSkills pipeline (from the upstream README). <a href="examples/blotato-one-raw-take-edited-by-claude.mp4">Play with sound</a></sub></p>

<p align="center"><sub>Shorts 1 and 2: cut from our own tutorial (youtube.com/@prosamik) by Claude Opus 5.5 in Subclip, 0 credits, local Whisper captions, Subclip motion templates, no AI model. Example 4 is by Blotato (MIT), from blotato/contentskills.</sub></p>

<!-- examples:end -->
