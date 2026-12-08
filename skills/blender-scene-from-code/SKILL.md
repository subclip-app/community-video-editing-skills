---
name: blender-scene-from-code
description: Build and animate a Blender scene entirely from Python scripts run headless, check it on stills, then deliver it as a rendered clip or as a .glb for Subclip's 3D layer. Use for a 3D set, product stage, desk or room shot, a screen inside a 3D scene, or any Blender shot that must be reproducible from the command line with no hand modelling.
---

# Blender scene from code

A 3D shot made this way has no hand-arranged scene file. One script creates every object from numbers, a second writes every camera move and every moving part, and a shot list in JSON is the clock they share. To change the film you change a number and run the scripts again. That is what lets an agent work on it: render a few small stills, look at them, edit the numbers, repeat.

This skill needs a shell and a Blender install, so it is for coding agents (Claude Code, Codex, Cursor) working beside Subclip. The scripts in [references/example](references/example/README.md) are a small working scene to copy from. Subclip itself never runs them: it receives the result, either a video file or a `.glb`.

## When to use it

| The request | Use |
| --- | --- |
| A phone, laptop, tablet or watch showing the creator's media, turning or orbiting | Subclip's native 3D layer with a bundled device (`list_3d_models`, `add_3d_layer`). No Blender needed. |
| A simple 3D scene that must stay editable as code inside the timeline | A Three.js scene in a runtime layer (see the `threejs-3d-scenes` community skill). |
| A real set: a room, a desk, a product stage, props, lights with soft shadows, depth of field, several camera shots | This skill. |
| A creator already has a Blender scene open and wants it inspected or rendered through the interface | The `blender-to-subclip` community skill. |
| Organic sculpting, a character with a face, cloth, hair | Not this skill. Code builds boxes, cylinders, lathes and scattered scans well. It does not sculpt. Ask for a model file instead. |

Ask before starting if any of these is unknown: aspect ratio and frame rate (match the Subclip project), length, what must be readable on screen, and whether the result should be a finished clip or an editable 3D layer.

## The method

1. **Everything is code.** `build_scene.py` makes every mesh, material and light from numbers. `animate.py` makes every camera and keyframe. Never save a scene you arranged by hand, and never fix a still by nudging an object in the interface: fix the number.
2. **One clock.** The only time unit is film seconds, and `frame = round(seconds * fps)`. One file ([shots.json](references/example/shots.json)) holds the frame rate, the size, the length, every shot with its start and end, and the times of events. The scene, the screen content, the cuts and later the sound all read it. Change one shot length there and the film moves with it.
3. **Every moving thing is a function of time.** `lid_angle(t)`, `token_pose(t)`, `camera_state(shot, t)`. No simulation state, no "play from the start". Any frame can be rendered alone, in any order, on any machine.
4. **Bake every frame.** Write a key on every frame for every animated value, with linear interpolation. It costs little and removes drift, surprise easing and anything that depends on the frames before.
5. **A screen is a web page with `render(t)`.** If a display in the scene shows an app, a chart or text, draw it as an HTML page whose one entry point takes film seconds and draws that moment with no timers and no randomness. Capture it once per frame and use the pictures as an image sequence that glows on the screen mesh.
6. **Small helpers, real sizes.** A short kit of functions (material, box, cylinder, panel, pivot, light, camera, aim) is enough for a set. Build in metres at true size, so lenses, depth of field and light falloff behave like a photograph. Give every random choice a seed.
7. **Look before you spend.** Stills at low size and low samples, then a contact sheet of every shot, then a low-size animation, then the full render. Never the other way round.

Points 1 to 5 and 7 are the method of Riley Brown's films credited at the end. The wording, the kit and the example scene here are our own.

## Work loop

Run from the folder that holds the scripts. `blender` means the Blender binary (on macOS it is inside the app at `Contents/MacOS/Blender`). Arguments after the lone `--` go to the script.

```text
blender -b --factory-startup -P build_scene.py -- --plan shots.json --out work/scene.blend --screen work/screen
blender -b work/scene.blend -P animate.py -- --plan shots.json --out work/anim.blend
blender -b work/anim.blend -P check_cameras.py -- --plan shots.json
blender -b work/anim.blend -P render.py -- --plan shots.json --out work/stills --times 0.2,1.5,2.6,3.5,4.9,5.8 --scale 50 --samples 16
```

