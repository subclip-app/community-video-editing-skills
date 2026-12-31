---
name: talking-head-video-editing
description: Edit a talking head video into tight vertical shorts inside Subclip. Pick the moments that stand alone, cut mistakes, repeats, filler, breaths and pauses from the sound and not the transcript alone, frame the face 9:16, punch in on stressed words and every jump cut, place captions off the face and inside the app safe zone, build a complete edit with cutouts, big words, B-roll, motion graphics, a music bed and clean sound effects, then run a pass or fail check before export. Use when the creator says "edit my talking head video", "turn my video into shorts", "cut my mistakes and silences", "make reels from my raw clips", "find the best moments for short form", or hands over a raw take, a tutorial or a YouTube video of themselves talking.
---

# Talking head video editing (Subclip edition)

A short form edit method for a person talking to camera. It comes from Blotato's ContentSkills playbooks (`make-video`, `edit-first-draft`, `quality-check`, `sound-design`) and keeps their craft: cut by the sound, never by the transcript alone; the face is sacred; captions move to stay off it; every jump cut gets a punch or a move; nothing ships before a pass or fail check. Everything runs on Subclip's own tools: no web app, no API key, no outside service. Pauses down to 0.1 s come from Subclip's own audio measurement (`get_audio_analysis` with `include: ["pauses"]`), which decodes the real sound inside Subclip.

```
source -> 0 Pick moments -> 1 Cut (sound first) -> 2 Frame 9:16 -> 3 Punch-ins -> 4 Captions -> 5 Complete edit (picture and sound) -> 6 Check -> export
```

Blotato's original files are kept unchanged in `blotato/` for reference. Where they name ContentSkills or Borumi tools, use the Subclip tools in this file.

## Before you start

1. Load the official skills with `read_subclip_skill`: `subclip-video-editor`, `subclip-rough-cut`, `subclip-transcription`, `subclip-dynamic-captions`, `subclip-media-editing`. For shorts out of a long video also load `subclip-ai-clipping`. Follow their current tool schemas where they differ from this file.
2. `get_project_outline`, then `read_project_section` for the lanes you touch, and `list_editor_assets` for real file IDs. Pass the same `projectId` on every call. Never modify, move or re-encode the source file.
3. Read media context first: `get_media_context` with `includeContactSheet: true`. Missing context: `list_media_without_context`, `generate_media_context`, then `describe_media`. Never claim to have seen or heard a file from its name.
4. Language: the video has one language, taken from what the creator said, then the footage, then the language they write to you in. Never guess it from a name or country. Captions and any on-screen words use it.
5. Source shape. If the face is a camera box inside a screen recording (a tutorial layout), measure the box on a frame first, and check that it does not move or resize inside your range; split the clip where it does. A tight 9:16 box leaves no room above the head, which changes the opener (step 2).
6. Ask once only if it is unclear: where it will be posted (Shorts, Reels, TikTok all mean 9:16), the target length, and whether they want "just the cut first". Save the answers with `update_project_director_brief`. A clip already given is never held up by questions: start the cut while you wait.

## 0. Pick the moments (long source only)

Skip this for a raw take that is already one short.

1. `transcribe_project` on the source item (local mode for tests). Read it with `get_script`.
2. Score every candidate stretch with `references/short-form-fit.md`: a hook in the first sentence, one idea, a payoff, no "as I showed earlier", no screen the viewer must read to follow, 20 to 60 seconds after the cut.
3. Faces matter: run `detect_faces` or read the contact sheet. A stretch that is all screen recording with a tiny camera bubble is a weak talking head short; say so and mark it "needs B-roll or a screen layout".
4. List the picks to the creator with start and end times, the hook line, the payoff line and a one line reason each. Rank them. Build the top picks with `place_source_ranges` (one project per short, or `clone_project` per pick) unless the creator chose others.

## 1. Cut, by the sound

**The one rule:** never decide a cut from the transcript alone. A transcript folds "it's it's" into one word, gives no word to a cough or a breath, and stretches a word over the pause after it. Subclip's script tools carry the word timing; the audio tools carry the sound. Use both.

Cut without being asked:

