# Building the reel in Subclip

All calls carry the reel's `projectId`. One edit call at a time; generation jobs may run together within the approved budget.

## Timeline layout

- Voice: one audio item at 0 s (`audioType: "voiceover"`).
- Shots: one media item per shot, end to end with no gaps, each `fitMode: "cover"` on the 1080x1920 canvas. A 2:3 still or clip in cover mode sits at `position.x` of about -0.0926 (read it once with `read_project_section`, lane `media`, one `itemIds` entry).
- Music: one looped audio item under everything, volume about 0.12, fade out 1 s.
- Whooshes: one short whoosh per cut, starting 0.15 s before the cut, volume about 0.4.

## Whip and push keyframes

The kit's edit made a 3-frame motion-blur whip out and in on every cut, every third one vertical, and a slow push or pull on each shot. With `add_media_keyframe` (x and y are absolute canvas fractions; `bx` is the item's own x):

| Point | Time | Values |
| --- | --- | --- |
| Whip in | shot start | `blurPx: 22`, `x: bx + 0.12` (or `y: 0.12` for a vertical cut), `scale` 1.06 for clips, 1.12 for stills, easing `linear` |
| Settle | start + 0.13 s | `blurPx: 0`, `x: bx`, `y: 0`, `scale` 1.0 (clips) or 1.04 (stills), easing `ease-out-cubic` |
| Push | end - 0.12 s | `blurPx: 0`, `scale` 1.06 to 1.07 (clips) or 1.16 (stills), easing `ease-in-out-sine` |
| Whip out | end - 0.01 s | `blurPx: 22`, `x: bx - 0.12` (or `y: -0.12`), scale a little higher, easing `ease-in` |

The first shot has no whip in (the hook opens sharp) and the last shot has no whip out. Check two cuts with `view_frame` at start + 0.02 s and end - 0.02 s: the frame should be a blur of the shot, never black. A black frame means `x` or `y` went off screen.

## Captions

- `transcribe_project` (local) on the voice item makes word-timed captions.
- `update_caption_words` by `wordId`: numbers back to words ("40" to "forty"), punctuation at sentence ends, quotes around the doubter's lines.
- `update_caption_style`: `font: "Arimo"`, `fontWeight: 700`, `fontSize: 80`, `textColor: "#FFFFFF"`, `shadowColor: "#000000"`, `shadowColorOpacity: 70`, `shadowBlur: 18`, `shadowOffsetY: 3`, `strokeWidth: 0`, `positionY: 69`, `maxWidthPercent: 82`, `highlightMode: "none"`, `lineHeight: 1.1`. This is the format's own look, so it replaces the default preset.
- `arrange_dynamic_caption_pages` with `byPhrase: { maxWords: 5, maxChars: 24, pauseMs: 400 }`.

## Sound

- `search_public_audio` with `source: "freesound"` for a cheerful bed (we used "short ukulele loop" by reasanka, CC0) and `source: "sfx"` for "Short whoosh".
- `import_public_asset_to_timeline` with the result's import arguments and its attribution.
- The export masters the mix to -14 LUFS; `normalize_audio_loudness` with `dryRun: true` reports it beforehand.

## Review and export

- `view_frame` at the middle of each shot (up to 8 times per call) and around cuts; `get_timeline_contact_sheet` for the whole reel.
- `export_video` (MP4, 1080p) only when the creator asks; `get_export_status` until ready.
