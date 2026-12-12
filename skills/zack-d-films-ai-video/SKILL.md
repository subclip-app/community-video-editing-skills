---
name: zack-d-films-ai-video
description: Make a Zack D Films style AI video in Subclip, the viral 3D "what happens if" story reel. A calm narrator tells a second-person backyard story ("If you plant a garden on your garage roof, you get free vegetables") over clean 3D cartoon cutaway shots, with a neighbor who laughs, a "But..." problem, a "You see," comparison, a true "That's why" fact and a twist. Writes the story in the format's beats, locks a cast sheet and cuts one reference per character, makes matching gpt-image-2 stills, animates them with Seedance image-to-video, voices the narration, and edits it all on the Subclip timeline with motion-blur whips, slow pushes, white word-timed captions, a soft music bed and whooshes. 9:16 by default. Use when asked for a Zack D Films video, a Zack D Films AI video generator workflow, how to make videos like Zack D Films using AI, a 3D explainer reel, a "what happens if" video, a 3D cutaway story, or /zack-d-films-ai-video.
---

# Zack D Films style AI video (3D "what happens if" reel)

The format: one weird plan, told calmly in the second person, over clean 3D cartoon scenes. Most shots are cutaways (a garage sliced open like a dollhouse, the ground cut like a cake). White captions two to five words at a time. A fast blurry whip on every cut. A neighbor who mocks the plan and comes back in the last line. A real fact near the end. A full reel is 55 to 75 s; a test is 20 to 30 s.

This skill rebuilds Deser's explainer3d-reel kit for Subclip. The kit ran on outside image, video and voice accounts plus Python and a local edit script. Here every step uses Subclip tools, with no outside keys, and the result stays editable on the timeline.

```
IDEA -> STORY -> VOICE + WORD TIMES -> CAST SHEET -> REF CROPS -> STILLS -> CLIPS -> EDIT -> CHECK -> EXPORT
```

## Reference

Our test run made a 26 s reel, "If you plant a garden on your garage roof, you get free vegetables", in Subclip: one cast sheet and 8 stills on `gpt-image-2` (54 credits), 5 of them animated with Seedance 1.5 Pro at 720p for 4 s each (100 credits; that model is now retired, so this skill uses `seedance-2.5`), a local voice, local captions, a CC0 ukulele bed and Subclip whooshes. [Watch it with sound](examples/garage-garden-reference.mp4), see the [stills sheet](examples/garage-garden-stills-sheet.jpg), or the [silent preview](preview.mp4) edited from it. The creator's own stills sheet from the original kit is in [examples/creator-stills-sheet.jpg](examples/creator-stills-sheet.jpg).

## Before you start

1. Read Subclip's own skills with `read_subclip_skill`: `subclip-video-editor`, `subclip-ai-generation` (and its `references/creator-cli-generators.md`), `subclip-tts`, `subclip-transcription`, `subclip-dynamic-captions` and `subclip-sound-mix`.
2. Ask once if unknown: the topic (or "you pick", then offer 3 ideas from [references/story-beats.md](references/story-beats.md)), full length or a short test, and an optional app name for a call-to-action pill at the end (the originals have none).
3. Pick the generators:
   - **Stills:** offer the creator's own Codex CLI first when it is signed in and its image tool works (no Subclip credits). Otherwise use `generate_ai_media` with `modelId: "gpt-image-2"`, the model the kit names (quality `Medium`, aspect `2:3`, 6 credits; it has no 9:16, and 2:3 fills a vertical frame with `fitMode: "cover"`).
   - **Clips:** the kit used Seedance 1.0 Pro Fast at 720p with the still as first frame. Subclip does not list that version. Our test used Seedance 1.5 Pro, which kept faces, the garage and both cars steady; Subclip has since retired it and replaced it with `seedance-2.5` (480p or 720p, first and last frame, generated audio you can switch off). `seedance-2.5-flash` is the cheaper, faster sibling when the budget is tight. For a shot that must land on an exact picture, add a last frame (`role: "end_frame"`).
   - **Voice:** the kit used a calm, middle-aged American male cloud voice. In Subclip: `get_voice_samples`, `set_approved_voice`, then `generate_speech`, or free local speech with `generate_local_speech` (our test used local voice `marius`).
4. Call `list_ai_models` to confirm ids and prices, `estimate_ai_generation` for one still and one clip with the exact settings, and `get_ai_credit_status`. Quote before spending: shots, stills plus about 30% redos, seconds of video, and the total. A 60 s reel with 19 shots, all animated at 4 s, is about 19 x 6 + 6 x 6 (redos) + 19 x 20 = about 530 credits; a 25 s test with 8 shots and 5 animated is about 160. Get a yes for that scope.

## Step 1: Story (no tools)

Follow [references/story-beats.md](references/story-beats.md): hook, go, the doubter's line, "But...", "You see," with an everyday comparison, "So, you...", "That's why..." (true, checked) and the twist. About 3.4 words a second. Numbers as words. Every sentence must be drawable. Show the creator the script and the fact you checked, then wait for a yes.

## Step 2: Voice and word times

1. `create_project` with `canvasPreset: "vertical"` and a short name.
2. Generate the narration (cloud or local, above) in one block. Import it with `import_generated_audio_to_timeline` (local) or `import_speech_to_timeline` (cloud) at `startTime: 0`, `audioType: "voiceover"`.
3. `transcribe_project` (local) on that audio item, then `get_transcription_status` until done. Read the words with `read_project_section` lane `captions`, `fields: ["subtitleData"]` only when you need them (the full lane is large).
4. Write the shot list: one shot per 1.5 to 5 s of narration, each shot's start at the first word of its line and its end at the next shot's start. Merge lines under 1.5 s. The last shot ends about 0.5 s after the last word. `set_project_duration` to that.

