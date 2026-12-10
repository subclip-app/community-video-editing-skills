---
name: blender-explainer-shots
description: Build expensive-looking Blender animation shots for 3D explainer videos through the Blender MCP (x-ray cutaways, labelled hero objects, exploded views, globes, maps and route lines, bar and line charts, timelines, 3-second UI widgets, title cards, case-file desks, science and money metaphors), play them in the Blender viewport, capture the playback with the Subclip recorder instead of rendering frames, and finish in Subclip with titles, captions, voice, music and export. Also covers narrated Blender story Shorts (block town, voxel drama, 2.5D cartoon, documentary cutaway, map story, stickman survival). Use when the creator asks for a Blender animation, a blender explainer or 3D motion graphics shot, an x-ray animation or cutaway, a labelled product shot, or a Short built from such shots.
---

# Blender explainer shots

One short Blender animation that looks expensive, built to a plan, played in Blender's viewport and recorded straight into a Subclip project. No frame render, no render queue in Blender: the viewport in EEVEE Rendered shading is the picture, the Subclip recorder is the camera, Subclip is the edit.

```
IDEA -> AGREED PICTURE -> SHOT BRIEF -> BUILD IN BLENDER (MCP) -> CHECK SCREENSHOTS
     -> VIEWPORT SET UP -> RECORD PLAYBACK (SUBCLIP RECORDER) -> IMPORT RAW, TRIM, SPEED, CROP
     -> TITLES, VOICE, CAPTIONS, MUSIC IN SUBCLIP -> CHECK FRAMES -> EXPORT
```

The method and the recipe library come from the fuckscales Blender kit: agree a picture, build to it, prove it before you commit. This version swaps the kit's own MCP server and its frame render for the Blender MCP the creator already has and a viewport recording.

## When to use it, and when not

| The request | Use |
| --- | --- |
| One explainer shot with depth, light and a camera move: an x-ray, labelled parts, an exploded product, a globe, a route on a map, a chart in 3D, a UI widget, a title card | This skill, one recipe from [references/recipe-library.md](references/recipe-library.md) |
| A narrated Short made of such shots, or a Blender story format | This skill, [references/story-short-formats.md](references/story-short-formats.md) |
| A long continuous procedural shot where contact matters (wheels, feet, rigs), rendered in Cycles | `blender-procedural-shot` |
| A Blender scene built from scripts and exported as a .glb for Subclip's 3D layer | `blender-scene-from-code` |
| A finished Blender render that just needs to land on the timeline | `blender-to-subclip` |
| A phone or laptop showing real media | Subclip's native 3D device layer (`list_3d_models`, `add_3d_layer`), no Blender |
| Evidence boards and case files without Blender | `documentary-case-file`, `case-file-doc` |
| Flat charts, captions or titles only | Subclip text, title templates or HyperFrames layers |

## What you need

- Blender 4.2 or newer (tested on 5.3), open, with a Blender MCP connected (tools named `execute_blender_code`, `get_screenshot_of_window_as_image`, `get_objects_summary`). If the tools are missing or answer "Cannot connect to Blender", ask the creator to open Blender and start the MCP add-on's server. Do not install a different Blender MCP for this skill.
- The Subclip AI Editor with its MCP (recorder and editor tools).
- A machine that can play the shot in the viewport. On an Apple M2 a modest scene holds 15 fps while recording; see [references/viewport-capture.md](references/viewport-capture.md).

## Step 1: Read the project, agree the picture

