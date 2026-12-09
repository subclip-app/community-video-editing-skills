---
name: blender-procedural-shot
description: Build a complete procedural 3D shot in Blender from Python, in stages (environment, sky and light, hero set piece, a moving subject with correct mechanics, an optional rigged rider or driver with IK locks, path animation and camera beats, render setup), prove it with stills and a numeric check script, render a resumable motion-check cut before the full frames, synthesise the sound from the scene's own motion data, and bring the result into Subclip as a clip or a .glb. Use for any one-shot 3D sequence made entirely from code: a vehicle on a road, a board or ski run, a flythrough, a train, a boat, a machine, a product reveal, a ride POV.
---

# Procedural Blender shots from code

One continuous 3D shot, built only from Python that runs inside Blender. No downloaded models, textures, skies or sounds, and no image or video model. Every object comes from numbers, every motion comes from one clock, and the whole scene rebuilds from code in seconds, so an agent can look at a still, change a number and try again.

The method works for any subject that moves through a place: a mountain bike under a frozen wave (our worked example), a car on a coastal road, a train on a viaduct, a drone through a canyon, a sneaker on a turntable. You swap three things (the place, the subject and the path) and keep the rest.

This skill needs a shell and a local Blender install (we used Blender 5.3), so it is for coding agents such as Claude Code, Codex or Cursor working beside Subclip. Subclip never runs the scripts; it receives a finished clip or a `.glb`.

## When to use it

| The request | Use |
| --- | --- |
| A long, continuous shot of a subject moving through a built place, where contact matters (wheels, feet, hands, tracks) | This skill. |
| A phone, laptop or watch showing the creator's media | Subclip's native 3D layer with a bundled device (`list_3d_models`, `add_3d_layer`). No Blender needed. |
| A set with several cut shots (a desk, a room, a product stage) | The `blender-scene-from-code` community skill. |
| A creator who already has a scene open and wants it driven by hand through an MCP | The `blender-to-subclip` community skill. |
| A light 3D motion that must stay editable on the timeline | Route B below: export a `.glb` and use `add_glb_3d_layer`, or a Three.js runtime layer (`threejs-3d-scenes`). |

Ask before you start if any of these is unknown: the subject, the place, the length and frame rate, the aspect ratio of the Subclip project, the render budget (minutes per frame you can afford), and whether the result must be a photoreal render or a lighter real-time layer.

## The staged method

The scene is a folder of stage scripts, `s01_*.py` to `s07_*.py`, each with a `build()` function. [references/kit/shot_build.py](references/kit/shot_build.py) runs them in order in an empty scene and saves the `.blend`. Shared numbers (sizes, the path, the clock) live in one `common.py` that every stage imports. Replace the placeholders in angle brackets.

1. **Environment** (`s01_environment`). The ground of `<PLACE>`: terrain, the surface the subject touches (`<ROAD / TRAIL / TRACK / WATER>`), set dressing scattered with a seed. Build it in path coordinates (distance along the path `s`, sideways offset `d`, height `z`), so "rocks on the left, open sea on the right" survives every change to the path.
2. **Sky, sea and light** (`s02_sky_light`). World sky, one sun with its direction stated in degrees (`<SUN_AZIMUTH>`, `<SUN_ELEVATION>`), water or atmosphere, distant shapes for depth. A low sun and cool shadows read as late afternoon; a high sun flattens everything.
3. **Hero set piece** (`s03_set_piece`). The one element people remember: `<A FROZEN WAVE / A BRIDGE / A CANYON ARCH / A NEON TUNNEL / A STAGE>`. Model it as a cross-section swept along the path, so it always fits the route.
4. **The subject** (`s04_subject`). `<VEHICLE / PRODUCT / CREATURE / MACHINE>` built part by part at true size, with every moving part as a named pivot (an empty at the axle, the hinge, the crank). The hierarchy decides the mechanics: root (path position and heading) > lean or bank > body > steering > wheels, gears, pistons.
5. **A character, if any** (`s05_character`). A rider, driver or operator with an armature. Hands and feet are held by IK locks: an empty at each hand and foot, parented to the grip, pedal, stirrup or lever, with a pole for each knee and elbow. Fit the pole angle so the rest pose is unchanged.
6. **Animation** (`s06_animation`). Everything follows from one function, distance travelled `s(t)`. Wheels turn by `s / radius`, gears by their tooth ratio, a balancing vehicle leans by `tan(phi) = v^2 k / g` from the path's own curvature `k`, the bars steer by `tan(delta) = wheelbase x k`, a train or plane banks by the same law with a cap. The camera is written as beats in the subject's path coordinates (how far back, how far to the side, how high, which lens) and keyed on every frame. This stage also writes `motion.json` for the sound.
7. **Render setup** (`s07_render`). Engine, samples, denoise, colour (AgX), motion blur with a 180 degree shutter, output size. Low settings while you work, full settings for the final.

