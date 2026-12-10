---
name: ai-reaction-hooks
description: Make AI UGC reaction hooks for app ads in Subclip. A made-up character reacts to her phone for 2 to 3 seconds, then a hard cut shows the app doing the one thing the caption promises. Covers the character portrait and sheet, an AI face swap video on a reaction clip the creator filmed or has written consent for, a no-clip image-to-video route, phone-look finishing, TikTok hook ideas for the caption, an AI label and a realism review. Use when the creator asks for AI UGC ads, an AI UGC video generator workflow, a "girl reacts to my app" hook, a hook plus demo video, an AI face swap video for an ad, a Wan Animate style identity swap, or a reusable AI creator character for app marketing.
---

# AI reaction hooks (Subclip edition)

A short ad format for apps: a few seconds of a real-looking person reacting to her phone in disbelief, then a hard cut to the app on a phone screen. Only the face is made by AI. Body motion, camera shake, hands and room light come from a reaction clip someone really filmed, so the hook reads as phone footage. Nobody speaks in the hook, so there is no lip sync to get wrong.

The original kit by @maubaron ran on outside generation accounts and a local finishing script. In Subclip the character, the face swap, the grade, the caption, the demo cut and the export all happen with Subclip tools, with no outside keys.

```
CHARACTER -> REACTION CLIP -> FACE SWAP -> FINISH -> REVIEW -> EXPORT
(portrait,   (filmed by you   (P-Video     (trim,     (frames,   (vertical,
 sheet)       or consented)    Replace)     grade,     people)    AI label
                                            caption,              on post)
                                            demo)
```

## Reference

[Our example](examples/subclip-reaction-hook-test.mp4) is a 7 s hook made with this skill's no-clip route in Subclip: a fictional character portrait on `nano-banana-2.1`, a `wan-3` reaction at 480p, a hard cut to the subclip.app home page with a slow push-in, a stroked caption, an AI tag and free sound effects. It cost 11.4 credits for generation. For the creator's own hooks, see his post (link in Credit below); never use his clips, or any other found footage, as a reaction clip to swap.

## Consent and labelling rules (read first, never skip)

These come before any prompt. Stop and ask the creator if one of them is not met.

1. **Only reference clips the creator owns or has written consent for.** The creator or a friend films it, or the person in it agreed in writing to having their face replaced by AI. Never use a stranger's TikTok, Reel, YouTube clip or any footage found online. If the creator offers one, refuse and offer the "no clip yet" route below.
2. **The character is fictional.** Never make the character look like a real person, a celebrity or the person in the reference clip. The swap replaces the face, so the person who filmed the clip must be fine with that.
3. **Label it as AI.** Tell the creator to switch on the platform's AI-generated content label when posting (TikTok, Instagram and YouTube ask for it on realistic people). Add a small "AI" tag on the hook when the video is shared outside the creator's own ad account.
4. **The character never claims to be a customer.** No testimonial lines, no "I use this app", no fake reviews, no voice saying she paid for it. The caption is a reaction to a feature, not an endorsement by a person.
5. **Nothing is published from this skill** unless the creator asks for it and confirms in the app.

## Step 0: Choose generators and quote

Read Subclip's `subclip-ai-generation` skill first (`read_subclip_skill`), including `references/creator-cli-generators.md`.

- **Character images:** offer the creator's own Codex CLI first when it is signed in and its image tool works. Otherwise use `generate_ai_media` with kind `image`. The kit names gpt-image 2.6, which Subclip did not list on 2026-12-10; the closest are `gpt-image-2.5-sunburst` or `gpt-image-2.5-flare` (quality `medium`, 4 credits). `nano-banana-2.1` (1K, 2.86 credits) gave a very believable phone selfie in our test and is the cheaper choice. Say which one you used.
- **Face swap (clip in, new face out):** the kit used Wan 3.0 Prime in reference-video mode. Subclip's `wan-3` takes only a prompt and an optional first-frame image, with no reference video, so it cannot do this swap. Use `p-video-replace` (Pruna P-Video Replace): a source video for motion and sound plus 1 to 3 identity images. For stubborn clips, `seedance-2.5` in reference mode (reference videos plus reference images) is the closest to the kit's settings but costs far more per second. Details in `references/subclip-models.md`.
- **No clip yet:** `wan-3` image-to-video from the character portrait with a reaction prompt. It is less convincing than a swap on real footage, but it needs no reference clip and no one else's face.
- Call `list_ai_models` to confirm the ids and settings, then `estimate_ai_generation` for the exact seconds and resolution, and `get_ai_credit_status`. Quote: model, number of outputs, seconds, resolution, estimated total and a retry allowance (one retry per hook is normal). A direct request for the exact job counts as approval; a bigger bill needs a new decision. Never ask for outside accounts or keys.