## Step 3: Cast sheet, then one reference per character

1. One `gpt-image-2` image (2:3) of every recurring person, place and prop side by side on a plain grey background: the hero, the doubter, the building or object. The style words go in every prompt after this, unchanged. See [references/prompts.md](references/prompts.md).
2. Look at it. Never use the whole sheet as a reference: shots copy its layout (the neighbor appears everywhere, the hero twice). Cut one clean image per character with any image tool, import each with `import_external_media` and `addToTimeline: false`, and keep their file ids.

## Step 4: Stills

1. One `generate_ai_media` image per shot, sending only the references of who and what is in that shot (`sourceAssets` with `role: "reference"`). Start every prompt with "Make a NEW shot with its own camera angle", then the style words, the cutaway words when it is a cutaway, the action, "Only X appears, exactly once. Nobody else." and the no-text line. Independent generations may run at the same time within the approved budget.
2. Import each finished still at its shot start with `import_ai_operation_to_timeline` (`startTime`). This also gives you the file id to animate.
3. Make a one-row sheet of all stills and look at it. Redo a shot when someone is there who should not be, a person appears twice, a buried or hidden thing shows, any letters appear, or the shot does not show its line. A content filter refusal is not charged: reword and retry.

## Step 5: Clips

1. For each shot you animate: `generate_ai_media` with `kind: "video"`, `modelId: "seedance-2.5"`, `resolution: "720p"`, `aspectRatio: "adaptive"` (frame mode follows the still's shape), `durationSeconds: 4` (longer for shots over 4 s), `generateAudio: false`, and the still as `sourceAssets` `role: "start_frame"`. Frame inputs cannot be mixed with reference images, so send only the still (and an optional `end_frame`). The prompt says only what moves and how the camera moves, plus "same 3D cartoon look, same people, no text".
2. Test two first, look at their frames, then run the rest.
3. Swap each still for its clip in place: `import_ai_operation_to_timeline` with `replaceItemId` set to the still's item id. Then `update_media_item` with the shot's `startTime` and `endTime`, `sourceStartTime: 0`, `sourceEndTime` equal to the shot length, `muted: true` and `fitMode: "cover"`.
4. Shots you keep as stills get the same timing with `update_media_item`.

On a tight budget, animate the hook, the problem, the comparison and the twist, and keep the rest as stills with a push. Our test animated 5 of 8.

## Step 6: Edit on the timeline

Details and exact values are in [references/subclip-build.md](references/subclip-build.md).

1. **Whips and pushes:** four `add_media_keyframe` points per shot: blurred and shifted at the first frame, sharp 0.13 s later, a slow push to the last 0.12 s, then blurred and shifted out on the last frame. Every third cut goes vertical. Keyframe `x` and `y` are canvas fractions and absolute, so start from the item's own `position` (read it once with `read_project_section`).
2. **Captions:** keep the transcript captions. Fix misheard words, numbers and punctuation with `update_caption_words` (by `wordId`). Set the kit's look with `update_caption_style`: Arimo bold 80 px, white, soft dark shadow, no stroke, `positionY: 69`, `maxWidthPercent: 82`, highlight none. Then `arrange_dynamic_caption_pages` with `byPhrase` (`maxWords: 5`, `maxChars: 24`).
3. **Sound:** a soft, cheerful bed from `search_public_audio` (CC0 or CC BY, credit it) at about volume 0.12, looped with `update_audio_item` and a 1 s fade out; a short whoosh from the Subclip SFX catalog starting 0.15 s before every cut. The export masters to -14 LUFS.
4. **Optional CTA:** a white pill near the top for the last 3.5 s with `add_text_overlay`, only when the creator asked for one.

## Step 7: Check

1. `view_frame` at the middle of every shot and on both sides of two or three cuts. `get_timeline_contact_sheet` across the whole reel.
2. Captions sit on the picture and never over a face; no text in any generated image; the doubter is the same person in both of his shots; no black or empty frames at cuts.
3. Record decisions and spend with `update_project_director_brief` and `write_session_summary`.

## Step 8: Export

When the creator asks: `get_export_configuration`, `list_render_queue`, then one `export_video` (MP4, 1080p) and `get_export_status`. Report the models, the number of stills, redos and clips, and the credits actually spent.

## Gotchas

- Say where everyone is in every shot ("He is alone on the deck", "Nobody is in the garage"). Unlisted people appear otherwise.
- Edit-style wording ("change the garage to...") makes the image model copy the reference framing. Always ask for a new shot with its own camera angle.
- Short shots still cost a 4 s clip. Merge tiny lines.
- `seedance-2.5` with `aspectRatio: "adaptive"` returns the still's shape (2:3). A clip can run a little longer than asked: trim with `sourceEndTime`, do not stretch it.
- A keyframe `x` of 140 is 140 canvas widths, not pixels, and sends the shot off screen. Use fractions.
- Never generate words in the picture. Every word on screen is a caption or text layer.

## Credit

Adapted for Subclip from the explainer3d-reel kit ("The Claude 3D explainer skill") by Deser (@Deserclaude on X, https://dsrx.vercel.app/r/zack-style-explainer-skill, announced at https://x.com/Deserclaude/status/2131088324253344150). The kit states no license. Everything here is rewritten in our own words, and no prompts, scripts or code from the kit are included. The format it copies was made popular by Zack D. Films (https://www.youtube.com/@zackdfilms) and the account mildly elsewhere; this skill is not affiliated with either. Please confirm permission with the creator before relying on this skill.
