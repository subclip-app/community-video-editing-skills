# The showcase frame

![The showcase frame: title, effect chips with the current one in yellow, and the effects reel playing in a card on the speaker's chest](../frames/00-showcase-frame.jpg)

![The outro: karaoke caption and a profile card whose Follow button has turned into Following](../frames/00-showcase-outro.jpg)

Reference frames: `references/frames/00-showcase-frame.jpg` and `references/frames/00-showcase-outro.jpg` (our rebuild). In the original reel the frame runs 0 to 16.1 s and the outro 16.1 to 20.9 s.

All sizes are for a 1080 x 1920 canvas.

## Layers, bottom to top

1. Speaker: one continuous range, full frame, muted, lane 0. The speaker talks the whole time; the voice track is separate.
2. Voice: one audio item from 0 s. It names each effect while its chip is lit, then says the closing line.
3. Wrapper (HyperFrames, 0 s to the end of the effects reel, full frame, transparent):
   - Title, centred, top 118 px, two lines, Inter 800, 76 px, line height 1.02, tracking -2.5 px, white with a soft shadow. The number is yellow #FFE14D: "17 video effects" / "claude can create".
   - Chips: a centred flex row from 292 px, sides 90 px, gaps 14 x 12 px. Each chip 25 px bold white on rgba(70,70,70,.62), padding 10 x 18, fully rounded, nowrap. The current chip is #FFE14D with #111 text. Drive it from one GSAP clock tween whose onUpdate picks the chip whose start time has passed (no per-chip tweens).
   - Card border: a transparent box at (372, 1140), 336 x 597 px, radius 34, box-shadow 0 0 0 4px white at 85 % plus a soft drop shadow. It sits on the chest, below the chin; on a tight close-up move it lower rather than covering the mouth.
4. Effects reel clip: the exported effects reel, muted, `scale` 0.3111 (336 / 1080), `positionY` 0.443 (so its centre lands at 1438.5 px), `borderRadiusPx` 34, `layerPlacement: "above-motion"`. It must be above the motion plane or it disappears under the wrapper's plane; that is also why the counter pill lives inside the effects reel.
5. Outro (HyperFrames, from the end of the effects reel to the end):
   - Karaoke caption, centred, top about 1060 px (the chest), Inter 800, 84 px, nowrap. One phrase at a time; spoken words white, words still to come at 42 % white. Word times come from the voice transcript.
   - Profile card at (110, 1250), 860 x 370, white, radius 40, big shadow. It rises 120 px with back.out over 0.35 s about 2 s before the end. Round avatar 180 px (a still of the speaker), handle 46 px 800, name 30 px grey, one-line bio 28 px, a full-width 70 px button: blue #0095F6 "Follow", then grey #EFEFEF "Following" with a small press (scale 0.94 and back) about 1.2 s later.
   - Use the creator's own handle and bio. Do not show follower counts you have not checked.

## Timing

- The card plays the effects reel from 0 s; its last frame is the end of shot 17.
- When the card ends, the title, chips and card go in the same frame (a hard cut), and the outro caption starts.
- Chip highlight times are the effects reel's shot start times, not the original reel's.

## Checks

- Chip and counter agree on every second of a contact sheet.
- The card never covers the mouth; the outro caption and profile card do not overlap each other.
- Export with loudness mastering on (about -14 LUFS).

## Full-frame variant (our test example)

![Full-frame variant: one effect fills the 9:16 frame, with a white label at the top left reading 10 Chart grow](../frames/00-full-frame-label.jpg)

Instead of the card, every effect fills the whole 1080 x 1920 frame, and the outro stays the same. This is how our test example is built:

- Keep the original length (20.9 s for a 17-effect reel) and start each effect on the frame where the voice names it: place each shot from the effects reel render as its own clip and set `playbackRate` = shot length / window length (ours ran 0.73x to 1.5x; the reel is silent so speed changes are invisible).
- A top-left label names the current effect: a HyperFrames layer, white card at (64, 64), radius 22, soft shadow, the number in white on a #153592 pill (40 px, 900) and the name in #111 (42 px, 800), switched by one GSAP clock at the same start times; a small 0.08 s scale-in on each change.
- Hide the counter pill of the effects reel (the label replaces it).
