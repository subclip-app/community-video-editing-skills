# Subclip assembly

## Voice

- Final: `get_voice_samples`, `set_approved_voice`, `generate_speech` with a calm British male narrator. The kit's ElevenLabs voices (Bryn, George) are not in Subclip's catalog as of 2026-12-11; `list_ai_voices` with `accent: "british"` lists the alternatives.
- Tests: `generate_local_speech` (no credits). Import with `import_generated_audio_to_timeline`, `audioType: "voiceover"`, `startTime: 0.3`.
- The kit sped the read up about 8 to 10 percent. Write tight instead; if a read is slow, `update_audio_item` `playbackRate` 1.05 to 1.08 works, then re-transcribe.

## Sound

- Bed: a dark synth drone (we used a CC0 drone by pryanic on Freesound via `search_public_audio`), or `generate_music` with "slow dark minor-key synth drone, sparse plucks, documentary suspense, no drums".
- Cues: Subclip SFX catalog whooshes on cut changes, paper slaps on board slaps, page or click sounds on node steps, a low hit on the stat. Import each with `import_public_asset_to_timeline` at its cue time, or mix them into one cue track and import it with `import_external_media` (`audioType: "sfx"`).
- Levels: voice on top, bed about 18 dB under, cues under the voice, true peak under -1 dB. `normalize_audio_loudness` on the voice, `duck_audio_under_speech` on the bed if it competes. The export masters to -14 LUFS.

## Captions

`transcribe_project` writes captions in the owner's default preset. Fix words with `update_caption_words` and move them low with `update_caption_style` (`positionY: 86`, `verticalAnchor: "bottom"`).

Check the word spacing before you export. In our test the default Spotlight preset (a condensed serif with negative letter spacing) rendered words that ran together ("hooksbehindglass"), in frame previews and in the export, and setting `letterSpacing` or `wordRenderMode` did not open the gaps. `update_caption_style` with `houseStyle: "dark"` (Inter, white text on a near-black card) fixed it and suits the documentary look. Look at two or three caption pages with `view_frame` after any style change.

## Archival photos

Search Wikimedia Commons for the event and keep only files marked public domain or CC BY. Save the file page and licence for the credit, look at each image, and import it with `import_external_media` and `addToTimeline: false`. Pass its `subclip-media://asset/<fileId>` to the board layer.

## Duration and export

`set_project_duration` to the end of the closing pill. `export_video` with the destination the creator picks; for cloud renders the tool asks for `sync` and `tier`. Poll `get_export_status`.

## Record

`update_project_director_brief` with the topic, sources, voice and cue table; `write_session_summary` at the end.