Then verify, render and add sound, in this order: stills review rounds, the numeric check, the motion-check cut, the full render, the sound. Details for each stage, with the questions to settle and the numbers we used, are in [references/stages.md](references/stages.md).

## The kit

Reusable modules in [references/kit](references/kit/README.md). Copy the folder next to your stages; nothing in it is specific to bikes.

| Module | What it gives you |
| --- | --- |
| `shot_build.py` | Runs `sNN_*.py` stages in order in an empty scene, prints a report per stage, saves the `.blend`. |
| `path_curve.py` | An arc-length path from a curvature function or from sketched points: position, heading, curvature, path-to-world and back; `SpeedProfile` for `s(t)` and `v(t)`. |
| `rolling.py` | Rolling without slip, steered wheels, gearing, chain travel, lean, banking and steer from curvature, gait phase for legs. |
| `ik_locks.py` | Lock empties, poles, IK chains, pole angle fitting, lock gap measurement. |
| `camera_beats.py` | Hermite camera beats in path coordinates, orbit beats for turntables, FPV banking and jitter, keying with quaternions so the camera never flips. |
| `mesh_kit.py` | Mesh builder that merges many parts into one object, tubes, lathes, boxes, sprockets, node materials, seeded noise. |
| `checks.py` | Frame-by-frame numbers from a JSON config: framing margins, rolling slip, IK gaps, drift of a foot on a pedal, camera clearance; renders close-ups. |
| `render_frames.py`, `render_chunks.py` | Chunked, resumable render in fresh Blender processes, with GPU selection and a time estimate. |
| `motion_export.py`, `motion_sound.py` | Per-frame motion data from the scene, and layers of synthesised sound driven by it, mastered to a loudness target. |
| `export_glb.py` | The subject, its baked animation and the shot camera as one `.glb` for Subclip. |

The worked example in [references/example-ice-wave-ride](references/example-ice-wave-ride/README.md) uses every module.

## Work loop

Run from the project folder. `blender` is the Blender binary (on macOS, `/Applications/Blender.app/Contents/MacOS/Blender`).

```text
blender -b --factory-startup -P kit/shot_build.py -- --stages-dir stages --out work/scene.blend
blender -b work/scene.blend -P kit/checks.py -- stages/checks.json --stills work/checks/closeup
python3 kit/render_chunks.py --blend work/scene.blend --frames 1-720 --step 4     # motion-check cut
python3 kit/render_chunks.py --blend work/scene.blend --frames 1-720              # fill in the rest
python3 stages/sound_mix.py --motion work/motion.json --speed 1.5 --out work/sound.wav
```

The sound script needs Python 3 with numpy and scipy (outside Blender). Rebuilding the whole example takes about 15 seconds on an Apple M2; work stage by stage with `--only 1,2` while you shape one part.

## Verify before you spend

A script that runs without errors proves nothing about the picture. Two kinds of proof, both required.

**Stills review rounds.** After each stage, render 4 to 8 small stills (25 to 50 percent size, 8 to 16 samples) at the moments that matter: the first frame, each camera beat, the closest pass to a wall, the widest view, the last frame. Look at every image and write down what is wrong before you change anything: scale, framing, light, intersections, contacts, colours. Fix the numbers, rebuild, render the same stills again. Three rounds is normal. Never fix a still by moving an object by hand in the interface.

