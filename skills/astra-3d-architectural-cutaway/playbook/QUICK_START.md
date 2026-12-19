# Quick start

1. **Pick one subject and the spaces inside it.** A cruise ship, a skyscraper, an airliner, a submarine, a stadium. Choose a handful of spaces that contrast, for example luxury rooms above and machinery below. Decide the length (about 20–25 seconds works well) and the shape (vertical 9:16 for phones).
2. **Keep it fictional.** Ask for a believable, original design rather than a copy of a real, identifiable building or vehicle. You get a coherent result faster and avoid reproducing someone else's design.
3. **Add references, if you want them.** Put 3–5 clips you're allowed to study in `references/`. They're for studying composition, lighting, camera movement and how the section is shown, never for reuse.
4. **Add models only if you need them.** The agent can build everything with code. If you add models, put them in `assets/` with a note of where each came from and its license. If a model has no license, don't use it.
5. **Open your coding agent in the project folder.** The first step checks your references, GPU, operating system and FFmpeg before anything is built.
6. **Approve in order.** The concept, then the stills of the built scene, then the full cutaway preview, then the final render. Get the exterior and the level grid right before polishing rooms.
7. **Check the real video.** At the end you get a master, an editable scene, a poster, a contact sheet, the source and the credits. The agent decodes and inspects the actual file, and reports render time separately from total time.

## Rebuild the demo film

On a Mac with a Metal GPU, Xcode command-line tools, Python 3 and FFmpeg, follow `examples/whats-inside-a-cruise-ship/source/README.md`. Run `bash build.sh` and a 360-pixel preview first, then the full render, or `bash movie.sh` for everything. The build reads only its own source: no models, downloads or reference clips are needed.

## On Windows or Linux

The demo's renderer uses Apple's Metal, so it won't run as it is. The prompts still work: your agent builds an original pipeline with a backend your computer has, such as Blender with Python, OpenGL, Vulkan or WebGPU. Check a short preview before the full render. Quality and speed depend on your hardware.
