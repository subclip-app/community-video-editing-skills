# Example: a desk scene in three shots

A small, complete scene built only from code: a desk, a plain laptop whose lid opens and whose screen is a web page, a lamp that switches on, a mug, three books and a toy cube that hops. Six seconds, three camera shots, no outside files. Read it in ten minutes, run it in five, then replace the numbers with your own.

All files here are original work written for this skill, MIT licence. Tested with Blender 5.3.0 on macOS (Apple M2), headless. Written to run on Blender 4.2 and later; other versions are untested.

## Files

| File | What it does |
| --- | --- |
| [shots.json](shots.json) | The one clock: frame rate, size, length, seed, event times and the three shots. |
| [scene_kit.py](scene_kit.py) | Helpers: arguments, clock, easing, materials, box, cylinder, panel, pivot, lights, camera, engine and device setup. |
| [build_scene.py](build_scene.py) | Builds every object and light from numbers and saves `scene.blend`. |
| [animate.py](animate.py) | Bakes the lid, the lamp, the cube and one camera per shot on every frame, and saves `anim.blend`. |
| [check_cameras.py](check_cameras.py) | Reports one-frame jumps in camera rotation or position. No rendering. |
| [render.py](render.py) | Renders stills at film times or a range of frames, each with its shot's camera. |
| [screen/screen.html](screen/screen.html) | The laptop screen: a page with `render(t)`, a pure function of film seconds. |
| [capture_screen.py](capture_screen.py) | Photographs that page once per frame with a headless Chrome. Plain Python, no packages. |
| [export_glb.py](export_glb.py) | Exports the hero objects, the baked animation and the cameras as one `.glb`. |
| [check_glb.py](check_glb.py) | Confirms the `.glb` is glTF 2.0 binary with a clip and a camera. Plain Python, no packages. |

## Run it

You need Blender, ffmpeg, Python 3 and (for the screen only) Chrome or Chromium. `blender` below is the Blender binary: on macOS `/Applications/Blender.app/Contents/MacOS/Blender`. Run from this folder.

```text
# 1. The screen: three preview pictures first, then every frame (0 to 144)
python3 capture_screen.py --plan shots.json --page screen/screen.html --out work/screen_preview --times 1.5,2.6,5.6
python3 capture_screen.py --plan shots.json --page screen/screen.html --out work/screen

# 2. Build the set, then bake the animation
blender -b --factory-startup -P build_scene.py -- --plan shots.json --out work/scene.blend --screen work/screen
blender -b work/scene.blend -P animate.py -- --plan shots.json --out work/anim.blend

# 3. Check the cameras without rendering
blender -b work/anim.blend -P check_cameras.py -- --plan shots.json

# 4. Stills at chosen film seconds, then a contact sheet. Open the sheet and look at it.
blender -b work/anim.blend -P render.py -- --plan shots.json --out work/stills --times 0.2,1.5,2.6,3.5,4.9,5.8 --scale 50 --samples 16
ffmpeg -pattern_type glob -i 'work/stills/*.png' -vf "scale=640:-1,tile=3x2" -frames:v 1 work/sheet.png

# 5. A low-size animation, assembled, with a check that every frame differs from the last
blender -b work/anim.blend -P render.py -- --plan shots.json --out work/frames --range 0,6 --scale 50 --samples 8
ffmpeg -framerate 24 -start_number 0 -i work/frames/%05d.png -c:v libx264 -pix_fmt yuv420p -crf 18 work/preview.mp4
ffmpeg -i work/preview.mp4 -vf "tblend=all_mode=difference,signalstats,metadata=print:key=lavfi.signalstats.YAVG:file=-" -f null - | grep YAVG

# 6. Export for Subclip's 3D layer and check the file
blender -b work/anim.blend -P export_glb.py -- --plan shots.json --out work/desk.glb
python3 check_glb.py work/desk.glb
```

Step 1 can be left out. Without `--screen` the laptop shows a flat blue placeholder, which is easy to spot in a still.

For the final picture, repeat step 5 with `--scale 100` and more samples, or add `--engine cycles` after reading [rendering.md](../rendering.md).

## What to expect

- Step 2 prints `BUILT 28 objects` and `BAKED 145 frames`.
- Step 3 prints `CAMERAS ok`.
- Step 4 prints one `FRAME` line per still, then `DIFF` lines. Ours ranged from 11 to 35. A value near 0 means two stills are the same picture.
- Step 5 writes 144 frames. In the last command every `YAVG` value should be above zero. Ours averaged 1.9 with no static pair.
- Step 6 prints one clip named `Scene` of 6.000 s that moves `cam_screen`, `cam_token`, `cam_wide`, `laptop_hinge` and `token_root`, and three cameras.

The [contact sheet](../../examples/desk-scene-contact-sheet.jpg) and the [preview clip](../../examples/desk-scene-preview.mp4) in this skill's examples were made with exactly these commands.

## How the pieces fit

- **Origin and units.** Metres, Z up, the origin in the middle of the desk top, the camera side at -Y. A prop's Z is its height above the desk.
- **The clock.** `frame = round(seconds * fps)`, frame 0 is second 0. `shots.json` gives `lid_open`, `lamp_on` and `hops` in seconds. `animate.py` reads them to move things, `capture_screen.py` reads `lid_open` to decide when the screen wakes.
- **Functions of time.** `lid_angle(t)`, `lamp_level(t)`, `token_pose(t)` and `camera_state(shot, t)` in `animate.py` each return a value for a film second. The bake loop calls them on every frame.
- **The hinge.** The lid and screen hang from an empty at the back edge of the base. Rotating that one empty opens the laptop. Use the same idea for doors, arms and turntables.
- **Squash and stretch.** The cube hangs from an empty at its feet. Scaling the empty in Z, with X and Y scaled the other way, squashes it without lifting it off the desk.
- **The screen.** `panel()` makes a rectangle with UVs from 0 to 1. `screen_material()` plays an image sequence into its emission, with file number equal to scene frame.
- **Shots.** One camera per shot, keyed from one frame before its start to its last frame, bound to a marker at its first frame. `render.py` picks the camera from the shot list for each frame.

## Make it yours

- Another length or cut: edit `shots.json`. Nothing else needs to change.
- Another camera move: change `from`, `to`, `look_from`, `look_to`, `lens` in a shot. Render that shot's stills again.
- Another prop: add a function to `build_scene.py` using `kit.box`, `kit.cylinder` and `kit.pivot`, and put it in the `hero` collection if it should be exported.
- Another moving part: write `thing(t)` in `animate.py` and key it inside the bake loop.
- Vertical video: swap `width` and `height` in `shots.json`, then re-aim every shot and render the stills again.
- Another screen: rewrite `screen.html`. Keep one `render(t, start)` with no timers and no randomness, and keep the 1280 x 800 size or change `SCREEN_SIZE` to the same ratio.