**The numeric check.** [checks.py](references/kit/checks.py) steps through every frame and reports worst values against limits from a JSON file:

- framing margin: the subject's bounding box against the frame edge (0 = touching, negative = cut off),
- rolling slip: wheel angle times radius against distance travelled, in millimetres per frame,
- IK gaps: the end of each limb against its lock,
- drift: a foot measured in the pedal's own frame, which must not move,
- camera clearance: the camera's nearest distance to rock, walls or ice.

It prints one `CHECKS` line of JSON with `"pass": true` or the list of failures, and renders side close-ups of the contacts. In our run: slip 0.016 mm per frame, IK gaps under 0.17 mm, foot drift under 0.06 mm, the subject never left the frame (worst margin 0.157 at frame 432), the camera never closer than 0.75 m to the rock.

## Render: motion-check cut first

1. **Motion-check cut.** Render every 4th frame (`--step 4`) at half size and low samples, play it at a quarter of the frame rate (for 24 fps, 6 fps; for a 20 second delivery of a 30 second shot, 9 fps). It shows the camera path, the pacing, the light changes and any pop, for a quarter of the cost.
2. **Full frames.** Run the same command without `--step`: frames already on disk are skipped, so the motion-check frames are reused.
3. **Chunks.** `render_chunks.py` runs about 30 frames per fresh Blender process, because one long animation render slowly leaks memory, and writes each frame atomically, so you can stop it and run the same command again at any time.

Our numbers: 180 frames of the motion-check cut at 960x540, Cycles 20 samples with denoise, Apple M2 GPU: 31 minutes, 7 to 14 seconds a frame (the tunnel frames are the slowest). The full 720 frames at that size are about 2.1 hours. The original brief asked for 1920x1080 at 48 samples; its author reported about 10.5 hours.

Encode the PNG sequence at the delivery frame rate with any H.264 encoder and add the WAV as AAC, then check the file at one frame per second before you import it.

## Sound from the motion data

The animation stage writes `motion.json`: per frame, the camera position, rotation and lens, the positions of sound sources (axles, the crank, a point on the sea) and any numbers the stages know (speed, wheel angular speed, crank angle, distance to rock, a flag for "under the ice"). [motion_sound.py](references/kit/motion_sound.py) turns those into layers:

| Layer | Driven by |
| --- | --- |
| rolling | tread or knob impacts at the real rate (wheel revolutions per second x knobs), plus surface hiss rising with speed squared |
| periodic | teeth or engine firings per revolution of an angle, swelling with each stroke |
| wind | camera speed and height |
| whoosh | camera distance to a wall or rock |
| ambience | sea, river or crowd, muffled while something blocks it |
| events | drips, creaks, groans, cracks, clanks, only while a flag is on, through a synthetic reverb |

Every source is panned to where it sits in the frame, from that frame's camera and lens. `master()` normalises to a loudness target (-16 LUFS in the example) and holds peaks under -1 dBFS. If the delivered video plays faster than the render rate (720 frames at 36 fps instead of 24), pass `--speed 1.5` and every rate is scaled to match.

## Deliver to Subclip

Read `subclip-video-editor` with `read_subclip_skill` and start with `get_project_outline` on the creator's project.

**Route A: the rendered clip.** `import_external_media` with the project ID, the absolute path of the MP4 and a `startTime`. Check it with `view_frame` at the start, the middle and the end. Light, glass, motion blur and the synthesised sound are all in the file. Any change to the scene means a new render.

**Route B: a .glb for a lighter, real-time version.** When the creator wants to move the camera, retime the move or keep editing in Subclip, and photoreal light is not essential:

```text
blender -b work/scene.blend -P kit/export_glb.py -- --out work/shot.glb --collections <Subject>,<Character> --camera <ShotCam>
```

