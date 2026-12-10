---
name: ps2-sitcom-shorts
description: Make vertical AI sitcom shorts in PS2 graphics, the early 2000s aesthetic of a console cutscene (low-poly faces, blurry textures, flat baked light), with a recurring three-person cast, deadpan dialogue and bold yellow subtitles. Character sheets and empty sets with Nano Banana (or Codex), talking clips with Seedance and reference images, then speed, captions and the PS2 aesthetic finished natively in Subclip. Use when the creator wants a PS2 style or retro game cutscene video, an AI TV show generator for a recurring cast, Seedance prompts for a comedy episode, or a new episode for a cast they already have.
---

# PS2 sitcom shorts (Subclip edition)

A 9:16 comedy short that looks like a cutscene from a 2003 console game. The look stops the scroll. The recurring cast and one fixed joke shape bring people back. One episode is one or two generated clips, sped up, captioned in yellow and about 10 to 20 seconds long when finished.

```
CAST SHEETS (once) -> EMPTY SETS -> SCRIPT -> SEEDANCE CLIPS -> SPEED, TRIM, CAPTIONS, LOOK -> EXPORT
```

## What this skill adds

The general mechanics of a recurring AI cast (show bible, turnaround sheets, one scene per generation, cutting scenes into an episode) live in `cartoon-episodes`. Read it for those parts. This skill is the format on top:

