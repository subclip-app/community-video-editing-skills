# Finishing in Subclip

The original kit finished each episode with two shell scripts: one trimmed the fade at the end of each clip, joined the clips, crushed the picture to a low resolution and sped everything up 1.5x with the pitch kept; the other burned yellow subtitles. In Subclip none of that runs as a script. Each step is a normal timeline edit you can change later.

| Original step | Subclip tool | Status |
| --- | --- | --- |
| Cut the fade to black (or the silent beat) at the end of each clip | `view_current_frame` to find the last good frame, then `trim_media_item` with `sourceEndTime` | Native |
| Join the clips | Import both with `import_ai_operation_to_timeline`, place clip 2 at clip 1's `endTime` with `update_media_item` | Native |
| Speed 1.5x | `trim_media_item` with `playbackRate: 1.5` (it recalculates `endTime`) | Native |
| Voice pitch kept at 1.5x | `extract_timeline_audio` (scope item, mixdown, `addToTimeline: true`), then `update_media_item` `muted: true` on the video | Native, one extra step. Without it the export plays the voices about 1.5x higher |
| Yellow subtitles at the bottom | `transcribe_project` (local, `en`, exact `mediaItemId`), `update_caption_words`, `update_caption_style` | Native |
| Low-resolution crunch (scale down to 480x854 with hard pixel edges, then back up) | No equivalent | Missing. See below |
| Slight grade (a touch less contrast, a little brighter, a little more colour) | `add_media_effect` with `contrast` and `saturation`, tuned with `update_media_effect` | Native, approximate |

## Speed, pitch and timing

- Do the speed change before captions so word timings follow the faster clip.
- `trim_media_item` with `sourceStartTime`, `sourceEndTime` and `playbackRate: 1.5` sets trim and speed together and works out `endTime`. `update_media_item` ignores `duration`; if you use it, set `endTime` yourself. Example: a 10.0 s clip starting at 0 becomes `playbackRate: 1.5`, `endTime: 6.667`.
- Pitch: tested on 2026-12-10 with a cloud export, a video item at `playbackRate: 1.5` keeps its sound but resamples it, so the voices rise by about the same factor (median voice 208 Hz in the source, 276 Hz in the export). `extract_timeline_audio` renders the same item's sound with a tempo filter instead (216 Hz, pitch kept). So after the captions: extract the clip's sound as a mixdown with `addToTimeline: true`, mute the video item, and export. One audio item per clip; if you change a trim or the speed later, delete that audio item and extract again.
- Check the boundary with `view_current_frame` a few frames before and after the cut.
- Finish with `set_project_duration` at the last clip's end so there is no blank tail. It refuses while a caption word runs past the end; shorten that word's `endMs` first.

## Caption style

Starting point, then judge it on real frames:

```
update_caption_style {
  projectId, font: "Arial", fontWeight: 800, fontSize: <about 6 to 7 percent of the frame height>,
  textColor: "#FFE600", strokeColor: "#000000", strokeWidth: 3,
  fontStyle: "normal", shadowColorOpacity: 0, shadowBlur: 0, letterSpacing: 0, backgroundColorOpacity: 0,
  positionX: 50, positionY: 80, verticalAnchor: "bottom", textTransform: "none"
}
```

- Transcription gives every new word its own style override from the default preset (a serif font, white, italic on many words, a soft shadow). `update_caption_style` clears the fields it changes from those overrides, so run it after `transcribe_project`, and include `font`, `textColor`, `fontStyle: "normal"`, `shadowBlur: 0` and `letterSpacing: 0`. A style set only before transcription does not reach the new words.
- One caption page per spoken line. Split longer pages with `update_caption_words` if a page holds two speakers.
- Keep the enabler's opener as its own word so it shows every time.
- Captions sit below the mouths. If a close-up puts a chin near the bottom, raise `positionY` a little rather than covering the mouth.

## The missing pixel step

The original look comes partly from crushing the frame to about 480 pixels wide with nearest-neighbour scaling, which gives hard stair-step edges. Subclip's effect list (`list_element_catalog`) has blur, noise, scanlines, halftone, contrast and saturation, but no pixelate or nearest-neighbour resize. What to do:

1. Get the look from the generation. "Low-poly characters, soft low resolution textures, flat baked light" in the first sentence of every image and clip prompt does most of the work.
2. Do not use a full-frame `censor-blur` Element as a pixel filter. It looks like the right tool (a mosaic with a block size), but on 2026-12-10 the frame renderer could not draw it and the frames failed. Delete it if you added it.
3. Optional: a very light `noise` effect and the contrast and saturation tweak above. Do not add scanlines unless the creator wants a CRT feel; the original is clean, not a TV filter.
4. Tell the creator the hard pixel edges are not reproduced. If they need them exactly, that is a post step outside this skill.

## Final checks

- `get_timeline_contact_sheet` across the whole episode.
- `view_current_frame` on every line start, every cut and the last frame.
- Captions match the approved script table, colour reads on bright and dark frames.
- Export only when asked: `get_export_configuration`, then `export_video`.
