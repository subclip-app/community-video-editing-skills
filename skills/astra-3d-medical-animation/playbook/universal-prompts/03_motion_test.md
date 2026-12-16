# 03 · Build a motion test

Picks a renderer your computer can run and renders a 5–10 second test.

Use this after prompt 02. Copy everything inside the box below into your coding agent. Replace anything in [BRACKETS] first.

````text
Step 3 of 5: build a short motion test from the approved brief, storyboard and assets in ./analysis and ./assets.

1. Check the machine: operating system, CPU and GPU, languages and runtimes, installed renderers and libraries (for example Blender), ffmpeg and free disk space. Report what you found and what's missing. Ask before installing anything large or system-wide.
2. Choose the rendering approach that gets closest to the storyboard on this machine, explain why, and say what it won't do well (for example true subsurface scattering, fluid simulation or volumetric light). Don't use AI video generation services or stock footage.
3. Put the source in ./src, organised so anatomy, materials, camera, timing and captions are easy to change. Make the render deterministic: fixed seeds and fixed time steps. Cache prepared meshes so you don't rebuild them for every render.
4. Build the hook and the single most important moment as a 5–10 second motion test at the target aspect ratio. Render a small, fast preview first, then real frames at full size, and encode renders/motion-test-v1.mp4.
5. Check your own output: confirm duration, size and frame rate, extract frames and view them, and put them beside matching reference frames on a sheet. Check the anatomy against the brief. Fix obvious defects and render again.

STOP: deliver the motion test, 3–5 stills, the comparison sheet, a README with the exact render commands, an honest list of what still differs, and measured render times. Wait for my approval or my notes.
````