## Step 1: Make the character once, reuse her

1. **Portrait.** A 3:4 front-camera selfie of a fictional, ordinary person in an ordinary room. Use the portrait frame in `references/prompts.md`. Make two and keep the one that looks least generated: check teeth, ears, hair edges, glasses and any hands.
2. **Sheet.** A 16:9 turnaround sheet from the portrait (portrait as the reference image): three full-body views and three close-ups on a plain grey background. It keeps the identity stable from every angle.
3. Keep both in the project (`import_external_media` for Codex files, or `import_ai_operation_to_timeline` / project media for Subclip outputs). Save what they show with `describe_media`. For a reusable character across projects, `create_ai_avatar` can store the portrait as a saved avatar.

Do not reuse the kit's bundled characters. Make your own.

## Step 2: Get the reaction clip

The motion comes from this clip, so it must be the creator's own (rule 1).

- Front camera, vertical, 1080p, 30 fps. Stabilisation and portrait or cinematic modes off.
- Handheld at arm's length, a little below eye level, a real room with one real lamp or window.
- Already mid-reaction on the first frame: no wind-up. Shoot 4 second takes, 10 to 15 of them, keep the best.
- Reactions that read well: a hand slowly covering the mouth; jaw drop then a look into the lens; both hands on the head; a gasp then both hands over the face; a slow "no way" head shake; leaning in toward the phone with wide eyes; lying in bed with the phone overhead, eyes widening.
- The same gender and a similar build as the character swap more cleanly.

Import it (`import_attachment_to_timeline` or `import_external_media`), call `get_media_context` with `includeContactSheet: true`, and read its real duration from `get_project`. Trim it to the best 2 to 3 seconds with `trim_media_item`. If it has burned-in text, cut around it or film again: the model copies on-screen text.

### No clip yet

When the creator has no consented clip, make the reaction from the portrait with `wan-3` image-to-video: the portrait as the start frame (`sourceAssets` with `role: "start_frame"`), prompt and negative prompt from `references/prompts.md` (reaction motion section), `settings: { "enable_prompt_expansion": false }`, 4 seconds. 480p costs 8.5 credits for 4 s and is enough for a phone-look hook; 720p doubles it. Say plainly that this route is fully generated and usually less believable.

What the test showed:

