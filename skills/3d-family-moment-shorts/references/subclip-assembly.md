# Cut it in Subclip

The original kit ended with a terminal recipe that stitched the clips, burned in captions and mixed the audio in one script. In Subclip the timeline is the edit: every step below is a native, editable change, so the creator can open the project and move a cut, change a caption or lower the music afterwards.

Pass the same `projectId` on every call. Make one editing call at a time and re-read the project (`read_project_section`) after each coherent change.

## 0. Project

- `create_project` with `canvasPreset: "vertical"` (1080 x 1920) and a clear name, or reuse the creator's project.
- `set_project_duration` to the planned length (15 to 25 s) once the shots are in.

## 1. Shots in order

- Import each finished shot with `import_ai_operation_to_timeline` (Subclip generations) or `import_external_media` (Codex or Grok files), in shot-list order, back to back. Hard cuts only.
- Mute the clip sound unless the creator kept model room sound: `update_media_item` with `muted: true`.
- Fit each shot to its beat window with `trim_media_item` (`sourceStartTime`, `sourceEndTime`, `timelineStartTime`). Cut on movement or on a look, never in the middle of a gesture.
- If a shot is a little short, slow it with `playbackRate` no lower than 0.8. Shorter than that looks like slow motion; take a longer shot instead.
- Hold the payoff: the last shot stays on screen 2 to 3 s after the hug or the smile lands.
- A still key frame can stand in for a shot during drafts: `add_media_keyframe` with `scale` 1 at the start and about 1.06 at the end, `easing: "linear"`, for a slow push in.

## 2. Music and room sound

- Music: `generate_music` (approved) and import the completed operation, or `search_public_audio` and `import_public_asset_to_timeline` for a free track (keep the attribution it returns).
- Line the music up so its build lands on the gesture and its release on the payoff. Move the music with `update_audio_item` (`startTime`, `sourceStartTime`) rather than moving the picture.
- `update_audio_item` on the music: `fadeIn` about 0.5, `fadeOut` 1.5 over the last 1.5 s, `endTime` equal to the film end.
- Room sound (a cup set down, rain, a fire): `search_public_audio`, import at the exact moment, `volume` about 0.3 to 0.5.

## 3. Narration (only when the film has it)

- Test and draft: `generate_local_speech` with a soft, warm voice from `get_voice_samples`, then `import_generated_audio_to_timeline` at the planned time (usually in the last third).
- Final cloud voice: `get_voice_samples`, `set_approved_voice`, `generate_speech`, then `import_speech_to_timeline`.
- The voice line may set the timing of the last beats: if it runs long, trim the shot before it, not the payoff hold.

## 4. Levels and ducking

- Narration: `normalize_audio_loudness` with `target: "items"`, the narration `itemIds` and `targetLufs: -14` (in our test `target: "dialogue"` found no dialogue once the video clips were muted). A quiet local voice may stop a little short at the -1 dB peak limit; about -15 LUFS is fine.
- Music with narration: set the music level first (`normalize_audio_loudness` with `target: "items"` on the music, about -20 to -23 LUFS, or `update_audio_item` `volume`; a quiet free track may need volume 2), then `duck_audio_under_speech` with the music `musicItemIds` and `duckDb` about 10, so the music sits far under the voice while it speaks and comes back in the gaps.
- Silent film (music only): `normalize_audio_loudness` with `target: "mix"` and `targetLufs: -14`, peak at -1 dB.
- You cannot hear the mix. Tell the creator which moments need a listen (the payoff swell and the voice line).

## 5. Captions (with narration)

1. `transcribe_project` with `mode: "local"`, `language`, and the narration's `audioItemId` (one job, wait for it; external clients poll `get_transcription_status`). Do not use `allTimelineClips`.
2. Fix misheard words with `update_caption_words`.
3. `arrange_dynamic_caption_pages` so each caption shows 1 to 3 words. For a line of one or two sentences, pass explicit `pages` (word IDs from `read_project_section` lane `captions`) that follow the sentences, for example "Seven tries" / "One crooked scarf"; local Whisper drops the full stops, and its own 3-word pages can run across a sentence end. For longer narration use `byPhrase: { maxWords: 3 }`.
4. `update_caption_style`: a bold rounded sans serif (`list_fonts`; we used `Nunito`), `fontSize` about 88 on 1080 x 1920, `fontStyle: "normal"`, `letterSpacing` 0, `fontWeight` 800, `textColor` a soft white such as `#FFF8EE`, a soft dark shadow (`shadowColor` `#000000`, `shadowColorOpacity` about 45, `shadowBlur` about 12), `strokeWidth` 0, `textAlign: "center"`, `positionX` 50, `positionY` about 70 to 72, `animationWordType: "fade"`, `highlightMode: "none"`. In our test `pop` squeezed the gaps between words ("Grandmanever") in the rendered frames; `fade` keeps normal word spacing. Check a frame at full size after any caption style change.
5. Check the caption pages on `get_timeline_contact_sheet`: captions never sit on a face, a hand holding the signature prop or the payoff hug. Nudge `positionY` if they do.

Silent film: skip captions, or add one short closing line with `add_text_overlay` in the same soft white, clear of faces.

## 6. Ad mode extras

- CTA: one short line in the last 3 s, spoken (if there is narration) and as a caption or `add_text_overlay`. The product is already inside the story, so the line only names the action.
- Hook variants: keep the main film, then make copies of the project (or a second sequence) with each alternative opener swapped in for shot 1 using `import_ai_operation_to_timeline` with `replaceItemId`.

## 7. Review

- `get_timeline_contact_sheet` across the whole film, then `view_current_frame` at every cut, the hook frame, the gesture and the last second.
- Check: frame one is the strongest image; characters match in every shot (face, hair, outfit, signature detail); no generated text or logos; no warped hands or faces; captions readable and clear of faces; no black frames; no shot ends mid-gesture; the payoff is held.
- Fix what fails, then check again. Record decisions with `update_project_director_brief`.

## 8. Export (only when the creator asks)

- `get_export_configuration`, `list_render_queue` (do not queue the same project twice), then `export_video` for a 1080 x 1920 MP4. External clients follow `get_export_status`.
- `write_session_summary` with what was made, the models, the credits spent and any shot worth re-taking.
