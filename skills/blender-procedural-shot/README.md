Written for Subclip by the Subclip community skills authors, MIT. Inspired by a shot and production brief by m0h ([@exploraX_](https://x.com/exploraX_)) on X.

# Procedural Blender shots from code

<!-- cli:start -->
> Install from your terminal: `npx @subclip/community-skills install blender-procedural-shot`
<!-- cli:end -->

Teach a coding agent to make one continuous 3D shot in Blender from Python alone: the place, the light, a hero set piece, a moving subject whose wheels, gears or feet never slide, an optional rider held on by IK locks, a camera move written as beats, and a render setup. The agent proves the shot with stills and a numeric check, renders a cheap motion-check cut before the full frames, and synthesises the sound from the scene's own motion data. The result goes into Subclip as a rendered clip, or as a `.glb` for a lighter, editable 3D layer.

It works for any subject that moves through a place: a car on a coastal road, a snowboard run, a drone through a canyon, a train on a viaduct, a product on a turntable. Our worked example is a mountain bike ride under a frozen wave.

It is for agents with a shell and a Blender install (Claude Code, Codex, Cursor). Subclip does not run the scripts. It receives the clip or the model.

Example request: "Build a 20 second shot in Blender from code: a red hatchback on a cliff road at sunset, wheels that never slip, body roll in the curves, one chase camera move that ends wide. Show me stills first, then a motion-check cut, then render and add sound from the motion."

[Watch the silent preview](preview.mp4): our ice wave ride, edited in Subclip.

## What is inside

- [SKILL.md](SKILL.md): when to use it, the seven stages, the kit, the work loop, stills and numeric checks, the motion-check render, sound from motion, the two delivery routes, 12 use cases with starter prompts, opening the example scene.
- [references/stages.md](references/stages.md): what to settle and what to check in each stage, with the numbers our example used.
- [references/kit](references/kit/README.md): reusable modules: stage runner, arc-length path and speed profile, rolling and steering maths, IK locks, camera beats, mesh helpers, a frame-by-frame check script, a chunked resumable renderer, motion export, motion-driven sound synthesis and a GLB export.
- [references/example-ice-wave-ride](references/example-ice-wave-ride/README.md): the full example scene as seven stages on the kit, its check config, its sound mix and the scripts that bake it into a lit `.glb` for Subclip.

## Open the example scene

Download [bike-ride-ice-wave.blend](https://subclipweb.subclip.app/downloads/blender/bike-ride-ice-wave.blend) (12 MB, compressed, saved with Blender 5.3). It opens in the shot camera at frame 237, in Rendered mode, with overlays off. The steps, viewport tips for a Mac without a numpad and paste-in configs are in [SKILL.md](SKILL.md#open-the-scene-yourself).

What you will see, depending on the viewport shading:

<p align="center"><img src="media/open-1-solid.webp" alt="Solid shading from far above: the whole scene as grey clay, the ocean plane with ripples, the tube of the ice wave along the cliff and the sea stacks" width="720"><br><sub>Solid (the default when you orbit out): everything is grey clay. This is normal.</sub></p>

<p align="center"><img src="media/open-2-material-preview.webp" alt="Material Preview from above: dark rippled ocean, the ice wave as a green grainy tube beside brown basalt columns, sea stacks, the grid visible" width="720"><br><sub>Material Preview uses Blender's own test light: the ice looks green and grainy. That is expected, not the real look.</sub></p>

<p align="center"><img src="media/open-3-rendered-aerial.webp" alt="Rendered view from above: a calm dark sea, the glassy white and green ice wave along the basalt cliff, sea stacks with reflections" width="720"><br><sub>Rendered: the real materials and light. The ice turns glassy and the sea reflects the sky.</sub></p>

<p align="center"><img src="media/open-4-rendered-frame-237.webp" alt="Rendered view at frame 237 inside the ice tunnel: ribbed translucent ice overhead, basalt columns on the left, the opening to the sunset and a sea stack ahead, the camera frame outline and the timeline visible" width="720"><br><sub>Rendered at frame 237, under the arch, with overlays on. It sharpens over 30 to 60 seconds; the tunnel is the slowest part.</sub></p>

## Blender render vs GLB in Subclip

Our first `.glb` of the whole scene (19.65 MB, about 23 s to export, plain glTF colours) matched the motion and framing of the Cycles render, but looked flat: no bounce light, no glass ice, no sky. So we baked it: Cycles rendered the light, shadows, reflections and procedural detail of every static surface into textures (33 min on the M2 GPU), the sky went into a 4K dome inside the file, and the result is one 12.5 MB `.glb` with about 938k triangles and 26 baked textures, about 41 minutes from the `.blend` in all. Subclip rendered the 30 second shot from it at 720p in 23.5 s. Baking fixed the lighting, shadows, ice, wet path and sky; it cannot give reflections that follow the camera, a moving ocean, motion blur, a rider shadow or the animated zoom. The GLB carries no sound (glTF has no ratified audio, and Blender's exporter does not write any), so the WAV made from the motion data goes on the Subclip timeline under the 3D layer. Steps, timings and scripts in [SKILL.md](SKILL.md#blender-render-vs-glb-in-subclip).

### Before you export as GLB

- **Sound.** A GLB carries no audio. Keep the sound as a separate WAV (or render it from Blender's sequencer or speakers as its own file), place it on the Subclip timeline under the 3D layer, and check that it lines up at the start and the end.
- **Frame rate.** Export the GLB animation and the WAV at the same frame rate as the Subclip project (24 fps here), or the timing drifts.
- **Rig.** Bake constraints, IK and drivers to keyframes before you export, or the rig does not move.
- **Modifiers.** Apply Ocean, Subdivision and Geometry Nodes modifiers. Animated modifiers become static.
- **Materials.** Procedural node materials do not carry over. Bake them, and the lighting, to textures, or everything turns into flat colours.
- **Sky.** The procedural sky does not export. Render it as a panorama and use it on a sky dome or as the background.
- **Camera.** Include the camera in the export. Lens (focal length) animation is not kept, only one field of view.
- **Size.** Keep the GLB small: Draco compression, decimate detail the camera never sees, sensible texture sizes. Very large scenes are slow in the cloud renderer and can exceed the cloud credit estimate (the render then stops and charges nothing).
- **Motion blur.** There is none in real time, so avoid very fast pans if that matters.

## Tested

Blender 5.3.0 on macOS, Apple M2, headless, on 2026-12-09. The example scene rebuilt from the kit in 15 seconds. The check script passed on all 720 frames: rear wheel slip 0.016 mm per frame, IK gaps under 0.17 mm, foot drift on the pedals under 0.06 mm, the subject always in frame (worst margin 0.157), the camera never closer than 0.75 m to the rock. The chunked renderer picked the Metal GPU and resumed correctly. The sound mix rendered 20 seconds at -16.0 LUFS with peaks at -1.0 dBFS. The GLB export gave a 0.9 MB file with one 30 second clip, a skinned rider and the animated camera, which Subclip's `inspect_3d_glb` accepted. The baked `.glb` of the whole scene played in a Subclip 3D layer and rendered the 30 second shot at 720p in 23.5 s on the same Mac.

We rendered only the motion-check cut (180 of 720 frames, 960x540, 20 samples, 31 minutes). The full frames were not rendered (about 2.1 hours at that size on the M2). Weak spots of the example: the rider looks like a mannequin up close, the ice streaks are a little regular, and the sunset is less orange than the brief asked.

## Credits

The idea comes from **m0h** ([@exploraX_](https://x.com/exploraX_)), who posted a Blender shot of a man riding a bicycle on a cliff path under a frozen breaking wave, made with code only, on December 8, 2026 ([post](https://x.com/exploraX_/status/2130214793344594311)), and shared his production brief in a reply ([brief](https://x.com/exploraX_/status/2130215274997538882)). We ran that brief as a test, then turned the method into a general skill and kit for any subject. His text and video are not copied here; the code, text and media in this folder are our own. See [LICENSE](LICENSE).

Related community skills: `blender-scene-from-code` (multi-shot sets from code, with a GLB route) and `blender-to-subclip` (drive an open Blender through its MCP).

<!-- examples:start -->

## Examples

<p align="center"><a href="examples/bike-ride-ice-wave.mp4"><img src="https://subclipweb.subclip.app/agent-skills/community-readme/blender-procedural-shot/bike-ride-ice-wave.gif?v=2" alt="Our example: a bike ride under a frozen wave, built from Python in Blender. Motion-check cut (every 4th frame), synth sound. No AI model." width="480"></a><br><sub>Our example: a bike ride under a frozen wave, built from Python in Blender. Motion-check cut (every 4th frame), synth sound. No AI model. <a href="examples/bike-ride-ice-wave.mp4">Play with sound</a></sub></p>

<p align="center"><a href="examples/bike-ride-baked-glb.mp4"><img src="https://subclipweb.subclip.app/agent-skills/community-readme/blender-procedural-shot/bike-ride-baked-glb.gif?v=2" alt="Our example: the same ride as a baked GLB in Subclip, Cycles light in 26 textures. 30 s at 720p rendered in 23.5 s, with sound." width="480"></a><br><sub>Our example: the same ride as a baked GLB in Subclip, Cycles light in 26 textures. 30 s at 720p rendered in 23.5 s, with sound. <a href="examples/bike-ride-baked-glb.mp4">Play with sound</a></sub></p>

<p align="center"><a href="examples/cycles-vs-baked-glb-side-by-side.mp4"><img src="https://subclipweb.subclip.app/agent-skills/community-readme/blender-procedural-shot/cycles-vs-baked-glb-side-by-side.gif?v=2" alt="Our example: Blender Cycles left, the baked GLB in Subclip right, at 1.5x pace, with sound made from the scene's motion data." width="480"></a><br><sub>Our example: Blender Cycles left, the baked GLB in Subclip right, at 1.5x pace, with sound made from the scene's motion data. <a href="examples/cycles-vs-baked-glb-side-by-side.mp4">Play with sound</a></sub></p>

<p align="center"><img src="examples/cycles-unbaked-baked-glb.webp" alt="Frames 1, 345 and 717: Cycles, the first unbaked GLB and the baked GLB. Baking brings back the light, ice, wet path and sky." width="720"><br><sub>Frames 1, 345 and 717: Cycles, the first unbaked GLB and the baked GLB. Baking brings back the light, ice, wet path and sky.</sub></p>

<p align="center"><img src="examples/bike-ride-ice-wave-contact-sheet.jpg" alt="The whole 30 second shot on one sheet: tunnel, arch opening, rear-wheel drop, wide causeway. Cycles, 960x540. No AI model." width="720"><br><sub>The whole 30 second shot on one sheet: tunnel, arch opening, rear-wheel drop, wide causeway. Cycles, 960x540. No AI model.</sub></p>

<p align="center"><img src="examples/rig-check-side-frame-400.jpg" alt="Rig check close-up at frame 400: hands locked to the grips, feet to the pedals, rendered by the check script." width="720"><br><sub>Rig check close-up at frame 400: hands locked to the grips, feet to the pedals, rendered by the check script.</sub></p>

<p align="center"><img src="examples/drivetrain-closeup.jpg" alt="Drivetrain from code: 32 tooth chainring, 12 speed cassette, jockey wheels and a 102 link chain that moves with the cranks." width="720"><br><sub>Drivetrain from code: 32 tooth chainring, 12 speed cassette, jockey wheels and a 102 link chain that moves with the cranks.</sub></p>

<p align="center"><sub>Our own test of the skill: built by Claude from Python only in Blender 5.3, Cycles on an Apple M2. Prompt idea by m0h (@exploraX_ on X). Scene download: subclipweb.subclip.app/downloads/blender</sub></p>

<!-- examples:end -->