- Make the portrait at 9:16 from the start (Wan 3 keeps the start image's shape and ignores the aspect ratio setting). There is no need for a separate 3:4 portrait on this route.
- The first output frame is the start image, so a calm portrait means a calm first half second. Trim about 0.5 s off the start (`trim_media_item`, `sourceStartTime: 0.5`) so the hook opens mid-reaction, then keep the best 2 to 3 seconds.
- `wan-3` returned a sound track even with `generateAudio: false`. Mute the clip (`update_media_item`, `muted: true`) before you add your own sound.

## Step 3: Swap the identity

Run `generate_ai_media` with kind `video` and `modelId: "p-video-replace"`:

- `sourceAssets`: the trimmed reaction clip with `role: "source_video"`, then the sheet and the portrait with `role: "reference"`.
- `prompt`: the swap prompt from `references/prompts.md`, with the character's details filled in. Subclip sends it as the model's placement instruction.
- `resolution: "720p"`. 720p is enough: the export and the platform compress it anyway, and compression hides small flaws.
- `settings`: `save_audio` true only when the clip's room sound is the creator's to use; otherwise false and add sound later.

Keep the operation id. When it completes, `import_ai_operation_to_timeline`. Then check it frame by frame (`view_current_frame` at the first frame, each big hand move and the last frame):

- Same hand moves and the same timing as the reference.
- No new moles or marks, teeth look like teeth, glasses stay on when hands pass the face, hair edges hold.
- The face is the character's, not a blend with the person who filmed it.

If one is off, run it again once within the quoted retry allowance. Two failures on the same clip: try another take, or quote the `seedance-2.5` reference route.

## Step 4: Finish on the timeline

Build the ad natively, one edit call at a time, with the same `projectId` on every call. `references/subclip-finish.md` has the full mapping and settings.

1. `set_canvas_properties` with preset `vertical`.
2. Hook: trim each swapped clip to 2 to 3 seconds (never past 4) with `trim_media_item`. For a compilation, chain 3 or 4 hooks with different characters and the same caption, about 15 to 20 seconds in total.
3. Phone look: on each hook add `saturation` (slightly down), `contrast` (slightly up) and a light `noise` grain with `add_media_effect`. Each takes one `amount` parameter (`list_element_catalog` lists the effects but not their parameters). Values that worked: `saturation` 0.88, `contrast` 1.08, `noise` 0.06. Change them later with `update_media_effect`.
4. Demo: import the app demo as a second media item right after the last hook, with a hard cut (no transition). A real phone in a hand or a screen recording, 4 to 6 seconds, showing only the moment the app does the caption's promise. A phone screenshot of the app also works: show it 4 to 5 seconds with a slow push-in (two `add_media_keyframe` calls, `scale` 1 at the cut and about 1.12 at the end, easing `ease-in-out-sine`). `place_source_ranges` makes the hook plus demo sequence gapless.
5. Caption: one `add_text_overlay` with `look: "plain"`, white text, then `update_text_item` for a black outline (`strokeWidth`, `strokeColor`), lower middle of the frame (about 62% down), clear of the face and the platform buttons. It stays on through the demo unless the demo has its own text there; then end it at the cut (`update_text_item` with `endTime`), as in our test, where the caption ran into the demo page's own headline and buttons. Ideas in `references/caption-hooks.md`.
6. AI tag: a small `add_text_overlay` card reading "AI" in a top corner over the hooks.
7. Sound: no speech in the hook. Mute the generated clips with `update_media_item` (`muted: true`) unless the room sound is wanted, then add a sound the creator owns, a short track from `search_public_audio`, or keep the demo's own sound. A tension riser under the hook that peaks on the cut, plus a whoosh starting about 0.3 s before the cut, works well (both free in `search_public_audio`). Keep music under the demo quiet.
8. `set_project_duration` to the end of the demo. No blank tail.

## Step 5: Review before export

The kit used a blind "real or AI?" check by an outside model. This skill does not call outside services. Instead:

1. `get_timeline_contact_sheet` across the whole video, then `view_current_frame` at the first frame, the biggest hand move in each hook, the last hook frame and the first demo frame.
2. Walk the checklist in `references/realism-review.md` (teeth, hands crossing the face, glasses, hair edges, jewellery, extra marks, caption over the face).
3. Write what you saw with `describe_media` on each hook file.
4. Tell the creator that this is the agent's own review, not a blind test. For a real blind test they can show the export to five people who do not know and ask "real or AI?". If they want an outside model's opinion, they run that themselves outside Subclip.

Fix any hook that fails, then export with `get_export_configuration` and `export_video` when the creator asks for the file.

## What to tell the creator when done

Show the export, the caption text, the models used and the credits spent, and what the review found. Remind them to switch on the AI label when posting and that the character must never claim to be a customer. Ask which hook or character to make next.

Record decisions with `update_project_director_brief` and finish with `write_session_summary`.

## Files

- `references/subclip-models.md`: which model does each step, verified inputs, prices and the Wan swap note.
- `references/prompts.md`: portrait, sheet, swap and no-clip reaction prompt frames, written for this skill.
- `references/caption-hooks.md`: how to write the caption and 15 hook patterns of our own.
- `references/subclip-finish.md`: the finishing steps as native Subclip edits.
- `references/realism-review.md`: the frame checklist that replaces the outside blind test.

## Related skills

- `ugc-ad-engine` and `ugc-ad-director` for talking UGC ads with a script and an avatar.
- `higgsfield-to-subclip` for relighting or swapping the background of real footage.
- `screen-recording-polish` for a clean app demo segment.

## Credit

Adapted for Subclip from the AI reactions kit by Mau Baron (@maubaron on X, https://sauce.maubaron.com/r/reactions, announced at https://x.com/maubaron/status/2130764492246327362). The kit states no license. Everything here is rewritten in our own words, and no prompts, captions, scripts or character images from the kit are included. Please confirm permission with the creator before relying on this skill.