1. If a project exists: `get_project_outline`, then `read_project_section` for the lanes you touch and `list_editor_assets` for exact IDs. Pass the same explicit `projectId` on every project call. Read `get_media_context` before describing any attached reference or model. Otherwise `create_project` (landscape for a single shot unless the creator wants vertical; never start a name with "QA-"). One editing call at a time.
2. Pick the nearest recipe. Nothing fits? Answer the seven questions in [references/blender-playbook.md](references/blender-playbook.md) and borrow the closest structure.
3. Agree on one picture before building. It is the contract for the build.
   - If the creator attached a reference, study layout, palette, type and light direction.
   - A reference still helps: offer the creator's own signed-in Codex CLI first (GPT image generation, no Subclip credits; see `read_subclip_skill` for `subclip-ai-generation`, `references/creator-cli-generators.md`). Otherwise Subclip's `generate_ai_media` with Nano Banana (`nano-banana-2.1` in `list_ai_models`), one image, quoted with `estimate_ai_generation` and approved first, and only when `get_ai_credit_status` shows room. The kit names no model; Nano Banana is our pick because it follows layout and quoted text well.
   - Without an image: describe the planned frame in 3 to 5 lines and get a yes.
   - Images can also be textures inside the shot (a front page, a map, a card face, a banknote of your own design), with the same generator order.
4. Ask once for anything the shot cannot be built without: exact on-screen words, a model for a hero animal, person or hand. Otherwise choose sensibly and say what you chose.

## Step 2: Write the shot brief

Before touching Blender:

```
Shot: <name>, <seconds> s (<frames> frames at 30 fps), 1920x1080 (or 1080x1920), EEVEE viewport
Design: what is in frame and where; every on-screen word in quotes
Animation: one line per move, with frame numbers
Lighting: key, rim, fill, practicals
Finish: view transform, glow, depth of field
Subclip: title, voice line, captions, music, length on the timeline
```

Keep it to one idea. The camera always moves. Reveal elements one after another. Labels big enough to read at 1080p.

## Step 3: Build in Blender through the MCP

Follow [references/blender-playbook.md](references/blender-playbook.md). In short:

- Look first with `get_objects_summary`; work in a new or saved-copy .blend in the creator's scratch or project folder.
- Build in small `execute_blender_code` calls in this order: scene settings, backdrop, subject, materials, lights, camera rig and move, element animation, labels. Keep shared helpers in one file and `exec` it at the top of each call. Return a small dict as `result`.
- After each stage, `get_screenshot_of_window_as_image` at the brief's key frames (set `scene.frame_set(n)` first). Check layout, text, light, materials, finish, in that order, against the agreed picture. Fix before moving on.
- Save the .blend after every stage.

## Step 4: Set up the viewport and record the playback

Follow [references/viewport-capture.md](references/viewport-capture.md). In short:

1. Viewport in camera view, Rendered shading, overlays and gizmos off, the 3D view filling the window, passepartout at 1.0, camera frame centred. Close Blender's splash screen first.
2. Measure playback with the timer probe. Turn shadows off, keep only the shell Blended, convert finished text to meshes, until it plays steadily.
3. Play at half speed with Play Every Frame (scene fps 15 for a 30 fps shot). Play once before recording so shaders are compiled.
4. `recording_status` (idle?), `list_app_windows` (the Blender window, `onScreen` true), then `start_recording` with that `windowId`, a clear `name`, `clickEmphasis: "none"`, no camera, no microphone, no system audio.
5. Hold the first frame about 1 s, play once with the stop-at-end timer, hold the last frame about 1 s, `stop_recording`. Put the scene fps back.
6. Another agent or the creator may be using the screen. Keep takes short, and if the Blender window is not on screen, ask rather than moving windows around.

## Step 5: Bring the take into Subclip

1. `import_recording_to_project` with the `projectId`, the `recordingId` and **`version: "raw"`**. The default edited version cuts "idle" time and removes the playback.
2. Find the first moving frame and the last frame with a contact sheet or `get_media_context` with `inspectAtSeconds`.
3. `trim_media_item` with the source range and `playbackRate` = recorded playback seconds divided by the shot length you want. Leave a short hold on the last frame if the voice runs longer.
4. `update_media_item`: `cropTop` for the title bar, `cropLeft` and `cropRight` for the camera margins, `fitMode: "cover"`, `muted: true`.
5. `get_timeline_contact_sheet` at 1 second steps: the frames must show Blender's viewport only, the whole camera frame, no cursor, no other window.

## Step 6: Finish in Subclip

