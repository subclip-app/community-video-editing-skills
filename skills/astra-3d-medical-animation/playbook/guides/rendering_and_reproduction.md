# Guide: rendering and reproduction

How to keep renders fast, repeatable and easy to fix, with what worked in the example film. Use it with prompts 03 and 05.

## Choosing a renderer

Let the agent check the machine first. Options, roughly from most to least realistic for tissue:

- **Blender with Python (Cycles):** path tracing, subsurface scattering and volumes built in. Slower per frame. Best if Blender is installed or you're happy to install it.
- **A custom GPU renderer:** what the example film used (Metal on a Mac, because Blender wasn't installed). Fast, but realism comes from approximations: shadow maps, ambient occlusion, soft diffuse wrap, red-biased light diffusion, wet highlights, depth blur and a filmic tone curve.
- **Real-time engines and WebGL** (for example Three.js): quick to iterate, harder to make tissue look soft and wet.

Ask the agent to say plainly what its choice can't do, such as true subsurface scattering, fluid simulation or volumetric light.

## Make it repeatable

- Fixed random seeds and fixed time steps, so the same command gives the same frames.
- Download assets once and verify them with checksums before each full render.
- Cache prepared meshes and volumes, so camera or material changes don't rebuild them.
- Keep the camera path and timing curves in one file, separate from anatomy and materials.
- One documented command for each stage, for example: prepare, preview, full, captions, check.

## Make it fast to fix

- **Preview small:** the example rendered previews at 270 × 480 with one sample per frame, and the final at 1080 × 1920 with four motion-blur samples.
- **Re-render only what changed:** the example fixed a stray cut face by re-rendering frames 342–677 and joining them to the untouched opening and ending.
- **Keep text out of the 3D render:** render a clean master, then composite captions over it. Caption changes then take seconds, not a full render.

## Encoding

- **Master:** H.264, yuv420p, BT.709, the target size and frame rate, high quality (the example used CRF 14). Keep it for uploading to social platforms.
- **Web version:** if a site limits file size, encode a separate copy instead of degrading the master. For example, Cloudflare Pages allows 25 MiB per file. A two-pass encode at a fixed bitrate hits a size target reliably:

```bash
ffmpeg -i master.mp4 -an -c:v libx264 -preset veryslow -b:v 5900k -maxrate 9000k -bufsize 12000k \
  -pix_fmt yuv420p -pass 1 -f mp4 /dev/null
ffmpeg -i master.mp4 -an -c:v libx264 -preset veryslow -b:v 5900k -maxrate 9000k -bufsize 12000k \
  -pix_fmt yuv420p -pass 2 -movflags +faststart web.mp4
```

  For a 30-second video this gives about 21 MiB. Size is roughly bitrate × duration, so scale the bitrate for other lengths. Check fine texture and caption edges side by side with the master.
- **Metadata:** write the title and the asset credit into the file, but always repeat the credit in the post text.

## Reproducing the example film

The example film's source code isn't included in this playbook. For reference, its own instructions were: run one script (`render.sh`) from a normal terminal on a Mac with GPU access, with Xcode's command-line tools, FFmpeg with libx264, and Python 3 with NumPy, SciPy, scikit-image, Numba and Pillow. The script verifies the BodyParts3D archive by checksum, prepares the meshes, compiles the renderer and renders the film. It has preview, cached, captions-only and check modes. It needs no network, and it doesn't work inside a sandbox without GPU access.

Why it isn't released as a starter kit: the camera path, timing, captions and material groups are written for this one film, the renderer runs only on macOS, and the captions depend on a system font that can't be redistributed. Turning it into a general tool would mean separating those parts and testing it on a different organ first.
