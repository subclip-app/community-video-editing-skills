# Video plan

How to turn one style entry, its recipe (`references/video-recipes.md`) and its story structure (`references/story-structures.md`) into a finished, editable Subclip video. This is the Odysseus video plan, with its render scripts replaced by Subclip editor tools.

## 1. The plan header

Write this first and keep it in the director brief (`update_project_director_brief`):

```text
<Style name>: <subject>
Recipe: <recipe id> | <seconds> s, <ratio>, <fps> fps, drawings held <hold> frames | finish: <finish>
How it is made: <route for the recipe's way, below>. <recipe Make>.
What makes it this style: <Signature move>. Look: <Look>.
Rules of motion: Moves <recipe Moves>. Camera <recipe Camera>. Cuts <recipe Cuts>. Words on screen <recipe Words on screen>. Sound <recipe Sound>. Keep out <recipe Keep out>.
```

Defaults when the creator says nothing: 30 seconds, 16:9, sound effects and music, no voice, the style's own palette.

## 2. Route by the recipe's way

| Way | Subclip route |
| --- | --- |
| `code` | Drawn in code. Build each scene as a HyperFrames layer with `add_runtime_layer` (read the internal HyperFrames skill with `read_subclip_skill` first). Every frame is a pure function of time, so seeking works. No credits. |
| `model` | One approved key still per shot, then a video model animates it. Credits: quote first. Free fallback: cut the still into layers and move them in a HyperFrames layer at the style's frame rate, and say plainly that the free version is simpler. |
| `edit` | Cut together from stills, documents or footage the creator may use, as native media items (`update_media_item`, `trim_media_item`, `add_media_keyframe`). Animate in a HyperFrames layer only where needed. |
| `blender` | 3D. Use Subclip's native 3D layers (`list_3d_models`, `add_3d_layer`, `set_3d_keyframe_sequence`, `verify_3d_layer_setup`) or a three.js HyperFrames layer. If the creator has their own Blender and wants a Cycles render, they render it and you import the frames or clip with `import_external_media`. |

Recipes that name an outside tool in `Make` (Manim, three.js, Blender, a canvas) describe the craft. Build the same result with the route above.

## 3. Story: the arc

Replace every beat of the story structure with something true and specific about the subject. Check facts, names, dates and shapes before anything is drawn.

- **Under 8 seconds:** one shot per beat of the story structure, sharing the time 12, 18, 25, 28 and 17 percent.
- **8 to 20 seconds, short arc:** a triple hook in the first 3 seconds or 20 percent (CONTEXT, LEAN, SNAPBACK), then STAKES (from 12 s), QUESTION and HEADFAKE, then the PAYOFF and a TEASE in the last 30 percent. Every shot is a turn.
- **20 seconds and longer, retention arc:** the triple hook in the first 4 seconds or 13 percent, then loops of STAKES, QUESTION, HEADFAKE, REHOOK, one loop every 10 to 15 seconds, each loop one step bigger, then PAYOFF and TEASE in the last 7 seconds or 10 percent. Raise each loop in this order: the everyday case, bigger (more at stake), closer (it could happen to the viewer), faster (less time, more pressure), stranger, a hidden cause, the one that changed the rules, the worst case so far, all of it at once.

What each role does:

| Role | Intensity (of 100) | What it does |
| --- | --- | --- |
| CONTEXT | 70 | Say and show the subject in the first half-sentence, picture and words at the same moment. |
| LEAN | 78 | Tip the viewer one way: a number, a pain or a shock they already half believe. |
| SNAPBACK | 90 | Tip them the other way; the picture changes hard on the turn word. |
| STAKES | loop peak minus 14 | What is at risk and who loses. |
| QUESTION | loop peak minus 4 | Open one question the viewer now needs answered. |
| HEADFAKE | loop peak plus 6 | Show the answer they expect, then the opposite; the biggest picture change of the loop. |
| REHOOK | loop peak | Answer part of it and open the next question at once. |
| PAYOFF | 100 | Close the first question with the full answer; the biggest image of the film. |
| TEASE | 72 | One line that opens the next video or asks for the follow, then cut on it. |

The loop peak starts at 84 and climbs to 92. Write one spoken line per shot, about 2.4 words per second in total if there is a voice. When there is a voice, record it first and time every shot to it.

## 4. Action rules for every shot

Each shot has a strike: the frame where the key word of the line lands. Around it:

