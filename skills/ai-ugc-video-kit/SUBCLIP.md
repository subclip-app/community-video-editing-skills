# Run the kit with Subclip

Written by Subclip, not by HEAT. His kits in [kit/](kit/) are unchanged. This page explains how to run them in the Subclip AI Editor and what happened when we did.

HEAT's kits use outside apps (Google Flow, Gemini, CapCut and free voice and video sites). Inside Subclip the same steps run on one 9:16 timeline: the images, the clips, the voice, the captions and the export. The prompts stay his, word for word; only the [brackets] change.

## Before any paid step

Tell the creator what each step costs. Call `list_ai_models` for the live catalog, then `estimate_ai_generation` with the exact model, duration, resolution and inputs, and `get_ai_credit_status` for the balance. Quote the whole plan (images, clips, lip sync, retries) and wait for a yes. A failed generation is not charged; a finished one is, so regenerate only the scene that failed, as the kit says.

## Steps

1. **Project.** `create_project` with `canvasPreset: "vertical"` (1080 x 1920). Import the product photo with `import_external_media` and record the product brief (name, verified features, audience, call to action) with `update_project_director_brief`.
2. **Plan.** Run the kit's planning prompt (PLANNING PROMPT in the niche kit, or "SAY THIS WITH YOUR PRODUCT IMAGE ATTACHED" in the Flow + Veo kit) with the product photo attached. Show the three scenes, spoken lines and prompts before any image.
3. **Images.** Offer the creator's own Codex CLI image generation first (it uses no Subclip credits; import the files with `import_external_media`). Otherwise use `generate_ai_media` with the image model the kits name: Google's Gemini image model, which Subclip lists as Nano Banana (`nano-banana-2.1` in our run). Make, in order: the product sheet, the character consistency sheet (front, side, back), then one reference image per scene with both sheets attached as `reference` sourceAssets, using the kit's IMAGE PROMPT. Run the kit's quality check on every image before spending video credits.
4. **Clips.** The kits name Veo 3.1 (Lite for talking clips). Use it when `list_ai_models` offers it and it generates: `generate_ai_media` with kind `video`, the scene reference as `start_frame`, 9:16 and the kit's SCENE VIDEO PROMPT, CLOSE-UP SCENE PROMPT or SILENT B-ROLL PROMPT. If Veo is missing or fails, use Kling for talking people (`kling-3-omni` in our run), never p-video. Keep each spoken line at 12 to 16 words so it ends before the clip does.
5. **Voice.** A Veo or Kling model with generated audio speaks the line itself. When the clip is silent, follow the free kit's step 3 and 4: make the voice separately (`generate_local_speech` for tests, which is free; `get_voice_samples`, `set_approved_voice` and `generate_speech` for a cloud voice), then lip sync the talking clips with `kling-lip-sync` (video plus that audio). The close-up scene can keep the voice off camera, as the niche kit's CLOSE-UP SCENE PROMPT says, so it needs no lip sync.
6. **Assemble.** `import_ai_operation_to_timeline` for each clip in order: hook, product close-up, call to action. Put the voice items on the audio lane at the start of their scene with `import_generated_audio_to_timeline` and mute the clips' own audio when the voice is separate. Place the silent B-roll over the feature section on an upper track (it gets a higher z-index when imported after the main clips; trim it with `update_media_item` `startTime` and `endTime`). Trim pauses, then `set_project_duration` to the last frame.
7. **Captions.** `transcribe_project` in local mode, then `apply_dynamic_caption_preset` with no preset id (the default captions). Keep them clear of the face and the label; check with `get_timeline_contact_sheet`.
8. **Check and export.** `view_frame` at every scene start and at the B-roll; look for a changed label, extra fingers, a different face or lips that move after the line ends (the kit's "Fix it fast" table has the fix for each). Then `export_video` (local, or cloud when the creator picks it). Turn on the platform's AI label when posting.

## Our test

[examples/dewla-ugc-test.mp4](examples/dewla-ugc-test.mp4), 15 s, 1080 x 1920, with voice and word captions. Product and presenter are original: a fictional DEWLA "daily dew drops" dropper bottle and a fictional woman with copper hair. We used the niche kit's beauty prompts and its example lines, word for word.

- **Images:** Codex CLI image generation was not available on this machine, so the product sheet, character sheet, two scene references and the B-roll still came from `nano-banana-2.1` (5 images, 11.8 credits). See [examples/dewla-character-sheet.jpg](examples/dewla-character-sheet.jpg) and [examples/dewla-product-sheet.jpg](examples/dewla-product-sheet.jpg).
- **Clips:** we first asked for Veo 3.1 Lite (6 s scenes, 4 s B-roll). All five requests failed at the provider within 30 seconds and were not charged, so we switched to `kling-3-omni`: three 5 s scenes and a 4 s B-roll from the reference images (79 credits in total).
- **Voice:** Subclip's local voice (Alba), free; the hook and call to action were lip synced with `kling-lip-sync` (about 10 credits). The close-up keeps the voice off camera.
- **Edit:** hook 0 to 5 s, close-up 5 to 10 s with the shelf B-roll on the upper track from 7.2 s, call to action 10 to 15 s, default captions, cloud render.
- **Total:** about 100 credits for the test, plus 1 credit for each cloud render (saver tier).

How close it came to the creator videos: the same shot types (a selfie hook with the product held up by the face, a label close-up, a product B-roll and a talking call to action), the same soft bedroom daylight and the same 12 to 20 s length. It is shorter than the kit's 24 s plan (5 s scenes instead of 8 s, to stay inside our test budget) and the local voice is flatter than the creators' natural voices; a cloud voice or a model with generated audio sounds more real.

The hero video on the skill page was edited in Subclip from this test and rendered in the Subclip cloud (saver tier).

## One-take option: Muse Video 2

For a single continuous selfie ad with sound (4 to 30 s, 720p), Muse Video 2 replaces steps 4 and 5: no separate voice and no lip sync.

1. Make the character sheet (six views of one person on a plain backdrop: full body front, side and back, then face front, profile and three-quarter, in casual everyday clothes) and a clean product photo, as in step 3.
2. `estimate_ai_generation` with `muse-video-2`, 720p, the duration and both images, and get a yes.
3. `generate_ai_media` with kind `video`, model `muse-video-2`, aspect ratio `9:16`, the sheet as the first `reference` sourceAsset and the product as the second, and a prompt that names them @image_1 and @image_2. Subclip sends reference images to Muse Video 2's reference-to-video mode. Do not mix a `start_frame` with references in one request.
4. Check the face against the sheet and the label against the product with `view_frame`, then import, caption and export as in steps 6 to 8.

Our run, [examples/subclip-muse-video-2-character-sheet-test.mp4](examples/subclip-muse-video-2-character-sheet-test.mp4) (8 s, 720 x 1280, with sound, one take, kept as generated): the sheet [examples/subclip-muse-video-2-character-sheet.jpg](examples/subclip-muse-video-2-character-sheet.jpg) and an original amber "Glow Drops" serum bottle were made with Nano Banana 2 (Codex CLI image generation was not available on this machine). The prompt:

```
Who: the woman from @image_1, same face, dark wavy hair, cream knit sweater and small gold hoop earrings. Where: her small sunny kitchen in the morning, a kettle and a green plant on the counter behind her. Camera: handheld vertical selfie on a phone front camera at arm's length, slight hand shake, natural phone exposure. Action: she lifts the amber dropper bottle from @image_2 next to her cheek with the label facing the camera, squeezes the dropper, puts two drops on her fingertips, pats them onto her cheek and smiles. She says, relaxed and chatty: "Okay, quick one before work. Two drops of these, that's it. My skin has honestly never looked this awake." Sound: real kitchen room tone, her voice close to the phone mic, no music.
```

She kept the sheet's face, hair, sweater and earrings, the label stayed readable, and the lines were spoken in sync in one take. muku's two 30 s ads in examples/ show the same model from text alone.

## The format this copies

- [HEAT's Free AI UGC Kit 2.0 post](https://x.com/Heatscales/status/2129078536250024196): 2.0M views and 28K bookmarks; it links the kit and its walkthrough video.
- [HEAT's pick your niche kit post](https://x.com/Heatscales/status/2134233644680036516): "8 niches, 50+ prompts and 30 hooks", 18K views.
- [@Tajudeen's post sharing the Flow + Veo kit](https://x.com/Tajudeen/status/2134163417581715523): 70K views.
- Sam's ([@sammgrowth](https://x.com/sammgrowth)) [free workflow post](https://x.com/sammgrowth/status/2133962278869627011) (69K views) and [A to Z workflow post](https://x.com/sammgrowth/status/2133564603309432908) (78K views), each with its character sheet, and his free [AI UGC Kit](https://sam-ugc-kit.pages.dev) (unlocked by following him on X).
- muku's ([@mukuarchives](https://x.com/mukuarchives)) [Muse Video 2 UGC post](https://x.com/mukuarchives/status/2133423510684930343) (189K views) and [his guide with both prompts](https://x.com/mukuarchives/status/2133591803198833096): one-take 30 s hair oil ads with sound.
- [AutoDS's YouTube tutorial](https://www.youtube.com/watch?v=TNk-M_77vSE) that the Flow + Veo kit and its PDF are based on.
- [DarkUGC](https://darkugc.com/), the library of viral UGC videos the niche kit points to for format ideas.

Links only. Their videos are not hosted here, except the seven short creator clips and Sam's two character sheets in examples/, shown with credit as examples of the format.
