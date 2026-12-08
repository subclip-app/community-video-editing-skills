---
name: old-problem-short
description: Make one finished Short of about 50 seconds on why an everyday thing used to fail ("Why Elevators Used to Need a Driver"). One glossy desk model of the thing on a plinth, lit like a product shot, is rebuilt in front of the viewer one failed fix after another; every fact checked on two sources; a calm narrator, 4-word captions and a loop back to frame 1. The model is a deterministic three.js HyperFrames layer; voice, captions, sound and export in Subclip. Use for "why X used to ..." history-of-invention Shorts, old problem and fix stories, or product-shot 3D explainers of everyday objects.
---

# Old Problem Shorts

One everyday thing, one finished 42 to 56 s vertical Short at 1080x1920 on why it used to fail: the old problem happens on frame 1, each "But" is a real failure acted out by the object, each "So" bolts the real fix onto the same object, "Finally," the fix that stuck, and "Today," the part still doing its job in the viewer's life. The object is a glossy desk model on a wooden plinth with a brass plaque, in front of a tiled wall, built from simple solids in three.js. Subclip makes the voice, the word timing, the captions, the sound and the export, and renders the model as a HyperFrames layer.

The creator's whole method is one long prompt, kept word for word in [references/creator-prompt.md](references/creator-prompt.md). Its inputs block is the trigger:

```text
Ask me 3 things, then wait:
1. The everyday thing ("elevators", "matches", "zippers") or a finished title in this formula: Why + an everyday thing + "Used to" or "Old" + what went wrong ("Why Elevators Used to Need a Driver"). If I say "you pick", pitch 3 true ones with each old problem in one line (skip soda bottles, vending machines and car starters: those Shorts exist) and take the first unless I choose.
2. The voice.
3. A short name for the brass plaque under the object (my channel name), or "none".
```

