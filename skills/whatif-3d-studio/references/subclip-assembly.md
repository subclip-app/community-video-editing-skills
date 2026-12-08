# Voice, timing, captions, sound and export in Subclip

The original kit made the voice with Kokoro `am_michael`, word times with faster-whisper, synthesized a music bed and the sound effects in code, burned in one-word captions and checked the result with ffmpeg (`voice.py`, `sound.py`, `finish.py`, `check.py`). This adaptation does those steps in Subclip, so the narration, captions and mix stay editable. Blender still renders the picture (see [blender-kit-setup.md](blender-kit-setup.md)).

Keep one explicit `projectId` on every project call and make one edit call at a time. Re-read the lane after each coherent edit.

## 1. Project

`create_project` with `canvasPreset: "vertical"` (1080x1920) and a name like "whatif-3d - <thing>". Then `get_project_outline`.

## 2. Voice first (it is the clock)

1. `list_local_voices`. Unless the creator already chose a voice, call `get_voice_samples` (`source: "local"`, one real line of the script as `text`) and let them pick. The format needs a **calm male narrator**; the original insisted on Kokoro `am_michael` and failed any other voice. With Subclip's English local model, try `marius` and `jean`. Then `set_approved_voice`.
2. `generate_local_speech` in a few long blocks (for example 3 or 4 rounds per block): long blocks keep the narrator's rhythm, one call per line adds pauses. Keep the 0.3 s pause after each "This is a ___" line.
3. `import_generated_audio_to_timeline` for each block with `audioType: "voiceover"` and an exact `startTime`: the first word at 0 s (the hook needs it), the next block about 0.1 s after the last one ends. Local speech can add silence at the start of a file: measure where the speech starts (`get_audio_timeline_sheet` or `get_audio_analysis`) and shift the item. No gap over 0.8 s.
4. `set_project_duration` to the last spoken word plus 1.0 s (the kit's `T.end`).
5. Pace: the original ran 190 to 260 words a minute for 64 to 76 s. If the local voice runs long, cut words; never stretch the audio.

The cloud route (`generate_speech` with a quoted price from `estimate_ai_generation` and a yes) is optional. Kokoro `am_michael`, the original voice, can still be run by the creator outside Subclip: import its WAV with `import_external_media` and continue from step 3.

## 3. Word times for Blender

1. `transcribe_project` with `mode: "local"`, `allTimelineClips: true`, `language: "en"` (free). Poll `get_transcription_status` until it is finished.
2. `read_project_section` with `lane: "captions"` and save the caption word list (each `text`, `startMs`, `endMs`) as `story/captions.json`.
3. `python kit/timing_from_captions.py story` writes `story/timing.json`, the file `build.py` reads (`T["id"]`, `T.word("id", "word")`, `T.end`). It lines the transcript up with the script's own words, so a misheard word keeps the script's spelling and a word the transcript missed gets a time between its neighbours. It prints the words it had to place.
4. Fix the caption words themselves with `update_caption_words` (part names are the usual misses: the original found "liner" heard as "line").

If you change the narration later, repeat steps 1 to 3 and re-render only the frames that moved.

## 4. Render and import the picture

Follow [scene-and-look.md](scene-and-look.md): smoke test, `scene.py`, stills until right, preview, final frames, then `frames_to_mp4.py`. Then `import_external_media` with the absolute path of `story/render.mp4`, `startTime: 0` and the `projectId`. A smaller draft is scaled to fill the 1080x1920 canvas; check it with `view_frame`. It has no audio.

## 5. Captions: one word at a time, mid-screen

The original: one word per caption, Title Case, Nunito Black, white with a dark outline and a soft shadow, about 3.4% of the frame high (92 px), centred at 52% of the height. Keep the key detail of every shot out of that band (scene rule 7).

1. `apply_dynamic_caption_preset` with a clean one-word preset from `list_dynamic_caption_presets` (`regroup: false`).
2. `update_caption_style`: `font: "Nunito"` (check `list_fonts`), `fontWeight: 900`, `fontSize: 92`, `textColor: "#FFFFFF"`, `strokeColor: "#12121A"`, `strokeWidth: 7`, a soft dark shadow (`shadowOffsetY: 6`, `shadowColorOpacity: 45`), `textTransform: "capitalize"`, `positionX: 50`, `positionY: 50`, no background, no highlight.
3. `arrange_dynamic_caption_pages` with `byPhrase: { maxWords: 1, maxChars: 16, pauseMs: 250 }`: one word per page.
4. `check_text_layout` until it reports no error, then `get_timeline_contact_sheet` with `at: "caption-pages"`: no word on the hero object or clipped at the edge.

## 6. Sound

The original synthesized everything in code: a soft plucked arpeggio over warm chords (about 96 bpm) about 12 to 13 dB under the voice and ducked while he speaks, plus one effect per `W.sfx` cue (dig, thud, pop, splash, pour, bubble, whoosh, click, hum, chime). In Subclip:

- **Effects:** read `story/sfx.json` (written by `build.py`: `type`, `at`, `vol`, `dur`). For each kind, find a short sound with `search_public_audio` and place it at each cue's `at` with `import_public_asset_to_timeline` (keep the attribution), or import sounds the creator owns with `import_external_media`. Set each one's level with `update_audio_item` (quiet: effects never cover the voice).
- **Music:** a gentle, light instrumental bed, no vocals. The creator's own track with `import_external_media` (`audioType: "music"`), a licensed one from `search_public_audio`, or `generate_music` after a quote from `estimate_ai_generation` and a yes.
- **Mix:** `duck_audio_under_speech` so the bed sits about 12 dB under the voice, a 1.2 s fade at the end, then `normalize_audio_loudness` with `target: "mix"` and `targetLufs: -14` (true peak at most -1 dBTP).

## 7. Check and export

- `get_timeline_contact_sheet` from 0 to the end every 0.5 s, plus `view_frame` at the first frame (dirt already flying, the first word on screen), just after every cut and on the last frame. The original `check.py` also failed: black or blank frames, one-frame flashes, frozen stretches, a length outside 55 to 80 s, silent gaps over 0.8 s, loudness far from -14 LUFS. Check those by looking and with `get_pacing_analysis`.
- Ask the creator to listen once: you cannot hear the voice or the mix.
- Only when the creator asks for the file: `get_export_configuration`, `list_render_queue`, then one `export_video` (MP4, no range fields), and `get_export_status` until it gives the path. The original also made a 7:8 copy for X (the whole frame at 1008x1152 with plain black sides); make it only on request.
- Then rate it with [the rater](rater/RATER_PROMPT.md); see SKILL.md.
- Record decisions and open checks with `update_project_director_brief` and `write_session_summary`.
