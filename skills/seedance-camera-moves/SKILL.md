---
name: seedance-camera-moves
description: Six camera moves for AI video by Andy Han, with the exact Seedance prompts behind each shot: tilt, pan, dolly in, tracking shot, orbit shot and pull back. Each prompt spells out where the camera starts, how it travels, when it arrives and what it reveals, with an optional Blender blocking step to plan the move first. Use when someone wants cinematic camera movements in AI video, Seedance prompts, a dolly shot, tracking shot, pan shot, tilt shot, orbit shot or pull back, or wants to block a camera move in Blender before generating.
---

# Seedance camera moves

Andy Han's free guide "6 Camera Moves", copied unchanged in [andyhan/](andyhan/): the original PDF and its text. Each move has a short story, a character portrait prompt and a full video prompt.

## The one rule

A camera term is only a name tag. Every prompt must say where the camera starts, how it travels, when it arrives and what it finds there. That is what the CAMERA section of each prompt does. Keep the headings: SCENE CONTEXT, ACTIVE REFERENCES, FIRST FRAME / BLOCKING, FORMAT MODE, OPTICS, CAMERA, ACTION, PERFORMANCE, PHYSICS, LIGHTING, AUDIO, STYLE, POSITIVE LOCKS.

## Pick a move

- **Tilt**: the camera stays put and looks up or down. Start on a detail that raises a question, end on the face that answers it. Prompt 1.
- **Pan**: the camera stays put and turns sideways. Keep the reveal out of frame until the second half of the turn. Prompt 2.
- **Dolly in**: the camera travels toward someone. Start with noise and people, end on the one person who is not part of it. Prompt 3.
- **Tracking**: the camera runs alongside someone at their speed. Keep the background rushing past. Prompt 4.
- **Orbit**: the camera circles someone. Start behind them and hide something in front. Prompt 5.
- **Pull back**: the camera travels away. Start on a happy face, let the wider view show what they do not know yet. Prompt 6.

The full prompts and the portrait prompts are in [andyhan/6-camera-moves-guide.txt](andyhan/6-camera-moves-guide.txt). Copy a prompt whole, or keep its CAMERA, OPTICS and FORMAT MODE sections and swap in the creator's own scene.

## Run it

1. Make the character first with the matching portrait prompt (pages 8 and 9 of the guide). It becomes `@image1` in the video prompt.
2. Optional: block the move in Blender with gray stand-ins and a camera path, so the start, travel, arrival and timing are clear before you spend credits. Write what you see into the CAMERA section in seconds.
3. Generate the shot with his settings: 5 seconds, 16:9, 720p, the portrait as an image reference.
4. Check the last two seconds: the face or reveal the POSITIVE LOCKS promise must be there.

## Reference

Our own test, made in Subclip: [examples/test-orbit-seedance.mp4](examples/test-orbit-seedance.mp4), an orbit shot on a new story (a boy at a snowy bus stop, the circle reveals the puppy inside his parka). One text to video shot with Seedance 2.6 Flash, 5 s, 16:9, 720p with audio, no portrait reference. The full prompt, with every heading of his structure, is in [examples/test-orbit-prompt.txt](examples/test-orbit-prompt.txt). The camera starts behind him at 0 s, passes his side at 2 s and arrives in front at 4 s, as the CAMERA section asks.

For more moves (pendulum swing, vertical arc, FPV, drone and others) with one character kept the same through character and location sheets, see the `consistent-character-camera-moves` skill.

## In Subclip

Read [SUBCLIP.md](SUBCLIP.md). Subclip runs Seedance and image models directly, so the portrait, the shot and the edit happen in one project.

Original guide: "6 Camera Moves" by Andy Han ([@andyhan.ai](https://www.instagram.com/andyhan.ai/)), from his reel https://www.instagram.com/reels/DhPe7qlxyEE/. License not stated, copied unchanged with credit.
