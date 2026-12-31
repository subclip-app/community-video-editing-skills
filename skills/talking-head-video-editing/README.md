Adapted for Subclip from [blotato/contentskills](https://github.com/blotato/contentskills) by Blotato, MIT.

# Talking head video editing

<!-- cli:start -->
> Install from your terminal: `npx @subclip/community-skills install talking-head-video-editing`
<!-- cli:end -->

Turn a talking head video into vertical shorts in Subclip. The skill picks the moments that stand on their own, cuts mistakes, repeats, filler, breaths and pauses by measuring the sound (not by trusting the transcript), frames the face 9:16, punches in on every jump cut, keeps captions off the face and inside the app safe zone, and runs a pass or fail check before export.

Example request: "Here is my 12 minute YouTube video. Find the three best moments for Shorts and edit them: tight cuts, punch-ins, captions under my chin."

What changed from the original: ContentSkills runs its own web app, Python pipeline, local Whisper and ffmpeg, and Borumi's editor. Here everything runs on Subclip's own tools: script and idle cuts, audio analysis, face detection and framing, dynamic captions placed off faces, and frame checks. A new first step picks the moments of a long video that fit short form. Blotato's four talking head playbooks (`make-video`, `edit-first-draft`, `quality-check`, `sound-design`) are kept unchanged in `blotato/`. Their faceless videos, themes library, social posting and writing skills were left out.

## The format this copies

- [Blotato ContentSkills](https://github.com/blotato/contentskills): "One raw take, edited by Claude", the talking head example in the README.
