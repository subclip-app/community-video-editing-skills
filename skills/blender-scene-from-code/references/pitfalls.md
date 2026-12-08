# Pitfalls

Each item says where it comes from. **Tested** means we reproduced it on Blender 5.3.0, macOS, Apple M2, headless, while writing this skill. **Reported** means the credited making-of pages say so and we did not reproduce it.

## Blender versions

- **EEVEE has two names. Tested.** `BLENDER_EEVEE_NEXT` is rejected on 5.3 with a `TypeError`. It was the name in 4.2 to 4.5. Try both in a loop.
- **You cannot list engines or view transforms from the type. Tested.** Reading the enum items of `render.engine` returned only EEVEE although Cycles could be set, and the view transform list returned `NONE`. Do not test for a value before using it. Assign inside `try` and fall back.
- **Actions have no `fcurves` list in Blender 5. Tested.** `action.fcurves` is gone; curves live under layers, strips and channel bags. Code that walks every curve to set linear interpolation breaks. Set `bpy.context.preferences.edit.keyframe_new_interpolation_type = "LINEAR"` before inserting keys, which works on every version, and read animated values back with `scene.frame_set()` when you need to check them.
- **Principled BSDF socket names changed in 4.0.** `Emission` became `Emission Color`, `Specular` became `Specular IOR Level`, and so on. Look sockets up by name with a fallback list and never by index.
- **The glTF exporter's options move between versions.** Print `bpy.ops.export_scene.gltf.get_rna_type().properties` when a name is refused.

## Background mode

- **A script error does not fail the command. Tested.** `blender -b --python-expr "raise RuntimeError('x')"` exits with code 0. Add `--python-exit-code 1`, and check that the output file was really written.
- **No window means no viewport operators.** Anything that needs a 3D view, a region or a mouse position fails or does nothing. Build meshes with bmesh and `bpy.data`, link objects to collections yourself, and rotate objects by setting `rotation_euler`. The example uses three operators only: load factory settings, save the file, and render.
- **Start empty. Tested.** `read_factory_settings(use_empty=True)` gives a scene with no cube, no light and no world. Make the world yourself or the background is black.
- **Selection still works. Tested.** `obj.select_set(True)` in a loop is what the GLB export uses to pick the hero collection and the cameras.
- **Matrices are stale until the scene updates.** After moving a parent, call `scene.frame_set()` or `view_layer.update()` before reading `matrix_world`. `animate.py` sets the frame before measuring the focus distance for this reason.

## Cameras and cuts

- **A marker camera beats `scene.camera`. Tested.** After binding cameras to timeline markers, a test that set `scene.camera` to another camera still rendered through the marker's camera. Clear the markers, or keep your own choice in step with them as `render.py` does.
- **Euler flips smear the frame. Tested.** We orbited a camera past the point where its yaw wraps. With plain `to_euler()` the keys jumped 345 degrees between two frames, `check_cameras.py` reported it, and the frame rendered with motion blur was a smear of the whole scene. With `to_euler("XYZ", previous_rotation)` the check passed and the frame was clean. The Fable of Clawd page reports the same glitch in a finished shot.
- **Leave a spare frame at a cut. Tested.** With motion blur on, an object that jumps to a new place on the first frame of a shot rendered as a ghost stretched between the two places. Keying the old place one frame past the end of shot one, the new place one frame before the start of shot two, and starting shot two a frame later gave a clean frame. The source gives each shot its own block of frame numbers for this reason. Our example needs no spare frames because nothing jumps at its cuts, but each camera is still keyed one frame past each end.
- **Clip distances.** The default near clip of 10 cm cuts the front off anything close. The kit sets 1 cm.
- **Small subjects have thin focus.** At desk scale an f/2.8 lens holds a few millimetres sharp. The Flower project gives the estimate: depth of field is about `2 * N * 0.015 mm * (distance / focal length)^2`. Raise the f-stop for close-ups and focus on the part that matters.

## Speed

- **The first Cycles GPU render on a machine can sit for minutes. Tested.** Our first Cycles frame on Metal took 326 seconds while the kernels compiled, with the process at 0 percent CPU. The next frames took 0.3 seconds. It is not a hang. Do a one-frame warm-up before timing anything.
- **Do not animate `hide_render` per shot. Partly tested.** The source reports renders about five times slower because the scene was rebuilt on every frame, and parks unused objects far away instead. In our small scene (Cycles, persistent data, ten frames) keying `hide_render` on one object cost about 30 percent more per frame (0.45 s against 0.34 s), while moving the same object 50 m away cost nothing measurable (0.36 s). The direction matches; expect the gap to grow with scene size.
- **One browser start per screen frame is slow. Tested.** `capture_screen.py` took 3 minutes 40 seconds for 145 frames. It is fine for a short clip and needs nothing installed. For a long film drive one open page with a browser automation library and call `render(t)` in a loop.
- **Seven builders at once froze the source's computer. Reported.** It dropped to two. Blender, a browser and a renderer each want the whole GPU.

## Colour and light

- **Hex colours need converting. Tested by construction.** Material inputs are linear. Assigning sRGB numbers directly gives pale, wrong colours.
- **Too much light shifts colour under AgX. Tested.** Our first stills had a salmon desk and a pale cube with a 260 W key light. At 90 W both looked like their colours. The source reports orange turning pink and gives the rule: lower the light, do not change the colour.
- **Light power is in watts and falls off with distance squared.** A lamp that looks right at 30 cm is invisible at 3 m. Area lights of 20 to 100 W suit a desk-sized set; a room needs hundreds.
- **An emissive bulb barely lights its surroundings in EEVEE.** Put a real light where the bulb is, as the example lamp does.

## Files and paths

- **Paths in a `.blend` are absolute by default.** Before moving a scene to another machine, make them relative and keep textures beside the file.
- **Image sequences need exact numbering. Tested.** The screen frames are `00000.png` onward with no gaps, and file number equals scene frame. Set `frame_start` and `frame_offset` on the image user so frame 0 shows file 0. The source notes that a screen with missing frames renders pink.
- **Relative output paths resolve against the folder you ran from**, not the script's folder. The example turns every path into an absolute one first.
- **Odd pixel sizes break the encoder. Tested.** 34 percent of 1280 x 720 is 435 x 245, and H.264 with `yuv420p` refused it until padded. Use 25, 50 or 100 percent, or sizes you have checked are even.

## Units and scale

- **Metres, true size.** A scene built 100 times too big renders, but depth of field, light falloff, clip distances and soft shadow sizes are all wrong, and a `.glb` arrives at a strange size.
- **Build meshes at final size.** The kit scales vertices, not objects, so object scale stays 1 except where scale is the animation (the hopping cube).

## glTF

- **Scene mode still made one clip per object. Tested.** `export_animation_mode="SCENE"` alone wrote five clips. Adding `export_anim_scene_split_object=False` gave one clip named `Scene` that moves all five animated nodes.
- **An image sequence exports as one picture. Tested.** The file has one image: the frame the scene was on at export.
- **Light and material animation is dropped. Tested.** The lamp's energy keys are not in the file; the clip holds only node transforms.
