---
name: launch-video-remake
description: Remake a product launch video or promo video you like and make it yours, for beginners. Study the reference frame by frame in Subclip (labelled contact sheets, cuts, holds, sound hits), rebuild it as editable motion graphics in HyperFrames or Remotion with measured positions and timing, check it side by side with the reference, then swap in the creator's logo, product, words, colours and voice line, add music, render and check before handing over. Also builds a launch or promo video from a short brief planned in scenes. Use when someone says "remake this video for my product", "recreate this launch video", "do this but for my brand", "copy this promo", "make a launch video like this", gives a reference video they like, or asks for motion graphics with Claude, a Remotion launch video, an app promo, a feature announcement or an animated ad.
---

# Launch video remake

The creator found a launch or promo video they love. This skill helps them end up with the same video for their own product: same rhythm, same moves, same cuts, but their logo, their product shots, their words, their colours and their voice. It is written for beginners: short questions, pictures instead of code talk, and every step checked before they see it.

Two routes, same tools:

- **Remake** (the main route): the creator gives a reference video. Study it, rebuild it frame by frame as editable layers, match it, then make it theirs.
- **From a brief**: no reference. Plan the video in scenes from their idea and build it the same way.

Nearby skills, use them instead when they fit better: [reanimate](../reanimate/SKILL.md) rebuilds one animation as precisely as possible and proves it moves the same, with no brand swap. [product-launch-motion](../product-launch-motion/SKILL.md) designs an original launch film with its own art direction. [video-breakdown-remake](../video-breakdown-remake/SKILL.md) explains how every shot of any video was made, including filmed and AI shots. See [references/overlap.md](references/overlap.md).

## Talking to a beginner

- Plain words. Never ask them to run a command, edit code or open a file by hand. You do the work through Subclip tools.
- One line before each step: what you are about to do and why. One line after: what came out.
- Ask at most four short questions at a time, each with clear options. When they must act, say exactly what to do: "Drop your logo file into this chat (SVG or PNG)."
- Show pictures. Contact sheets and frames are your eyes and theirs. Look at each sheet yourself first, then share it with a one-line caption: "The original on the left, ours on the right."
- Keep a running log in the director brief (`update_project_director_brief`), so any later chat can continue where this one stopped.

## Work in Subclip

Pass the same explicit `projectId` on every project call and make one edit call at a time. Start with `get_project_outline`, then `read_project_section` for the lanes you need and `list_editor_assets` for real item and file IDs. Re-read after each edit. Read Subclip's internal skills before building: `subclip-hyperframes-layer` (or `subclip-remotion-layer`), `subclip-timeline-contact-sheet`, `subclip-sound-mix` and `subclip-export`.

## 1. Pick the route

If the creator has not said, ask: "Do you have a video you want to remake for your product, or shall we make one from your idea?" Options: **Remake a video I like** / **Make one from my idea**. Note the answer in the brief.

## 2. Remake route

### 2.1 The reference and three questions

Bring the reference in:

| They give | Subclip route |
| --- | --- |
| A file in the chat | `import_attachment_to_project_media` |
| A file path or a public HTTPS file | `import_external_media` with `addToTimeline: false` |
| A public post link (X, TikTok, YouTube, Instagram) | `fetch_linked_media`, then `import_external_media` with its `originalPath`. Only for a video they may study. |

Remakes of 5 to 40 seconds go best. For a longer video, agree on the part to remake.

Then ask, in one round:

1. **What is it for?** Practice, a post showing the remake, or a version for their brand or product.
2. **What changes?** Words, logo and names, colours, product shots, the voice line, the ending.
3. **Sound?** The original's, the original's with the voice line replaced by theirs, their own or licensed music, or none.

Ask for real files: logo (SVG or PNG), product screenshots or photos (at least the size they will show, ideally twice), their exact words, brand colours as hex codes, a voice recording if they have one. Never draw, trace or generate a logo. If the remake is for their brand and they want to keep the original's music, say once that it is probably not theirs to use commercially and offer licensed music instead.

### 2.2 Study the reference

Make the creator a picture of the whole video, then go frame by frame. Details and the breakdown template: [references/study-and-plan.md](references/study-and-plan.md).

