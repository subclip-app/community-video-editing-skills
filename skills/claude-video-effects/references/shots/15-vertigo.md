# 15. Vertigo

![Vertigo rebuilt in Subclip: our reference frame for this shot](../frames/15-vertigo.jpg)

Reference frame: `references/frames/15-vertigo.jpg` (our rebuild, one frame near the moment the effect reads best; for the zoom-through cut that is the streak peak on the cut). In the original reel this shot runs at 13.25-14.25 s (https://www.instagram.com/reel/Dgof1l7QWvy/); open it and pause there to compare.

## What the viewer sees

A dolly zoom: the room rushes bigger behind the speaker while the speaker stays the same size. Bold uppercase caption with the key words in yellow.

## Timing

One shot of 1.0 s inside the effects reel. Everything finishes by about 70 % of the shot so the settled state is on screen before the cut.

## Build it in Subclip

1. Cutout at full size above-motion, no keyframes.
2. Background without a ghost: crop the base clip to a corner of the room with no person in it (cropLeft 0.72, cropBottom 0.72, fitMode cover) so it fills the frame as a clean plate, then keyframe scale 1 at start + 0.01 s to 1.45 at the end, blur 0 to 3, ease-in-out-sine. Scaling the uncropped base shows a bigger ghost of the person behind the cutout.
3. Caption: two text items side by side (x 31 % white, x 63 % yellow), 66 px weight 900, y 84 %.

## Check before moving on

- The ghost behind the cutout is soft enough not to read as a second person.
- `view_frame` at the start, middle and end of the shot and compare with the reference frame: same layout, same reading order, nothing on the eyes or mouth.
- For any cutout or HTML shot, export the shot as a segment once and look at a frame of the file: preview and export can differ.

## What changed while we wrote this

- v1: scaling the whole base left a soft ghost of the person behind the cutout.
- v2: base cropped to a person-free corner as a clean plate; no ghost.