Then `inspect_3d_glb` with the absolute path (it lists the clip, the cameras and the size), `add_glb_3d_layer` to import it with `durationSeconds` set to the clip length (the default is 6 seconds; for a faster delivery pass `animation: { mode: "all", playbackRate: 1.5 }` and the shorter length), `cameraSource` set to the exported camera for the planned move (or `"subclip"` to orbit by hand), and `verify_3d_layer_setup` plus `view_frame` at the first frame and at each beat. Export only the subject and the character: Subclip scales the longest side of the file to 2 units, so a whole landscape would leave the subject tiny. Our example exported to a 0.9 MB `.glb` with one 30 second clip, a skinned rider and the animated FPV camera, and `inspect_3d_glb` accepted it. Lights, Cycles materials, the ocean, depth of field and motion blur do not travel in glTF; light the layer with a Subclip lighting preset, or bake the light into textures (see the next section).

Add titles, captions or music on the Subclip timeline as usual, and export with `export_video` when the creator asks.

## Blender render vs GLB in Subclip

We exported the whole example scene (ice, cliffs, sea, bike, rider, FPV camera) as a `.glb` and played it in a Subclip 3D layer, twice.

**First, a plain export.** Bake constraints and IK to keys (12.9 s), apply modifiers and decimate 832k to 405k triangles (3.8 s), turn the 27 node materials into plain glTF PBR colours (under 0.1 s), export one embedded `.glb` with the camera (3.5 s, 19.65 MB). The motion and framing matched Cycles, but the look did not: direct sun only, hard dark shadows, the ice a flat pale shell, a flat sky colour, one colour per material.

**Then a baked export.** Baking means Cycles renders the light that falls on each static surface (bounce light, soft shadows, the procedural detail, reflections and refraction) into image textures once, and the `.glb` carries those images. Subclip then only has to draw textured triangles, so it looks lit without doing any path tracing. Scripts: [references/example-ice-wave-ride/glb-bake](references/example-ice-wave-ride/glb-bake/).

1. **Prepare** (`prep.py`, 11 s). Sample the camera on every frame, apply the ocean (frozen at frame 360) and the ice subdivision, decimate the ice, cut the static scenery into 25 m chunks along the path, give every chunk its own UV map and an empty bake image (2048 px for rock, ice and sea, 1024x2048 for the path), and add a sky dome and a far-sea disc.
2. **Bake in Cycles** (`bake.py`, 33 min on the M2 GPU, 128 samples). Combined bake of each chunk from the FPV camera about 10 m before the chunk starts, so view-dependent reflections and refraction are taken from where the viewer will be: rock 12.2 min, ice 14.3 min, path 5.3 min, ocean, sea disc and dome 1.3 min. The bike and rider are hidden: they stay live.
3. **Sky panorama** (`sky_pano.py`, 18 s). Render the procedural sky alone as a 4096x2048 equirectangular image.
4. **Convert the textures** (`post.py`, 6.5 min; `dome_tex.py`, 49 s for the sky). Subclip draws custom GLBs with Neutral tone mapping, so each display-referred bake is inverted through that curve and shipped as an emissive texture at strength 2: what reaches the screen matches the Cycles AgX pixel.
5. **Export** (`export.py`, 9 s). Bake the rig to keys, put the textures on the chunks, key the dome and the sea disc to follow the camera, export with Draco and JPEG textures. Then `patch_glb.py` makes the baked materials emissive only (black base, no specular, double sided, the ice slightly see-through).

The result: one 12.5 MB `.glb`, about 938k triangles, 26 baked JPEG textures and a 4K sky dome inside the file. About 41 minutes from the `.blend` to the `.glb`, nearly all of it the Cycles bake. Subclip rendered the 30 second shot to a 720p MP4 in 23.5 s on the same Mac.

| | Blender Cycles (M2, 960x540, 20 samples) | Baked GLB in Subclip |
| --- | --- | --- |
| Prepare | nothing | about 41 min, once (33 min of it the Cycles bake) |
| One frame | 10.36 s on average (7.7 s open, 13.2 s under ice) | well under a second |
| 30 s shot | about 2.1 hours for 720 frames | 23.5 s for a 720p MP4 |

