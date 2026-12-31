# Make one character in many animation styles in Subclip

Written by Subclip, not by the creators. Their guides in [tonistelk/](tonistelk/), [gobird/](gobird/) and [tudor/](tudor/) are unchanged; their PDFs are in [examples/](examples/) (GoBird's recompressed to fit the installer).

Work in one project with one explicit `projectId` on every call. One timeline edit at a time.

## 1. Pick the pack and the models

- Ask which pack (raincoat girl, samurai, walk loops) and how many styles. Three styles make a good first test.
- Images: offer the creator's own Codex CLI first (signed in to ChatGPT). Otherwise `list_ai_models` and `generate_ai_media` with an image model that takes a reference picture. The guides name Google Flow / Nano Banana or ChatGPT (raincoat), ChatGPT / GPT image (samurai) and Midjourney (walk loops); pick the closest model in the catalog and say which.
- Video: use the model the pack names when `list_ai_models` has it: Seedance 2.5 for the samurai, Seedance for the walk loops. The raincoat playbook names Veo, Kling or Runway; in Subclip use Veo or Kling from the catalog, or Seedance 2.6 Flash as the cheaper option.
- Quote first: `estimate_ai_generation` for one restyle and one clip, multiply by the number of styles, add a retry allowance, and wait for a yes. A 5 s 720p Seedance 2.6 Flash clip was about 36 credits and Seedance 2.5 about 77 on 2026-12-28; always use the live quote.

## 2. Base image

- Raincoat: generate the Image prompt (9:16), then run Edit 1 and Edit 2 on the result with the image as a reference. Samurai: the base pose prompt on page 3 of his guide. Walk loops: one Midjourney style prompt (the look) per style, 9:16, then place it centred on a 3:4 white frame.
- Import the picked image with `import_external_media` (`addToTimeline: false`) and look at it with `get_media_context` before restyling. Check the anchors: strict side view, one eye, the string; or the cupped hands and closed eyes.

## 3. Restyle per style

- One `generate_ai_media` call per style, the base image as the reference, the style prompt from the guide. Raincoat: the style sentence plus the shared keep block. Samurai: that style's "Generate the image" text.
- Always restyle from the base image, never from another style.
- Look at every result. Raincoat: regenerate when the string breaks, with the author's line "The string must be a continuous line from her back hand to the front of the toy car." Samurai: if the old style carries over, ask for the same pose and framing and rebuild face, costume and landscape from the new material.

## 4. Animate each style

- Image to video with the restyle as the start frame (`role: "start_frame"`). Raincoat: 9:16, the style's motion prompt (Soft Clay paragraphs plus the style lines), 8 s in the guide; 5 s is enough for a reel. Samurai: 4 to 6 s, the style's motion prompt plus his stabilizer line. Walk loops: 3:4, 4 s, the same image as the end frame too (`role: "end_frame"` when the model supports it) so the clip loops.
- Keep each operation ID and check it with `get_ai_operation`. Never resubmit a job that is only slow.
- Import with `import_ai_operation_to_timeline` and check frames at the start, middle and end with `view_frame`.

## 5. Free route: animate the samurai in code

No AI credits. Build each style as a HyperFrames layer that draws the character on a canvas from time: start from [references/samurai-code-styles.js](references/samurai-code-styles.js) (Origami, Stained Glass, Light Painting), drive it from one paused GSAP timeline that calls `paint(ctx, seconds, style, width, height)`, and keep every motion periodic over 6 s. To animate the creator's own still instead, import it, cut the moving pieces as separate images and pin them at their pivots in the same way.

Check the loop: export two cycles, then compare frame 1 with frame 181 and step through frames 178 to 182. Nothing should jump.

## 6. Rebuild the compilation reel

- 1080x1920 project. Import every style clip into Project Media, read their URLs with `list_editor_assets`.
- Open [references/style-reel-layer.html](references/style-reel-layer.html), replace `CLIP_URL_1` to `CLIP_URL_10` with those URLs, set the title lines and style names, then `validate_runtime_layer_source` and `add_runtime_layer` (kind `hyperframes`, 0 to 12 s, full frame). It draws the black starry background, the numbered list and the 9:16 card that wipes in from the right every 1.2 s. For our code styles, swap the video elements for one canvas that calls `paint` (as in [examples/test-code-style-reel.mp4](examples/test-code-style-reel.mp4)).
- For the samurai look use straight cuts instead: native media items on the timeline at his frame table ([references/reel-layouts.md](references/reel-layouts.md)), a paper background and the names as text items.
- Sound: a soft swipe on every cut (`search_public_audio`, "swipe" or "whoosh") and a light music bed under -1 dB peak. Keep audio as native audio items, not inside the layer.
- End card: hold the last style or a grid, no price and no "comment for the prompt" unless the creator wants one.
- Check with `get_timeline_contact_sheet` and `view_frame` inside a wipe and right after it, then `export_video` when the creator asks.

## 7. Write it down

`update_project_director_brief` with the pack, the styles, the models and the credits spent, and `write_session_summary` with what still needs a listen.
