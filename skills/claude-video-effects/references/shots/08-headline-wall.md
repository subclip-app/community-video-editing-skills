# 08. Headline wall

![Headline wall rebuilt in Subclip: our reference frame for this shot](../frames/08-headline-wall.jpg)

Reference frame: `references/frames/08-headline-wall.jpg` (our rebuild, one frame near the moment the effect reads best; for the zoom-through cut that is the streak peak on the cut). In the original reel this shot runs at 6.5-7.5 s (https://www.instagram.com/reel/Dgof1l7QWvy/); open it and pause there to compare.

## What the viewer sees

Newspaper cards (cream and black, serif bold 44 px, slight rotations) slam in one after another all around and behind the speaker's head on a warm grey wall.

## Timing

One shot of 1.0 s inside the effects reel. Everything finishes by about 70 % of the shot so the settled state is on screen before the cut.

## Build it in Subclip

1. Cutout at scale 0.8, positionY 0.178, above-motion; base hidden by the backdrop.
2. HTML motion graphic with a warm radial backdrop (#d8d1c4 to #a99f8f). Eight cards 360 px wide, rotation -5 to +5 degrees via a CSS variable, pop from scale 1.6 with a springy cubic-bezier, 0.18 s, every 0.06 s.
3. Write headlines from the creator's own topic; never copy someone else's.

## Check before moving on

- At least five headlines readable around the head at the end of the shot.
- `view_frame` at the start, middle and end of the shot and compare with the reference frame: same layout, same reading order, nothing on the eyes or mouth.
- For any cutout or HTML shot, export the shot as a segment once and look at a frame of the file: preview and export can differ.

## What changed while we wrote this

- v1: full-size cutout on the real room hid the cards. Fix: smaller bottom-anchored cutout and a plain wall backdrop.