1. **Plan.** Write the shot list first: shots of 2 to 5 seconds, one idea each, each with a lens, a start and end camera position and an aim point. If other agents will build parts (a screen page, a second set), write the contract before splitting the work: canvas size, the `render(t)` entry point, object names, the units and where the origin is. Run at most two heavy builders at once on one computer.
2. **Build.** Start from an empty scene, not the startup file. Name every object. Put the things a shot needs into named collections (`hero`, `set`, `lights`, `cameras`).
3. **Animate.** One camera per shot, keyed only inside its shot. Bind each camera to a timeline marker so a plain animation render cuts too.
4. **Check without rendering.** `check_cameras.py` reads the baked keys and reports any one-frame jump in camera rotation or position.
5. **Render stills and look at them.** See the next section. This step is not optional.
6. **Render the preview animation** at about a third of the size and 8 samples, assemble it, and check it moves.
7. **Final render**, then deliver by one of the two routes below.

## Verification: look at the pictures

A script that exits without an error proves nothing about the picture. Before any long render:

1. Render at least three stills per shot (first, middle, last frame) at 25 to 50 percent size and low samples. Add stills at every event time (a lid opening, a jump, a light switching on) and one just before and after each cut.
2. Tile them into a contact sheet and open the image. Read it, do not assume it.

   ```text
   ffmpeg -pattern_type glob -i 'work/stills/*.png' -vf "scale=640:-1,tile=3x2" -frames:v 1 work/sheet.png
   ```

3. Check each still for:
   - **Scale.** Props look their real size next to each other. A mug is 9 cm tall, a desk 74 cm.
   - **Framing.** The subject is whole and inside the frame at both ends of the move. Nothing important touches an edge. Leave room where a title will go.
   - **Light.** The subject is readable, nothing is flat white or solid black, and strong colours still look like themselves. If a saturated colour turns pale under a bright light, lower the light. Do not repaint the object.
   - **Clipping.** The camera is not inside a wall or a prop. Objects do not pass through each other. Things that touch really touch: check every contact on a still.
   - **Screens and pictures.** Upright, not mirrored, showing the frame that belongs to that film second.
   - **Motion.** Things that should move are in a different place in neighbouring stills. `render.py` prints a `DIFF` number for each pair of stills; a value near zero means nothing changed.
   - **Focus.** With depth of field on, the subject is sharp. Small objects close to the lens have a few millimetres of focus: raise the f-stop.
4. Fix the numbers, rebuild, render the same stills again. Repeat until the sheet is right.
5. Only then render the low-size animation, and confirm every frame differs from the one before (the commands are in the example README).
6. Say in your report which images you looked at and what you changed because of them. Do not claim a check you did not run.

## Engines

| | EEVEE | Cycles |
| --- | --- | --- |
| What it is | Real-time style renderer | Path tracer |
| Speed | Well under a second for a small frame on a laptop | Seconds to minutes a frame |
| Use it for | Previews, stylised work, motion design, anything needed today | Photoreal light: window light, soft shadows, glass, a screen that lights the keys |
| Watch for | Light leaks, weaker reflections, less accurate soft shadows | Noise at low samples, long renders, a silent fall back to CPU |

Develop the scene in EEVEE even when the final is Cycles, then re-tune the lights once in Cycles. Details, starting settings, GPU selection, render farms and the ffmpeg commands are in [references/rendering.md](references/rendering.md).

## Deliver, route A: a rendered clip

Render the frames, assemble them, import the file.

```text
blender -b work/anim.blend -P render.py -- --plan shots.json --out work/frames --range 0,6 --scale 100 --samples 64
ffmpeg -framerate 24 -start_number 0 -i work/frames/%05d.png -c:v libx264 -pix_fmt yuv420p -crf 16 work/shot.mp4
```

In Subclip: read `subclip-video-editor` with `read_subclip_skill`, call `get_project_outline`, then `import_external_media` with the project ID, the absolute path of the MP4 and a `startTime`. Check the result with `view_current_frame` at the start, middle and end. Lighting, depth of field and the animated screen are all in the picture. Changes to the 3D scene mean a new render.

