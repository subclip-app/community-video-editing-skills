# 12. Green screen

![Green screen rebuilt in Subclip: our reference frame for this shot](../frames/12-green-screen.jpg)

Reference frame: `references/frames/12-green-screen.jpg` (our rebuild, one frame near the moment the effect reads best; for the zoom-through cut that is the streak peak on the cut). In the original reel this shot runs at 10.5-11.5 s (https://www.instagram.com/reel/Dgof1l7QWvy/); open it and pause there to compare.

## What the viewer sees

The room is replaced by a saturated purple backdrop with a big white app card (a dark timer header that ticks down a second, checklist rows). The cut-out speaker stands in front; a boxed caption (white on black rounded boxes) sits on the chest.

## Timing

One shot of 1.0 s inside the effects reel. Everything finishes by about 70 % of the shot so the settled state is on screen before the cut.

## Build it in Subclip

1. Cutout at scale 0.8, positionY 0.178, above-motion; backdrop hides the base.
2. HTML motion graphic: linear-gradient(160deg,#6a35ff,#4314d6); card inset 70 px, top 120, bottom 200, radius 44; timer digits swapped at 50 %.
3. Caption: add_text_overlay look card, cardColor #111111, text white, 64 px, y 80 %.

## Check before moving on

- The app header reads above the head.
- `view_frame` at the start, middle and end of the shot and compare with the reference frame: same layout, same reading order, nothing on the eyes or mouth.
- For any cutout or HTML shot, export the shot as a segment once and look at a frame of the file: preview and export can differ.

## What changed while we wrote this

- First matte job failed in the cloud; retried once and it worked (0.34 credits).
