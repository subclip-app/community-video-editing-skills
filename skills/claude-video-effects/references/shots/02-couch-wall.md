# 02. Couch wall

![Couch wall rebuilt in Subclip: our reference frame for this shot](../frames/02-couch-wall.jpg)

Reference frame: `references/frames/02-couch-wall.jpg` (our rebuild, one frame near the moment the effect reads best; for the zoom-through cut that is the streak peak on the cut). In the original reel this shot runs at 0.75-1.75 s (https://www.instagram.com/reel/Dgof1l7QWvy/); open it and pause there to compare.

## What the viewer sees

The speaker is cut out and sits in front of a wall of small clip tiles (4 columns, 5 rows, white 5 px frames, 22 px radius) that pop in from the centre outwards. A two-size caption sits on the chest: a small white word (64 px) over a huge white word with a full stop (190 px, weight 800, tight tracking).

## Timing

One shot of 1.0 s inside the effects reel. Everything finishes by about 70 % of the shot so the settled state is on screen before the cut.

## Build it in Subclip

1. Cutout: duplicate the clip on lane 1, remove_media_background (cloud video matting, about 0.35 credits per second), then layerPlacement above-motion.
2. Frame the cutout smaller and bottom-anchored: scale 0.8, positionY 0.178 (position units are canvas widths; 0.178 x 1080 = 192 px moves a 0.8-scaled 1920 frame down so its bottom meets the canvas bottom).
3. Hide the base clip (opacity 0). The tile layer is a HyperFrames layer with its own dark radial backdrop, so nothing of the old room shows.
4. Tiles: 240 x 330 px at x 36 + col*256, y 60 + row*364, img from a sprite of the creator's stills. GSAP fromTo scale 0.2 rotation -8 to scale 1, back.out(2), 0.2 s, stagger 0.025 from centre.
5. Caption: two native text items, small at y 72.5 %, big at y 79 %, shadow blur 24 at 55 %.

## Check before moving on

- Tiles visible above and beside the head; caption clear of the mouth.
- `view_frame` at the start, middle and end of the shot and compare with the reference frame: same layout, same reading order, nothing on the eyes or mouth.
- For any cutout or HTML shot, export the shot as a segment once and look at a frame of the file: preview and export can differ.

## What changed while we wrote this

- v1: full-size cutout over a full-size base: the close-up face hid almost every tile. Fix: cutout at 0.8 scale, bottom-anchored, base hidden, tile wall fills the frame on its own backdrop.