## Deliver, route B: a .glb for Subclip's 3D layer

Export the hero objects, their baked animation and the shot cameras as one binary glTF. Subclip renders it itself, so the creator can still move the model, change the camera, retime the clip and add keyframes.

```text
blender -b work/anim.blend -P export_glb.py -- --plan shots.json --out work/desk.glb
python3 check_glb.py work/desk.glb
```

Then, with `subclip-3d-mockup` loaded: `inspect_3d_glb` with the absolute path to confirm the clip and cameras, `add_glb_3d_layer` to import, and `cameraCuts` to recreate the shot changes, because Blender's marker camera switching does not export. The shot list already has the cut times in seconds. Export only the hero collection: Subclip scales the longest side to 2 units, so a whole room would leave the subject tiny.

What does not travel in a `.glb`: lights and their animation, Cycles or EEVEE shading, procedural textures, depth of field, animated focal length, and the moving screen (glTF keeps one picture per texture). Full list and settings in [references/glb-for-subclip.md](references/glb-for-subclip.md). Choose route A when the look depends on any of those.

## Pitfalls

The ones we hit while testing on Blender 5.3 are in [references/pitfalls.md](references/pitfalls.md). The short list:

- API names change between versions. Never assume: try, catch, fall back, and print what was chosen.
- Do not use operators that need a window (viewport, selection clicks, area overrides). Use `bpy.data` and bmesh.
- A camera bound to a timeline marker overrides `scene.camera` on every frame change.
- Keep camera rotation continuous. A flip in the Euler angles smears the whole frame under motion blur.
- When objects jump at a cut, leave a spare frame between shots and bake one frame past each end.
- Do not switch objects on and off per shot with `hide_render`. Park them far away instead.
- Pick even pixel sizes. A percentage scale can give an odd width that the H.264 encoder refuses.
- Check the device line before a Cycles render. A CPU fallback is silent and slow.

## Assets, licences and credits

- Build shapes in code. For scanned textures, skies and plants use CC0 sources such as Poly Haven, or files the creator owns. Keep a list of every outside file with its source and licence in the project, and keep any credit line a licence asks for.
- Do not reproduce a company's logo, product design, app interface, mascot or character, or a typeface you have no licence for. Make a plain laptop, an invented app, your own toy.
- Sound follows the same rule: CC0 or licensed for the creator. In Subclip, use its own sound and music tools.
- The example scene here uses no outside files at all.

## Inspired by

This skill teaches a method shown in public by Riley Brown, in films made with Claude Fable 5.2:

- [The Edge: Claude Fable 5.2](https://v2.video/riley/the-edge-claude-fable-5-2) on v2.video (the original title uses a long dash). A 59 second film where the room is a Blender scene written in Python and the laptop screen is a web page. Its write-up names the ideas this skill is built on: everything is code, one clock, the screen as a pure function of time, bake every frame, and "Look before you spend."
- [The Fable of Clawd, how the film was made](https://claude.ai/artifact/BkA6dzdGMx796WymCFpRyZ). Its making-of page is the source of several rules repeated here with credit: a camera rotation that stays continuous, no per-shot `hide_render`, a spare frame at each cut for motion blur, lowering a light instead of changing a colour, a written contract before splitting work, and its Cycles settings as a starting point.
- [The Fable of the Flower](https://v2.video/riley/the-fable-of-the-flower) on v2.video. Each shot as one function of time, a stills review of every contact between objects, and the depth of field arithmetic for small subjects.

Those projects state no licence, so nothing was copied from them: no code, no text beyond the short quotes marked as such, no textures, sounds, characters or branding. Every script and every sentence in this folder was written for this skill, and the example scene is our own. We tested the claims we could on Blender 5.3 and say in [references/pitfalls.md](references/pitfalls.md) which ones we confirmed and which are reported by the source. Prior art that works differently is listed in the [README](README.md).

Written for Subclip. Method inspired by [The Edge: Claude Fable 5.2](https://v2.video/riley/the-edge-claude-fable-5-2) and [The Fable of Clawd](https://claude.ai/artifact/BkA6dzdGMx796WymCFpRyZ) by Riley Brown, credited here as the source of the method. No code or assets copied.
