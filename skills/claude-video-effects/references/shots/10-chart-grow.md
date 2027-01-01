# 10. Chart grow

![Chart grow rebuilt in Subclip: our reference frame for this shot](../frames/10-chart-grow.jpg)

Reference frame: `references/frames/10-chart-grow.jpg` (our rebuild, one frame near the moment the effect reads best; for the zoom-through cut that is the streak peak on the cut). In the original reel this shot runs at 8.5-9.5 s (https://www.instagram.com/reel/Dgof1l7QWvy/); open it and pause there to compare.

## What the viewer sees

Weekday letters across the top; a thick yellow line draws from left to right behind the speaker, rising slowly then steeply to the top right, ending on a dot with a yellow SCALE pill.

## Timing

One shot of 1.0 s inside the effects reel. Everything finishes by about 70 % of the shot so the settled state is on screen before the cut.

## Build it in Subclip

1. Cutout at full size above-motion; base unchanged so the real room stays.
2. HTML motion graphic with an inline SVG polyline (stroke #ffe94d, 14 px, plus a 46 px translucent copy for glow), stroke-dasharray 1700 drawn over 0.6 s from 0.08 s. Dot and pill pop at 0.6 to 0.66 s.

## Check before moving on

- The line visibly passes behind the head; the pill does not touch the hair.
- `view_frame` at the start, middle and end of the shot and compare with the reference frame: same layout, same reading order, nothing on the eyes or mouth.
- For any cutout or HTML shot, export the shot as a segment once and look at a frame of the file: preview and export can differ.

## What changed while we wrote this

- First build matched; glow is subtle on a dark room.