(Shortened here: the full prompt also names the original's voice and install steps, which this adaptation replaces.)

## When to use it

- "Why X used to ..." or "why old X ..." Shorts about an everyday mechanical thing: elevators, matches, zippers, locks, traffic lights, toasters.
- Works in the in-app agent or any agent beside Subclip; no shell is needed. Optional creator-run steps (a synthesized sound file, the 7:8 crop) need Python or ffmpeg.
- Not for: footage, people on screen, brands or logos, or a thing whose story cannot be backed by two sources.

## Ask first (3 things, then wait)

1. The everyday thing or a finished title (Why + thing + "Used to" or "Old" + what went wrong). On "you pick", pitch 3 true ones with the old problem in one line each (skip soda bottles, vending machines and car starters) and take the first unless the creator chooses.
2. The voice: "default voice" is a free Subclip local voice (calm male narrator). A cloud voice from Subclip's catalog is optional and is quoted in credits first. Never ask for a provider key.
3. A short name for the brass plaque (the creator's channel name), or "none".

Then say everything else is free: Subclip's local voice and local transcription, a three.js layer rendered inside Subclip, no installs, no accounts.

## Hard rules (from the prompt)

1. **Two sources per fact.** Every fact, name, year and number in the script on two independent sources in `sources.md`, with both links and the read date. A fact with one source stays out. If the web cannot be read, stop and say so.
2. **One object, one stage.** A wooden table top, a glossy metro tile wall in one deep colour (teal #0c5a57, oxblood #6b1f1a or navy #1c2f55), a 4 cm plinth with the brass plaque. The object 0.25 to 0.6 m tall, built from simple solids, with the 6 to 10 parts people know it by.
3. **Banned:** photos, footage, downloaded 3D models or textures, logos and brand marks, AI images, AI video, downloaded music, people. A hand or a passenger is a plain wooden peg on a brass foot.
4. **The structure:** 42 to 56 s, 125 to 160 words, the voice from 0.0 s, no intro or title card. Line 1 states the old problem flat with "once" (12 words at most). Two or three "But" and "So" pairs, then "Finally,", the fix's name, and a last line starting "Today,". Sentences of 5 to 14 words. Never a question, a call to action, "imagine" or "did you know".
5. **The loop:** the failure is under way on frame 1 and complete by 2 s; in the 1.2 s after the last word the new parts lift away and the object is back as it stood on frame 1.
6. **Nothing is built until the creator says go** after seeing the title, facts with sources, the script and the shot list.

## Workflow

1. **Read first.** [references/creator-prompt.md](references/creator-prompt.md) (the look, the structure, the build and the gotchas, word for word) and [references/subclip-build.md](references/subclip-build.md) (what replaces each stage in Subclip). `read_subclip_skill` for `subclip-video-editor`, `subclip-tts`, `subclip-transcription`, `subclip-dynamic-captions`, `subclip-hyperframes-layer` and `subclip-sound-mix`.
2. **Ask the 3 things**, then wait.
3. **Facts.** Search, open both sources for every fact, write `sources.md`. Check every name, year and number; a fix cannot come before the problem it fixes.
4. **Show, then wait for go.** The title, the facts with their two sources, the script (word count, seconds per sentence at about 180 words a minute) and the shot list (what the object does and where the camera is for every sentence, and the word each animation starts on). Save `script.json`.
5. **Voice.** `create_project` (vertical), `get_voice_samples` and `set_approved_voice` unless chosen, `generate_local_speech` per sentence (years spelled out), `import_generated_audio_to_timeline` with the first word at 0.0 s and 0.42 s between sentences, `set_project_duration` to the last word plus 1.2 s.
6. **Word times.** `transcribe_project` (local), `get_transcription_status`, `update_caption_words` to the script's words with digits for years, `read_project_section` (captions) into a word table.
7. **The model.** One deterministic three.js HyperFrames layer for the whole film, following the layer contract: `state(t)` from the time alone, the word table pasted in so every "But" and "So" moves on its word, the stage and light from the prompt, cuts on sentence starts. `validate_runtime_layer_source`, then `add_runtime_layer`; revise with `read_layer_source` and `edit_layer_source`.
8. **Stills.** `get_timeline_contact_sheet` every 2 s, then every 0.5 s around each "But" and "So", and `view_frame` at 0, 1, 2 s and the last frame. Fix the layer until every tile holds. Time a 5 s segment export and tell the creator the full render estimate.
9. **Captions.** Jost 500 at 60 px (or the closest sans in `list_fonts`), white, soft dark shadow, no box, centred at 68% down, up to 4 words, a page break after every comma, colon and full stop (`arrange_dynamic_caption_pages`), `check_text_layout`.
10. **Sound.** A soft pulse bed, a whoosh on every cut, a tick, pop or thud on every moving part, 12 dB under the voice: `search_public_audio` and `import_public_asset_to_timeline`, or the prompt's numpy synth as a creator-run WAV. `duck_audio_under_speech`, `normalize_audio_loudness` to -14 LUFS.
11. **Check.** Contact sheet every 0.5 s of the finished film; the caption words match the script; the first second shows the failure; the last second is back at frame 1.
12. **Export** when the creator asks: `get_export_configuration`, `list_render_queue`, one `export_video`, `get_export_status`. The 7:8 X cut is an optional creator-run ffmpeg crop (subclip-build.md section 7).
13. **Record and hand over.** `update_project_director_brief` and `write_session_summary`; say what was checked and what could not be (the sound by ear).

## Cost

- Free route (default): local voice, local transcription, the three.js layer, library or synthesized sound. 0 Subclip credits.
- Optional: a cloud voice (`generate_speech`) or `generate_music`. Quote with `estimate_ai_generation`, say the total, one take after a yes. Never generate images or video: the object is built in code.
- Time: the creator measured about 70 minutes on a PC with a graphics card, almost all of it agent work. A three.js layer renders slower without a graphics card: measure a short segment first.

## Verification

- `sources.md` has two sources for every fact in the script, and nothing in the script lacks them.
- Frame 1 shows the failure under way; by 2 s it is complete. The last frame matches frame 1, so the Short loops.
- Every "But" moves the failing part on its word; every "So" adds the fix on the word that names it; something moves at least every 1.5 s.
- The object reads as the real thing at a glance; close-ups show what they are close-ups of; no black under the stage; no people, logos or photos.
- Captions match the script, at most 4 words, clear of the named part, at 68% down. Loudness -14 LUFS. Never claim a check you did not run.

## Reference

- [examples/toaster-reference.mp4](examples/toaster-reference.mp4): our own output of this skill, "Why Toasters Used to Burn", 20.4 s, a short test of the format: the toast burning on frame 1, the slice flipped by hand, the 1921 spring that pops it up, the pop-up Toastmaster and the same spring still throwing toast today. One three.js HyperFrames layer, local voice `jean`, local transcription, the 4-word captions, CC0 sound, exported from Subclip. No AI model.
- [examples/toaster-reference-sheet.jpg](examples/toaster-reference-sheet.jpg): the same video, one frame per second.
- [preview.mp4](preview.mp4): the silent 16:9 preview, edited in Subclip from that output.
- [examples/creator-example.mp4](examples/creator-example.mp4): the creator's own elevator Short, made by the original prompt.

Facts in our reference come from Wikipedia (Charles Strite, Toaster) and MNopedia (Toastmaster). Sound: "Slow Bass Percussion Loop 04" by kkenny101 and "Toaster pop" 2 and 4 (Freesound, CC0), a whoosh from the Subclip effects library.

## Credit

Old Problem Shorts by Theo, [@theoardley](https://x.com/theoardley): [creator page](https://theoardley.orderly-oak.workers.dev/r/old-problem-short/) and [post on X](https://x.com/theoardley/status/2123417425588994423). The page says "Free to use. MIT licence."; see [LICENSE](LICENSE).

Adapted for Subclip from https://theoardley.orderly-oak.workers.dev/r/old-problem-short/ by theoardley, MIT
