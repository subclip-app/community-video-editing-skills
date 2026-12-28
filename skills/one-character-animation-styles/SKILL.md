---
name: one-character-animation-styles
description: One character, many animation styles. Three free creator guides that keep the same character and pose and change only the look, then animate every style and cut a numbered style reel. Tonistelk's raincoat girl in 10 styles (Soft Clay, Cel Anime, Pixel Quest, Clean Vector, Ink Comic, Feature 3D, Sunday Toon, Polygon Pop, Watercolor Tale, Brick Town), GoBird Masterclass's samurai in 10 materials with a video route and a code route, and Morari Tudor's 8 seamless 2D walk cycle loops. Use when someone wants different animation styles for one character, an art style challenge, a "same character in 10 styles" reel, AI animation style prompts, a walk cycle loop, or the list and card style compilation.
---

# One character animation styles

The method in one line: make one clean base image, keep the character, pose and framing locked, change only the material or drawing style, animate each version with the same motion, then cut them into a numbered reel. Three creators share the same idea with different subjects. Their guides are copied unchanged in their own folders.

## Pick a pack

| Pack | Subject | Styles | Motion | Guide |
|---|---|---|---|---|
| Raincoat girl by Tonistelk | a girl in a red raincoat pulling a toy car, strict side view | 10: Soft Clay, Cel Anime, Pixel Quest, Clean Vector, Ink Comic, Feature 3D, Sunday Toon, Polygon Pop, Watercolor Tale, Brick Town | 8 s tracking walk, 9:16 | [tonistelk/raincoat-10-styles-playbook.md](tonistelk/raincoat-10-styles-playbook.md) |
| One samurai by GoBird Masterclass | a samurai meditating by a pond, front view, cupped hands | 10: Origami, Claymation, Ink Wash, Rubber Hose, Clockwork, Light Painting, Stained Glass, Yarn, Petal Swirl, Kinetic Type | one small action, 4 to 6 s, or a 6 s code loop | [gobird/](gobird/) (PDF and text) |
| 2D walk loops by Morari Tudor | a different character per style, strict side profile on white | 8: Anime cel, Angular shapes, Flat cartoon, Comic line, Classic feature, Paper cutout, Painterly, Hand-drawn wobble | 4 s walk in place, first frame = last frame | [tudor/](tudor/) (PDF and text) |

Pick the raincoat pack for a story feel and a moving camera, the samurai pack for still poses and the code route (no AI credits), the walk loops for clean loops that cut out on white.

## The rules all three share

1. **One base image first.** Strict side view (raincoat, walk loops) or a centred front view (samurai). Whole body in frame, the hands doing one clear thing. Pick the cleanest take before you restyle anything.
2. **Restyle from the same base every time.** Attach the base image and change only the look. Never restyle a restyle. Describe how the style is made (line, fill, shadow, texture, palette), not a studio or a show.
3. **Keep the anchors.** Raincoat: the string from her back hand to the car stays one unbroken line, and she never turns to camera. Samurai: hips, knees and cupped hands stay planted. Walk loops: same size, centred, treadmill walk.
4. **One motion per clip.** Name the one thing that moves and lock the camera unless the pack asks for a track.
5. **Cut the reel on the beat.** About 1.2 to 1.5 s per style, the list fills in as each style arrives.

## Run it

1. **Base image.** Raincoat: the Image prompt, then Edit 1 (simple fence) and Edit 2 (taller trees). Samurai: the base pose prompt on page 3, or the Origami prompt on page 6. Walk loops: the six part Midjourney prompt per style.
2. **Restyle.** Raincoat: one "Turn this image into" prompt per style plus the shared keep block. Samurai: one image prompt per style page with the base PNG attached. Walk loops: change part 3 (the style) and part 4 (the palette).
3. **Animate.** Raincoat: 9:16 image to video, 8 s, start frame, that style's motion prompt (shared camera and character paragraphs plus the style lines). Samurai: image to video 4 to 6 s with his stabilizer line, or the code route below. Walk loops: Seedance image to video, 3:4, 4 s, the same image as first and last frame.
4. **Check before you keep a clip.** Pause at the start, middle and end. Raincoat: is the string still there? Samurai: same face and thumbs? Walk loops: does the last frame match the first?
5. **Cut the reel.** See "The style reel" below.

## The code route (samurai, no AI credits)

GoBird's Route B animates a still in code: cut the pieces along natural edges, pin the hips and hands, set pivots, run a 6 s cycle from a `paint(seconds)` function and export 180 frames at 30 fps (frame 180 repeats frame 0). His origami numbers, in a 301 x 508 drawing: chest up about 6 px, shoulders 5 px, hands under 2 px, the shoulder plates rotate 2.5 degrees about the collar over 3 s and back, the head settles a little later, a leaf lands at 4.14 s with three ripples 0.14 s apart. The breath curve: `breath = (1 - cos(2 * PI * seconds / 6)) / 2`.