1. `get_media_context` with `includeContactSheet: true`. Check its size, frame rate and length.
2. Overview: `get_media_contact_sheet` with `everySeconds: 0.5` over the whole file. Share it with a few plain lines: "4 scenes: logo builds (0 to 2 s), three phones slide in (2 to 5 s), ..."
3. Frame by frame: `get_media_contact_sheet` with `everySeconds` = 1 / frame rate (0.0333 at 30 fps) over each scene, with `from` and `to`. Every tile is labelled with its time and source frame number. Use those frame numbers everywhere so nothing drifts.
4. Mark the **cuts** (the whole picture changes), **jumps** (one thing pops or swaps in a single frame), **holds** (six or more frames with nothing moving) and the first frame of every entrance and every word.
5. Sound: place the reference on a scratch lane with `place_source_range` and read `get_audio_analysis` for beats, speech segments and sudden hits. `transcribe_project` in local mode on that item gives the voice line's words and times. Remove the scratch item when you are done, or keep it muted as the comparison layer.
6. `extract_video_frames` at exact times for a full-size look at frames that decide a measurement.

Write the breakdown, scene by scene, into the brief (or `set_project_data` with key `launch-remake-breakdown` when long): background colour, each element (what, where in pixels, font, size, weight, colour, first frame, how it enters and leaves), each move (frame to frame, from where to where, easing family), the sound in that scene.

### 2.3 Plan with the creator

Show a short table: scene, frames, what is on screen, what is copied exactly, what changes. List what you still need from them. Ask: "Anything to change before I build?" Build when they say go.

### 2.4 Build, one scene at a time

1. Match the canvas to the reference: `set_canvas_properties` with the preset that fits it (landscape 16:9, vertical 9:16 or square 1:1) and `set_project_duration` for the length. A reference in another shape (4:5, 21:9) is built at its own proportions inside the nearest preset; tell the creator. Convert the reference's frame numbers to seconds (frame / its frame rate) for layer times.
2. Build each scene as an editable layer. HyperFrames is the default. Use Remotion when the creator asks for Remotion or React, or the project already has a Remotion layer for this; the original kit is built in Remotion, so either fits. Deterministic seeking only: no timers, no unseeded randomness.
3. `validate_runtime_layer_source`, then `add_runtime_layer` with explicit `startTime`, `duration`, `x`, `y`, `width` and `height`. Revise in place with `read_layer_source` and `edit_layer_source`.
4. Copy times from the frame numbers you read, not by feel. Two frames late feels wrong even when nobody can say why.
5. Measure, do not guess: positions and sizes come from cropped sheets (`crop` on `get_media_contact_sheet`) and full-size frames. Place, compare, correct by the difference, repeat once.
6. Fonts: ask if they know the font. Otherwise pick the closest free font from `list_fonts` by comparing letter shapes at full size. A font they own can be used exactly.
7. Filmed footage (people, real places) cannot be redrawn in code. Use the creator's own clips as native media items, or leave those parts out. Text, shapes, UI, screenshots, logos and product shots can all be rebuilt.

Layer patterns and the timing maths: [references/build-and-match.md](references/build-and-match.md).

### 2.5 Compare side by side

Keep the reference on the timeline as a muted comparison item (`place_source_range`, then `update_media_item` to sit it beside or under the build at the same size), then:

1. `get_timeline_contact_sheet` with `times` one frame apart across a scene, or at its key moments: first frame of each entrance, the middle of each move, each landing, each cut.
2. `get_item_contact_sheet` with `isolate: true` and the same `times` on the reference item and on the layer, for an exact look at each side.
3. `view_frame` at the worst moments of the round.

A scene matches when cuts land on the same frame, every entrance starts within one frame, every move has the same easing family and lands within two frames, and positions sit within a few pixels. Fix the biggest difference first. Share a sheet now and then. After five rounds without progress on one element, stop and say why (a substitute font, a move you approximated).

### 2.6 Make it theirs

Change only what they asked to change and keep the reference's language: same font size and weight, same centre (or left edge), same rhythm. Their words use the same frames: longer text travels further on the same curve, so the sound stays in sync. Their logo sits where the original's was, fitted to its height. Their colours go where the reference's colours were. Their numbers and names are real; never invent a stat, a customer or a review. Boxes around new text (buttons, pills, tags) keep the reference's padding. Rules and edge cases: [references/make-it-yours-and-sound.md](references/make-it-yours-and-sound.md).

