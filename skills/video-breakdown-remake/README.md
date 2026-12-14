Adapted for Subclip from https://github.com/JuneYaooo/rea-video by June (@yao_june12106), Apache-2.0

# Video breakdown and remake for Subclip

<!-- cli:start -->
> Install from your terminal: `npx @subclip/community-skills install video-breakdown-remake`
<!-- cli:end -->

Give your agent a video and ask how it was made. It does a video breakdown inside Subclip: a shot list from the video with every cut and transition, how each shot was made (live action, AI video, avatar, 3D, code render, screen capture, 2D, stop motion, film clip, still pan or still), whether the video is AI and why, what sits on top (captions, titles, stickers), how the voice, music and effects were made, and which real footage you would need. Then it plans how to recreate the video shot by shot with Subclip tools and models, quoting credits before anything is generated.

Works with Claude Code, Codex, Cursor and the in-app agent, like other Claude skills and agent skills for Subclip.

Try asking:

- "Is this video AI? Break it down shot by shot."
- "Give me a shot list from this video and how each shot was made."
- "Recreate this video with my product photo, only the AI shots."
- "How was this ad lit and cut? I want to shoot one like it."

## What you get

- `SKILL.md`: the workflow on Subclip tools. Media context first, cuts found with contact sheets and close frames, one timeline item per shot, evidence per shot, sound from the transcript and audio analysis, the packaging layer, the answer, then the remake plan with credit quotes and checks against the reference.
- `references/production-methods.md`: the 11 production methods, AI edits on live footage, quick cues, the easily confused pairs (live versus AI, cartoon 3D AI versus real 3D, particles versus 3D, code versus screen capture and more) and the cut and transition rules.
- `references/sound.md`: what Subclip measures, how to judge whether voice and music are AI or library, and how to rebuild three clean tracks.
- `references/real-material.md`: real footage versus references to prepare, known misses, stock and film clips.
- `references/answer-format.md`: the breakdown and plan format with a worked shot row.
- `references/remake-in-subclip.md`: route per method, which model to use from the live catalog, generation units, fixes for AI edits, assembly.
- `references/overlap.md`: how this differs from nearby skills.

## Rules it follows

- Every conclusion needs evidence. When it cannot tell, it says "to confirm", what it leans to and what is missing.
- A breakdown can study any video. A remake uses only material you have the rights to: your footage, your product, your voice, licensed or generated assets. The reference stays a muted study layer and is removed before export unless the video is yours.
- Captions and titles never go into a generation prompt; they are Subclip layers added afterwards.
- No paid generation before you approve the quoted scope.

## Changes and what is not included

The original is a Claude Code and Codex plugin with a Python command line tool. It measures frames, noise and frame cadence, splits audio into stems with downloaded models, runs speech recognition and OCR, can call an outside vision model with your own key, writes a report and a VIDEO.md package, and hands remakes to partner tools. None of that code is included. This version keeps the method: the 11 production methods and their cues, the confusion pairs, the cut and transition rules, the sound source priors, the real material rules, the answer format, and the remake rules (generation units, shooting setups, adapting actions when the subject changes, packaging kept out of generation). Measurements are replaced by Subclip contact sheets, close frames, face detection, transcription and audio analysis; generation and assembly use Subclip tools. Sponsor links and partner installers from the original are left out. The reference files are translated from Chinese and each is marked as modified. `LICENSE` and `NOTICE` are unchanged from the original.

The full original, with its own command line tool and the cases it was tested on, lives at [JuneYaooo/rea-video](https://github.com/JuneYaooo/rea-video) (site: https://www.reavideo.ai/). Found through [@woodxbt's article](https://x.com/woodxbt/status/2130694007047032835).

## Related skills

[reanimate](../reanimate/) (rebuild one animated shot in code and prove it moves the same), `video-shotcraft`, `camera-angle-prompts-guide`, `higgsfield-to-subclip`, `cut-to-the-beat`.

<!-- examples:start -->

## Examples

<p align="center"><a href="examples/video-breakdown-remake-test.mp4"><img src="https://subclipweb.subclip.app/agent-skills/community-readme/video-breakdown-remake/video-breakdown-remake-test.gif?v=2" alt="Our example: our own 3D myth short split into 4 labelled shots, shot 1 remade in code beside the original. No new AI generation." width="480"></a><br><sub>Our example: our own 3D myth short split into 4 labelled shots, shot 1 remade in code beside the original. No new AI generation. <a href="examples/video-breakdown-remake-test.mp4">Play with sound</a></sub></p>

<p align="center"><img src="examples/video-breakdown-remake-test-contact-sheet.jpg" alt="Our example: one frame per second of the test, original vs code remake, then each shot named by how it was made." width="720"><br><sub>Our example: one frame per second of the test, original vs code remake, then each shot named by how it was made.</sub></p>

<p align="center"><img src="examples/rea-video-worked-example.jpg" alt="Original author's diagram: one product video cut into 5 shots, evidence per shot, a verdict and a remake plan. No AI model." width="720"><br><sub>Original author's diagram: one product video cut into 5 shots, evidence per shot, a verdict and a remake plan. No AI model.</sub></p>

<p align="center"><sub>Ours: made with this skill in Subclip by Claude Opus 5.5 over MCP from our own 3d-myth-short preview, remake as a HyperFrames layer, 1 cloud render. Diagram by June (JuneYaooo), Apache-2.0, from github.com/JuneYaooo/rea-video. Its case videos are third-party clips, so not copied.</sub></p>

<!-- examples:end -->
