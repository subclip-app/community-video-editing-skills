# 15. Vertigo

![Vertigo rebuilt in Subclip: our reference frame for this shot](../frames/15-vertigo.jpg)

Reference frame: `references/frames/15-vertigo.jpg` (our rebuild, one frame near the moment the effect reads best; for the zoom-through cut that is the streak peak on the cut). In the original reel this shot runs at 13.25-14.25 s (https://www.instagram.com/reel/Dgof1l7QWvy/); open it and pause there to compare.

## What the viewer sees

A dolly zoom: the room rushes bigger behind the speaker while the speaker stays the same size. Bold uppercase caption with the key words in yellow.

## Timing

One shot of 1.0 s inside the effects reel. Everything finishes by about 70 % of the shot so the settled state is on screen before the cut.

## Build it in Subclip

1. Cutout at full size above-motion, no keyframes.
2. Base keyframes: scale 1 blur 0 at start + 0.01 s, scale 1.5 y -0.15 blur 10 at the end, ease-in-out-sine. The blur hides the enlarged copy of the person behind the cutout; without a clean background plate there is always a soft ghost.
3. Caption: two text items side by side (x 31 % white, x 63 % yellow), 66 px weight 900, y 84 %.

## Check before moving on

- The ghost behind the cutout is soft enough not to read as a second person.
- `view_frame` at the start, middle and end of the shot and compare with the reference frame: same layout, same reading order, nothing on the eyes or mouth.
- For any cutout or HTML shot, export the shot as a segment once and look at a frame of the file: preview and export can differ.

## What changed while we wrote this

- First build read as a dolly zoom with a soft ghost; reference had a clean plate.