### 2.7 Sound and voice line

| They want | Subclip route |
| --- | --- |
| The original's sound (practice or a credited "I remade this" post) | Keep the reference audio as a native audio item. |
| The original's sound with their voice line | Silence the old line with `remove_timeline_audio` on that stretch, then add their line where the old one started. |
| Their own or licensed music | Their file with `import_external_media`, or `search_public_audio` then `import_public_asset_to_timeline` with the returned attribution, or `generate_music` after a credit quote. |
| No sound | Leave the audio lanes empty. |

Their voice line: their own recording (`import_external_media`); or a free offline clone of their own voice (`clone_local_voice`, then `generate_local_speech` and `import_generated_audio_to_timeline`); or Subclip cloud speech (`get_voice_samples`, `set_approved_voice`, `generate_speech`, `import_speech_to_timeline`). Keep it close to the old line's length. Then `duck_audio_under_speech` for music under a voice and `get_audio_analysis` to check levels: true peak under -1 dBTP, voice clearly above music.

### 2.8 Render, check, hand over

1. Remove the reference from the timeline with `delete_timeline_item` unless it is the creator's own and they want it kept (it stays in Project Media).
2. Check before they see it: `get_timeline_contact_sheet` across the whole video, `view_current_frame` at every cut and the last frame, `get_pacing_analysis` for read times and cuts on the beat, `check_text_layout` and `lint_text_style` for clipped text and stray punctuation, `get_audio_analysis` for the mix.
3. Export only when they ask: `get_export_configuration`, then `export_video` once and `get_export_status`.
4. Share the video and a four-frame side-by-side sheet, with one line per change and anything that is not exact and why. Ask them to watch it with sound on: you read frames and numbers, you cannot watch or listen.
5. If they post it, suggest a credit line for the original creator.

## 3. From a brief

1. Ask only what is missing, in one round: what it is for and where it will be shown (that decides wide 16:9, vertical 9:16 or square), length (default 20 to 30 s), their exact words, brand colours, logo file and font, the end card (name, logo, web address, call to action) and music. Without a stated ratio, use 16:9. Use their words as written; anything you add is marked "added by me". Never invent a company name.
2. Plan in scenes: hook, the idea, two or three beats, payoff, end card. One idea per scene, with from and to seconds. Show the table and go on unless they want changes.
3. Build one scene at a time as in 2.4, check stills at each scene start, mid-move and landing, then the whole video as in 2.8.

## Notes rounds

Creators answer with notes ("at 0:05 the logo is too small", "it feels choppy"). Each round: turn each note into a time and frame, look at those frames, change only what the note touches, check, and reply with one line per note. If a note is unclear, pick the likeliest reading, build it, and say how you read it. Clone the project with `clone_project` before a round when the delivered version must stay as it was.

## Standards

- Timing to the frame in a remake; something always moves in a video from a brief; nothing pops in or out unless the reference does.
- Copy the reference's motion blur, or its absence.
- Real assets only. No invented logos, numbers, customers or reviews.
- Keep every version the creator has seen.

## Cost

Studying, contact sheets, code layers, local speech, offline voice clones and local exports cost no credits. Paid steps (cloud speech, generated music, any AI image for a stand-in asset) are quoted first: for images, offer the creator's own signed-in Codex CLI first; otherwise quote the model and price from `list_ai_models` and `estimate_ai_generation`, check `get_ai_credit_status`, and wait for a yes before `generate_ai_media`, `generate_speech` or `generate_music`.

## Honest limits

- You read frames and loudness numbers; you cannot watch or listen. The creator should watch each version.
- The reference's font may be a paid font. The closest free font usually comes within a few pixels.
- Rights: remaking a video to learn, or posting "I remade this" with credit, is common. The original's logos, footage, music and copy belong to their owners. A commercial version needs the creator's own assets and its own music.
- Remotion is free for individuals and companies of up to 3 people; larger companies need a Remotion company license (remotion.dev/license). Say this once when you build in Remotion. HyperFrames layers do not need it.

Record decisions, rounds and anything not exact with `update_project_director_brief` and `write_session_summary`.

Adapted from Motion Kit by Abdulrahman Mousa (@armousa7), https://abdul-motion-kit.vercel.app/ and https://x.com/armousa7, license not stated. Independent adaptation written in our own words for Subclip; no files, text or code copied.
