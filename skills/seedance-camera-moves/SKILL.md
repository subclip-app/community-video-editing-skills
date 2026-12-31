---
name: seedance-camera-moves
description: Camera moves for AI video with the exact Seedance prompts behind each shot. Andy Han's 12 moves (tilt, pan, dolly in, tracking, orbit, pull back, whip pan, tilt down, follow, slide, crane up, push through), each blocked in Blender first, and Simone Ferretti's 10 car chase moves with the lens for each (drone dive, wheel cam, top-down, orbit, push-in, whip pan, car to car, dolly zoom, chase cam, free fall). Every prompt spells out where the camera starts, how it travels, when it arrives and what it reveals. Use when someone wants cinematic camera movements in AI video, Seedance prompts, a dolly shot, tracking shot, whip pan, crane shot, dolly zoom, FPV drone dive, a car chase, or wants to block a camera move in 3D before generating.
---

# Seedance camera moves

Two free guides, copied unchanged:

- [andyhan/](andyhan/): Andy Han's "12 Camera Moves" (text here, PDF in [examples/andyhan/](examples/andyhan/)) and his earlier "6 Camera Moves" (the same text as moves 1 to 6 of the 12 move guide). Each move has a short story, a portrait prompt and a full video prompt.
- [sferro21/](sferro21/): Simone Ferretti's "10 Epic Camera Moves" (text here, PDF in [examples/sferro21/](examples/sferro21/)), one car chase at sunrise shot ten ways. Each move has a "when to use it" line, a context block you rewrite and a camera block you keep, with the lens in mm.

## The one rule

A camera term is only a name tag. Every prompt must say where the camera starts, how it travels, when it arrives and what it finds there. In Andy's prompts that is the CAMERA section; keep the headings: SCENE CONTEXT, ACTIVE REFERENCES, FIRST FRAME / BLOCKING, FORMAT MODE, OPTICS, CAMERA, ACTION, PERFORMANCE, PHYSICS, LIGHTING, AUDIO, STYLE, POSITIVE LOCKS. In Simone's guide it is the block under "THE CAMERA MOVE": copy it as it is and write your own scene in the context block.

## Pick a move

Andy Han, people and small stories (prompts in [andyhan/12-camera-moves-guide.txt](andyhan/12-camera-moves-guide.txt)):

- **Tilt** (1): the camera stays put and looks up. Start on a detail, end on the face.
- **Pan** (2): the camera stays put and turns sideways. Keep the reveal out of frame until the second half of the turn.
- **Dolly in** (3): the camera travels toward someone. Start with noise and people, end on one face.
- **Tracking** (4): the camera runs alongside someone at their speed.
- **Orbit** (5): the camera circles someone. Hide something in front, then come around to it.
- **Pull back** (6): the camera travels away. The wider view shows what they do not know yet.
- **Whip pan** (7): the camera snaps sideways so fast the picture blurs. Let the character look first, then whip with their eyes.
- **Tilt down** (8): the angle drops from the faces to the detail that changes the story.
- **Follow** (9): the camera walks behind someone. Keep the face hidden, then let them turn around.
- **Slide** (10): the camera moves sideways in a straight line. Let something close, like a wall, cross the frame, and reveal what is behind it.
- **Crane up** (11): the camera rises straight up. Start so close we cannot tell where we are, then let the height explain it. His note: the prompt asks for a camera roll, Seedance gave a straight rise; the guide has a replacement CAMERA line for the rise.
- **Push through** (12): the camera travels through a window or doorway. Show one story from outside and correct it inside.

Simone Ferretti, vehicles and action (prompts in [sferro21/10-epic-camera-moves-guide.txt](sferro21/10-epic-camera-moves-guide.txt)):

| Move | Lens | When to use it |
| --- | --- | --- |
| Drone dive | 24 mm | Open the scene: from the landscape straight to the hero |
| Wheel cam | 25 mm | Make speed physical, lens just above the road |
| Top-down | 21 mm | Show who is ahead and how close the other one is |
| Orbit | 25 mm | The hero moment, the threat in the background |
| Push-in | 32 mm | From the action to the face through the windshield |
| Whip pan | 28 mm | Reveal the threat without a cut |
| Car to car | 28 mm | Hunter and hunted in one unbroken move |
| Dolly zoom | 46 to 24 mm | Dread: the danger keeps its size while the world bends |
| Chase cam | 21 mm | Put the viewer in the next car, reacting late |
| Free fall | 24 mm | The ending: the car flies over the lens and falls |

Copy a prompt whole, or keep its camera part (Andy: CAMERA, OPTICS and FORMAT MODE; Simone: the camera block) and swap in the creator's own scene.

## Run it

1. For Andy's moves, make the character first with the matching portrait prompt (pages 14 and 15 of the 12 move guide). It becomes `@image1`; moves 7 to 12 use a second person as `@image2`.
2. Optional: block the move in 3D with grey stand-ins and a camera path, so start, travel, arrival and timing are clear before you spend credits. Both creators show Blender. The `camera-blocking-previs` skill builds the same grey blockout as a three.js layer inside Subclip and uses its render as the video model's camera reference.
3. Generate with their settings. Andy: 16:9, 720p, 5 seconds (6 seconds for moves 11 and 12), portraits as image references, and for moves 7 to 12 he set bitrate to High. Simone lists no settings; his reel cuts 16:9 shots of about 2 to 6 seconds each.
4. Check the last two seconds: the face or reveal the prompt promises must be there.

## Reference

Our own test, made in Subclip: [examples/test-orbit-seedance.mp4](examples/test-orbit-seedance.mp4), an orbit shot on a new story (a boy at a snowy bus stop, the circle reveals the puppy inside his parka). One text to video shot with Seedance 2.6 Flash, 5 s, 16:9, 720p with audio, no portrait reference. The full prompt is in [examples/test-orbit-prompt.txt](examples/test-orbit-prompt.txt).

From the creators' reels: each of Andy's 12 moves as the Blender blocking and as the Seedance shot, his second reel in full ([examples/andyhan-full-reel-part-2-moves-7-to-12.mp4](examples/andyhan-full-reel-part-2-moves-7-to-12.mp4)), each of Simone's 10 moves with his camera map, and his reel in full ([examples/sferro21-full-reel-10-car-camera-moves.mp4](examples/sferro21-full-reel-10-car-camera-moves.mp4)).

For more moves (pendulum swing, vertical arc, FPV, drone and others) with one character kept the same through character and location sheets, see the `consistent-character-camera-moves` skill.

## In Subclip

Read [SUBCLIP.md](SUBCLIP.md). Subclip runs Seedance and image models directly, so the portrait, the shot and the edit happen in one project.

Original guides: "12 Camera Moves" and "6 Camera Moves" by Andy Han ([@andyhan.ai](https://www.instagram.com/andyhan.ai/)), from his reels https://www.instagram.com/reels/DhPe7qlxyEE/ and https://www.instagram.com/reels/DhWCNiXRO2Y/; "10 Epic Camera Moves" by Simone Ferretti ([@sferro21](https://www.instagram.com/sferro21/)), from his reel https://www.instagram.com/reels/DhQq6zvs2JE/. License not stated, copied unchanged with credit.