1. Mistakes and sentences that make no sense when the whole script is read.
2. False starts and repeated words or phrases. Of two takes, keep the later, cleaner one unless the first is plainly better.
3. Filler openers ("okay so", "um", a stray "like" or "so"). Keep "okay so" only where it opens a new section on purpose.
4. Tails added after a sentence should have ended.
5. Coughs, loud breaths, clicks, stretches with no clear speech.
6. Pauses over 0.15 s, tightened to about 0.1 to 0.15 s. Never clip a sentence ending: leave at least 0.12 s after the last word and let its quiet tail finish.
7. Slivers under 1 s left by earlier cuts. Read every one; delete wordless ones.

Steps:

0. Frame first (step 2), then cut: framing is set per media item and there is no batch tool, so every piece a cut creates would need framing again.
1. Transcribe the placed range with local Whisper (`transcribe_project`). YouTube or other caption files are too coarse to cut by: their words run end to end over the pauses. Use them only as a spelling reference.
2. `propose_script_cleanup` shows fillers and repeats. Read it against `get_script`. (`propose_idle_cuts` / `apply_idle_cuts` are Recorder tools that take a `recordingId`; they do not work on an editor project.)
3. Find pauses from the sound, not the words: `get_audio_analysis` with `include: ["pauses"]` lists every pause in the voice from 0.15 s (`minPauseSeconds` to change it; `pauseThresholdDb` about -35 to catch louder breaths), with the words either side, a `stretchedWord` where the transcript stretched a word over the silence, and a `cutRange` that keeps 0.05 s of air. Cut pauses over about 0.3 s down to that; keep a short beat where the creator pauses for effect.
4. Cut with `cut_script_words` using **time ranges** taken from the sound (the `cutRange` values), not word ids: Whisper stretches words over the pause, so an id cut can delete a caption word whose audio stays. Work from the end of the timeline back to the start. `restore_script_cut` brings a cut back.
5. **Transcribe again after cutting.** It is required: caption words and times drift after ripple cuts. Re-proofread names.
6. After every dropped take, read how the sentence now reads across the join. A join that loses the sense is worse than the repeat. When two takes run together with no quiet between them, keep both and say so.
7. `smooth_dialogue_cuts` with `levelMatch: false` for a single mic (level matching moves pieces of one take by several dB). Then `check_cuts_and_zooms`: its `cut-mid-word` findings come from Whisper word spans; a cut you placed in measured silence is fine. `room-tone-dropout` on a source with gated silence cannot be fixed without adding room tone; report it.
8. Show the creator the cut: seconds removed, removed lines, kept alternates, and the joins worth a listen. Stop here on "just the cut first".

## 2. Frame it 9:16

1. `set_canvas_properties` to 1080x1920 unless the creator asked for another shape.
2. `detect_faces`, then frame the face in the upper middle: eyes about a third down, forehead below y 220 to 250 (the app's top bar), neck clear of the caption line. What works: `update_media_item` with `fitMode: "cover"`, `sourceZoom` and `focusX` / `focusY` (the source point at the frame's centre). Position and size fields are in canvas widths. Crop plus cover tends to over-zoom. Check every framing with `view_frame`.
   A camera box cut from a screen recording is already tight: the head nearly fills 9:16 and the hair sits near the top. Raise the picture so the neck clears the captions, and accept a small crop of the hair rather than a white strip at the bottom.
