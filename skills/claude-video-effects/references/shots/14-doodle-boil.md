# 14. Doodle boil

![Doodle boil rebuilt in Subclip: our reference frame for this shot](../frames/14-doodle-boil.jpg)

Reference frame: `references/frames/14-doodle-boil.jpg` (our rebuild, one frame near the moment the effect reads best; for the zoom-through cut that is the streak peak on the cut). In the original reel this shot runs at 12.25-13.25 s (https://www.instagram.com/reel/Dgof1l7QWvy/); open it and pause there to compare.

## What the viewer sees

A dark grey backdrop; white hand-drawn doodles (clapperboard, heart, star in yellow, squiggle, square) draw on around the speaker, pink hatching fills two of them, and all lines jitter a few pixels every 0.08 s like hand-drawn animation.

## Timing

One shot of 1.0 s inside the effects reel. Everything finishes by about 70 % of the shot so the settled state is on screen before the cut.

## Build it in Subclip

1. Cutout at full size above-motion, plus a white silhouette copy behind it for the outline: same cutout file on a lower lane, colorKey, brightness 5, saturate 0, scale 1.025, positionY -0.022.
2. HyperFrames layer with its own backdrop (radial #3d3d40 to #18181a) and an inline SVG. Measure each path with getTotalLength, set dasharray and dashoffset, draw with GSAP over 0.42 s, stagger 0.05 s. Hatching is plain line elements faded in at 0.45 s. Boil: tl.set on the group every 0.08 s cycling five small x, y, rotation offsets.

## Check before moving on

- Export a segment: the doodles and the backdrop must be in the render.
- `view_frame` at the start, middle and end of the shot and compare with the reference frame: same layout, same reading order, nothing on the eyes or mouth.
- For any cutout or HTML shot, export the shot as a segment once and look at a frame of the file: preview and export can differ.

## What changed while we wrote this

- v1 was an HTML motion graphic using an SVG pattern fill and a darkened base clip: the export lost both and showed white. Fix: HyperFrames layer, explicit hatch lines, own backdrop.
- v2: white silhouette copy added for the outline.
