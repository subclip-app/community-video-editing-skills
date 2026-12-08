# The Blender kit: what the creator sets up once

The picture is rendered by the creator's own Blender from the original kit (`kit/world.py` and `kit/build.py` by theoardley, MIT). Subclip never runs these files; the creator (or their coding agent with a shell, such as Claude Code, Codex or Cursor) runs them and imports the finished clip. The original guide installed Blender, Python packages, the Kokoro voice and all assets by itself with download scripts; those scripts are not included here. Ask the creator before installing or downloading anything.

## What is needed

- **Blender 4.2 or newer** (free, from blender.org). Below, `BLENDER` means the path to its executable. Always headless: `BLENDER -b --factory-startup --python ...`.
- **Python 3** for one small helper (`timing_from_captions.py`, no packages). Pillow is optional, only to tile stills into one sheet.
- **About 570 MB of free CC0 assets from Poly Haven** (polyhaven.com), placed in an `assets/` folder next to `kit/` (the kit looks for `<work folder>/assets/`). The original fetched exactly these, at these sizes:

| what | Poly Haven names | where it goes |
|---|---|---|
| sky (HDRI, 2k, `.hdr`) | kloofendal_48d_partly_cloudy_puresky | `assets/hdri/kloofendal_48d_partly_cloudy_puresky.hdr` |
| textures (1k: Diffuse, Normal GL, Roughness, Displacement) | excavated_soil_wall, leafy_grass, plastered_wall, clay_roof_tiles, concrete_floor_02, gravel_stones, square_concrete_pavers, dark_wooden_planks, brick_wall_02, brown_mud, rock_face_01, coast_sand_01, rusty_metal_02, metal_plate, dirt, red_laterite_soil_stones | `assets/tex/<name>/diff.jpg`, `nor.jpg` (or `.png`), `rough.jpg`, `disp.png` (or `.jpg`) |
| models (1k glTF with its files) | garden_gnome, island_tree_01, tree_small_02, shrub_01, shrub_02, shrub_04, planter_pot_clay, potted_plant_01, outdoor_table_chair_set_01, rock_09, rock_moss_set_01, grass_medium_01, nettle_plant | `assets/models/<name>/<name>.gltf`, with its `.bin` and texture files kept at the relative paths the glTF names |

The Nunito font and the Kokoro voice model the original also fetched are not needed: Subclip does the captions and the voice.

A missing texture is skipped by `tex_mat` (the material falls back to its plain colour, which raters call "cheap"); a missing model or sky stops the build. If the smoke test fails, check these folders first.

## Folder layout

```text
work/
  kit/        world.py, build.py, timing_from_captions.py, frames_to_mp4.py (from references/kit)
  assets/     hdri/, tex/, models/ (above)
  story_test/ the two-line smoke test (references/kit/examples/smoke)
  story/      script.json, facts.md, captions.json, timing.json, scene.py, stills/, frames/, sfx.json, render.mp4
```

## Commands (all creator-run)

```text
BLENDER -b --factory-startup --python kit/build.py -- story_test --stills 0.5            smoke test, one JPG
python kit/timing_from_captions.py story                                                  captions.json -> timing.json
BLENDER -b --factory-startup --python kit/build.py -- story --stills 0.5,4,9,15,22,30     stills to look at
BLENDER -b --factory-startup --python kit/build.py -- story --preview                     half size, 8 samples
BLENDER -b --factory-startup --python kit/frames_to_mp4.py -- story preview_frames        story/render_preview_frames.mp4
BLENDER -b --factory-startup --python kit/build.py -- story --final                       1080x1920 frames
BLENDER -b --factory-startup --python kit/frames_to_mp4.py -- story                       story/render.mp4, silent
```

- A stopped render resumes where it stopped: frames already on disk are skipped. If you change `scene.py` after a render, delete `story/frames/` first. After a crash, delete the last frame (it may be half-written).
- `--cuts` re-renders just the first two frames of every shot; `--range START-END` re-renders a stretch (frame = seconds x 30 + 1).
- Time on the original's RTX 3070: about 1.5 to 2.5 s a frame at full size, about 60 to 90 min for a 73 s video; the half-size preview about 20 min. Slower GPUs and Apple Silicon take longer. Tell the creator the size you rendered.
