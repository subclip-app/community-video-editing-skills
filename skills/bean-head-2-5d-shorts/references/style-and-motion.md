# Style, motion and camera rules

These rules condense the creator's rulebook and his frame-by-frame study of a popular 2D-in-3D Shorts channel (19 videos, about 33,000 frames measured). The kit copies the style only: stories, scripts, characters and shots are always new.

## The look

- **Characters:** the locked bean-head renderer in the layer. A white head slightly wider than tall with no nose, a thick near-black brown brush outline (heavier at the bottom), a pear-shaped body with painted clothes, chunky dark limbs, small dark hands and shoe ovals. Eyes: tall dark ovals, dashes (bored, sleepy, blink), white rings (shock), half lids (angry, smug), chevrons (laugh). Thick arched brows that are always visible. Hats sit on the crown and never hide the brows; a moustache sits under where the nose would be; a beard starts below the mouth.
- **A new cast for every video.** Show a lineup still before the full build.
- **Faces stay pure white.** Cards are drawn unlit; the grade and scene light touch only the world.
- **Only the characters are 2D.** Coins, paper, smoke, sparkles, birds, lamps, signs, "!" marks and confetti are real 3D shapes with the ink outline.
- **The world:** dense, detailed sets built from simple shapes with painted canvas textures (planks, cobbles, plaster, tiles, stone). Every set needs real architecture (trim, beams, shutters), a textured ground with clutter, props in every corner, something alive (birds, smoke, water, crowds), haze and depth of field, and light that fits the story.
- **Colour:** bright overall, at least 4 hue families per frame (costumes, props, signs), neutral warmth. Night is a saturated readable blue, never dark grey. White flashes only for literal light, at most one per video.
- **Signs:** 3 to 6 in-world signs or labels per video that carry a joke or a fact. Abstract ideas become labelled physical props (a box labelled LAW). Auto-fit sign text so it never overflows its board.

## Something moves every frame: the 7 motion layers

Build a word-by-word action list first: every clause gets a story action and a camera move. Every shot stacks at least 4 of these, always A or D, plus F and G:

| Layer | What happens |
| --- | --- |
| A. Story action | The character does exactly what the narrator says, on that word. |
| B. Face | The expression changes every 0.3 to 0.8 s by meaning; eyes dart; blinks; the mouth flaps on quoted lines. |
| C. Body | Sway, weight shifts, fidgets, props in hand move. |
| D. Reactors | Others laugh, lean in, walk in, point, fall over. |
| E. Props and effects | Sparks, glints, pours, smoke, steam, glow-ups, paper flutter, impacts. |
| F. Living environment | Water, weather, flames, clocks, birds, smoke, twinkles, crowds. Always on. |
| G. Parallax | Foreground objects near the lens while the camera glides. |

- Something new starts about every second.
- No procedural wiggle instead of acting: no nods or hops pulsed on syllables.
- Never quantise motion coarser than 0.02 (the layer's `q2` helper).
- 3 or more characters on screen in at least a quarter of the frames.

## Camera: one continuous flight

- The camera moves on at least 83% of frames and never parks. A fast eased move (0.3 to 0.6 s) brings in each composition, then a slow drift with 1 to 3 degrees of roll. The layer adds a subtle handheld drift to every frame.
- A new composition at least every 2.2 s, made with camera moves, not cuts. At most 2 hard cuts per video, on a word onset.
- Transitions to rotate: moving dissolve, pull-back reveal from a macro detail, tilt-up reveal, follow the object, orbit, foreground wipe, push through a door or window, look-through iris, speed whip, cutaway dive into a mechanism.
- Alternate scale: macro, wide, face. Never two medium shots in a row. A typical head is small (about 7% of the frame width); save big close-ups for reactions and punchlines.
- No body-part-only frames, no hat-only frames, no over-zoom, never an empty set, never a camera through a wall or ceiling. Aim at the face (standing face height is about 1.6 to 1.9 m in the layer's units).
- 9:16 is narrow: at 2 to 4 m the visible half-width is only 0.4 to 0.9 m, so keep two-shots within about 0.5 to 0.7 m of the look point.

## Structure beats on screen

- Frame 0 is the hook happening, camera already moving fast, and a second visual beat (reveal, impact, glow, follow) by 2.5 s. Never an establishing shot.
- "You see," explanations stay physical: a mechanism tour, the hero demonstrating, metaphor props, a reenactment, or a dive into the thing described. Never a talking head.
- The ending is the biggest spectacle, then reaction faces or an ironic sign, then the cut about 0.3 s after the last word.

## Measured targets (median of the 19 studied videos)

| Metric | Target |
| --- | --- |
| Length | 40 to 65 s |
| Frames with any motion | 95% or more |
| Dead frames | 4.5% or less, longest dead stretch 0.7 s or less |
| Share of the frame moving | 30% or more |
| Composition change | every 2.2 s or less |
| Hard cuts | 2 or fewer |
| Narration speed | 3.6 to 3.8 words per second, pauses under 0.5 s |
| Music bed under the voice | about 20 dB |
| Sound effects | about 8 per 10 s, about 12 dB under the voice |
| Final loudness | -14 LUFS, true peak -2 dBTP |

In Subclip, check these with `get_timeline_contact_sheet` at short intervals and frames 0.1 s apart around every transition. The original measured them with a Python script on a preview render; that script is not part of this adaptation.

## Pre-delivery checklist

- [ ] A story with a person, a trick and a twist; the title passes the title test.
- [ ] The hook passes the triple hook and the visual hook rule.
- [ ] Every clause has a story action and a camera move.
- [ ] Every shot has 4 or more motion layers, including A or D, F and G.
- [ ] New cast approved; faces pure white; extras in a quarter of the frames.
- [ ] Only characters are 2D; no feet-only or hat-only frames.
- [ ] 4 or more hue families, bright, 3 to 6 signs.
- [ ] A still from the middle of every shot checked.
- [ ] Voice never clipped, music about 20 dB under, effects about 12 dB under, -14 LUFS.
- [ ] The ending is a spectacle plus a reaction or sign, cut about 0.3 s after the last word.