- **Subject:** anticipation (a small move the opposite way, the recipe's anticipation frames), release on an arc with ease, overshoot, follow-through (loose parts trail 2 to 4 frames), then settle and hold with a small breath or blink. On SNAPBACK, HEADFAKE and PAYOFF the release shows the style's signature move.
- **Prop:** draws on or slides in before it is used; reacts on the strike; on peaks it takes the hit (squash, breaks, flips or lights up).
- **Background:** holds still, quieter than the subject; on peaks it changes on the strike frame (the reveal).
- **Light:** one focal spot on the subject, the rest at least two stops darker, contact shadows. Styles with no light focus by contrast instead.
- **Camera:** locked, a little wider on QUESTION; on peaks punch in 100 to 115 percent on the strike, no ease, held to the cut (as far as the style's camera allows).
- **Text:** on CONTEXT, QUESTION, HEADFAKE and PAYOFF, 1 to 4 words naming the thing, drawn into the picture with an arrow, off on the cut.
- **Sound:** a Foley sound on every hit, arrival and whoosh; 6 frames of silence before the line on SNAPBACK and REHOOK; music drops to half on QUESTION and comes back on PAYOFF.

Keys land on whole multiples of the recipe's hold. A long shot gets a second smaller beat so it never sits still.

Pace check before export: the triple hook lands in time, there is a rehook at least every 15 seconds, nothing is dead for more than 4 seconds, and shot lengths vary (no five shots in a row of nearly the same length).

## 5. Motion prompt for a video model

Only for the `model` way, one approved still per clip, one action per clip, at the shortest length the model allows that fits the action (about 4 to 6 seconds). Read the model's `duration` in `list_ai_models` first: some take any length in a range, others only fixed lengths (Seedance 2 in Subclip takes only 5, 10 or 15 seconds). Trim the clip on the timeline if the shot is shorter. Crop the still to the video's ratio (16:9) before you send it as the start frame: a 3:2 still comes back padded or with invented edges.

```text
Animate this exact picture and keep its drawing, faces, objects and materials unchanged. Style in motion: <style name>. The move this style is known for: <Signature move>. Movement: <recipe Moves>. Camera: <recipe Camera>. Timing: each drawing or pose is held for <hold> frames at <fps> frames per second. One action from start to finish, then hold. Do not show: <recipe Keep out>, <first five items of the recipe Image negative>, new objects, changing faces, cuts inside the clip, text, watermark.
```

When the recipe holds drawings for 1 frame, say "<fps> frames per second, natural weight" instead.

## 6. Models and credits

- **Pictures:** offer the creator's own image route first (no Subclip credits): the Codex CLI when it is logged in with ChatGPT (an API key login has no image tool), or another image tool they have, such as an image generation MCP server. Odysseus itself makes its stills with GPT image models. Import each file with `import_external_media`. Otherwise call `list_ai_models` and use a GPT image model there when it is listed, else Subclip's best image match, and say which and why (quote first). `references/creator-cli-generators.md` of the internal `subclip-ai-generation` skill has the CLI commands. Most image tools make 3:2 pictures, not 16:9: keep the subject in the middle band so the 16:9 crop does not cut it.
- **Video:** Odysseus names Seedance 2, Wan 3, Kling and Veo from real use. Use the one `list_ai_models` offers that suits the shot (Seedance 2 for clean simple actions, Wan 3 at 720p when others drift, Kling for cloth and water, Veo to keep a face close to the still). If none is offered, use the closest Subclip video model and name the swap. Prices differ a lot per second (compare `pricingLabel` in `list_ai_models`; at the time of writing a 5 second Seedance 2 clip at 720p was 60 credits and Wan 3 at 720p about 4 credits a second), so price the whole plan before choosing, and offer Wan 3 or fewer animated shots when the creator's budget is small. The creator's own Grok CLI may also be offered for video when it is signed in and working.
- Before any paid call: `estimate_ai_generation` with the exact inputs, `get_ai_credit_status`, then quote the model, number of outputs, durations, settings, total and retry allowance. Wait for a yes unless the request already approved that exact scope.
- Make the hardest shot first, show it, and make the rest only after the creator approves it.
- Keep the operation id. Check `get_ai_operation` at reasonable intervals (in-app agents wait for the completion event). Import with `import_ai_operation_to_timeline`. Never submit a duplicate because a job looks slow.

## 7. Assembly in Subclip

1. `get_project_outline`, then `read_project_section` for the lanes you need, and `list_editor_assets` for real ids. Use the same project id on every call. Read `get_media_context` before using any of the creator's media.
2. Set the frame with `set_canvas_properties` (16:9 unless the creator or the main video says otherwise).
3. Voice first when there is one: `get_voice_samples` and `set_approved_voice`, then `generate_speech` and `import_speech_to_timeline`. For tests and free runs: `generate_local_speech` and `import_generated_audio_to_timeline`. Use the voice timings as the clock for every shot (transcribe the voice item first to get word times). The first local speech call can time out while the voice engine loads; call it once more.
4. Build shots in story order, one edit call at a time: HyperFrames layers with `add_runtime_layer` (check them with `validate_runtime_layer_source`), imported stills and clips as media items (a still that is not 16:9 comes in with side bars: set `fitMode` cover and stretch the item to the whole canvas with `update_media_item`; place each still in its shot's slot first, then swap in its clip with `import_ai_operation_to_timeline` and `replaceItemId`, and trim it back to the slot with `trim_media_item`, since the swap takes the clip's full length), titles with `add_text_overlay` only when the style needs plain type. Revise a layer in place with `read_layer_source` and `edit_layer_source`.
5. Music: the creator's track first. Otherwise `search_public_audio` or `generate_music` (quote first). Keep voice and music as separate audio items and balance them with `update_audio_item`.
6. Captions when wanted: `transcribe_project` on the voice item, then `update_caption_style` in the style's own type. On light or busy pictures use dark text with a light outline, keep the words off faces and the key subject, and page them by phrase with `arrange_dynamic_caption_pages` so no page runs across two sentences.
7. `set_project_duration` to the last shot so there is no blank tail.
8. Check: `get_timeline_contact_sheet` across the film, then `view_current_frame` at the first, middle and last frame of each peak shot. Saved state is not visual proof.
9. Export only when the creator asks: `get_export_configuration`, `list_render_queue`, then `export_video`. Then look at the exported file at one frame a second: captions can wrap onto two lines in the export when the preview showed one (widen `maxWidthPercent` with `update_caption_style` and export again).
10. Record decisions and failed checks with `update_project_director_brief` and finish with `write_session_summary`.

## 8. Accept it only if

- The recipe's `Accept it only if` line holds.
- The signature move is visible.
- Every mark looks made by the recipe's image medium.
- A stranger could name the style from three random frames.
- It makes sense muted, and every word stays up long enough to read twice.
- It passes the check in `references/no-slop.md`.
- No flashing faster than 3 times a second and no red flashing; anything told apart only by red against green also gets a shape, a label or a lighter colour.
