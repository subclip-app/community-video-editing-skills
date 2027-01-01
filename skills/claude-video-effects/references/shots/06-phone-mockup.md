# 06. Phone mockup

![Phone mockup rebuilt in Subclip: our reference frame for this shot](../frames/06-phone-mockup.jpg)

Reference frame: `references/frames/06-phone-mockup.jpg` (our rebuild, one frame near the moment the effect reads best; for the zoom-through cut that is the streak peak on the cut). In the original reel this shot runs at 4.5-5.5 s (https://www.instagram.com/reel/Dgof1l7QWvy/); open it and pause there to compare.

## What the viewer sees

A black phone slides in at the top right and plays a tiny chat: an orange user bubble, three typing dots, then a reply card with a white Render button. A small white sentence caption reveals word by word low on the frame.

## Timing

One shot of 1.0 s inside the effects reel. Everything finishes by about 70 % of the shot so the settled state is on screen before the cut.

## Build it in Subclip

1. Base: unchanged, full frame.
2. Phone: HTML motion graphic. Body 330 x 680 px at (720,1000), over the right shoulder, clear of the face and hair; radius 60, 6 px dark rim, island. On a wider shot the original top-right position next to the head works. Slide in from +420 px with 8 degree rotation over 0.28 s. Bubble at 0.22 s, dots 0.38 to 0.68 s, reply at 0.68 s.
3. Caption: same layer, 54 px, nowrap, top 1760 px (below the phone), four words at 0.08, 0.30, 0.42, 0.62 s.

## Check before moving on

- The phone may touch the hair but never the eyes or mouth.
- `view_frame` at the start, middle and end of the shot and compare with the reference frame: same layout, same reading order, nothing on the eyes or mouth.
- For any cutout or HTML shot, export the shot as a segment once and look at a frame of the file: preview and export can differ.

## What changed while we wrote this

- v1: base untouched, phone covered the right eye. v2: scale 1.5 filled the frame with face and left a strip. v3: scale 1.3, positionX -0.15: phone overlaps hair only. With a tight close-up there is no clean space; prefer a wider source for this shot.
- v4: phone moved over the right shoulder with the base untouched; face and hair clear.
