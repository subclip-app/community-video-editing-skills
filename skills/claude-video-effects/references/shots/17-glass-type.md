# 17. Glass type

![Glass type rebuilt in Subclip: our reference frame for this shot](../frames/17-glass-type.jpg)

Reference frame: `references/frames/17-glass-type.jpg` (our rebuild, one frame near the moment the effect reads best; for the zoom-through cut that is the streak peak on the cut). In the original reel this shot runs at 15.25-16.1 s (https://www.instagram.com/reel/Dgof1l7QWvy/); open it and pause there to compare.

## What the viewer sees

A glossy, extruded chrome word behind the head at the top, scaling in from 1.25 as it fades in.

## Timing

One shot of 0.85 s inside the effects reel. Everything finishes by about 70 % of the shot so the settled state is on screen before the cut.

## Build it in Subclip

1. Cutout at full size above-motion.
2. HTML motion graphic: 190 px weight 900 near-white text; eight stacked 1 px text-shadows from #d8dde2 to #7b8187 for the extrusion, a soft drop shadow and a faint white top glow. Scale 1.25 to 1 with opacity over 0.35 s. Never a CSS filter on text (it can vanish in export).

## Check before moving on

- Readable above the hair line.
- `view_frame` at the start, middle and end of the shot and compare with the reference frame: same layout, same reading order, nothing on the eyes or mouth.
- For any cutout or HTML shot, export the shot as a segment once and look at a frame of the file: preview and export can differ.

## What changed while we wrote this

- First build matched; the reference's glass is more refractive, a real 3D text layer would get closer.
