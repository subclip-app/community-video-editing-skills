# 04. Frame break

![Frame break rebuilt in Subclip: our reference frame for this shot](../frames/04-frame-break.jpg)

Reference frame: `references/frames/04-frame-break.jpg` (our rebuild, one frame near the moment the effect reads best; for the zoom-through cut that is the streak peak on the cut). In the original reel this shot runs at 2.5-3.5 s (https://www.instagram.com/reel/Dgof1l7QWvy/); open it and pause there to compare.

## What the viewer sees

The full-frame shot shrinks into a rounded card on a dark green-black vignette, then the speaker grows out of the card: head above the top edge, shoulders past the sides, body still lined up with the card bottom.

## Timing

One shot of 1.0 s inside the effects reel. Everything finishes by about 70 % of the shot so the settled state is on screen before the cut.

## Build it in Subclip

1. Backdrop: an HTML motion graphic, full frame: background radial-gradient(ellipse at 50% 45%, #3b4641 0%, #1c2421 45%, #080b0a 100%).
2. Base: layerPlacement above-motion, borderRadiusPx 70. Keyframes with add_media_keyframe: scale 1 at start + 0.01 s (a keyframe must be inside the item), scale 0.55 at +0.3 s, ease-out-cubic. The keyframe fields x and y use the same units as positionX and positionY: canvas widths from the centre, positive y is down.
3. Cutout: layerPlacement above-text (it must sit above the base; two items on the same placement did not stack the way the lane numbers suggest). Keyframes: scale 1 opacity 0 at start, scale 0.55 opacity 0 at +0.3 s, opacity 1 at +0.33 s, then scale 0.74 with y -0.168 at +0.67 s, easing spring. The y offset keeps the cutout's bottom on the card's bottom (card bottom 960 + 0.55*960; cutout bottom 960 + 0.74*960; difference 182 px = 0.168 canvas widths).

## Check before moving on

- No doubled microphone or body below the card; the head clearly crosses the card's top edge.
- `view_frame` at the start, middle and end of the shot and compare with the reference frame: same layout, same reading order, nothing on the eyes or mouth.
- For any cutout or HTML shot, export the shot as a segment once and look at a frame of the file: preview and export can differ.

## What changed while we wrote this

- v1: cutout grew from the centre, so a second, bigger mic hung below the card. Fix: keyframe y so the bottoms line up.
- v2: cutout was hidden behind the card because both were above-motion. Fix: cutout above-text.
- Fresh-agent test: matched the reference in preview and export using these numbers unchanged; gradient shape and the keyframe units were added.
