# Make it theirs, then the sound

## The brand swap

Swap only what the creator asked to change. Everything else stays as matched.

| Swap | Rule |
| --- | --- |
| Words | Their exact words, in the reference's font, size, weight and colour, on the same centre (or the same left edge for left-aligned text). Same rhythm: words that appeared four frames apart still do. Longer text keeps the size if it fits, else the smallest size that fits. A move with longer text travels further on the same frames and the same curve. Do not re-time. |
| Logo | Their real file only (SVG or PNG). Never draw, trace or generate one. Fit it to the height of the original's logo, centred where its centre was. A wide wordmark replacing a square mark: fit the height, then check it clears everything around it. |
| Product | Their screenshots, photos or screen recordings, at least the size shown. A screen recording goes in as a native media item, framed and keyframed to the reference's move; or onto a 3D device with `list_3d_models`, `add_3d_layer` and `set_3d_screen_content` when the reference shows a device. `remove_media_background` cuts out a product photo. |
| Colours | Their brand hex codes in the places the reference's colours were: background, accent, text. Check contrast on every frame where text sits on colour. |
| Names and numbers | Theirs and real. Never invent a stat, a customer, a review or a company name. |
| Boxes around text | Buttons, pills and tags keep the reference's padding, so the box grows or shrinks with the text and stays centred. A fixed card in a row keeps its size; fit the text inside. |
| Ending | Their end card: name, logo, web address, call to action, in the reference's end card layout. |

After the swap, compare again. Scores drop where content changed; judge only the parts that did not change. Log every change in the brief.

## Sound

### What the reference's sound may be used for

- Practice, or a post that says "I remade this" and credits the original: the original sound is usually fine to keep for the study, but posting it is the creator's call.
- A version for their brand or product: use their own or licensed music. Say this once, without lecturing.

### Replace the voice line

1. Find the old line: speech segments from `get_audio_analysis`, or the words and times from `transcribe_project` in local mode on the reference item.
2. Silence that stretch with `remove_timeline_audio` (the item and the start and end time, plus a few frames on each side). Music under the old voice goes silent too; tell the creator and offer their own music under their voice instead.
3. Add their line so its first word lands where the old first word did:
   - their recording: `import_external_media`
   - their own voice, offline and free: `clone_local_voice` from 3 to 30 seconds of their speech, then `generate_local_speech` and `import_generated_audio_to_timeline`. Only clone their own voice or one they have permission to use.
   - Subclip cloud speech: `get_voice_samples`, `set_approved_voice`, then `generate_speech` and `import_speech_to_timeline`, after a credit quote
4. Keep the new line about as long as the old one, or the pictures it belongs to drift. If it is longer, shorten the words before stretching the picture.

### Music

- Their file: `import_external_media`.
- Licensed: `search_public_audio`, then `import_public_asset_to_timeline` with the returned attribution; put the credit in the description when they post.
- Generated: `generate_music` after a credit quote, then import the finished operation as an audio item.
- Line the music's beats up with the cuts the reference put on beats: `get_audio_analysis` gives the beats; `get_pacing_analysis` reports cuts that miss them.

### Mix

- `duck_audio_under_speech` lowers music under the voice and brings it back in the gaps.
- `get_audio_analysis`: true peak under -1 dBTP, the voice clearly above the music, no masked segments.
- `normalize_audio_loudness` when levels are uneven. Export masters to -14 LUFS by default.
- Tell the creator what plays when ("your line starts at 4.9 s, where the old one started") and ask them to listen.
