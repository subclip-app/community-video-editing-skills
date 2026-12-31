---
name: talking-head-video-editing
description: Edit a talking head video into tight vertical shorts inside Subclip. Pick the moments that stand alone, cut mistakes, repeats, filler, breaths and pauses from the sound and not the transcript alone, frame the face 9:16, punch in on stressed words and every jump cut, place captions off the face and inside the app safe zone, add motion graphics from the Subclip template library on the beats an explainer talks about, keep sound effects off unless asked, then run a pass or fail check before export. Use when the creator says "edit my talking head video", "turn my video into shorts", "cut my mistakes and silences", "make reels from my raw clips", "find the best moments for short form", or hands over a raw take, a tutorial or a YouTube video of themselves talking.
---

# Talking head video editing (Subclip edition)

A short form edit method for a person talking to camera. It comes from Blotato's ContentSkills playbooks (`make-video`, `edit-first-draft`, `quality-check`, `sound-design`) and keeps their craft: cut by the sound, never by the transcript alone; the face is sacred; captions move to stay off it; every jump cut gets a punch or a move; nothing ships before a pass or fail check. Everything runs on Subclip's own tools: no web app, no API key, no outside service. Pauses down to 0.1 s come from Subclip's own audio measurement (`get_audio_analysis` with `include: ["pauses"]`), which decodes the real sound inside Subclip.

```
source -> 0 Pick moments -> 1 Cut (sound first) -> 2 Frame 9:16 -> 3 Punch-ins -> 4 Captions -> 5 Motion graphics and sound -> 6 Check -> export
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

## 5. Motion graphics and sound

In an explainer the face and the captions are often the only things on screen. Motion graphics carry the idea the creator is explaining: a number, a comparison, a list, a step. Use the Subclip template library first, and build your own only when no template fits.

1. Find templates: `list_motion_graphics_templates` with a `query` for the beat (`stat`, `count`, `compare`, `list`, `status`, `highlight`, `map`, `notification`, `punch lines`), then `view_motion_graphics_templates` with up to 12 `catalogId`s to see real frames before you pick. Never choose from the name alone.
2. Import with `add_runtime_layer` using the template's `importArguments` (`kind` and `templateId`), then fill its `editableKeys` with `update_runtime_layer`: the creator's own words and numbers, in the video's language, never an invented figure. Set its colours to match the captions.
3. Place it on the word it belongs to: it starts as the word is said and holds about 1.5 to 3 s. Keep the face visible and big: put the graphic in the band above the head (y 250 to the forehead) with the face lowered, or above a face card at least 86% of the canvas width, or in the top half of a split. Never shrink the face to a small card on an empty background to make room.
   Size: the graphic's main words are at least 64 to 80 px tall on 1080x1920 and the graphic fills about 85% of the width. Templates are drawn for 16:9: keep the layer's own size at 1280x720 (a 9:16 layer size scales the template's stage below 1 and can garble letters and spaces), then make the layer box larger on the canvas or raise its `fontSize` key. Small UI rows (toggles, lists) need the most scaling or a different template. A full-frame template (punch lines, a title card) may cover the face for at most 2 s, on a beat where the voice carries on.
4. Pace: about one graphic every 6 to 10 seconds, so a 30 s short has 3 or 4. Not two in a row of the same template. Hide or move captions for a beat if a graphic needs their spot; never stack a caption on a graphic.
5. Good matches: a stat or percentage said aloud (counter or stat card), A versus B (a two-column card or split), a list of reasons (list items revealed as named), a status or a step (status pill, toggle rows), a key phrase (text highlight). `add_text_overlay` for a plain label and `add_html_motion_graphic` only for what no template covers.
6. Check every graphic on frames with `view_frame` at its start, middle and end: text fits, nothing is cut off, the face stays clear.
7. A hook title for the first 2 to 3 seconds, in the creator's words, above the head.
8. Sound effects are off by default. Library whooshes and swishes tend to sound cheap on a talking head and pull attention from the voice. Add them only when the creator asks, and then sparingly: one on a big layout change at most every 5 seconds, trimmed so the peak lands on the cut, at about 0.2 volume, and played back to the creator before export. A low music bed only if the creator's style uses one, `duck_audio_under_speech` under the voice. The voice is never altered beyond one even gain.
9. Loudness: one uniform gain on the voice (`normalize_audio_loudness` may stop near -16 LUFS at the true-peak limit, and per-item peaks give pieces of one take different gains). Let `export_video`'s loudness mastering bring the file to about -14 LUFS, true peak under -1 dBTP, and measure the exported file.

## 6. Check before calling it done

No short is done until it passes `references/quality-check.md`. Use `get_timeline_contact_sheet` and `view_frame` on the frames it names. FAIL on any of: caption on the face, caption or headline outside the safe zone, caption on a graphic, face under the top bar, caption out of sync with the word said, wrong shape, silence before the first word, a pause over 1.5 s, loudness far off -14 LUFS. Fix the cause and check again. After 5 rounds without a pass, stop and tell the creator what still fails and the trade off.

Then `export_video` only when the creator asks for the file. Report honestly: you read the sound measurements and looked at still frames; you did not listen. Name the joins worth a listen.

## Reporting

- Per short: length, hook line, what was cut (grouped), layouts used, any judgment calls with timestamps, and the check result.
- For a long source: the ranked list of moments, including the ones you rejected and why.
- Record decisions with `update_project_director_brief` and `write_session_summary`.

---

Adapted for Subclip from [blotato/contentskills](https://github.com/blotato/contentskills) by Blotato, MIT.
