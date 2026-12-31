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

<p align="center"><a href="examples/people-trust-local-apps.mp4"><img src="https://subclipweb.subclip.app/agent-skills/community-readme/talking-head-video-editing/people-trust-local-apps.gif?v=2" alt="1. People trust local apps, 32 s: cutouts on bold backgrounds, B-roll, big words, motion templates, music and sound effects." height="480"></a><br><sub>1. People trust local apps, 32 s: cutouts on bold backgrounds, B-roll, big words, motion templates, music and sound effects. <a href="examples/people-trust-local-apps.mp4">Play with sound</a></sub></p>

<p align="center"><a href="examples/web-apps-ship-fixes-fast.mp4"><img src="https://subclipweb.subclip.app/agent-skills/community-readme/talking-head-video-editing/web-apps-ship-fixes-fast.gif?v=2" alt="2. Web apps ship fixes fast, 32 s: cutouts, stock and screen B-roll, a deploy card, big words, a follow end card, music and sfx." height="480"></a><br><sub>2. Web apps ship fixes fast, 32 s: cutouts, stock and screen B-roll, a deploy card, big words, a follow end card, music and sfx. <a href="examples/web-apps-ship-fixes-fast.mp4">Play with sound</a></sub></p>

<p align="center"><a href="examples/app-ranks-decay-seo-compounds.mp4"><img src="https://subclipweb.subclip.app/agent-skills/community-readme/talking-head-video-editing/app-ranks-decay-seo-compounds.gif?v=2" alt="3. App ranks decay, SEO compounds, 40 s: cutouts, his own notes as B-roll, an app grid, a growth chart, music and sfx." height="480"></a><br><sub>3. App ranks decay, SEO compounds, 40 s: cutouts, his own notes as B-roll, an app grid, a growth chart, music and sfx. <a href="examples/app-ranks-decay-seo-compounds.mp4">Play with sound</a></sub></p>

<p align="center"><img src="examples/people-trust-local-apps-contact-sheet.jpg" alt="4. One frame per second of short 1: something new on screen every one to two seconds." height="480"><br><sub>4. One frame per second of short 1: something new on screen every one to two seconds.</sub></p>

<p align="center"><a href="examples/blotato-one-raw-take-edited-by-claude.mp4"><img src="https://subclipweb.subclip.app/agent-skills/community-readme/talking-head-video-editing/blotato-one-raw-take-edited-by-claude.gif?v=2" alt="5. By Blotato: one raw take edited by Claude. Its storyboard, edit list and word timings are in blotato/examples/talking-head." height="480"></a><br><sub>5. By Blotato: one raw take edited by Claude. Its storyboard, edit list and word timings are in blotato/examples/talking-head. <a href="examples/blotato-one-raw-take-edited-by-claude.mp4">Play with sound</a></sub></p>

<p align="center"><sub>Shorts 1 to 3: cut from our own tutorial (youtube.com/@prosamik) by Claude Opus 5.5 in Subclip for about 2 credits each (cutouts). Music: our own AI library. Stock: Pexels, Pixabay. Example 5 is by Blotato (MIT).</sub></p>

<!-- examples:end -->