3. Layouts for contrast between beats (see `references/layouts.md`): full face, face with a card above, a split with a screen or picture. A hard switch on a jump cut, a short move elsewhere. A screen recording in the source becomes a split or a picture in picture, never a tiny unreadable full frame.
4. The opening shot is the face. With a wide source, full frame with the hook above the head. With a tight camera box there is no room above the head: open on a face card (the face smaller, in a rounded card) with the hook above it for the first 2 to 3 seconds, then cut hard to full face.
5. Split with `apply_two_way_split_scene`: on a 9:16 canvas it stacks the screen on top and the face below (`direction: "vertical"`, `tutorialShare` for the screen's part, about 0.5). For a tutorial with a camera box, pass the same item id for both: it clones the scene and mutes the copy. Then frame each half with `update_media_item` (`sourceZoom`, `focusX`/`focusY`): the screen part on the notes that match the words, the face part on the camera box. Hide captions for that beat if no spot is left off the face.

## 3. Punch-ins and moves

1. Every jump cut gets a change: a punch in or out as a hard step on the cut, or a small sideways reframe, so the cut reads as meant. `check_cuts_and_zooms` reports these as `abrupt-zoom-continuing-shot` and suggests `smooth_cut_zooms`: on a jump cut this skill's hard step wins, on purpose. Inside one continuous shot, zoom with an ease instead.
2. Zoom on stressed words and turns in the argument with a short eased push (about 0.5 s). Vary the sizes, not on every sentence. On a wide source about 1.08x to 1.25x; on a tight camera box about 1.05x to 1.12x, or the forehead and captions run out of room.
3. Zoom about the face. After every zoom and layout, check frames with `view_frame`: the head never leaves the frame and the forehead stays below y 220.

## 4. Captions

1. `apply_dynamic_caption_preset` (it needs a `presetId`: `list_dynamic_caption_presets`). Pick a sans preset with a dark box: 2 to 4 words per page, about 62 to 80 px, one line. Avoid presets whose emphasis words switch to a thin italic serif: on a light shirt they are hard to read.
2. Position: `place_captions_off_faces` with `home: "project"` and `verticalAnchor: "bottom"`, the caption bottom at about 76% of the height (y 1460). Its own "bottom" home lands below the safe zone. Confirm on frames: inside the safe zone (top 220, bottom 450, sides 64 px on 1080x1920), never on the face, never under a card. `check_text_layout` may warn that a caption touches its neck margin; on a tight camera box that is expected when the frames show the caption below the chin.
3. Proofread every word with `get_script`; fix names, brands and numbers as said with `update_caption_words`. Words Whisper missed are typed in by hand on their times. To drop a caption word, delete it (`delete_caption_segment`); `hide_script_words` keeps its width and can wrap the page.
4. Break pages at sentence ends by hand when the transcript has no punctuation, and never show the same words twice on two pages.
5. Mark the words that matter (emphasis) sparingly: one or two per page at most, as bold or a colour, never a thinner font.

## 5. The complete edit: motion graphics, B-roll, music and sound

A talking head short that is only a face and captions looks unfinished. Something on screen changes every 1 to 2 seconds: a punch-in, a graphic, a B-roll insert, a background change, a big word. Build every layer below, in this order, then check it on frames.

**Picture**

1. Cutout scenes. For the hook and 2 or 3 big lines, cut the speaker out and put them over a bold background (a grid or a sunburst from the motion templates, or a colour) with one or two huge words behind the head. It reads as a designed shot, not a webcam.
   - Keep the voice: place a muted copy of the range (`place_source_range` with `muted: true`), run `remove_media_background` on the copy, and leave the original clip under it for its sound (opacity 0 for that beat). Put the cutout above the backdrop layer (`layerPlacement: "above-motion"`).
   - Check the key on a frame: the cutout must show no green. If it does, set the colour key with `update_media_effect` to the green the result really has, at a low similarity (about 0.12) so a light shirt stays solid.
   - Cutouts are cheap (well under 1 credit per clip); a still frame of the speaker cut out with the image remover works for an end card when no take fits.
2. Big kinetic words. Hide the captions under them for the whole caption page (a hidden word keeps its page on screen, so hide its neighbours too), and re-check words at the edges of a hidden range.
   Size and place: On the lines that matter, 1 or 2 words at a time, very large (120 to 200 px), bold, white or the accent colour with a dark outline. Put them above the head when there is room. On a tight camera box there is none: use about 90 px, one line, in the caption band below the chin, with those caption words hidden for that beat. One every 4 to 6 seconds.
3. B-roll every 3 to 6 seconds, full frame or as a card over the speaker, each on the word it shows:
   - the creator's own screen recording from the source (an app, a site, the notes they show), cropped so it reads on a phone;
   - motion templates that act like B-roll: app icons, notifications, comment cards, social icons, charts, a desktop window (`list_motion_graphics_templates`, `view_motion_graphics_templates` first);
   - stock footage or pictures from `search_public_media` (free licences only; note the credit);
   - a screenshot of a site the creator names (`inspect_public_website`).
   Never invent a figure or a logo the creator did not mention.
   - File ids can change while you work (after imports, in a cloned project): read the id from the clip itself (`read_project_section` with fields `["fileId"]`) right before each `place_source_range` or `place_editor_asset`. Set a zIndex on every B-roll item so it lands above the speaker clip; check it on a frame.
   - The creator's own notes or screen as full-frame B-roll: `fitMode: "contain"`, crop away the browser bar and desktop, size and position in canvas widths, a slow pan across a few whole lines at 48 px or more. Hide the speaker clip under it and check one frame: only one copy of the text may show.
   - `split_timeline_item` copies every keyframe to both halves, and position or size keyframes override `update_media_item` framing: after a split, overwrite them at the same times with `add_media_keyframe`.
   - A camera box that moves or resizes inside a range needs its own crop per piece; check the frames around the change.
   - 16:9 device and app templates take 2 s or more to reach their content and crop badly in 9:16: use them only for their first strong moment (an icon pop) or pick a 9:16 friendly template.
4. Motion graphics carry the idea being explained: a number, a comparison, a list, a status. Same rules as before: the creator's own words, about one every 6 to 10 seconds, never two of the same template in a row.
5. Size: graphic text at least 64 to 80 px tall, filling about 85% of the width; keep a template layer's own size at 1280x720 and scale the layer box (a 9:16 layer size can garble letters). Keep the face visible and big: a face card is at least 86% of the width, never a small card on an empty background.
6. End card: the last 2 to 3 seconds are a call to action (follow, comment a word, the link), on the bold background with the cutout. If the creator never says it, add it as text over a cut-out still with a slow push, and keep it short and in their voice.
   Wide 16:9 cards (progress bars, dashboards) do not scale well into 9:16: pick a narrower template or show the card full frame as B-roll instead of over the face.

**Sound**

7. Music: an instrumental bed that fits the mood (an upbeat electronic or product-demo track for tech explainers). `generate_music` or a free track from `search_public_audio`, 48 kHz. Start it at 0, sit it 18 to 22 dB under the voice with `duck_audio_under_speech`, let it come up on the end card and fade out. If caption words are hidden (under big words), pass `speechRanges` so those stretches are ducked too. A long music file can stretch the project: trim it and check the project length (`set_project_duration` to the last layer's end). Check `get_audio_analysis`: no speech segment masked.
8. Sound effects are part of the edit, and they must sound good:
   - Use short one-shots only (under 1 s): a soft whoosh on a layout change or B-roll entry, a pop or click when a word or card appears, a few typewriter ticks under typed text, one riser into the end card. `search_public_audio` with source `sfx` first (Whoosh, Riser short, Typing), then `freesound`; CC0 or CC BY only, and name the source of each effect in the report.
   - Trim every effect so its peak lands exactly on the frame it belongs to. Long swells sound cheap: cut them to the hit.
   - Level: set it by measurement (the `peakDb` that `get_audio_analysis` reports for each effect), not by a volume number: each effect's peak 10 to 14 dB under the voice's peak (library files peak near 0 dBFS, so this is often a volume around 0.3 to 0.4). The voice always wins.
   - Spacing: at most one effect every 1.5 seconds, and not on every cut. Vary the sounds; never the same whoosh ten times.
   - Check with `get_audio_analysis` (sfx, cutSync and issues) and list each effect with its time in the report so the creator can listen to those spots.
9. Loudness: one uniform gain on the voice; `export_video`'s loudness mastering brings the mix to about -14 LUFS, true peak under -1 dBTP. Measure the exported file.

## 6. Check before calling it done

No short is done until it passes `references/quality-check.md`. Use `get_timeline_contact_sheet` and `view_frame` on the frames it names. FAIL on any of: caption on the face, caption or headline outside the safe zone, caption on a graphic, face under the top bar, caption out of sync with the word said, wrong shape, silence before the first word, a pause over 1.5 s, loudness far off -14 LUFS. Fix the cause and check again. After 5 rounds without a pass, stop and tell the creator what still fails and the trade off.

Then `export_video` only when the creator asks for the file. Report honestly: you read the sound measurements and looked at still frames; you did not listen. Name the joins worth a listen.

## Reporting

- Per short: length, hook line, what was cut (grouped), layouts used, any judgment calls with timestamps, and the check result.
- For a long source: the ranked list of moments, including the ones you rejected and why.
- Record decisions with `update_project_director_brief` and `write_session_summary`.

---

Adapted for Subclip from [blotato/contentskills](https://github.com/blotato/contentskills) by Blotato, MIT.
