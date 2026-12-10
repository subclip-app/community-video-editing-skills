# Worked example: a battery x-ray in 8 seconds

Our own test of this skill on 2026-12-10 (Blender 5.3 through the Blender MCP, Subclip AI Editor over MCP, Apple M2). Recipe: x-ray cutaway with labels. No AI image or video model.

## Brief

```
Shot: battery-xray, 6 s of animation (180 frames at 30 fps) plus a 1 s hold, 1920x1080, EEVEE viewport
Design: a lithium cell lying on its side, Subclip blue wrap, curved dark navy backdrop.
        Labels: "STEEL CAN / also the negative end", "JELLY ROLL / anode, separator, cathode",
        "VENT CAP / lets gas out if it overheats"
Animation: frames 1-30 opaque; 30-60 wrap fades to glass; 45-80 inner layers glow;
           60-120 scan ring travels the length; callouts at 95, 113, 131 (dot, line, label);
           camera orbits from -9 to +7 degrees and pushes in 10 percent the whole time
Lighting: warm area key 280 W, cool spot rim behind (no shadow), weak cool fill (no shadow)
Finish: AgX medium high contrast, glow from emission only
Subclip: title card "Inside a lithium cell", local voice, local captions, CC0 music bed
```

## Build, call by call

1. Clear the scene, 1920x1080, 30 fps, frames 1 to 180, EEVEE, AgX, dark world. Save to the scratch folder.
2. A cyclorama: one mesh whose profile runs along the floor, bends up through a quarter circle of 4 m radius and becomes the back wall, with a gradient emission that brightens upward.
3. The cell along the X axis: a 3.4 m shell of radius 0.56, a positive cap and vent disc at one end, a base disc at the other, a thin centre pin.
4. The jelly roll as five tubes (radius 0.47 down to 0.15) in two alternating warm colours. Each tube's right end steps out 0.42 m further than the one around it, so the layers read as a telescope rather than one solid block.
5. The shell material: an opaque blue Principled and a clear branch (Transparent plus a faint tinted glass plus a Fresnel rim in Subclip cyan), mixed by a keyframed factor, render method Blended.
6. Lights, the camera on a rotating and scaling empty, a Track To constraint on an aim empty at the cell's centre, a thin emissive torus as the scan ring.
7. Three callouts: emissive dots, leader lines as cylinders scaled from 0 to 1 along their length, two text lines per label on an empty with Copy Rotation to the camera, popped in with a small overshoot. Text converted to meshes.

Check screenshots at frames 15, 100, 150 and 180 caught three problems: the strong key made the blue wrap beige, the outer tube hid the inner layers (fixed by the telescope steps), and labels too close to the top edge (lowered).

## Capture

- Viewport set up as in viewport-capture.md. Shadows off took playback from 10 to 20 fps up to 21 to 27; converting text and lines brought the start to 30 fps, but it still sank to about 20 after a few seconds.
- Recorded at half speed (scene fps 15, Play Every Frame). While the recorder captured the 2940x1672 window, the 180 frames took 16.3 s to play instead of 12.
- Imported raw (the edited version had cut the playback away as idle time), trimmed from 2.0 to 20.63 s of the source, playback rate 2.3286 (16.3 s of playback into 7 s, then a 1 s hold of the last frame), cropped 3.83 percent top and 1.36 percent left and right, muted.

## Finish in Subclip

- Title: `add_text_overlay` "Inside a lithium cell", Subclip blue on a white card, 0.2 to 2.2 s, at the top while the cell is still opaque.
- Voice: `generate_local_speech` (voice alba, 6.96 s) "What is inside a lithium cell? A steel can, a rolled up sandwich of electrodes, and a vent cap that lets gas escape.", placed at 0.4 s.
- Captions: `transcribe_project` local on the voice item, default preset, then `update_caption_style` with `fontStyle: "normal"` and `letterSpacing: 0`, and two words corrected with `update_caption_words` (Whisper heard "an event cap").
- Music: "Mysterious Background Music" by Antenalosmusic (CC0, Freesound) at volume 0.22, fades in and out.
- `set_project_duration` 8.0 to remove a black last frame, then a cloud export (saver tier, 720p).
