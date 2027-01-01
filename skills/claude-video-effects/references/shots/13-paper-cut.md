# 13. Paper cut

![Paper cut rebuilt in Subclip: our reference frame for this shot](../frames/13-paper-cut.jpg)

Reference frame: `references/frames/13-paper-cut.jpg` (our rebuild, one frame near the moment the effect reads best; for the zoom-through cut that is the streak peak on the cut). In the original reel this shot runs at 11.5-12.25 s (https://www.instagram.com/reel/Dgof1l7QWvy/); open it and pause there to compare.

## What the viewer sees

A scrapbook: cream paper, a torn pale blue strip with a blue zigzag at the top, yellow lined paper, grid paper, red crosses. Ransom-note tiles (blue, white, yellow) drop in one at a time to spell a number, then a red hand-drawn ellipse circles them. The cut-out speaker stands in front.

## Timing

One shot of 0.75 s inside the effects reel. Everything finishes by about 70 % of the shot so the settled state is on screen before the cut.

## Build it in Subclip

1. Cutout at scale 0.8, positionY 0.178, above-motion.
2. HTML motion graphic: clip-path for the torn strip, repeating-linear-gradient for lined paper, two linear-gradients for grid paper, three 150 x 170 tiles with rotations, margin-top drop 0.12 s at 0.06, 0.20, 0.34 s; SVG ellipse drawn with dashoffset over 0.25 s from 0.48 s.
3. Sticker outline: do not use the outline media effect on a colour-keyed cutout (it exports as a white box). Instead place a second copy of the cutout file on a lower lane, add the same colorKey effect, set brightness 5 and saturate 0 so it turns white, scale it 2 % larger than the cutout and keep the bottoms lined up (scale 0.818, positionY 0.162 under a 0.8 / 0.178 cutout). It shows as a white edge and survives export.

## Check before moving on

- Export a segment and look at it: the cutout must not show a white rectangle.
- `view_frame` at the start, middle and end of the shot and compare with the reference frame: same layout, same reading order, nothing on the eyes or mouth.
- For any cutout or HTML shot, export the shot as a segment once and look at a frame of the file: preview and export can differ.

## What changed while we wrote this

- v1 export: outline effect turned the keyed cutout into a white box (preview was fine). Fix: removed the outline.
- v2: white silhouette copy behind the cutout gives the sticker edge and exports correctly.
