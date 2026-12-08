# Example: a bike ride under a frozen wave

Our test of the method, built by Claude from Python only in Blender 5.3. No downloaded models, textures, skies or sounds, and no image or video model. The brief we tested was posted by m0h ([@exploraX_](https://x.com/exploraX_)) on X ([post](https://x.com/exploraX_/status/2130214793344594311), [brief](https://x.com/exploraX_/status/2130215274997538882)).

- Result: [bike-ride-ice-wave.mp4](../../examples/bike-ride-ice-wave.mp4) (20 s, with sound; motion-check cut) and the [contact sheet](../../examples/bike-ride-ice-wave-contact-sheet.jpg).
- Finished scene: [bike-ride-ice-wave.blend](https://subclipweb.subclip.app/downloads/blender/bike-ride-ice-wave.blend) (12 MB, saved with Blender 5.3, opens in the shot camera at frame 237).

## Files

| File | Stage |
| --- | --- |
| `common.py` | Clock (24 fps, 720 frames), sizes (29 inch wheel radius 0.368 m, 32/14 gearing, 36 knobs per tyre turn), the ride path from a curvature function on the kit's `CurvaturePath`, the speed `s(t)` (5.5 m/s with a slow swell). |
| `s01_terrain.py` | Wet path, bevelled hexagonal basalt columns on the cliff side and the causeway, rubble, grass. |
| `s02_sea_sky.py` | Ocean modifier near the path, a far sea, sea stacks, sky and a low sun (38 degrees azimuth, 5 degrees elevation). |
| `s03_ice_wave.py` | The frozen wave: a swept barrel cross-section with a spiral lip that peels away, a ragged end, flow streaks in the shader, 1,454 icicles. |
| `s04_bike.py` | A hardtail 29er part by part: frame, fork, stem, bar, grips, levers, spoked wheels with knobby tyres, rotors and calipers, chainring, 12-speed cassette, a 102 link chain on the real belt path, derailleur with jockey wheels, cranks and pedals. |
| `s05_rider.py` | One continuous body surface skinned to an armature, clothing regions, helmet, glasses, backpack, and IK locks (feet to pedals, hands to grips) with the kit's `ik_locks`. |
| `s06_animation.py` | Wheels, cranks, chain and pedals from distance (kit `rolling`), lean and steer from curvature, rider sway with the pedal stroke, the FPV camera in four beats (kit `camera_beats`), the framing and clearance report, `motion.json`. |
| `s07_render_setup.py` | Cycles, AgX Punchy, motion blur with a 180 degree shutter. Size and samples from `RES_PCT` (default 50) and `SAMPLES` (default 20); the brief's final is 100 and 48. |
| `checks.json` | Config for the kit's `checks.py`: framing of the rider and bike, rear wheel slip, four IK locks, feet on pedals, camera clearance to the basalt, four close-ups at frames 400 to 406. |
| `sound_mix.py` | Six layers from `motion.json` with the kit's `motion_sound`: tyres, chain, wind, rock whoosh, ice events with a cave reverb, sea wash. Mastered to -16 LUFS. |

## Run it

From the `references` folder:

```text
blender -b --factory-startup -P kit/shot_build.py -- --stages-dir example-ice-wave-ride --out work/scene.blend
blender -b work/scene.blend -P kit/checks.py -- example-ice-wave-ride/checks.json --stills work/checks/closeup
python3 kit/render_chunks.py --blend work/scene.blend --frames 1-720 --step 4 --out work/frames
python3 example-ice-wave-ride/sound_mix.py --motion work/motion.json --speed 1.5 --out work/sound_20s.wav
```

For the final look, build with `RES_PCT=100 SAMPLES=48` in the environment, then render without `--step`.

## Baked GLB for Subclip

The [glb-bake](glb-bake/) folder turns the finished scene into one lit `.glb`: static scenery in 25 m chunks with Cycles light baked into textures, the sky as a 4K dome, the bike, rider and FPV camera as live animation. Run from this folder on a saved `work.blend` of the scene (each script writes next to itself):

```text
blender -b work.blend -P glb-bake/prep.py                 # 11 s: chunks, UVs, bake images, dome, sea disc
blender -b glb-bake/prepped.blend -P glb-bake/bake.py     # 33 min on an M2 GPU, 128 samples, resumable
blender -b work.blend -P glb-bake/sky_pano.py             # 18 s: 4096x2048 sky panorama
blender -b --factory-startup -P glb-bake/post.py          # 6.5 min: bakes to emissive textures
blender -b --factory-startup -P glb-bake/dome_tex.py      # 49 s: sky dome texture
blender -b glb-bake/prepped.blend -P glb-bake/export.py   # 9 s: rig to keys, Draco export
python3 glb-bake/patch_glb.py glb-bake/bike_scene_baked_raw.glb work/bike_scene_baked.glb
```

Our result: 12.5 MB, about 938k triangles, 26 baked JPEG textures; Subclip rendered the 30 s shot at 720p in 23.5 s. The `.glb` has no sound: place the WAV from `sound_mix.py` under the 3D layer on the Subclip timeline.

## Our numbers

| | |
| --- | --- |
| Build | 15 s for all seven stages (the animation stage and its per-frame report take 10 s) |
| Geometry | 124,657 basalt column faces, 58,460 wave faces, 31,498 body faces |
| Checks | slip 0.016 mm per frame, IK gaps 0.03 to 0.17 mm, foot drift under 0.06 mm, worst framing margin 0.157 (frame 432), closest camera to rock 0.75 m, 347 frames under the ice |
| Motion | maximum lean 9.7 degrees, maximum steer 3.8 degrees |
| Motion-check cut | 180 frames, 960x540, Cycles 20 samples, Apple M2 Metal: 31 minutes, 7 to 14 s a frame, slowest in the tunnel |
| Full frames | not rendered; about 2.1 hours at 960x540 on the M2 |
| Sound | 20.0 s at -16.0 LUFS, peak -1.0 dBFS; 51 drips, 5 creaks, 3 groans, 3 cracks under the ice |

## What is weak

- The rider reads as a mannequin up close: no face, smooth clothes without folds or seams.
- The flow streaks in the ice repeat a little too regularly.
- The sunset is cooler and less orange than the brief asked.
- Only the motion-check cut exists; the 1080p, 48 sample final was not rendered.
