# Voice, word timing, layers, captions, sound and export in Subclip

The original kit unpacked itself, installed Python and Node packages, downloaded fonts, a Kokoro voice, a faster-whisper model and Mixkit sounds, then rendered `reel.html` frame by frame in a headless browser and mixed and checked the result with ffmpeg scripts (`voice.py`, `render.js`, `sound.py`, `finish.py`, `check.py`). This adaptation does all of it inside Subclip, so the voice, the slides, the captions and the mix stay editable. `reel.html` is kept in [kit/](kit/reel.html) as the design source the layers are ported from; it is not run as it is.

Keep one explicit `projectId` on every project call and make one edit call at a time. Re-read the lane after each coherent edit.

## 1. Project

`create_project` with `canvasPreset: "vertical"` (1080x1920) and a name like "explainer-reel - <topic>". Then `get_project_outline`.

## 2. Voice first (it is the clock)

1. `list_local_voices`. Unless the creator already chose a voice, call `get_voice_samples` (`source: "local"`, one real line of the script as `text`) and let them pick a calm, clear male voice, then `set_approved_voice`. Never clone or imitate a real person's voice.
2. `generate_local_speech` once per beat (`say` text, the approved `voice`). It is free and needs no confirmation.
3. Place each beat with `import_generated_audio_to_timeline` (`audioType: "voiceover"`) at an exact `startTime`: the voice starts at about 0.05 s; 0.28 s between lines, 0.45 s before a numbered point, plus any `pause`. Local speech can add silence at the start of a file: measure where the speech starts (`get_audio_timeline_sheet` or `get_audio_analysis` after import) and shift the item so the gaps stay as planned. No silent gap over 0.4 s mid-reel.
4. `set_project_duration` to the last word plus the 0.8 s tail.
5. Pace: 45 to 60 s and 165 to 185 words a minute. Too long: cut words and voice the beat again. Never speed the audio up.

The cloud route (`generate_speech` after a price from `estimate_ai_generation` and a yes) is optional. Kokoro, the original's voice, can still be run by the creator outside Subclip; import its WAV with `import_external_media`.

## 3. Word times

1. `transcribe_project` with `mode: "local"`, `allTimelineClips: true`, `language: "en"` (free). Poll `get_transcription_status` until it finishes.
2. `read_project_section` with `lane: "captions"`: every word with `startMs` and `endMs`. These times drive every cue in the layers.
3. Fix misheard words with `update_caption_words`, and set the screen form of spoken code and paths ("skill dot M D" becomes `SKILL.md`) the way `story.json` `captions` maps them.
4. Write the cue table: for each beat, its start and end, and the time of every cue word (`at`, `cues`, `stat.at`, `loopAt`). A cue word said twice in a line takes the occurrence `"word#2"` names.

If a `say` line changes later, voice that beat again, re-transcribe, and update only the segments whose times moved.

## 4. The slides: HyperFrames segments

Read `read_subclip_skill` for `subclip-hyperframes-layer` (and its authoring contract) before the first layer.

- **One layer per stretch of 2 to 4 beats** (about 8 to 15 s), never one giant layer for the whole reel. Each is a full-frame scene (`x: 0, y: 0, width: 100, height: 100` is allowed here: the cream page is the background), placed with an exact start and duration from the cue table so the layers butt together with no gap or overlap.
- **Port from [kit/reel.html](kit/reel.html):** the CSS (page, grain, header, cards, stamps, badges, ring, wipe, terminal bar), the presenter SVG with its mouth shapes, and the build functions (`buildCard`, `slamTitle`, `countUp`, `drawWipe`). Put the beats' data and their word times (seconds from the segment start) into the layer's variables. Every frame must depend only on time: GSAP 3.15.0 timeline, seeded noise for the grain, no `Math.random()`, no `Date`.
- **Fonts:** Anton, Instrument Sans, Instrument Serif italic and JetBrains Mono. Check `list_fonts` first; otherwise load them in the layer from Google Fonts over HTTPS, and confirm them in a rendered frame. If one cannot load, say which font replaced it.
- **Presenter and lip-sync:** the original built a per-frame mouth track from Kokoro's phonemes and the voice level. Here, build it in the layer from the transcript word times: for each word, map its letters to the kit's mouth shapes (m b p closed, f v, o u w round, a wide, e i smile, the rest teeth), spread them over the word's time, open wider on vowels, and rest between words. Lips meet for at least 2 frames on m, b, p. Blink about every 3 to 4 s, glance at what lands, nod on titles and stamps, raise the pointing hand on each numbered point, wave at the start and at the end. Keep the presenter in the same place in every segment so cuts between layers do not jump.
- **The loop:** the last segment snaps back to beat 1's frame 0 on the `loopAt` word, so the last frame matches the first.
- `validate_runtime_layer_source`, then `add_runtime_layer`. Revise with `read_layer_source` and `edit_layer_source`, or `update_runtime_layer` for a full replacement.

