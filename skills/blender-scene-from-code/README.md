Inspired by and adapted from https://v2.video/riley/the-edge-claude-fable-5-2 by Riley Brown, written for the Subclip AI editor

# Blender scene from code

<!-- cli:start -->
> Install from your terminal: `npx @subclip/community-skills install blender-scene-from-code`
<!-- cli:end -->

Teach a coding agent to make a 3D shot in Blender without touching the mouse. One Python script builds every object from numbers, a second bakes every camera move and moving part, a JSON shot list is the clock they share, and the agent checks small stills before it spends time on a render. The result goes to Subclip as a rendered clip, or as a `.glb` that Subclip's 3D layer plays with its animation and cameras.

It is for agents with a shell and a Blender install (Claude Code, Codex, Cursor). Subclip does not run the scripts. It receives the clip or the model.

Example request: "Build a six second desk shot in Blender from code: a laptop opens, the screen shows a progress chart, cut to a close-up. Render a preview, then give me a GLB for my Subclip project."

[Watch the silent preview](preview.mp4): the example scene from this skill, three shots in six seconds.

## What is inside

- [SKILL.md](SKILL.md): when to use it, the method, the work loop, the stills check, the two delivery routes.
- [references/example](references/example/README.md): a small working scene with exact commands. A helper kit, a build script, an animation script driven by a three-shot JSON list, a camera check, a render script, a screen page captured per frame, a GLB export and a GLB check.
- [references/rendering.md](references/rendering.md): headless runs, the preview ladder, EEVEE or Cycles, GPU selection, assembling frames, splitting a render across machines.
- [references/glb-for-subclip.md](references/glb-for-subclip.md): export settings, what does not survive glTF, importing with `add_glb_3d_layer`.
- [references/pitfalls.md](references/pitfalls.md): what went wrong while testing, each marked tested or reported.

## Tested

Blender 5.3.0, macOS, Apple M2, headless. The example was built, baked, checked, rendered as stills and as a 144 frame clip in EEVEE, exported to a 57 KB `.glb` with one 6 second clip and three cameras, and that file was read by Subclip's `inspect_3d_glb`. Cycles was used only for a small timing test. The render farm notes and the Cycles quality settings are reported from the source and were not run by us. Importing the `.glb` into a project with `add_glb_3d_layer` was not run.

## Inspired by

The method comes from films Riley Brown made with Claude Fable 5.2 and documented in public:

- [The Edge: Claude Fable 5.2](https://v2.video/riley/the-edge-claude-fable-5-2) (v2.video; the original title uses a long dash). The ideas of everything as code, one clock in film seconds, the screen as a pure function of time, a key on every frame, and stills before spending.
- [The Fable of Clawd, how the film was made](https://claude.ai/artifact/BkA6dzdGMx796WymCFpRyZ). The rules about continuous camera rotation, not animating `hide_render`, a spare frame at cuts, light level and colour under AgX, a contract before parallel work, and its Cycles settings.
- [The Fable of the Flower](https://v2.video/riley/the-fable-of-the-flower) (v2.video). One function of time per shot, a stills review of every contact, depth of field at small scale.

Riley Brown shares these films so others can learn from them and build their own, with credit. We took the method and wrote everything here ourselves: no code, text, textures, sounds, characters or branding from them is in this folder. See [LICENSE](LICENSE).

## Other work in this area

These are different tools for nearby jobs. None is used or copied here.

| Project | What it does | How this skill differs |
| --- | --- | --- |
| [ahujasid/mcp-for-blender](https://github.com/ahujasid/mcp-for-blender) (MIT, formerly blender-mcp) | An add-on and MCP server that lets a model drive a running Blender. | This skill runs headless scripts and leaves a reproducible project. See also the `blender-to-subclip` community skill, adapted from it. |
| [Blender MCP by Blender Lab](https://projects.blender.org/lab/blender_mcp) (GPL-3.0) | Blender's own MCP server for a live session. | Same difference: live session against scripts. |
| [MartinRapcan/blender-claude-skill](https://github.com/MartinRapcan/blender-claude-skill) (MIT) | A skill for writing robust headless bpy scripts. | Closest in spirit. This skill adds the film side: one clock, a shot list, screens, a stills gate and delivery to an editor. |
| [EL4CTEO/blender-skills](https://github.com/EL4CTEO/blender-skills) and [arjun988/blender-skills](https://github.com/arjun988/blender-skills) (MIT) | Skill packs for modelling, UVs, baking, rigging and export. | Asset production, not shots for a video. |
| [achimala/dream-loop](https://github.com/achimala/dream-loop) (MIT) | 3D visuals with Blender, image generation and a critic agent. | This skill uses no image model and reviews plain stills. |
| [DLR-RM/BlenderProc](https://github.com/DLR-RM/BlenderProc) (GPL-3.0) and [princeton-vl/infinigen](https://github.com/princeton-vl/infinigen) (BSD-3-Clause) | Headless, code-driven Blender for synthetic training data and procedural worlds. | Built for datasets and research, not for an edit. |
| [yuki-koyama/blender-cli-rendering](https://github.com/yuki-koyama/blender-cli-rendering) (GPL-3.0) | Example bpy scripts rendered from the command line. | Examples for people; older API. |
| [SceneCraft](https://arxiv.org/abs/2403.01248) (paper) | A model writes Blender scripts and a vision model reviews the renders. | The same look-then-fix loop, for still scenes. |

Licences and descriptions were read from each project's page on 2026-11-28.

<!-- examples:start -->

## Examples

<p align="center"><a href="examples/desk-scene-preview.mp4"><img src="https://subclipweb.subclip.app/agent-skills/community-readme/blender-scene-from-code/desk-scene-preview.gif?v=2" alt="1. The example scene: three shots, six seconds, built and animated by the scripts in this skill. EEVEE, no AI model." width="480"></a><br><sub>1. The example scene: three shots, six seconds, built and animated by the scripts in this skill. EEVEE, no AI model. <a href="examples/desk-scene-preview.mp4">Play with sound</a></sub></p>

<p align="center"><img src="examples/desk-scene-contact-sheet.jpg" alt="2. The stills check: six film moments on one sheet, the review the agent runs before any long render." width="720"><br><sub>2. The stills check: six film moments on one sheet, the review the agent runs before any long render.</sub></p>

<p align="center"><sub>Test outputs made with this skill's own example scripts in Blender 5.3 (EEVEE, headless). Original scene, no outside assets, no sound, no image or video model.</sub></p>

<!-- examples:end -->
