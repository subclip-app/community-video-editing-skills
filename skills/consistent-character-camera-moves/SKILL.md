---
name: consistent-character-camera-moves
description: Samir's consistent character workflow for AI animation in a mid-century 2D style. Make one character sheet and one location sheet first, use them as references (not as opening frames), then shoot any of 30+ AI camera moves with a timed prompt per second, from Pendulum Swing and Vertical Arc to POV, FPV, crane, orbit and drone. Includes a story mode (one story told in 12 moves) and a render style step from INK. Use when someone wants a consistent character across shots, a character sheet prompt, a character turnaround sheet, a location sheet, AI camera movement prompts, mid-century modern or 1950s cartoon style animation, or a grid reel of camera moves.
---

# Consistent character camera moves

Three free guides by Samir, copied unchanged in [samir/](samir/), each as the PDF and its text:

- [mid-century-2d-animation-12-camera-moves.txt](samir/mid-century-2d-animation-12-camera-moves.txt): one character. Sheet prompts, prompt blocks and 12 moves: Vertical Arc, 180 Arc, FPV, POV, Backward Tracking, Pendulum Swing, Crane Down, 360 Arc, Selfie, Close-Up, Side Tracking, Drone.
- [mid-century-2d-animation-30-shots.txt](samir/mid-century-2d-animation-30-shots.txt): a couple. Male and female sheet prompts, one location sheet, 30 moves from Pendulum Swing to Symmetrical Walk-Away.
- [kindness-comes-full-circle-12-shots.txt](samir/kindness-comes-full-circle-12-shots.txt): story mode. One story in 12 moves with seven supporting characters, six locations and a master shot reference per shot. This guide was sponsored by a video model maker; we keep it as written and only credit the model by name.

## The rules that make it work

1. **Lock the character first.** One character sheet: a large portrait, five turnaround views, six expressions, five key poses, detail crops and a palette, on warm off-white paper. With a real person, the face is the identity anchor; with a made-up character, the sheet is.
2. **Lock the world second.** One location sheet with 8 panels of the same place, each built for a move type: wide establishing, frontal hero, low angle, a long corridor for tracking, a narrow passage for POV or FPV, an open plaza for orbits, a high angle for crane moves, an aerial view for drones.
3. **Sheets are references, not frames.** Never use a sheet as the opening frame. The prompt describes a new shot; the sheets only hold identity and world.
4. **Name the path, not just the move.** Every prompt gives a lens, the camera path in seconds and the action in seconds. The guides' timing: 0 to 2 s establish, 2 to 7 s the main move and action, 7 to 10 s a clear payoff.
5. **Keep the blocks.** References, Duration and Aspect (10 s, 4:3), Scene, Camera, Action, Environment, Style, Sound (diegetic only, no music), Negative rules (no cuts, no identity drift, no CGI look).
6. **If it drifts, simplify the action** before you change the style.

## Pick a move

Match the move to a location panel:

| Location panel | Moves |
| --- | --- |
| Long corridor or colonnade | Pendulum Swing, Side Tracking, Backward Tracking, Diagonal Tracking Walk |
| Narrow passage | FPV, POV, Push-Through Doorway Reveal |
| Open plaza | 360 Orbit, 180 Arc, Backward Orbit, Overhead Spiral, Two-Shot |
| High angle or staircase | Crane Down, Vertical Arc, Tilt Up, Following Down the Stairs |
| Aerial view | Drone |
| Close on the face | Close-Up, Selfie, Joined Hands Detail |

The full prompts are in the guides. Copy one whole, or keep its CAMERA lines and swap in the creator's own scene and action.

## Story mode

To tell one story instead of showing a catalog, follow the 12-shot guide: setup in shots 1 and 2, the middle in shots 3 to 9, the turn and payoff in 10 to 12. Make a sheet for every recurring character and one location reference per place, then one master shot reference image per shot. The master reference shows the key moment of the shot, not its first or last frame.

## Render style step (from INK)

INK's reel ([DgVYvlkT9sx](https://www.instagram.com/reels/DgVYvlkT9sx/)) shows a way to set the look before any sheet exists. No prompts were shared; this is our summary of its six steps:

1. Start from a piece of 2D concept art for the character.
2. Give a language model a still from a film with the look you want and ask it to describe the render style as a short list (in the reel: a 3D animated feature film look, long stylized proportions, soft studio light on white, pencil strokes on 3D, linen and denim textures).
3. Apply that style list to the concept art to get the character in the new look.
4. Do the same for every character, with the same style list.
5. Do the same for every set or location.
6. Give all of them to the video model together as image references for each shot.

Use it as step 0 when the creator wants a look other than mid-century 2D: the style list replaces the STYLE block in Samir's sheet prompts.

## Grid reel like his

His reels show 12 moves at once: a 3 by 4 grid of 4:3 clips on a white grid paper page, a label under each tile, the title on top and the character and location sheets at the bottom, 1080 by 1920.

## Reference

- The examples start with his three full grids, then our own free tests: [examples/test-pendulum-swing-threejs.mp4](examples/test-pendulum-swing-threejs.mp4) and [examples/test-crane-down-threejs.mp4](examples/test-crane-down-threejs.mp4), two moves blocked in three.js on a mid-century colonnade by the sea, no AI model. The pendulum matches prompt 06 of the 12-move guide: hidden behind a pillar at 0 s, revealed at 1 s, hidden again at 3.6 s, in view from 5 s.
- Our Seedance 2.6 Flash tests with one character sheet and one location sheet as the only references (5 s, 4:3, 720p): [examples/test-seedance-pendulum-swing.mp4](examples/test-seedance-pendulum-swing.mp4), [examples/test-seedance-push-in.mp4](examples/test-seedance-push-in.mp4) and [examples/test-seedance-reverse-tracking.mp4](examples/test-seedance-reverse-tracking.mp4). The astronomer keeps her face, round glasses, bob, mustard coat, teal scarf and satchel in all three. The pendulum hides her behind a pillar at 0 s and again near 3 s and ends with her turning to the lens; the push in lands on her face as the first star appears. Misses: she carries a rolled map, not the brass telescope, and the reverse tracking walks a flat path in afternoon light instead of climbing the stairs at dusk.
- Then every move as its own tile, cut from the grids at native size, and INK's full reel.
- Related skills: [seedance-camera-moves](../seedance-camera-moves/) (six live action moves with Blender blocking) and [camera-angle-prompts-guide](../camera-angle-prompts-guide/) (44 camera angles).

## In Subclip

Read [SUBCLIP.md](SUBCLIP.md).

Original guides by Samir ([@ahmadiesamir](https://www.instagram.com/ahmadiesamir/)) from his reels https://www.instagram.com/reels/DhINjOLRFr2/, https://www.instagram.com/reels/DhNR9_CO-G8/ and https://www.instagram.com/reels/Dge7afVN-vD/. License not stated, copied unchanged with credit. Render style step after INK's reel https://www.instagram.com/reels/DgVYvlkT9sx/ (@ink.industries_), in our own words.
