---
name: self-install-reel
description: Photo to video AI for trades. Turns job-site photos (or one photo plus a list of steps) into the viral "watch this job install itself" reel in Subclip. Every pair of step photos becomes a start frame and end frame AI video, so the parts move into place on their own with nobody touching them. The clips play back to back with no gaps, a black "How to install / A ___" hook box sits on top for exactly 3 seconds, a music bed runs under it, and it exports 1080 x 1920. Use when asked for a self-install reel, "make the job install itself", "animate my job photos", an AI video from photos of a job, an AI reel generator for electrician marketing or trades marketing, a step by step install reel, a before and after video that builds itself, or "a reel like the bathroom fan one".
---

# Self-install reel (Subclip edition)

A 12 to 45 second vertical reel where a job builds itself: the old switch pops out, the bracket flies to the wall, the shelf slides on, the plants land on top. It is made from still photos of the job, one photo per step, and an AI video model that is told where each clip starts AND where it ends. Nobody is in the shot. The reel reads as real because the photos are real (or look like phone photos), and it works as photo to video AI for any trade: electricians, handymen, plumbers, installers, cleaners, landscapers, interior designers.

```
PHOTOS -> 1 Ask -> 2 Step photos -> 3 Clip prompts -> 4 Quote and approve -> 5 Clips (start + end frame) -> 6 Stitch, hook box, music -> 7 Check every join -> 8 Export
```

Read first: `references/format.md` (the format and the lessons), `references/subclip-models.md` (which model for which step, prices), `references/prompts.md` (prompt patterns), `references/subclip-assembly.md` (the native edit, step by step).

Which skill is right? This one animates real or photo-like job steps between fixed start and end photos. For a character story made from key frames use `3d-family-moment-shorts`; for camera moves on one image use `ai-camera-shots`; for a product ad with a talking object use `ai-ad-formats`.

## The format this copies

