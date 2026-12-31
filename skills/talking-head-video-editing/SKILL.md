---
name: talking-head-video-editing
description: Edit a talking head video into tight vertical shorts inside Subclip. Pick the moments that stand alone, cut mistakes, repeats, filler, breaths and pauses from the sound and not the transcript alone, frame the face 9:16, punch in on stressed words and every jump cut, place captions off the face and inside the app safe zone, add quiet sound on the cuts, then run a pass or fail check before export. Use when the creator says "edit my talking head video", "turn my video into shorts", "cut my mistakes and silences", "make reels from my raw clips", "find the best moments for short form", or hands over a raw take, a tutorial or a YouTube video of themselves talking.
---

# Talking head video editing (Subclip edition)

A short form edit method for a person talking to camera. It comes from Blotato's ContentSkills playbooks (`make-video`, `edit-first-draft`, `quality-check`, `sound-design`) and keeps their craft: cut by the sound, never by the transcript alone; the face is sacred; captions move to stay off it; every jump cut gets a punch or a move; nothing ships before a pass or fail check. Everything runs on Subclip's own tools. No Python, no ffmpeg, no local Whisper, no web app, no API key.

```
source -> 0 Pick moments -> 1 Cut (sound first) -> 2 Frame 9:16 -> 3 Punch-ins -> 4 Captions -> 5 Sound -> 6 Check -> export
```

Blotato's original files are kept unchanged in `blotato/` for reference. Where they name ContentSkills or Borumi tools, use the Subclip tools in this file.

## Before you start

1. Load the official skills with `read_subclip_skill`: `subclip-video-editor`, `subclip-rough-cut`, `subclip-transcription`, `subclip-dynamic-captions`, `subclip-media-editing`. For shorts out of a long video also load `subclip-ai-clipping`. Follow their current tool schemas where they differ from this file.
2. `get_project_outline`, then `read_project_section` for the lanes you touch, and `list_editor_assets` for real file IDs. Pass the same `projectId` on every call. Never modify, move or re-encode the source file.
3. Read media context first: `get_media_context` with `includeContactSheet: true`. Missing context: `list_media_without_context`, `generate_media_context`, then `describe_media`. Never claim to have seen or heard a file from its name.
4. Language: the video has one language, taken from what the creator said, then the footage, then the language they write to you in. Never guess it from a name or country. Captions and any on-screen words use it.
5. Ask once only if it is unclear: where it will be posted (Shorts, Reels, TikTok all mean 9:16), the target length, and whether they want "just the cut first". Save the answers with `update_project_director_brief`. A clip already given is never held up by questions: start the cut while you wait.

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

1. `propose_script_cleanup` and `propose_idle_cuts` show fillers, repeats and silences. Read them against `get_script` before applying.
2. `apply_script_cleanup` / `apply_idle_cuts` for the plain ones, then `cut_script_words` for your own decisions (word ids or ranges, ripple delete). Work from the end of the timeline back to the start. Re-read `get_script` after each ripple. `restore_script_cut` and `undo_idle_cuts` bring anything back.
3. Sound check: `get_audio_analysis` (or `get_audio_timeline_sheet`) on the cut. Look for loud stretches with no word (a breath or cough unless the transcript missed words) and quiet stretches still left in. Cut what is noise, then check again. Repeat until it comes back clean or lists only what you mean to keep.
4. After every dropped take, read how the sentence now reads across the join. A join that loses the sense is worse than the repeat.
5. `smooth_dialogue_cuts` on the joins, then `check_cuts_and_zooms`.
6. Show the creator the cut: seconds removed, removed lines, kept alternates, and the joins worth a listen. Stop here on "just the cut first".

## 2. Frame it 9:16

1. `set_canvas_properties` to 1080x1920 unless the creator asked for another shape.
2. `detect_faces`, then `set_media_framing` / `set_media_source_focus` so the face sits in the upper middle: eyes about a third down, forehead below y 250 (the app's top bar and search field), chin well above y 1470 (the bottom caption and buttons).
3. Layouts for contrast between beats (see `references/layouts.md`): full face, face with a card above, a split with a screen or picture. A hard switch on a jump cut, a short move elsewhere. A screen recording in the source becomes a split or a picture in picture, never a tiny unreadable full frame.
4. The opening shot is always the face, full frame.

## 3. Punch-ins and moves

1. Every jump cut gets a change: a punch in or out (`add_media_keyframe` with a hard step on the cut) or a small reframe, so the cut reads as meant.
2. Zoom on stressed words and turns in the argument. Vary the sizes (about 1.08x to 1.25x). Not on every sentence.
3. Zoom about the face. After every zoom and layout, check frames with `view_frame`: the head never leaves the frame and the forehead stays below y 220.

## 4. Captions

1. `transcribe_project` again after the cut if timing moved, then `apply_dynamic_caption_preset` (2 to 4 words per page, bold, a box or dark outline for contrast).
2. `place_captions_off_faces`. Then confirm on frames: captions inside the safe zone (top 220, bottom 450, sides 64 px on 1080x1920), never on the face, never under a card. Hide or move them while a full card is up.
3. Proofread every word with `get_script`; fix names, brands and numbers as said with `update_caption_words`.
4. Mark the words that matter (emphasis colour) sparingly: one or two per caption page at most.

## 5. Graphics and sound

1. Graphics sit on the word they belong to: a number when a number is said, list items as they are named. Use `add_text_overlay` for short labels and `add_html_motion_graphic` for small pieces. Never invent a figure. Never cover the face; place above or below it.
2. A hook title for the first 2 to 3 seconds, in the creator's words, above the head.
3. Sound: a quiet whoosh or tick on layout changes and punch-ins, thinned so they never crowd (at most one every 2 to 3 seconds). `search_public_audio` for effects, a low music bed only if the creator's style uses one, `duck_audio_under_speech` under the voice. The voice is never altered beyond leveling.
4. `normalize_audio_loudness` to about -14 LUFS, true peak under -1 dBFS.

## 6. Check before calling it done

No short is done until it passes `references/quality-check.md`. Use `get_timeline_contact_sheet` and `view_frame` on the frames it names. FAIL on any of: caption on the face, caption or headline outside the safe zone, caption on a graphic, face under the top bar, caption out of sync with the word said, wrong shape, silence before the first word, a pause over 1.5 s, loudness far off -14 LUFS. Fix the cause and check again. After 5 rounds without a pass, stop and tell the creator what still fails and the trade off.

Then `export_video` only when the creator asks for the file. Report honestly: you read the sound measurements and looked at still frames; you did not listen. Name the joins worth a listen.

## Reporting

- Per short: length, hook line, what was cut (grouped), layouts used, any judgment calls with timestamps, and the check result.
- For a long source: the ranked list of moments, including the ones you rejected and why.
- Record decisions with `update_project_director_brief` and `write_session_summary`.

---

Adapted for Subclip from [blotato/contentskills](https://github.com/blotato/contentskills) by Blotato, MIT.