## 5. Captions: top left, one line, grey to ink, key word in red italic

This format places captions in the top band under the label, because the presenter fills the bottom right. That is the format's own choice, so captions do not go bottom-centre here.

1. `list_dynamic_caption_presets`, then `apply_dynamic_caption_preset` with a word-reveal preset (`regroup: false`).
2. `update_caption_style`: `font: "Instrument Sans"` (or the closest font `list_fonts` has), `fontSize: 58`, `fontWeight: 500`, `textColor: "#1E1C1A"`, no stroke, no shadow, no background, `textAlign: "left"`, `positionY` about 13 (under the label), `maxWidthPercent: 83`, one line.
3. `arrange_dynamic_caption_pages` with `byPhrase: { maxWords: 5, maxChars: 30, pauseMs: 250 }`. Pages break at sentence and clause ends and never leave one word alone.
4. The original also showed unsaid words in light grey and set one key word per line in red Instrument Serif italic. Get as close as the native styles allow (word highlight in red, key words as the emphasised ones). If the native captions cannot show it well enough, turn caption rendering off and draw the captions inside the layers from the same word times, as `reel.html` does, and tell the creator which one you used.
5. `check_text_layout` until it reports no error, and `get_timeline_contact_sheet` with `at: "caption-pages"`: no caption over a title, card, stamp or the presenter.

## 6. Sound

- **Effects:** one short sound per on-screen event (wipe, card, title, typing, tick, check, cross, badge, stamp, strike, ring), quiet. Find them with `search_public_audio` and place each with `import_public_asset_to_timeline` at its cue time (keep the attribution), or import effects the creator owns with `import_external_media`. The original used Mixkit effects the creator downloads under Mixkit's free licence; they may be used inside videos but not handed on as files, so never put them in a shared project or this folder.
- **Music:** a quiet instrumental bed, no vocals. The creator's own track with `import_external_media` (`audioType: "music"`), a licensed one from `search_public_audio`, or `generate_music` after a quote from `estimate_ai_generation` and a yes.
- **Mix:** the music about 18 dB under the voice (`duck_audio_under_speech` or `update_audio_item`), a short fade at the end. `normalize_audio_loudness` with `target: "mix"` and `targetLufs: -14.5`, true peak at most -1.5 dBTP.

## 7. Check

Look, do not assume. Saved state is not proof.

- `get_timeline_contact_sheet` every 0.5 s over the whole reel, plus `view_frame` at frame 0, just after each wipe, on every stamp and count-up, and on the last frame (it must match frame 0).
- The rules from the original `check.py`, checked by hand against the cue table and the sheet:
  - length 30 to 75 s (aim 45 to 60);
  - something new on screen at least every 1.8 s, never a still stretch over 2.4 s (`get_pacing_analysis` helps);
  - every number on screen appears within 0.3 s of being spoken and stays at least 1.2 s;
  - no black frames, and the first frame already shows the hook;
  - 150 to 200 words a minute, loudness -15.2 to -13.8 LUFS, true peak at most -1.0 dBFS;
  - every card fills within 1.5 s; no card cut off; nothing over the presenter.
- Look at the presenter's mouth on 10 frames around a few words: closed on m, b, p, open on vowels.
- Tell the creator to listen to the first 10 seconds once: you cannot hear audio.

## 8. Export

Only when the creator asks: `get_export_configuration`, `list_render_queue`, then one `export_video` (MP4, no range fields), and `get_export_status` until it gives the path. The original also made a 7:8 copy for X (the whole 9:16 frame scaled to 1008x1152 with plain black bars) and a cover from frame 0; make them only when asked (`export_current_frame` at 0 s gives the cover).

Then rate it with [the rater](rater/RATER_PROMPT.md), and record the topic, sources, voice and rater result with `update_project_director_brief` and `write_session_summary`.