The format comes from Instagram creator Suneel Singh Basi, an electrician who posts as [@suneelbasi](https://www.instagram.com/suneelbasi/). His reel "How to install / A bathroom fan" (about 5.7M views) is made from his own job-site photos, each step animated into the next, with a black two-line hook box at the top. His account also has "How to install a bathroom fan part 2" and "How to install a motion light" in the same style. Watch them on his account; we link to them and never copy or re-host them.

@Deserclaude (Deser apps) broke the format down and shared a free Claude skill for it in [this post](https://x.com/Deserclaude/status/2130424842985873538), with the original reel and the account grid side by side. This Subclip skill is rewritten in our own words from that kit; see the credit at the end.

## Rules for every reel

- **One change per photo.** Each step photo differs from the one before by one visible change (a part arrives, a cover comes off, the camera moves closer). Two changes at once make the model guess.
- **Start frame AND end frame.** Every clip gets the earlier photo as `start_frame` and the next photo as `end_frame`. A model that only takes a start frame drifts away from the next photo and the joins jump.
- **Name the end state.** The clip prompt describes the parts moving by themselves, in order, and ends with exactly what the end photo shows ("its plug pushes itself into the outlet below it"). A vague prompt makes the model snap into the end photo in the last few frames.
- **Rigid parts stay rigid.** Metal brackets, boards and boxes must not bend. If a model melts them, change the model or add a step photo in between. Say "rigid", "solid", "keeps its shape".
- **Every leaving part goes somewhere.** A part that is in the start photo but not the end photo has to slide out of frame, fold flat or drop into a box. Say where.
- **Nobody in the shot.** Every clip prompt says "nobody is in the shot, no hands, no people".
- **Same look in every photo.** Real photos with one generated photo stand out. Make all generated photos look like the same phone.
- **Hook box for exactly 3.0 seconds**, then a hard cut off. No captions, no voice: the format is music only.

## Step 1: Ask what is missing, in one message, then wait

Skip what the creator already gave.

1. **The job** and the hook in two lines: "How to install" / "A floating shelf" (or "How to mount" / "A TV on the wall").
2. **Photos.** A folder of real job photos in order (best), or one starting photo, or nothing (we make the first photo). If there are no photos, the list of steps.
3. **Length.** 12 to 18 s for a test, 30 to 45 s for a full job (7 to 10 photos).
4. **Generators.** Images: offer the creator's own signed-in Codex CLI first (no Subclip credits), else Subclip. Video: Subclip (start + end frame model, see `references/subclip-models.md`).
5. **Music.** A free track from `search_public_audio` (default) or `generate_music`.

## Step 2: Get the step photos

Create or reuse a vertical project (`create_project` with `canvasPreset: "vertical"`). Pass the same `projectId` on every project call. One edit call at a time.

**A. Real photos.** Import each with `import_external_media` (`addToTimeline: false`). Call `get_media_context` and look at them before you describe them. Put them in job order. Drop a photo that is the same as the one before. If a step is missing, make it with B from the photo before it.

**B. One photo (or none) plus steps.** Make the step photos one at a time, each from the photo before it:

- First photo, when there is none: a text to image prompt for a plain phone photo of the place before the job (see `references/prompts.md`). Codex CLI first; else `gpt-image-2.6-flare` in Subclip, 9:16.
- Each next photo: an image edit with the previous photo as the only `reference`, and a prompt that says keep everything the same and change only one thing, with where it is in the frame. Codex CLI first; else `seedream-5-lite` (2K, 9:16).
- **Close-up, the crop trick.** Never ask the model for "the same room but closer": it drifts. Cut the close-up out of the wide photo first with `edit_screenshot` (`filePath` = the wide photo, `crop` = a 9:16 box in pixels, `frame.backgroundOn: false`), then run the edit on that crop. The crop is free and exact.
- **Back to the wide shot, the paste trick.** Put the edited close-up back into the wide photo at the same box with `edit_screenshot` and an `image` annotation (`imagePath` = the close-up, `x`, `y`, `width`, `height` = the crop box). Then run the next edit on that pasted wide photo; the edit blends the seam. The wide shot now matches the close-up exactly.
- Bring each file into the project with `import_external_media` (Codex or `edit_screenshot` files) or `import_ai_operation_to_timeline` (Subclip images), `addToTimeline: false` where possible.

Check every photo before animating it (`get_media_context` or `preview_asset`). Redo a photo (one image edit) when a part sits somewhere impossible, text or a logo shows up, a person or hand appears, or the room shifted.

## Step 3: Write one clip prompt per pair

One clip for each pair of neighbouring photos. Each prompt says, in plain words:

1. The shot: "Handheld phone video of <the wall>, the camera stays on <it> with a little natural hand shake."
2. The camera move, read from the framing: wide then close-up = "the camera walks slowly toward the wall and stops close to it"; close-up then wide = "the camera pulls back to show the whole wall".
3. What moves by itself, in the order it happens, ending on exactly what the end photo shows.
4. Where every leaving part goes.
5. "Nobody is in the shot, no hands, no people. Real materials, realistic physics, rigid parts keep their shape, smooth motion."

Length: 5 s for one small change, 6 s for a camera move plus a change. Patterns are in `references/prompts.md`.

A part that arrives during a camera move is where models add hands: in our test the first take showed two hands carrying the board. Bring the part in from a frame edge ("glides in from the right edge of the frame") and say "the scene is empty: no hands, no arms, no fingers".

## Step 4: Quote, then approve

Before any paid call, give the creator: models, number of images and clips, seconds, resolution, the total from `estimate_ai_generation` (quote one clip and multiply), a retry allowance (one clip and one photo), and `get_ai_credit_status`. Wait for approval unless the creator already approved this exact scope. Save the plan with `update_project_director_brief`.

Preview only risky pairs: a camera move plus a new part, a whole object arriving, a part coming from out of frame. A preview is the same model at the shortest length and lowest resolution. Simple pairs go straight to the final clip.

## Step 5: Make the clips

`generate_ai_media`, `kind: "video"`, `aspectRatio: "9:16"`, `generateAudio: false`, the start photo as `start_frame` and the end photo as `end_frame` in `sourceAssets`. The kit's pick, Wan 3, has no end frame in Subclip, so the default here is `p-video` (start + end frame, 720p, cheapest); `seedance-2.5` at 480p with `aspectRatio: "adaptive"` is the step up for heavy rigid parts (it replaced Seedance 1.5 Pro, which Subclip retired). Check `supportsEndFrame` in `list_ai_models` before you pick. Clips are independent, so they may run together within the approved budget. Keep each operation ID; check with `get_ai_operation`, never resubmit a slow job.

Import each finished clip with `import_ai_operation_to_timeline`. Then look at it: `get_media_context` with `includeContactSheet: true`, and `inspectAtSeconds` at the moments where things move. Redo a clip when:

- hands, arms or a person appear;
- a solid part bends, melts or changes shape;
- text or labels turn to garbage;
- something pops in or out instead of moving, or snaps into the end photo in the last half second;
- the room warps during a camera move.

A cord changing thickness for a few frames is fine. Nobody watches a reel frame by frame.

## Step 6: Stitch, hook box, music

Follow `references/subclip-assembly.md`:

- Clips in order on one lane, back to back from 0 s, no gaps, muted, `fitMode: "cover"` (`p-video` returns 704 x 1280 at 24 fps, a hair narrower than 9:16). Each clip ends on the same photo the next one starts on, so trim one frame off the end of every clip but the last with `trim_media_item`: the steps then run straight into each other.
- Trim dead time at the start or end of a clip; speed a slow clip to 1.1 to 1.2 with `playbackRate`; hold the finished job for about 1 s at the end (`set_media_loop_and_duration` or a still of the last photo).
- Hook box: two `add_text_overlay` items, `look: "card"`, `cardColor: "#000000"`, `textColor: "#FFFFFF"`, a bold sans font, line 1 "How to install" and line 2 the job, stacked in the upper third (about 20% and 25% from the top), `startTime: 0`, `duration: 3`. Inside the safe zone: x 11% to 89%, y 12% to 77%.
- Music: `search_public_audio` for an upbeat hip hop or lo-fi bed around 90 to 100 BPM (CC0 first, or CC BY with credit), or `generate_music`. Import it, fit it to the reel, fade out the last second, peak under -1 dB. No voice.
- `set_project_duration` to the end of the last clip.

## Step 7: Check every join

- `get_timeline_contact_sheet` over the whole reel.
- `view_current_frame` 0.1 s before and after every clip boundary: the two frames must match. Fix a jump by trimming, by a new end frame, or by redoing the clip.
- Check the hook at 0.5 s and that it is gone at 3.1 s, readable and inside the safe zone.
- Saved state and successful tool calls are not visual proof. Tell the creator to listen to the music level; you cannot hear it.

## Step 8: Export

Only when asked: `get_export_configuration`, `list_render_queue`, then `export_video` (1080 x 1920 MP4). Finish with `update_project_director_brief` and `write_session_summary`: what was made, models, credits spent, clips worth redoing. If the creator posts it and says how it was made, credit the model honestly ("animated from my job photos with AI").

## Reference

Our test of this skill in Subclip: [How to install a floating shelf](examples/floating-shelf-test.mp4), 14.5 s with music, and its [1 second contact sheet](examples/floating-shelf-test-sheet.jpg). The bracket rises out of its box onto the wall, the oak board glides on, and a plant, books and a vase land on the finished shelf. One `gpt-image-2.5-flare` photo, three `seedream-5-lite` edits (one through the crop trick, one through the paste trick), three `p-video` start + end frame clips (one retake for hands), a CC0 beat: 52.94 credits, plus 1 for the cloud render. [Silent hero](preview.mp4). What broke and what we learned is in `references/format.md`.

The format this copies: [@suneelbasi on Instagram](https://www.instagram.com/suneelbasi/) ("How to install / A bathroom fan"), as broken down by [@Deserclaude](https://x.com/Deserclaude/status/2130424842985873538).

---

Adapted for Subclip from the free self-install reel kit by Deser (@Deserclaude, https://x.com/Deserclaude, https://dsrx.vercel.app/), shared in https://x.com/Deserclaude/status/2130424842985873538. No license is stated for the original; this skill is written in our own words. The format it copies is by Suneel Singh Basi (@suneelbasi on Instagram).
