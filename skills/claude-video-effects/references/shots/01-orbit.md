# 01. Orbit

![Orbit rebuilt in Subclip: our reference frame for this shot](../frames/01-orbit.jpg)

Reference frame: `references/frames/01-orbit.jpg` (our rebuild, one frame near the moment the effect reads best; for the zoom-through cut that is the streak peak on the cut). In the original reel this shot runs at 0.0-0.75 s (https://www.instagram.com/reel/Dgof1l7QWvy/); open it and pause there to compare.

## What the viewer sees

The speaker talks to camera, full frame. A two-line title sits at the top: a small white lead-in (about 46 px, sans, bold) over a big gold serif line (Playfair Display, 100 to 118 px, colour #E8C766, soft dark shadow). Three small 9:16 cards (190 x 330 px, 26 px radius, 6 px white border, drop shadow) orbit on a flat ellipse in front of the chest.

## Timing

One shot of 0.75 s inside the effects reel. Everything finishes by about 70 % of the shot so the settled state is on screen before the cut.

## Build it in Subclip

1. Base: the talking clip on lane 0, full frame.
2. Title: two native text items (look plain). Lead-in at y 7.5 %, serif line at y 12.5 %. Keep the serif line inside the 5 % side margins: at 1080 wide, 100 px fits about 17 characters.
3. Cards: one HyperFrames layer, full frame, transparent. Three cards show stills of other moments of the same creator (one sprite image imported into the project, each card an img offset inside an overflow-hidden div). A GSAP tween drives p from 0 to 1 over the shot; each card sits at angle p*0.9*PI + i*2*PI/3 on an ellipse centred (540, 1390), rx 360, ry 110. Scale 0.78 to 1.10 by depth (sin of the angle), z-index by depth, rotation -12 * cos(angle) degrees.
4. Cards fade in over 0.12 s, staggered 0.04 s.

## Check before moving on

- Cards stay below the chin and never cover the mouth; the title does not clip at the sides.
- `view_frame` at the start, middle and end of the shot and compare with the reference frame: same layout, same reading order, nothing on the eyes or mouth.
- For any cutout or HTML shot, export the shot as a segment once and look at a frame of the file: preview and export can differ.

## What changed while we wrote this

- v1: base clip started where the source camera box was still resizing, so the frame edge showed. Fix: pick a base range where the face camera is stable.
- v1: serif line at 118 px overflowed the frame. Fix: 100 px.
