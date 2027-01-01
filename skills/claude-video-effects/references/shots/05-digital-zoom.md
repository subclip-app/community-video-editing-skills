# 05. Digital zoom

![Digital zoom rebuilt in Subclip: our reference frame for this shot](../frames/05-digital-zoom.jpg)

Reference frame: `references/frames/05-digital-zoom.jpg` (our rebuild, one frame near the moment the effect reads best; for the zoom-through cut that is the streak peak on the cut). In the original reel this shot runs at 3.5-4.5 s (https://www.instagram.com/reel/Dgof1l7QWvy/); open it and pause there to compare.

## What the viewer sees

A hard punch-in on the stressed word: normal framing, then in two frames the face jumps to about 1.55x, then creeps to 1.62x. Big two-word caption: the first word white (150 px), the key word yellow #FFE14D (170 px) under it.

## Timing

One shot of 1.0 s inside the effects reel. Everything finishes by about 70 % of the shot so the settled state is on screen before the cut.

## Build it in Subclip

1. Keyframes on the base: scale 1 at the word minus 0.07 s, scale 1.55 with y 0.12 at the word (ease-out, 2 frames), scale 1.62 at the shot end (linear).
2. Captions: two native text items, the white word from the shot start at y 71 %, the yellow word from the punch at y 80 %.

## Check before moving on

- Eyes stay in the upper third after the punch; caption clear of the mouth.
- `view_frame` at the start, middle and end of the shot and compare with the reference frame: same layout, same reading order, nothing on the eyes or mouth.
- For any cutout or HTML shot, export the shot as a segment once and look at a frame of the file: preview and export can differ.

## What changed while we wrote this

- First build matched; no change.
