# 11. Pull-back reveal

![Pull-back reveal rebuilt in Subclip: our reference frame for this shot](../frames/11-pull-back-reveal.jpg)

Reference frame: `references/frames/11-pull-back-reveal.jpg` (our rebuild, one frame near the moment the effect reads best; for the zoom-through cut that is the streak peak on the cut). In the original reel this shot runs at 9.5-10.5 s (https://www.instagram.com/reel/Dgof1l7QWvy/); open it and pause there to compare.

## What the viewer sees

The full-frame shot pulls back into an app window on a cream page: traffic-light title bar, a blue progress bar filling under the video, a big serif counter ticking up at the top left and a small checklist card ticking green.

## Timing

One shot of 1.0 s inside the effects reel. Everything finishes by about 70 % of the shot so the settled state is on screen before the cut.

## Build it in Subclip

1. Base: layerPlacement above-motion, borderRadiusPx 18. Keyframes: scale 1 x 0 y 0 at start + 0.01 s; scale 0.62 x 0.13 y 0.06 at +0.32 s, ease-in-out-cubic.
2. HTML motion graphic under it: cream page, white window (322,360) 716 x 1340 whose content area matches the scaled clip, counter 63, 66, 71, 80 switched with keyframes, checklist rows ticking every 0.15 s, progress 20 % to 92 %.
3. Keep every card beside the window: anything that must overlap the video would need to be above it, and motion layers always sit below an above-motion clip.

## Check before moving on

- The clip edges sit exactly inside the window chrome.
- `view_frame` at the start, middle and end of the shot and compare with the reference frame: same layout, same reading order, nothing on the eyes or mouth.
- For any cutout or HTML shot, export the shot as a segment once and look at a frame of the file: preview and export can differ.

## What changed while we wrote this

- First build matched the reference frame.