- **A fixed three-role sitcom**: the calm enabler with a one-word opener on every line (the creator's own cast opens with a flat hum), the hype friend, and the voice of reason who loses every argument.
- **The PS2 aesthetic in the prompts**: low-poly sheets and empty sets that read as an early 2000s console cutscene.
- **Seedance prompts for talking clips**: six fixed blocks, references tagged in order, 9:16 at 720p.
- **The finish**: tail trim, 1.5x speed with the voice pitch put back, bold yellow subtitles at the bottom.

## Before you start

1. Read project state: `get_project_outline`, then `list_editor_assets`. Pass the same explicit `projectId` on every project call. If the creator attached a cast already, call `get_media_context` first and look at the contact sheets before you describe anyone.
2. Create or reuse one project with `create_project`, vertical 9:16 (1080x1920). Make one editing call at a time.
3. Choose generators once. Stills: offer the creator's own Codex CLI first (GPT image generation, no Subclip credits; it needs a ChatGPT sign-in, a Codex CLI signed in with only an API key has no image tool; see `read_subclip_skill` for `subclip-ai-generation`, `references/creator-cli-generators.md`). Otherwise use Subclip's `generate_ai_media` with the image model this format was built on, Nano Banana (`nano-banana-2.1` in the catalog). Clips: Seedance (`seedance-2.5` in the catalog), because it takes several reference images and speaks dialogue with lip-sync in one pass. Check `list_ai_models` first; the live catalog wins over names written here.
4. Quote before spending: model, number of outputs, seconds, resolution, the total from `estimate_ai_generation` with the exact inputs, and one retry. Images are cheap, clips are not. As a guide (catalog of December 2026): a Nano Banana still is about 3 credits, Seedance 2.5 is about 8.7 credits a second at 480p and 19.7 at 720p, so one 15 s clip at 720p is close to 300 credits. Quote the live price, never these numbers. Get a yes for that scope. Pass `confirmed: true` only for the exact approved job. Check `get_ai_credit_status` and stop at a credit or storage limit.

## Step 1: The cast (once per show)

Three fixed roles. The creator names them and picks the looks; `references/cast-and-sets.md` has the role table, a sample cast and the sheet prompt.

- **The enabler**: calm, slow, treats every bad idea as wisdom. Give him one short signature opener he uses on every line.
- **The hype friend**: loud, impulsive, makes the absurd choice and adores the enabler for it.
- **The voice of reason**: sees the obvious problem and cannot believe nobody else does.

One turnaround sheet per character, 4:3 (to save credits, two characters fit on one 4:3 sheet; then name them by side in the clip prompt, "the woman on the left of @image_1"): front, side and back full body, plus a large chest-up portrait, on plain white. Always write "adult" and an age range (it avoids false safety blocks). Give each person two differences you can read at phone size, such as hair colour and top colour. Original people only: no real people, no game characters, no brands.

Import each sheet (`import_external_media` for Codex files, `import_ai_operation_to_timeline` or project media for Subclip outputs) and save a short description with `describe_media`. Keep the file IDs in the director brief (`update_project_director_brief`), for example `CAST-enabler`.

## Step 2: Empty sets

One image per location, 16:9, with nobody in it, because the people come from their sheets. Put the joke's prop inside the set (the oversized purchase, the blocked door, the thing outside the window). Screens stay dark and signs stay blank, since generated lettering comes out garbled. Prompt in `references/cast-and-sets.md`.

## Step 3: Write the episode

Read `references/episode-writing.md`. The short version:

1. The voice of reason asks the obvious question in the first second.
2. The enabler answers with something absurd, flat, after his opener.
3. She pushes back once; he tops it.
4. (Clip 2) The hype friend arrives and loves it; the two men agree completely.
5. She reacts in silence. Cut.

About 2.5 words per second, under 8 words per line, first line at 0 seconds, no establishing shot, at most two speakers per clip. Everyday topics: money, shopping, moving, driving, phones, family. Show the script as a table (seconds, speaker, line, action) and get a yes before any clip.

## Step 4: Generate each clip

Read `references/seedance-prompt.md` for the six-part prompt (opening line, CHARACTERS, SETTING, SHOTS, AUDIO, AVOID).

`generate_ai_media` with `kind: "video"`, `modelId: "seedance-2.5"` (or the Seedance the catalog lists), `aspectRatio: "9:16"`, `resolution: "720p"` (480p for drafts), `durationSeconds` 4 to 15 (the model refuses anything under 4 s even when the catalog lists 1 s; a refused job costs nothing), `generateAudio: true`, and the sheets in `sourceAssets` with `role: "reference"`: characters first, the set last. Subclip tags them in order as `@image_1`, `@image_2` and so on; use those tags in the prompt. Do not mix a `start_frame` with references in the same Seedance job; the model refuses it.

Wait on `get_ai_operation` (do not resubmit a slow job). If `generate_ai_media` itself times out, the job was often accepted anyway: check `list_ai_operations` for the project before you send it again. Then `import_ai_operation_to_timeline`. Look at the start, middle and end with `view_current_frame`. Check faces against the sheets, lip-sync, and that no subtitles or text were baked in. Rewrite only the broken shot line before you spend on a retake.

## Step 5: Finish in the editor

The original kit finished with shell scripts. Here every step is native and stays editable. Use the episode cut from `cartoon-episodes` (`references/subclip-assembly.md` in that skill: import order, trims, levels, duration, frame review), with these format-specific changes. Full notes in `references/subclip-finish.md`.

1. **Trim the tail.** Seedance often ends on a fade to black or a beat of silence after the last word. Find the last good frame with `view_current_frame` and the end of the last word in the audio, then cut just after it. Butt clip 2 against clip 1.
2. **Speed 1.5x.** `trim_media_item` with `sourceStartTime`, `sourceEndTime` and `playbackRate: 1.5` sets the trim and the speed in one call and works out the new `endTime` itself (`update_media_item` ignores `duration`; there you must set `endTime` = start + source length / 1.5).
3. **Yellow subtitles.** `transcribe_project` with the exact `mediaItemId`, `mode: "local"`, `language: "en"`, after the speed change so timings match. New captions arrive with per-word styling from the default preset (a serif, white, many words italic), so call `update_caption_style` after transcription, never only before it: bold sans (Arial or Inter), weight 800, `textColor: "#FFE600"`, black stroke about 3, `shadowBlur: 0` and `shadowColorOpacity: 0`, `letterSpacing: 0`, no box, `fontStyle: "normal"`, `positionY` about 78 to 80 with `verticalAnchor: "bottom"`. Then fix words and punctuation with `update_caption_words` (keep the opener as its own word; make sure no caption word ends after the clip). One short line per spoken line. This yellow look is part of the format, so it replaces the default caption preset.
4. **Keep the voice pitch.** A sped-up video item is exported with its sound resampled, so the voices come out about 1.5x higher, like a chipmunk (measured in our test: 208 Hz became 276 Hz). Fix it after the captions (the order we tested): `extract_timeline_audio` with `scope: "item"`, the clip's `itemIds`, `mode: "mixdown"` and `addToTimeline: true` renders the sped-up sound with a tempo filter that keeps the pitch and places it at the clip's start; then mute the video item with `update_media_item` `muted: true`. Redo this step (delete the old audio item first) whenever you change the trim or the speed. Listen to one line of the export.
5. **The PS2 look.** Most of the crunch must come from the prompt (low-poly, blurry low-res textures, flat baked light). Subclip has no nearest-neighbour downscale effect, so the hard pixel blocks of the original finish are not reproducible natively. Optional and subtle: `add_media_effect` with `contrast` and `saturation` for the slightly washed console grade, and a very light `noise`. Call `list_element_catalog` for the live effect list and parameters first. Say plainly in the brief that the pixel step is approximate.
6. Set the length with `set_project_duration` (no blank tail). Check the cut with `get_timeline_contact_sheet` and `view_current_frame` at each line, each cut and the last frame.

Export only when asked: `get_export_configuration`, then `export_video`. Record decisions and failed checks with `update_project_director_brief` and `write_session_summary`.

## Step 6: Posting notes for the creator

Caption the post with the punchline or the first line plus a question. Post the same file on TikTok, Reels and Shorts. Make episodes in batches with the same cast: viewers start coming back for the cast after a few episodes. Publishing stays outside this skill unless the creator asks for it by name.

## Checklist

- [ ] Every face and outfit matches its sheet in every shot.
- [ ] First line at 0 s, lines under 8 words, at most two speakers per clip.
- [ ] Sets empty, no letters on screens or signs, no baked subtitles.
- [ ] Tail trimmed, 1.5x speed, voices at normal pitch (extracted audio on the timeline, video muted).
- [ ] Yellow captions at the bottom, readable, clear of mouths.
- [ ] 9:16, about 10 to 20 s, credits quoted and approved before every clip.

## Related skills

- `cartoon-episodes`: the general show bible and scene method for any cartoon style, 16:9 by default.
- `wan-animation-styles`: a low-poly PS1 style frame from a photo, animated with Wan 3.
- `3d-myth-short`: a narrated 3D short instead of a dialogue sitcom.

## Reference

- `references/cast-and-sets.md`: roles, sample cast, sheet and set prompts.
- `references/episode-writing.md`: joke shape, timing rules and 20 episode ideas.
- `references/seedance-prompt.md`: the clip prompt and a worked two-character example.
- `references/subclip-finish.md`: the original finishing steps mapped to Subclip tools, with what is missing.
- The creator's own episodes are on his X account, @maubaron (for example https://x.com/maubaron/status/2130366284785414592).

## Credit

Adapted for Subclip from https://sauce.maubaron.com/r/ps2 by Mau Baron (@maubaron on X, https://x.com/maubaron/status/2130682170108977659), Not stated. Rewritten in our own words with our own cast; the kit states no license, so confirm permission with the creator before relying on this skill.
