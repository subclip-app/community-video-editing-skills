# 03. UI world

![UI world rebuilt in Subclip: our reference frame for this shot](../frames/03-ui-world.jpg)

Reference frame: `references/frames/03-ui-world.jpg` (our rebuild, one frame near the moment the effect reads best; for the zoom-through cut that is the streak peak on the cut). In the original reel this shot runs at 1.75-2.5 s (https://www.instagram.com/reel/Dgof1l7QWvy/); open it and pause there to compare.

## What the viewer sees

The top half of the frame becomes an app: cream panel (#f5f1e8), a brand mark, a white rounded input card. Five clip thumbnails fly into the drop zone, a yellow RAW CLIPS tag pops, a slash command types itself and the send button turns orange. The speaker fills the bottom half with a one-line bold uppercase caption near the bottom.

## Timing

One shot of 0.75 s inside the effects reel. Everything finishes by about 70 % of the shot so the settled state is on screen before the cut.

## Build it in Subclip

1. Base: move the clip down with positionY 0.62 so the face sits in the lower half.
2. Panel: one HyperFrames layer: panel 0-960 px opaque, card at (60,170) 960 x 560, radius 40. Thumbnails 150 x 200 fly from (+180,-260, rotate 12, scale 1.3) with power3.out, 0.16 s, stagger 0.045. Drop zone text fades at 0.12 s. Tag pops at 0.30 s. Command types over 0.22 s from 0.36 s. Send button colour at 0.60 s.
3. Caption in the same layer: white-space nowrap, 68 px, weight 900, top 1700 px, words shown one by one every 0.12 s.

## Check before moving on

- Caption on one line; tag text on one line; face not covered by the panel.
- `view_frame` at the start, middle and end of the shot and compare with the reference frame: same layout, same reading order, nothing on the eyes or mouth.
- For any cutout or HTML shot, export the shot as a segment once and look at a frame of the file: preview and export can differ.

## What changed while we wrote this

- v1: 84 px caption wrapped to two lines and sat on the chin. Fix: 68 px, nowrap, top 1700.
- v1: tag wrapped. Fix: nowrap and move it up.
