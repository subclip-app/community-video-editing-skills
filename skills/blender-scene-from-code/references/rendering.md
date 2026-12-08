# Rendering: engines, devices, farms and assembly

## Headless basics

```text
blender -b --factory-startup -P build_scene.py -- --plan shots.json --out work/scene.blend
blender -b work/anim.blend -P render.py -- --plan shots.json --out work/stills --times 0.2,3.5
```

- `-b` runs without a window. `-P file.py` runs a script. A `.blend` named before `-P` is opened first. Everything after the lone `--` is left for the script to read.
- `--factory-startup` ignores the user's preferences and startup file, so the run behaves the same on every machine. Use it for the build step.
- Order matters: Blender handles its arguments left to right.
- Print one clear line per stage (`BUILT`, `BAKED`, `FRAME`, `RENDERED`) and search the log for those. Blender's own log is long.
- A Python error inside a script does not make Blender exit with a failure code: in our test it exited 0. Add `--python-exit-code 1` so a script error fails the command, and check that the output file exists and has a fresh date.

## The preview ladder

| Step | Size | Samples | What it answers |
| --- | --- | --- | --- |
| Stills, one to three per shot | 25 to 50 percent | 8 to 32 | Is the picture right? |
| Contact sheet of all shots | tiles of the stills | | Does the film read as a sequence? |
| Low animation | about a third | 8 | Does it move, do the cuts land? |
| A few full-size frames | 100 percent | final | Noise, fine detail, real frame time |
| Full render | 100 percent | final | |

Multiply the full-size frame time by the frame count before starting the full render, and tell the creator the number.

On our test Mac (M2, Blender 5.3, EEVEE): a 640 x 360 still at 16 samples took about half a second, and 144 frames at 640 x 360 and 8 samples took 32 seconds.

## EEVEE or Cycles

Use EEVEE for previews and for stylised or motion design work. Use Cycles when the shot depends on how light really travels: sun through a window, soft contact shadows, glass, a screen lighting its surroundings. Expect Cycles to be tens of times slower.

The EEVEE engine identifier is `BLENDER_EEVEE` in Blender 5 and in 4.1 and earlier, and `BLENDER_EEVEE_NEXT` in 4.2 to 4.5. Try both.

### Cycles starting point (reported by the source, not tuned by us)

The making-of page for The Fable of Clawd lists the settings of its finished 4K film. Treat them as a place to start for a photoreal interior, not as rules:

- Samples 64 for sunny exteriors, 112 to 176 for interiors, adaptive sampling on with a noise threshold of 0.02.
- OpenImageDenoise with albedo and normal passes, prefilter accurate.
- Light paths: 7 bounces in total, diffuse 4, glossy 4, transmission 6, transparent 12. Indirect clamp 6, direct clamp off, caustics off.
- Motion blur on with a shutter of 0.5, centred on the frame.
- View transform AgX with the medium high contrast look, exposure 0.
- Persistent data on, so the scene is built once per machine and not once per frame.

It reports about 13 seconds for one 4K frame on a high-end desktop GPU. A laptop will be many times slower, so render previews locally and the final elsewhere, or lower the size.

### GPU selection

Cycles renders on the CPU unless told otherwise, and says nothing about it. Set the backend in code (OptiX or CUDA on NVIDIA, Metal on Apple Silicon, HIP on AMD, oneAPI on Intel), enable the devices, set `scene.cycles.device = "GPU"`, and print what was chosen. `pick_cycles_device` in [scene_kit.py](example/scene_kit.py) does this and prints a `DEVICE` line. Read that line before every long render. On our Apple M2 it printed `DEVICE METAL Apple M2 (GPU - 8 cores)`. The first Cycles frame on a machine can take minutes while the GPU kernels compile (326 seconds for us, then 0.3 seconds a frame), so warm up with one small frame.

EEVEE always uses the GPU and worked with `-b` on macOS in our tests. On a server with no display it still needs a GPU with working drivers; we did not test that.

## Colour

- Colour inputs on materials are linear. Convert sRGB hex values before assigning them (`srgb()` in the kit), or every colour comes out washed.
- AgX is the default view transform and handles bright screens and lamps without clipping to white. Under it, a strongly lit saturated colour drifts paler. The source reports orange turning pink. We saw the same in our first stills: the desk and the orange cube looked salmon until the key light went from 260 W to 90 W. Lower the light.
- Save stills as PNG and long sequences as PNG or high-quality JPEG. Do not render straight to a video file: one crash loses everything, and frames cannot be shared between machines.

## Assembling frames

```text
ffmpeg -framerate 24 -start_number 0 -i work/frames/%05d.png -c:v libx264 -pix_fmt yuv420p -crf 16 work/shot.mp4
```

- `-framerate` must be the frame rate in the shot list.
- H.264 with `yuv420p` needs an even width and height. A percentage scale can give an odd size (34 percent of 1280 x 720 is 435 x 245). Choose a percentage that gives even numbers, or add `-vf "pad=ceil(iw/2)*2:ceil(ih/2)*2"`.
- Check the result: `ffprobe -v error -show_entries stream=width,height,nb_frames,r_frame_rate work/shot.mp4`. The frame count must equal seconds times frame rate.
- Add sound in Subclip, not here, so narration and music stay editable.

A finishing pass on the frames (a slight contrast curve, a soft glow on highlights, a vignette, fine grain, titles) is part of the look of the credited films. In Subclip, do titles with text items and grading with effects so they stay editable.

## Many machines (optional)

A long Cycles render can be split across rented GPU machines. The pattern, described generically:

1. Pack the baked `.blend` with relative paths plus every texture into one archive. Pack image sequences as a near-lossless video and unpack on the machine: thousands of small files upload slowly.
2. Give machine k of n every nth frame, not a block of frames. A machine that dies then leaves an even sprinkle of gaps, not a missing shot, and two runs can share one output folder safely.
3. On each machine, check the device line first. Stop the machine if it is rendering on the CPU.
4. Before anything else, set a timer on each machine that shuts it down after a fixed time. A laptop that sleeps must not leave a bill running.
5. Pull finished frames back every few minutes. Count frames on disk, not log lines. Re-render the gaps, replace machines that are much slower than the rest, then shut everything down and confirm it is down.
6. Render three test frames on one machine before renting the rest.

Renting machines costs money and needs the creator's own account. Quote the frame count, the measured seconds per frame, the number of machines and the expected cost, and get a clear yes before starting. Never put account secrets in the project files.

We did not test this section. It is the method the credited projects report.
