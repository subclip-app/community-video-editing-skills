# Subclip behaviour that cost us iterations

Checked while building this skill (January 2027). Re-check on a newer Subclip: some of these may be fixed.

## Layer order

- Native media sits under motion graphics (HTML and HyperFrames) unless you set `layerPlacement`: `above-motion` puts a clip over the graphics, `above-text` over text too.
- Two clips on the same placement did not stack the way their lane numbers suggested. When a cutout must be above another clip (frame break), give it a higher placement (`above-text`) instead of relying on lanes.
- A small clip in the normal media plane under a full-frame clip stayed hidden whatever its lane; moving it to `above-motion` made it show. Anything that must draw on top of it then has to live inside that clip (the counter pill is baked into the effects reel for this reason).

## Position and keyframes

- On a 16:9 canvas, media `size` and `position` are in canvas heights and `position` is the top-left corner of the item's box (a 9:16 clip is 0.5625 x 1 and centred at x 0.6076). Check `read_project_section` before placing cards.

- `positionX` / `positionY` on media are in canvas widths (0.1 = 108 px at 1080 wide), from the centre.
- A keyframe time must be inside the item; the item's exact start time can be refused, so use start + 0.01 s. The item's first frame then shows the item's own (base) values, not the keyframe's: set the base values to match the first keyframe or the export pops for one frame.
- Keyframe `x` and `y` use the same units as `positionX` / `positionY`; positive y is down.
- The last keyframe holds; there is no need to repeat it at the end.

## Graphics

- HTML motion graphics refuse CSS `url()` images ("cannot load remote or executable CSS assets"). Use a HyperFrames layer with `img src="subclip-media://asset/<id>"` (the id from `list_editor_assets`), or a native media item.
- One sprite image of the creator's stills, imported once, is enough for every tile, card and thumbnail: each is an overflow-hidden box with the sprite offset inside.
- An HTML motion graphic that used an SVG `pattern` fill exported as a white frame although the preview was right. Rebuilt as a HyperFrames layer with plain lines it exported fine.
- Never put a CSS `filter` on text or on anything that contains text in a HyperFrames layer: it can vanish in export.
- Playfair Display and Inter render in text items and in graphics; check other families with `list_fonts`.

## Cutouts

- `remove_media_background` on video is cloud matting that returns a green-screen clip with an editable colour key. About 0.35 credits per 1 s clip. Sending many at once made two of ten fail; run them one at a time and retry a failure once.
- The matte keeps the chair and microphone. That is fine for most shots; plan framing with it in mind.
- The `outline` media effect on a colour-keyed cutout looked right in preview and exported as a white rectangle, even with the documented parameters after the colour key. For a sticker outline use a second copy of the cutout behind it: same file, colorKey, brightness 5, saturate 0, scaled about 2 % larger. It exports correctly.
- `sourceZoom` and focus did not reframe a clip in our test; `cropLeft` / `cropBottom` with `fitMode: cover` did.
- A cutout scaled up over its own base shows a second, larger copy of the person wherever the cutout does not cover. Line the bottoms up (frame break) or crop the base to a person-free corner as a clean plate (vertigo).

## Checking

- `view_frame` is fast and matches the editor preview; it is not proof of the export. Export the shot or the reel and pull frames from the file (a 2 frames a second contact sheet is enough).
- Exports reuse pre-rendered parts; a changed shot is re-rendered, the rest is reused, so re-exporting after a fix is quick.
