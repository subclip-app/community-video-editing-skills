# Exporting a .glb for Subclip's 3D layer

Subclip's native 3D layer can import a Blender `.glb` with its animation clips and cameras. The layer stays editable: model position, rotation and scale, the Subclip camera, keyframes, lighting presets, clip in and out points and playback rate. Read the official `subclip-3d-mockup` skill with `read_subclip_skill` before importing. It is the authority on the tools named here.

## What Subclip accepts

- glTF 2.0 binary only (`.glb`), one self-contained file, at most 200 MB. A `.gltf` with separate `.bin` or texture files is refused.
- Draco and meshopt compression are supported. KTX2 textures are refused.
- On import the model is centred and its longest side is scaled to 2 units, with the camera fitted to 16:9.

## Export settings

[export_glb.py](example/export_glb.py) sets these through `bpy.ops.export_scene.gltf`. The names are from Blender 5.3; print the operator's properties if a name is rejected on another version.

| Setting | Value | Why |
| --- | --- | --- |
| `export_format` | `GLB` | One file with textures inside. |
| `use_selection` | `True`, after selecting the hero collection and the cameras in code | A whole room makes the subject tiny after auto-framing. |
| `export_apply` | `True` | Bevels, mirrors, subdivision and Geometry Nodes become real geometry. |
| `export_cameras` | `True` | The shot cameras travel with the file. |
| `export_lights` | `False` | Blender writes lights in physical units that wash out most viewers. Subclip ignores them by default anyway. |
| `export_animations` | `True` | |
| `export_animation_mode` | `SCENE` | The whole timeline as one clip. |
| `export_anim_scene_split_object` | `False` | Without this, Scene mode still wrote one clip per object in our test (five clips). With it: one clip named `Scene`. |
| `export_force_sampling` | `True` | A key on every frame, whatever drove the motion: constraints, drivers, parents. |
| `export_draco_mesh_compression_enable` | `True` | Our example went from 124 KB to 57 KB. |

Set the scene frame before exporting. The frame decides which picture of an image sequence is embedded and the rest pose of anything not animated.

## What does not survive

- **Lights and light animation.** Light the layer with a Subclip lighting preset. `useEmbeddedLights` exists if you do export them.
- **Shading.** Only Principled base colour, metallic, roughness, emission, normal maps and image textures. Procedural nodes must be baked to images first. Keep textures at 2K or below.
- **Depth of field, motion blur, colour management.** These belong to a render, not to a model file.
- **Animated focal length.** Camera position and rotation play. The field of view stays at its exported value.
- **Marker camera switching.** Recreate the cuts with `cameraCuts`.
- **A moving screen.** glTF stores one image per texture, so an image sequence becomes a single poster frame. Imported layers also have no bindable device screens. For a live screen in Subclip use a bundled device model, or deliver a rendered clip.
- **Material and visibility animation, particles, volumes, Grease Pencil.**

## Import

1. Check the file yourself: `python3 check_glb.py work/desk.glb` lists clips, cameras, meshes and extensions and fails if a clip or camera is missing.
2. `inspect_3d_glb` with the absolute `path` reads the same facts through Subclip without importing.
3. `add_glb_3d_layer` with the absolute `path`. Use `animation: { mode: "all" }` or the default `auto` so every animated object plays.
4. Set `cameraSource` to a camera name from the result when the shot should use Blender's camera, and pass `cameraCuts` built from the shot list:

   ```text
   [{ "time": 0, "camera": "cam_wide" }, { "time": 2.5, "camera": "cam_screen" }, { "time": 4.4, "camera": "cam_token" }]
   ```

   Times are seconds from the start of the layer. Use only names the tool returned.
5. Verify with `verify_3d_layer_setup` and `view_current_frame` at the first frame, each cut and the end. The first frame is the one most likely to be wrong.

While a camera from the file is active, Subclip's own camera values and camera keyframes are ignored. Choose the Subclip camera when the creator wants to orbit by hand.