What baking fixed: the light and soft shadows, the glassy look of the ice, the wet path, the sky. What it cannot fix, because a bake is frozen: view-dependent effects (the reflections on the wet path do not shift as the camera moves, and the ice refraction is frozen per chunk), the ocean does not move, there is no motion blur, the rider casts no shadow (the bike and rider are live and unlit by the bake), and the lens stays at 16 mm instead of the animated zoom. Re-bake when the scenery changes; the bike, the rider and the camera can change freely.

### Before you export as GLB

- **Sound.** A GLB carries no audio. Keep the sound as a separate WAV (or render it from Blender's sequencer or speakers as its own file), place it on the Subclip timeline under the 3D layer, and check that it lines up at the start and the end.
- **Frame rate.** Export the GLB animation and the WAV at the same frame rate as the Subclip project (24 fps here), or the timing drifts.
- **Rig.** Bake constraints, IK and drivers to keyframes before you export, or the rig does not move.
- **Modifiers.** Apply Ocean, Subdivision and Geometry Nodes modifiers. Animated modifiers become static.
- **Materials.** Procedural node materials do not carry over. Bake them, and the lighting, to textures, or everything turns into flat colours.
- **Sky.** The procedural sky does not export. Render it as a panorama and use it on a sky dome or as the background.
- **Camera.** Include the camera in the export. Lens (focal length) animation is not kept, only one field of view.
- **Size.** Keep the GLB small: Draco compression, decimate detail the camera never sees, sensible texture sizes. Very large scenes are slow in the cloud renderer and can exceed the cloud credit estimate (the render then stops and charges nothing).
- **Motion blur.** There is none in real time, so avoid very fast pans if that matters.

**Why the GLB has no sound.** glTF and GLB carry geometry, materials, animation and cameras, but no audio: there is only an unratified draft audio extension, and Blender's glTF exporter does not export sound. Keep the sound as a separate WAV made from the motion data (`sound_mix.py`) and place it on the Subclip timeline under the 3D layer. It lines up because both follow the same 24 fps timeline; for a faster delivery, render the WAV with the same `--speed` as the layer's `playbackRate`.

Use the plain GLB for fast previews, layout and timing; bake it when the GLB itself is the deliverable; render in Blender (route A) when you need moving water, motion blur or reflections that follow the camera.

## Use cases

Each starter is one message to the agent. The last column says which stages change; everything else in the kit stays.

| Idea | Starter prompt | What changes |
| --- | --- | --- |
| Car or motorbike on a coastal road | "Build a 20 s shot of a red hatchback on a cliff road at sunset, from code in Blender: four wheels with no slip, body roll from the curves, a chase camera that swings out to a wide shot." | Subject builder (four wheels, suspension roll instead of lean), path, environment. |
| Skateboard or snowboard run | "A snowboarder carves down a groomed slope, one FPV shot, board edges biting into each turn, rider rigged with feet locked to the bindings." | Subject (board, no wheels), character IK to bindings, lean from curvature, terrain. |
| Drone flythrough of a canyon | "One continuous drone flight through a red sandstone canyon at golden hour, skimming the walls, ending on a wide reveal of a river bend." | No subject: the path is the camera's own route, set piece is the canyon, whoosh from wall distance. |
| Train crossing a bridge | "A steam train crosses a stone viaduct over a valley; wheels and rods turn with the distance, carriages follow the lead with a lag, camera tracks alongside." | Subject (bogies, coupling rods), `heading_follow` for carriages, bank from curvature, bridge set piece. |
| Product reveal | "A sneaker on a turntable in a soft studio, then the camera moves from the sole to the laces; 12 s, clean white light." | Subject builder (lathe and lofts), `orbit_camera` beats instead of a path, environment is a studio sweep. |
| Architecture or real-estate walkthrough | "Walk through a two-room loft from the door to the window at eye height, slow, with light through the window." | Environment is the building, no subject, camera path through rooms, clearance check against walls. |
| Robot or machine with moving parts | "A robotic arm picks a box from a conveyor and places it on a pallet, gears and pistons driven from one angle." | Subject is the machine, `geared_angle` and piston maths, no path, camera beats around it. |
| Horse or animal on a trail | "A low-poly horse trots along a forest trail; legs plant on the ground with no sliding, camera at shoulder height." | Subject with a simple leg rig, `foot_phase` for stance and swing, IK locks to ground contacts. |
| Rollercoaster ride POV | "First-person ride on a wooden rollercoaster through a loop and a drop, banking in the turns, 25 s." | Path with height (`from_points` with `heights`), bank from curvature, camera on the car. |
| Boat through waves | "A small fishing boat pushes through grey swell at dawn, pitching and rolling with the waves, camera on the stern." | Ocean as the environment, subject pitch and roll sampled from the wave height under its hull. |
| Space shuttle launch | "A shuttle lifts off a pad at night, camera rises with it, then holds as it arcs away; smoke as particles." | Vertical path with acceleration in `SpeedProfile`, set piece is the pad, events layer for rumble and cracks. |
| Data center or factory conveyor | "Glide along a factory line where boxes ride a conveyor and robot arms stamp them in rhythm." | Belt offset from distance (`chain_travel`), repeated machines with phase offsets, periodic sound layer. |

## Open the scene yourself

Our finished example is a download: [bike-ride-ice-wave.blend](https://subclipweb.subclip.app/downloads/blender/bike-ride-ice-wave.blend) (12 MB, compressed, saved with Blender 5.3). It opens in the shot camera at frame 237, in Rendered mode, with overlays off. Use Blender 5.3 or newer.

- **Look through the shot camera.** On a Mac without a numpad: View > Cameras > Active Camera, or the backtick key (`) for the view pie menu, then View Camera. Or turn on Blender > Settings > Input > Emulate Numpad and press 0 on the top row.
- **Shading.** Press Z for the shading pie. Solid shows grey clay, which is normal. Material Preview uses Blender's own test light, so the ice looks green and grainy; that is expected and not the real look. Rendered shows the real sunset and the glassy ice; it sharpens over 30 to 60 seconds and inside the tunnel is the slowest. Turn the Overlays button off to hide the grid and the camera frame.
- **Good frames.** 1 (the tunnel entrance), 237 (under the arch), 345 (low skim by the rock), 717 (the wide end). The left and right arrow keys step one frame. Do not press play in Rendered mode: every frame restarts the path tracer.
- **Agent control.** Install and enable the Blender MCP add-on and start its server (it needs Edit > Preferences > System > Allow Online Access), so your agent can switch views and frames for you. Simulated clicks that do not move the real mouse do not work in Blender.

Paste these in Blender's Scripting tab (Text > New, paste, Run Script).

Camera preview at one frame:

```python
import bpy
FRAME = 237
bpy.context.scene.frame_set(FRAME)
for area in bpy.context.screen.areas:
    if area.type == "VIEW_3D":
        space = area.spaces.active
        space.region_3d.view_perspective = "CAMERA"
        space.shading.type = "RENDERED"
        space.overlay.show_overlays = False
```

Fast preview while you look around:

```python
import bpy
sc = bpy.context.scene
sc.cycles.preview_samples = 16          # viewport samples in Rendered mode
sc.cycles.use_preview_denoising = True
# Or a much faster, less accurate look: sc.render.engine = "BLENDER_EEVEE"
# Or switch the viewport to Material Preview (Z, then Material Preview).
```

Final render settings (what the original brief asked for):

```python
import bpy
sc = bpy.context.scene
sc.render.engine = "CYCLES"
sc.render.resolution_x, sc.render.resolution_y = 1920, 1080
sc.render.resolution_percentage = 100
sc.cycles.samples = 48
sc.cycles.use_denoising = True
sc.render.use_motion_blur = True
sc.render.motion_blur_shutter = 0.5     # 180 degree shutter
```

Motion-check cut (every 4th frame, chunked and resumable), from a terminal in the folder that holds the kit, after saving the file:

```text
python3 kit/render_chunks.py --blend bike-ride-ice-wave.blend --frames 1-720 --step 4 --out work/frames
```

Rebuild the whole scene from code instead of opening the download:

```text
blender -b --factory-startup -P kit/shot_build.py -- --stages-dir example-ice-wave-ride --out work/scene.blend
```

In the original run folder the same two steps were called `build.py` and `run_render.py`; the kit versions take arguments instead of fixed paths.

## The worked example: a ride under a frozen wave

Our own test of the method, built by Claude from Python only. A hardtail mountain bike with every part modelled (frame tubes, fork, stem, bar, grips, levers, spoked wheels with knobby tyres, disc rotors and calipers, chainring, 12-speed cassette, a chain of 102 real links, derailleur, cranks and pedals) rides a wet path through a tunnel under a translucent ice wave with icicles, past bevelled hexagonal basalt columns, out onto a causeway beside the sea with sea stacks, under a low sun. One FPV camera move in four beats: low behind the rider in the tunnel, rise and pull back as the arch opens, drop behind the rear wheel, wide pull-back. 720 frames at 24 fps, 32/14 gearing, IK-locked rider, six synthesised sound layers at -16 LUFS.

What we rendered is the motion-check cut only: every 4th frame, 960x540, Cycles 20 samples, played at 9 fps for 20 seconds with the sound re-timed to match. Everything in the brief was met except: the rider reads as a mannequin (blank face, smooth clothes), the ice streaks look a little regular, the sunset is less orange than asked, and the full-frame render was not run (about 2.1 hours at 960x540 on an M2 GPU). Files, numbers and the stage-by-stage notes are in [references/example-ice-wave-ride](references/example-ice-wave-ride/README.md).

Reference: [examples/bike-ride-ice-wave.mp4](examples/bike-ride-ice-wave.mp4) (20 seconds, with sound), the [contact sheet](examples/bike-ride-ice-wave-contact-sheet.jpg), the [rig check close-up](examples/rig-check-side-frame-400.jpg), the [drivetrain close-up](examples/drivetrain-closeup.jpg) and the [scene file](https://subclipweb.subclip.app/downloads/blender/bike-ride-ice-wave.blend).

## Pitfalls

- Blender API names change between versions. Print what you set; try, catch and fall back (the kit does this for engines, GPU backends and glTF options).
- Key the camera rotation as quaternions. Euler angles can flip by 360 degrees between frames and smear the frame under motion blur.
- Derive every rotating part from distance, never from time with a guessed speed. One source of truth is what makes the numeric check pass.
- Smooth curvature before you lean or steer from it, and look ahead a little (0.6 m for the lean, one wheelbase for the steer), or the subject reacts late.
- A camera that follows in path coordinates can pass through walls on tight bends. Check clearance every frame, not on a few stills.
- Big merged meshes (thousands of columns or rocks) are fast; thousands of separate objects are slow to build and to render. Use one builder per material group.
- Check the GPU line printed by the renderer. A silent fall back to the CPU is many times slower.
- Material Preview lies about glass and water. Judge the look only in Rendered mode or in a real render.

## Credits

Written for Subclip by the Subclip community skills authors. The scripts, text and media in this folder are our own.

The shot that inspired it was posted by **m0h** ([@exploraX_](https://x.com/exploraX_)) on X on December 8, 2026: a man riding a bicycle on a cliff path under a frozen breaking wave, one FPV shot, "no stock assets, no AI video. just code" ([his post](https://x.com/exploraX_/status/2130214793344594311)). He shared his detailed production brief [in a reply](https://x.com/exploraX_/status/2130215274997538882): a fully modelled mountain bike where nothing slides, an IK-locked rider, a translucent ice wave tunnel with icicles, hexagonal basalt columns, a wet reflective path, an ocean with sea stacks, a low sun, one continuous camera move in four beats, staged build scripts, a motion-check render first, chunked resumable rendering and a sound design synthesised from the motion data. He reported about 3,600 lines of Python and 10.5 hours of Cycles rendering on his MacBook. We ran his brief to test it, then generalised the method; his text is not copied here, so read it in his post.
