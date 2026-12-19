# What's Inside a Cruise Ship?

**Voyage** is an original 24-second vertical cutaway film. The fictional ship is about 240 metres long. The camera moves from a three-quarter bow view to a midship section, climbs to the pool and descends through the atrium, dining room, suites, galley and engine hall before sweeping astern.

This folder holds its complete source: the scene, camera, renderer, ocean shader, sound synthesis, GLB exporter and the scripts that build, render, encode and verify the film. Nothing else is downloaded or read during a build.

## Requirements

- A Mac with a Metal GPU, run from Terminal in a normal macOS session. A restricted process that cannot create a Metal device stops with “Metal unavailable”.
- Apple Clang with the Metal and Foundation frameworks (`xcode-select --install`)
- Python 3, standard library only
- FFmpeg and ffprobe with libx264 and AAC

No Python packages, network access, API keys or third-party art are needed. Tested on an Apple silicon Mac. The renderer uses Metal and does not run on Windows or Linux.

## Rebuild

Run everything from this folder.

```bash
bash movie.sh
```

`movie.sh` runs every stage in order and overwrites earlier outputs. To run the stages one at a time:

```bash
bash build.sh
bash sound.sh
bash export.sh
mkdir -p review
bash render.sh 360 0 720 1 4 review/preview.mp4
bash render.sh 1080 0 720 1 12 build/master.mp4
bash finish.sh
bash verify.sh
```

| Stage | What it does | Output |
| --- | --- | --- |
| `build.sh` | Compiles the renderer | `build/voyage` |
| `sound.sh` | Compiles and runs the sound synthesis | `build/sound.wav`, 48 kHz 24-bit stereo |
| `export.sh` | Compiles the exporter and writes the exchange model | `scene/Voyage.glb` |
| `render.sh` | Renders frames and encodes them with libx264 | the file you name |
| `finish.sh` | Adds the soundtrack and writes the delivery files | `film/Voyage.mp4`, `film/Preview.mp4` (360 × 640), `film/Opening.jpg`, `review/final.jpg` |
| `verify.sh` | Decodes both films, checks frame-to-frame motion and validates the GLB | `review/final-motion.txt` |

The renderer accepts width, first frame, frame count, frame stride, samples per frame and destination. Use a width divisible by 18. Frame indices start at zero. For a quick look at the atrium at 9.5 seconds, run the following after building.

```bash
bash render.sh 540 285 1 1 4 build/atrium.mp4
ffmpeg -y -i build/atrium.mp4 -frames:v 1 build/atrium.png
```

## The film

`film/Voyage.mp4` is 1080 × 1920 at 30 fps, 720 frames, H.264 with stereo AAC at 256 kb/s. The final render uses 12 samples per frame for anti-aliasing and motion blur.

## The editable model

`scene/Voyage.glb` is a static glTF 2.0 model in metres. Hide the **Sliding shell** object to open the section. Ten groups separate the shell, fixed exterior, sun deck, lifts and principal interiors: Sliding shell, Fixed exterior, Sun deck, Atrium, Dining, Suites, Galley, Engine hall, Forward lift and Aft lift.

The GLB holds the geometry with simplified PBR materials. It has no animation. The camera path, the opening and closing of the section, the lighting, the procedural finishes, the ocean, wake and sky, and the sound exist only in the source code. `bash export.sh` writes the model again from the same scene code.

## Scene guide

The procedural scene uses Y up, X toward the bow and Z toward the opening. The cut edge lies at Z = 6 m. Floors are indexed in 3.4 m increments with larger rooms spanning multiple levels. The ship stays at the origin while the wave field moves aft. The two facade sections pull clear, slide toward the ends and are masked at the section boundaries. This is an architectural visualization convention. The arrangement and machinery are fictional.

| Edit | File |
| --- | --- |
| Mesh primitives, palette and shell split | `src/main.mm` |
| Lofted hull, balconies, superstructure, bridge and pools | `src/ship.h` |
| Furnishings, floors, lifts, galley and machinery | `src/interior.h` |
| Deck fittings, pantry, stern, engine details | `src/refine.h` |
| Camera keys, sun and reveal timing | `src/camera.h` |
| Metal draw passes, shadow caching and shutter sampling | `src/render.h` |
| Waves, wake, sky, surface shading, reflections, occlusion and grade | `src/ocean.metal` |
| Original stereo synthesis and event timings | `src/sound.cpp` |
| GLB grouping, indexing and packing | `src/export.mm`, `src/pack.py` |

The renderer uses rasterized geometry, a directional shadow map, procedural wave heights and normals, screen-space floor reflections and ambient occlusion. Balcony glazing uses a reflective approximation. Water, foam and the reflected horizon are shader effects. These choices keep the project self-contained and give the film a polished CGI look. Fine rails and peripheral repeated cabins may show aliasing or reduced detail during fast passes.

`build/` holds regenerable executables, the silent full-resolution master and the WAV mix. `review/` holds the preview, the contact sheet and the motion check. See [credits](CREDITS.md).
