# 09. Zoom-through cut

![Zoom-through cut rebuilt in Subclip: our reference frame for this shot](../frames/09-zoom-through-cut.jpg)

Reference frame: `references/frames/09-zoom-through-cut.jpg` (our rebuild, one frame near the moment the effect reads best; for the zoom-through cut that is the streak peak on the cut). In the original reel this shot runs at 7.5-8.5 s (https://www.instagram.com/reel/Dgof1l7QWvy/); open it and pause there to compare.

## What the viewer sees

Serif words sit on the chest (small sans line, big serif number line, small sans line). The camera rushes forward into the chest with radial streaks, and the next clip lands zoomed in, then settles, with a small tracked-out caption.

## Timing

One shot of 1.0 s inside the effects reel. Everything finishes by about 70 % of the shot so the settled state is on screen before the cut.

## Build it in Subclip

1. Clip A (about 0.5 s): keyframes scale 1 at start + 0.01 s, scale 1.04 at +0.27 s, then scale 2.6, y -0.25, blur 14 at the cut minus 0.01 s, ease-in.
2. Clip B: first set the item itself to scale 1.8 and blurPx 12 with update_media_item (otherwise its first exported frame is sharp and unzoomed, a one-frame pop), then keyframes scale 1.8 blur 12 at start + 0.01 s and scale 1 blur 0 at +0.27 s, ease-out-cubic.
3. One HTML motion graphic, 0.7 s long, starting 0.434 s before the cut so its 62 % mark lands on the cut. Chest text block: centred, top 1180 px, white with a soft shadow; a small line (Inter 46 px bold), a big line (Playfair Display 150 px bold, line height 1) and a small line, words from the speaker. The block holds until 38 %, then scales to 3.2 and fades out by 66 %. Streaks: a 2280 x 2520 px box centred on the frame with repeating-conic-gradient (white .95 for 1.2 deg, rgba(40,30,25,.85) to 4 deg), masked with a radial gradient clear to 12 % and solid from 40 %; opacity 0 until 40 %, 1 at 62 %, 0.9 at 72 %, 0 at 100 %, scaling 1.4 to 0.8 and rotating 0 to 10 deg.
4. Caption after the cut: a native text item (look plain), white, 44 px, weight 500, y 66 %, from the cut + 0.12 s to the shot end; set letterSpacing 14 and a soft shadow with update_text_item. Words from the speaker, uppercase.

## Check before moving on

- A frame at the cut shows streaks covering most of the frame, so the jump between clips is hidden.
- `view_frame` at the start, middle and end of the shot and compare with the reference frame: same layout, same reading order, nothing on the eyes or mouth.
- For any cutout or HTML shot, export the shot as a segment once and look at a frame of the file: preview and export can differ.

## What changed while we wrote this

- Our build matched the reference frame in preview.
- Fresh-agent test: the export showed clip B sharp and unzoomed on its first frame, because the first keyframe sits at start + 0.01 s. Fix: set the item's own scale and blur to the first keyframe's values.
- Fresh-agent test: overlay start time, text sizes, streak values and the caption type were missing. Added.
