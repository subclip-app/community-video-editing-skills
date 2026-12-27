# Block the camera in Subclip, then shoot it

Written by Subclip, not by the creators. Their guides in [diana/](diana/), [melika/](melika/) and [yuichiro/](yuichiro/) are unchanged. They build the blockout in Blender; in Subclip it is a three.js scene in a Remotion layer, so nothing has to be installed.

## 1. Plan the shot by the second

Ask for the story, the length (Seedance takes up to 15 s per shot in their guides) and the format (9:16 or 16:9). Write a timing table like Diana's: one row per beat with the time range, where the camera is, what it sees and how it moves. Write the lens in mm for each space. Show the table and agree on it before building.

## 2. Build the grey blockout as a three.js layer

1. `create_project` (or use the creator's project) with the shot's canvas.
2. Write one Remotion component with `ThreeCanvas` from `@remotion/three`. Read the `subclip-remotion-layer` skill first. Rules that matter here:
   - Create a `THREE.PerspectiveCamera` once, pass it as the canvas `camera`, and set its position, `lookAt` and `fov` from `useCurrentFrame()` on every render. No `useFrame()`.
   - Lens to field of view: `fov = 2 * atan(18 / lensMm)` on the long side of the frame (a 36 mm sensor, Blender's default fit).
   - Cones and spheres for people, boxes for objects, flat grey plus a few flat colours. A small nose or marker shows where a head faces.
   - When the camera travels with something (a train, a car), write the path in that object's own space and add its offset each frame.
   - To fly through a window or door, build the wall from panels around a real opening, with double-sided material.
   - A seconds counter and the current lens as a small readout, switchable with a prop.
3. `validate_runtime_layer_source`, then `add_runtime_layer` (`kind: "remotion"`, full frame).
4. `view_frame` at every beat in the table. Correct the path in plain words and patch the source with `read_layer_source` and `edit_layer_source`. Expect a few rounds.

A finished example to start from: [references/threejs-dolly-zoom-layer.md](references/threejs-dolly-zoom-layer.md) (Melika's dolly zoom, with a `rig` mode that draws the camera, its frustum and its path from the side).

## 3. Export the motion reference

Turn the readout off for the model's copy, then `export_video` with `startTime` and `endTime` for just the shot, and poll `get_export_status`. Keep a second export with the counter on for the creator to review. Bring the clean file into the project with `import_external_media` (`addToTimeline: false`).

## 4. Make the references (the look)

The blockout gives motion only. Make the first frame, the person (an original face), the outfit and any product as images. Offer the creator's own Codex CLI first for images; otherwise `generate_ai_media` with the image model the creator picks (Diana used Seedream 5.0). Write the product's real size into the prompt. Look at each image before using it.

## 5. Shoot it with the blockout as `@video1`

1. `list_ai_models` and pick a video model that takes a reference video (`acceptedInputs` includes `video`). Diana used Seedance 2.5, Melika Seedance 2.6, Yuichiro Seedance 2.5; HVM Lab used HappyWan Prime. Use the newest Seedance in the catalog unless the creator names another, and say which.
2. Write the prompt with Diana's skeleton: SCENE CONTEXT, ACTIVE REFERENCES (images first, then `@video1` as CAMERA PATH AND TIMING MASTER ONLY whose grey shapes never appear, and what each grey shape stands for), FORMAT MODE, CAMERA in the same seconds as the table, ACTION for every second, LIGHTING, OUTPUT SETTINGS, POSITIVE LOCKS. Write what you want, not what you don't.
3. `estimate_ai_generation` with the exact duration, resolution, audio and the reference video. Tell the creator the quote and wait for a yes.
4. `generate_ai_media` with `sourceAssets`: the images with `role: "reference"` in order, then the blockout with `role: "reference"` last. Keep the operation ID and check `get_ai_operation`; never resubmit a slow job.

## 6. Check and edit

`import_ai_operation_to_timeline`, then `view_frame` at each beat of the table. Compare with the blockout: same route, same arrival times, no grey shapes. If slow motion breaks a continuous move, split it into 2 or 3 shots and cut on camera motion, as Diana advises. For the reel, stack the blockout and the result (blockout on top, result below) with a short label on each. Effects come from the video model; music with `generate_music`, about 12 to 15 dB under the effects. Export when the creator asks.
