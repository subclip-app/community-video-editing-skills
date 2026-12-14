Adapted for Subclip from https://www.fuckscales.com/ by F*ck Scales (@fuckscales), Not stated

# Blender explainer shots for Subclip

<!-- cli:start -->
> Install from your terminal: `npx @subclip/community-skills install blender-explainer-shots`
<!-- cli:end -->

A recipe library for the Blender animation shots that make 3D explainer videos look expensive: x-ray cutaways, labelled hero objects, exploded views, globes, routes on maps, bar and line charts, timelines, 3-second UI widgets, title cards, case-file desks and science or money metaphors. Your agent builds the shot in Blender through the Blender MCP, plays it in the viewport, records the playback with the Subclip recorder, and finishes it in Subclip with titles, captions, voice, music and export. No frame render, and no AI model needed for the shot itself.

The method is by F*ck Scales, shared for free as a Blender kit for agents ([post on X](https://x.com/fuckscales/status/2130618579037110441), [site](https://www.fuckscales.com/)). This version rewrites the recipes in our own words and swaps the kit's render and encode steps for a viewport recording that lands straight on the Subclip timeline.

## What you get

- `SKILL.md`: the workflow from idea to export, with the Blender MCP for building and the Subclip recorder and editor for everything after.
- `references/recipe-library.md`: about 40 shot recipes in eight groups (objects and forensics, archive and history, case files, maps and data, brand and type, UI widgets, worlds and metaphors, figures and story beats), each with length, build, motion beats and the trap to avoid.
- `references/blender-playbook.md`: how to make a shot look filmed (backdrop, light jobs, texture, glass and x-ray bodies, labels that face the camera, animation rules, Blender 5.x notes, a fix table).
- `references/viewport-capture.md`: the capture route, measured: viewport setup, a playback probe, the speed-ups that worked, half-speed playback, recording, raw import, trim, speed and crop.
- `references/story-short-formats.md`: six narrated Blender Short formats (block town, voxel drama, 2.5D cartoon, documentary cutaway, map story, stickman survival) on the same route.
- `references/example-battery-xray.md`: our test shot, call by call.

## How it differs from the other Blender skills

- `blender-procedural-shot`: one long procedural Cycles shot where contact matters, rendered in chunks. This skill is short explainer shots with a recipe for each kind, and no render.
- `blender-scene-from-code`: a scene from scripts exported as a .glb for Subclip's 3D layer. This skill keeps the Blender look (glass, emission, lights) by recording the viewport.
- `blender-to-subclip`: placing a Blender render on the timeline. This skill builds the shot and captures it.

## What was changed from the original

The kit drives Blender through its own MCP server and add-on, renders frames in a background Blender process and encodes them to MP4. Here it uses the Blender MCP you already have, and the shot is never rendered: it plays in the EEVEE viewport and the Subclip recorder captures it. Story Shorts in the kit were assembled with local scripts (voice, word timings, burned captions, loudness); here voice, captions, music and the cut are native, editable Subclip steps. Reference stills and textures come from your own Codex CLI first, else Nano Banana on Subclip. The kit's own MCP server is not included or used. No text, prompts, code or layouts from the kit are copied.

## Tested in Subclip

On 2026-12-10 we built an x-ray of a lithium cell in Blender 5.3 through the Blender MCP (glass shell fading in, telescoping jelly roll, a scan ring, three labels on a slow orbit), recorded the viewport playback with the Subclip recorder, and finished it in Subclip with a title card, a local voice, local captions and a CC0 music bed. What the test changed in the skill: the recorder's edited version cuts agent playback as idle time (import the raw take), shadows and curve text slowed the viewport to 10 to 20 fps (turn shadows off, convert text), recording itself slows playback (play at half speed with every frame, then set the clip's playback rate), the default caption preset is italic and tight (set it upright, letter spacing 0), and the Blender window can sit on another desktop where it cannot be captured.

<!-- examples:start -->

## Examples

<p align="center"><a href="examples/battery-xray-test.mp4"><img src="https://subclipweb.subclip.app/agent-skills/community-readme/blender-explainer-shots/battery-xray-test.gif?v=2" alt="Our example: a lithium cell x-ray built in Blender via MCP, viewport recorded, voice, captions and music in Subclip. No AI model." width="480"></a><br><sub>Our example: a lithium cell x-ray built in Blender via MCP, viewport recorded, voice, captions and music in Subclip. No AI model. <a href="examples/battery-xray-test.mp4">Play with sound</a></sub></p>

<p align="center"><a href="examples/blender-viewport-take.mp4"><img src="https://subclipweb.subclip.app/agent-skills/community-readme/blender-explainer-shots/blender-viewport-take.gif?v=2" alt="Our example: the raw Subclip recorder take of the Blender 5.3 viewport playing the shot, sped up to time. No AI model." width="480"></a><br><sub>Our example: the raw Subclip recorder take of the Blender 5.3 viewport playing the shot, sped up to time. No AI model. <a href="examples/blender-viewport-take.mp4">Play with sound</a></sub></p>

<p align="center"><img src="examples/battery-xray-contact-sheet.jpg" alt="Our example: one frame per second of the finished test, from the opaque cell to all three labels. No AI model." width="720"><br><sub>Our example: one frame per second of the finished test, from the opaque cell to all three labels. No AI model.</sub></p>

<p align="center"><sub>Our own test of this skill: Blender 5.3 driven through the Blender MCP, recorded with the Subclip recorder, finished in Subclip with a local voice and local captions, edited by Claude Opus 5.5 over MCP. Music: Mysterious Background Music by Antenalosmusic (CC0, Freesound). 1 cloud render credit.</sub></p>

<!-- examples:end -->

## License

The kit's skill file and shot books state no license. See `LICENSE`. Permission from the creator still has to be confirmed.

## Related skills

`blender-procedural-shot`, `blender-scene-from-code`, `blender-to-subclip`, `documentary-case-file`, `case-file-doc`, `threejs-3d-scenes`.