- **Titles:** `add_text_overlay` for a plain title card, or a title template from a Subclip project. Place text after looking at `get_timeline_contact_sheet` for its range, clear of the subject and the labels baked into the shot.
- **Voice:** `generate_local_speech` (free) or, when the creator wants a cloud voice, `get_voice_samples`, `set_approved_voice`, a quote, then `generate_speech`. Import with `import_generated_audio_to_timeline` (or `import_speech_to_timeline`). Voice length sets the clock; adjust the trim and playback rate to it.
- **Captions:** `transcribe_project` in local mode on the voice item. Keep the default preset; set `fontStyle: "normal"` with `update_caption_style` (the default preset is italic), set `letterSpacing: 0` if words run together, and fix misheard words with `update_caption_words`. On a white background make the caption text dark.
- **Music:** `search_public_audio` for CC0 or credited tracks (keep the attribution), or `generate_music` after a quote. Import with `import_public_asset_to_timeline` or the generated audio route; `update_audio_item` for volume and fades; `duck_audio_under_speech` when the voice and music overlap.
- **Length:** `set_project_duration` to the last visible or audible beat, so there is no black last frame.
- Single shots can stay silent if the creator only wants the shot.

## Step 7: Check and export

- `get_timeline_contact_sheet` across the whole film; `view_current_frame` at the first frame, each label reveal and the last frame. Successful tool calls are not visual proof.
- Export only when the creator asks: `get_export_configuration`, `list_render_queue` (do not queue a duplicate), then `export_video`. Cloud export needs the creator's own choices for `sync` and tier.
- Finish with `update_project_director_brief` (the brief, the .blend path, recording id, trim and rate, open checks) and `write_session_summary`.

## Costs

Blender, the viewport recording, local voice, local captions and CC0 music cost no Subclip credits. Credits are spent only on: a reference still or textures from Subclip models, a cloud voice or generated music, and cloud exports. Quote each with `estimate_ai_generation` or the export's reservation before spending.

## Checklist

- [ ] One idea, a camera that moves, reveals staggered, every word spelled right and inside the frame at the first, middle and last frame.
- [ ] The look reads as filmed: lit curved backdrop, one key direction, a rim, textures.
- [ ] Hero animals, people and hands come from a supplied model or a stylised treatment.
- [ ] Every logo, headline, card and banknote is an original design.
- [ ] Viewport playback measured and steady before recording; the take shows only the Blender viewport.
- [ ] Imported raw, trimmed, sped to length, cropped, muted.
- [ ] Voice, captions and music edited in Subclip; captions upright and spelled right.
- [ ] Frames checked; brief and session summary written.

## Reference

- [references/recipe-library.md](references/recipe-library.md): about 40 shot recipes in eight groups.
- [references/blender-playbook.md](references/blender-playbook.md): look, light, glass, labels, animation, Blender 5.x notes, fixes.
- [references/viewport-capture.md](references/viewport-capture.md): the capture route with measured numbers and code.
- [references/story-short-formats.md](references/story-short-formats.md): six narrated Short formats on this route.
- [references/example-battery-xray.md](references/example-battery-xray.md): our test, call by call.
- Our test export: [examples/battery-xray-test.mp4](examples/battery-xray-test.mp4), an 8 s x-ray of a lithium cell built in Blender 5.3 through the Blender MCP, recorded from the viewport and finished in Subclip with a local voice, local captions and a CC0 music bed. Contact sheet: [examples/battery-xray-contact-sheet.jpg](examples/battery-xray-contact-sheet.jpg).
- The creator's own videos are on X: https://x.com/fuckscales/status/2130347285557231992 and https://x.com/fuckscales/status/2130618579037110441.

## Credit

Adapted for Subclip from the fuckscales Blender kit (https://www.fuckscales.com/) by F*ck Scales (@fuckscales on X, https://x.com/fuckscales/status/2130618579037110441), Not stated. Rewritten in our own words; the kit's own MCP server is not used. The kit states no license, so confirm permission with the creator before relying on this skill.
