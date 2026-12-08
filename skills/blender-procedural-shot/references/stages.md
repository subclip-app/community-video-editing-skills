# Stage by stage

What to settle in each stage, the questions to ask the stills, and the numbers our example used. Replace the placeholders in angle brackets with your own subject and place.

## Before stage 1: the plan

Write these down first, in `common.py`, as constants every stage imports:

- the clock: frame rate, frame count, and how the delivered video will play (24 fps as rendered, or faster for a short cut),
- the path: a curvature function or a list of sketched points (`CurvaturePath`), and the range of `s` the shot needs, plus margins before and after for what the camera sees,
- the speed: `s(t)` and `v(t)` (`SpeedProfile`, or a closed formula). Our ride: 5.5 m/s with a slow 0.3 m/s swell over 13 seconds,
- the subject's key sizes: wheel radius, wheelbase, gear teeth, leg lengths,
- the camera beats: time, back, side, height, lens,
- the sun direction in degrees.

A shot of 20 to 30 seconds is long. Plan the beats around what the camera reveals (inside, opening, close detail, wide end), not around the subject.

## s01: environment

- Surface the subject touches: a strip along the path, a little wider than the subject's track, with its own material (wet, dusty, snowy). Our path was 3.2 m wide.
- Everything else in path coordinates. Our basalt columns were hexagons of 0.5 m radius on a grid, heights from noise that rise towards the cliff side (`d < 0`) and fall towards the sea, bevelled tops, a few broken ones as rubble, grass in the gaps.
- Merge repeated parts into one mesh per material with the kit's `MeshBuilder` (our columns: 124,657 faces in one object, built in under 2 seconds).
- Seed every random choice.

Ask the stills: does the ground read at the right scale next to the subject? Does anything poke through the surface the subject touches? Is the near side busy enough to show speed?

## s02: sky, sea and light

- One sun, stated as azimuth and elevation. Our sun: 38 degrees azimuth, 5 degrees elevation, on the sea side ahead of the rider.
- A procedural sky with the sun matching the sun lamp's direction.
- Water: Blender's ocean modifier near the path, a flat far sea to the horizon, a few sea stacks for depth.
- Exposure and AgX with a look (we used AgX Punchy and exposure 0.3).

Ask the stills: is the sun where the brief says? Do the shadows fall away from the camera in the key beats? Is the horizon level?

## s03: the hero set piece

The element the shot is about: `<A FROZEN WAVE / A BRIDGE / A CANYON ARCH / A TUNNEL OF LIGHT / A STAGE>`.

- Model it as a 2D cross-section that changes with `s`, swept along the path. Our wave: an inner barrel radius and a spiral lip, a ceiling angle that grows into a full tube and then peels away between s = 66 and 84 m, a ragged end, 1,454 icicles under the lip and ceiling.
- Material detail that sells it: flow streaks along the sweep, thickness that varies, a translucent shader with absorption.
- Keep a function that answers "is the set piece overhead at s?" so the sound and the checks can use it.

Ask the stills: from inside, does it read as the thing it is? Is it clear where it opens? Does it cover the subject's path everywhere it should, and nowhere it should not?

## s04: the subject

`<VEHICLE / PRODUCT / CREATURE / MACHINE>`, at true size, part by part.

- Hierarchy of empties first, then meshes parented to them. Our bike: BikeRoot (position and heading on the path) > BikeLean (roll) > frame parts; Steer (its axis along the head tube) > fork, bar, grips, levers, FrontSpin > front wheel; RearSpin > rear wheel and cassette; Crank > chainring, arms > PedalL and PedalR; the chain as a link array along the real belt path around chainring, cog and jockey wheels.
- Every moving part has exactly one parameter: an angle or a distance.
- Store the numbers other stages need on the scene (`bpy.context.scene["bike"] = {"wheelbase": 1.19}` and so on): chain pitch radius, wheelbase, caster angle.

Ask the stills (close-ups from the side and from the front): are parts touching that should touch (tyre on ground, chain on teeth, pedal on crank)? Is anything floating or inside something else? Does it look like the real object at a glance?

## s05: a character, if any

- One continuous body mesh is better than stacked shapes; skin it to an armature with weights computed from distance to each bone.
- Clothes as regions of that body with their own materials, plus separate lofted pieces (helmet, backpack, shoes).
- IK locks with the kit: `add_lock` for each hand and foot, parented to the grip or pedal; `add_pole` for each knee and elbow, parented to the subject's lean so they ride along; `ik_chain`; then `fit_pole_angle` so the rest pose is unchanged (our worst fit: 0.63 mm).
- Small life: hips that rock with the pedal stroke, shoulders that counter, a head that stays steady.

Ask the stills: do the hands stay on the grips and the feet on the pedals at the top and the bottom of the stroke? Do the knees point forward? Does the body read as a person at a distance? (Ours read as a mannequin up close: no face, smooth clothes. Plan for a face, folds and seams if the camera comes close.)

## s06: animation

- Compute the whole shot first as arrays (one value per frame), then key every frame. Linear keys on every frame remove drift and surprise easing.
- From `s(t)`: position and heading from the path, wheel angles with `wheel_angle` and `steered_wheel_angle`, crank and chain with `geared_angle` and `chain_travel`, lean with `lean_from_curvature` (look 0.6 m ahead), steer with `steer_from_curvature` (look one wheelbase ahead). Our maxima: 9.7 degrees of lean and 3.8 degrees of steer.
- Camera: `follow_camera` with beats, `bank_roll` for an FPV feel, `fpv_jitter` for a little stick noise, `key_camera`. Our beats: 3.0 m back and 0.55 m high in the tunnel, rising to 10.5 m back and 4.6 m high as the arch opens, dropping to 2.6 m back and 0.6 m high behind the rear wheel, ending 17 m back and 5 m high.
- Write `motion.json` with `motion_export.export_motion` or your own loop: camera, sources, speeds, angles, distances, flags.
- Print a report: worst framing margin, closest approach to walls, maximum lean and steer, frames under the set piece.

Ask the stills: is the subject in frame at every beat? Does the camera ever enter a wall? Is the motion readable at the widest moment?

## s07: render setup

- Cycles for glass, water and low sun; EEVEE for fast previews and stylised looks.
- Samples and size from environment variables so one build serves both previews and finals (our example: `RES_PCT` and `SAMPLES`).
- Adaptive sampling, denoise, clamp indirect light, a few glossy and many transmission bounces for ice or glass, caustics off.
- Motion blur with a 180 degree shutter (`motion_blur_shutter = 0.5`).
- PNG output, 8 bit.

## After the stages

1. Stills review rounds (at least three).
2. `checks.py` with a JSON config for your object names. Fix until `"pass": true`.
3. The motion-check cut with `render_chunks.py --step 4`. Watch it twice: once for the camera, once for the subject.
4. Full frames, same command without `--step`.
5. Sound with `motion_sound.py`. Listen on headphones for panning that jumps and for layers that drown the subject.
6. Encode, check the file at one frame per second, then deliver to Subclip.
