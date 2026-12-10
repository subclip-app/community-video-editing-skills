# Remake in Subclip

Modified file (Apache-2.0 section 4b): adapted for Subclip from `skills/rea-video/SKILL.md` section 3 and `references/remake.md`, `references/code-render.md` and `references/diy.md` in JuneYaooo/rea-video at commit e8aa322, translated from Chinese. Changes: the outside generation pipeline, paid partner tools, local render scripts and intent files are replaced by Subclip models and native editing. Model names below were checked in Subclip's catalog on 2026-12-10; always confirm with `list_ai_models` and price with `estimate_ai_generation`.

## Intent (ask once)

- **Model.** The creator's named model first, then one they used before in this project, then the default below. Do not stop to ask when they gave none; say which default you used.
- **Scope.** `generate: ai` (default): generate only the shots the original made with AI; live shots get a shooting plan. `generate: all`: make every shot with models.
- **Swaps.** What changes and into what (a woman presenter to a man around thirty with short hair and a dark suit; the original lipstick to the creator's own thermos, with their photo). Write it into the director brief with `update_project_director_brief`.
- **Adapt the actions.** For each swapped subject, list the original actions that no longer work (no pocket to put a hand in, a zipped coat that cannot be pulled open, a heavy down jacket that does not float when turning) and the new action. Prefer keeping the arm motion and changing what it does. Check those exact seconds after generation.

## Route per production method

| Method | Remake route in Subclip | Credits |
| --- | --- | --- |
| live_action | Shooting plan: setups, light, gear, shot list. Import the creator's takes (`import_external_media`, `import_attachment_to_timeline`), trim to the measured shot lengths with `trim_media_item`. With `generate: all`, an AI approximation like ai_video | 0 unless generated |
| ai_video | Generation units with `generate_ai_media` (below) | Quote |
| avatar | `list_ai_avatars`, then `generate_ai_media` with `kind: "avatar"` and a `speech` script, or the creator's own avatar; lip sync on their own clip with Kling Lip Sync | Quote |
| cg_3d | Device or product shots: native 3D layers (`list_3d_models`, `add_3d_layer`, `set_3d_keyframe_sequence`, `verify_3d_layer_setup`). Scenes: a three.js runtime layer (see `threejs-3d-scenes`). Or an AI approximation with start and end frames | 0 for layers |
| code_render | HyperFrames runtime layers with `add_runtime_layer` (Remotion only on request). Rebuild the layout, colours and element timing from the breakdown, keyframes at the measured cut and beat times, never the original pixels | 0 |
| screen_capture | The creator records their own screen (Subclip recorder) or supplies the file; for games, they record the game | 0 |
| still_motion | One image (the creator's, Codex, or `generate_ai_media` image) plus `add_media_keyframe` scale and position matching the measured move | 0 to image cost |
| static_hold | One image item for the measured length | 0 to image cost |
| anim_2d | A character sheet image (Codex first), then start and end frame generation per unit; or a code layer for simple vector acting (see `svg-character-animation`) | Quote |
| stop_motion | Shoot it for real: locked camera, about 12 photos per second, import as an image sequence or clip. AI only approximates; say so | 0 |
| film_footage | The licensed clip, or reshoot with the same framing and light, or an AI approximation. Never the original clip | Varies |

Stock shots: find similar footage with `search_public_media` and `import_public_asset_to_timeline`, keep the attribution.

## Models (from the live catalog)

Images: offer the creator's signed-in Codex CLI first (GPT image generation), bring files in with `import_external_media`. Otherwise Subclip image models such as GPT Image 2.5 or Nano Banana 2.1.

Video, per need:

| Need | Subclip model to look for | Notes |
| --- | --- | --- |
| Default when the creator names none | MiniMax H3 Max (or H3 Max Turbo) | rea-video's own default is MiniMax H3. In Subclip it is text to video only, so use it for shots that need no start frame |
| Many shots in one call, reference images, a reference clip, motion from a clip | Seedance 2.5 | Up to 30 s, reference images and up to 10 reference videos (combined 30 s). A video input costs about four times more per second; quote both ways |
| One start frame, cheap | Wan 3, P-Video 2, LTX 2.5 Fast | LTX and P-Video also take an end frame |
| Start and end frame, multi-prompt | Kling 3 | |
| Edit the creator's own clip (same motion, new look) | P-Video Edit | Clip up to 15 s, up to 4 reference images |
| Replace a person or object in the creator's clip | P-Video Replace | |
| New lip movement on the creator's clip | Kling Lip Sync | |

If a named model is missing, take the closest one and say which and why.

## Generation units

1. **Inputs depend on what the model takes.** Model takes a reference video: give a clip of the creator's own footage or an earlier generation, never the third-party reference. Model does multi-shot with images: one frame image per shot for composition (made by the creator or generated, not a frame of someone else's video). Neither: start and end frames per shot.
2. **Fewest calls inside the limits.** Put neighbour shots into one call up to the model's length and reference limits. A subject described only in words looks different every time it is generated, so keep such shots in one call where possible.
3. **Lock characters and products.** One reference image per character and product, used in every unit.
4. **Prompts.** Write the shot list per unit in the model's style: shot by shot, camera move, action, the visible expression and gesture (not "happy" or "sad", and not bigger than the original), lines in quotes if the model makes audio. With a start frame, describe only motion and camera; the frame already holds the place and light.
5. **Packaging stays out.** No captions or titles in prompts; ask for a clean picture.
6. **Quote, approve, generate.** `estimate_ai_generation` per unit, total plus one retry, `get_ai_credit_status`, approval, then `generate_ai_media` with `confirmed: true` only for the approved configuration. Track with `get_ai_operation`; do not submit duplicates while one is queued.

## AI edits on live action

| Edit seen in the original | Subclip route on the creator's own footage |
| --- | --- |
| face_swap | P-Video Replace with the creator's approved face reference (their own or with consent only) |
| lip_sync | Kling Lip Sync with the new voice line |
| restyle | P-Video Edit, or Seedance 2.5 with the creator's clip as reference video |
| outfit_swap, object_edit | P-Video Edit with a reference image of the new item |
| bg_replace | `remove_media_background` and a new background, or the `higgsfield-to-subclip` relight route |
| beautify | Out of scope; mention it |

## Assembly

- Keep the shot items from the breakdown as slots. Drop each result in with `import_ai_operation_to_timeline` or `replace_media_item_source` (timing preserved), or `import_generated_media_to_timeline` with `replaceItemId` for project-local files. Trim with `trim_media_item`; use `endTime` to set length.
- Shots not made yet stay as muted reference placeholders with a clear name ("ref shot 4, to replace").
- Captions: after the new voice exists, `transcribe_project` on it, then `apply_dynamic_caption_preset` with no preset id (house default), then `update_caption_style` to match the measured look where the creator wants it. Titles and labels with `add_text_overlay` or a runtime layer, timed to the matching script line, not the old seconds. Layers that stayed across cuts in the original go on once for the whole range.
- Sound: three tracks, see `sound.md`.
- Side-by-side check: on a white canvas, put the reference shot and the remake at the same size next to each other for the shot's range, with a short label under each, then `view_frame` at the start, the key moment and the end of the shot. `adjust_media_transform` positions and sizes media in canvas-height units (a full 16:9 width is 1.778) from the top-left with `anchor: "top-left"`; `update_runtime_layer` x and y are the layer centre in percent and width and height are percent of the canvas.
- Over budget: when a generation quote is above what the creator allows, an AI shot with simple shapes can be approximated as a HyperFrames layer for 0 credits. Say it is an approximation and keep the paid route in the plan.
- Before export: every reference placeholder removed or replaced (unless the reference is the creator's own video), `get_timeline_contact_sheet` checked, `set_project_duration` with no blank tail.

## Partial remakes

The creator may want only a few shots redone. Make those, keep the rest as their own footage, and say which shots still show reference material that cannot be published.