Our version, [references/samurai-code-styles.js](references/samurai-code-styles.js), draws the samurai from flat polygons and paints three materials from the same pieces: Origami (folded facets, the breath and the leaf), Stained Glass (fixed panes, a light band sweeps across from 1 s to 3 s, lead lines stay on top) and Light Painting (glowing outlines, a gold pulse runs from the hands to the topknot over 1.2 s, the pond echoes it 0.15 s later). Every move is a periodic function of time, so the loop has no seam.

## The style reel

Two layouts from the reels:

- **List and card (raincoat).** 1080x1920, black starry background, a title on top, a numbered list on the left (the active number in coral, its name bold, earlier names grey, later rows show only the number), a 9:16 card on the right (about 522 x 925 at x 491, y 527) that wipes in from the right in about 0.13 s on every beat, then an end card. Cut times are in [references/reel-layouts.md](references/reel-layouts.md).
- **Paper and badge (samurai).** Off-white paper, a numbered list that fills in, a black pill title over the card, straight cuts, a 2.6 s end card. GoBird's frame table (30 fps, 506 frames) is on page 18 of his guide and in [references/reel-layouts.md](references/reel-layouts.md).

Our HyperFrames version of the list and card layout is [references/style-reel-layer.html](references/style-reel-layer.html): import the clips, paste their URLs and add it as one runtime layer.

## Reference

Our own tests, made in Subclip with no AI model:

- [examples/test-code-style-reel.mp4](examples/test-code-style-reel.mp4): the list and card reel rebuilt as a HyperFrames layer, with our three code styles in the card (Origami, Stained Glass, Light Painting), 12 s.
- [examples/test-origami-code-loop.mp4](examples/test-origami-code-loop.mp4): the origami breath loop in code following GoBird's numbers, two cycles of 6 s. Frame 181 matches frame 1 (under 0.001% of pixels differ beyond codec noise), so the join does not jump.
- [examples/test-contact-sheet.jpg](examples/test-contact-sheet.jpg): one frame per second of both tests.

Our Seedance 2.6 Flash tests, image to video, 5 s, 9:16, 720p:

- [examples/test-seedance-pixel-quest.mp4](examples/test-seedance-pixel-quest.mp4): Tonistelk's Pixel Quest motion prompt from our Pixel Quest restyle. The string stays one line from her back hand to the car bumper in every frame, she stays in strict side view, the feet do not slide and the fence and trees scroll in parallax. The pixel grid softens: up close it reads as a painted game sprite more than crisp 16-bit pixels.
- [examples/test-seedance-origami.mp4](examples/test-seedance-origami.mp4): GoBird's origami prompt and stabilizer line from our code-drawn start frame. Camera, closed eyes and folds hold, the shoulders shift a little and the red leaf drifts past his face and lands on the pond with a ripple. Because the leaf ends on the water, the last frame differs from the first, so this clip cannot loop the way the code version does.

Clips cut from the creators' posts: each full reel without its end card (`tonistelk-raincoat-full-reel.mp4`, `gobird-samurai-full-reel.mp4`, `tudor-walk-loops-overview.mp4`), then every style on its own (`tonistelk-01` to `10`, `gobird-01` to `10`, `tudor-01` to `08`). The samurai clips are cropped to the card, which drops the gobird wordmark and the model badge; in his full reel the badge is covered by our Community Skills card.

## In Subclip

Read [SUBCLIP.md](SUBCLIP.md). Base image, restyles, clips and the reel all happen in one project, and the reel is an editable HyperFrames layer.

## Related skills

[wan-animation-styles](../wan-animation-styles/) turns a photo into five other looks with Wan 3. [ai-style-atlas](../ai-style-atlas/) restyles explainers from 86 named styles. [perfect-loop](../perfect-loop/) builds seamless loops in code. [anime-styles-ai-video](../anime-styles-ai-video/) has 8 anime looks.

Original guides: the raincoat playbook by Tonistelk ([@tonistelk](https://www.instagram.com/tonistelk/), reel https://www.instagram.com/reels/DhKxel4ylwi/), "One Samurai, Ten Styles" by GoBird Masterclass ([@gobirdmasterclass](https://www.instagram.com/gobirdmasterclass/), reel https://www.instagram.com/p/Dg-15tNozZD/) and "2D AI Animations that don't look like slop" by Morari Tudor ([@tudormorari.ai](https://www.instagram.com/tudormorari.ai/), post https://www.instagram.com/p/Dg0U8RfnWE7/). License not stated, copied unchanged with credit.
