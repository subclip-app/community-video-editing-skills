# Viewport capture: from Blender to the Subclip timeline without a render

This skill never renders frames in Blender. The shot is played in Blender's viewport in Rendered (EEVEE) shading, the Subclip recorder records the Blender window, and the recording becomes a normal media item in Subclip. Everything below was measured in our test on 2026-12-10 (Blender 5.3, Apple M2, window 1470x836 points on a Retina screen).

## 1. Make the viewport show only the shot

Run once through `execute_blender_code`, after the camera exists:

```python
import bpy
win = bpy.context.window_manager.windows[0]
area = [a for a in win.screen.areas if a.type == "VIEW_3D"][0]
region = [r for r in area.regions if r.type == "WINDOW"][0]
space = area.spaces.active
space.shading.type = "RENDERED"          # EEVEE, the final look
space.overlay.show_overlays = False      # no grid, outlines or origins
space.show_gizmo = False
space.region_3d.view_perspective = "CAMERA"
bpy.context.scene.camera.data.passepartout_alpha = 1.0   # black outside the camera frame
with bpy.context.temp_override(window=win, area=area, region=region):
    bpy.ops.screen.screen_full_area(use_hide_panels=True)  # viewport fills the window
win = bpy.context.window_manager.windows[0]
area = [a for a in win.screen.areas if a.type == "VIEW_3D"][0]
region = [r for r in area.regions if r.type == "WINDOW"][0]
with bpy.context.temp_override(window=win, area=area, region=region):
    bpy.ops.view3d.view_center_camera()   # camera frame fills the viewport
result = {"ok": True}
```

- If Blender opened with its splash screen, close it first (it sits over the viewport in screenshots and recordings).
- The viewport can leave camera view on its own (a stray key press, another tool). Set `view_perspective = "CAMERA"` and `view_center_camera()` again right before every recording, and check with `get_screenshot_of_window_as_image`.
- The camera frame rarely matches the window's shape exactly. With the passepartout at 1.0 the margins are black and easy to crop in Subclip. In our test the margins were about 1.4 percent left and right, plus the macOS title bar (about 3.8 percent of the window height) at the top.

## 2. Make playback hold its frame rate

The recording is real time, so the viewport must play every frame at a steady rate. Measure it before recording with a small probe: start playback with `bpy.ops.screen.animation_play()` (inside a `temp_override` for the 3D view), register a `bpy.app.timers` callback that logs the time and `scene.frame_current` every half second, wait a few seconds, then read the log and stop playback with `animation_cancel(restore_frame=False)`.

What we measured on the M2 for a scene with a glass shell, five inner tubes, three labels and three lights:

| Setting | Viewport fps |
| --- | --- |
| Shadows on, curve text, blended inner parts | 10 to 20 |
| Shadows off (`scene.eevee.use_shadows = False`) | 21 to 27 |
| Plus text converted to meshes, lines as scaled cylinders | 30 early, then about 20 |
| Playing at 15 fps (`scene.render.fps = 15`) | a steady 15 |
| The same 15 fps playback while the recorder captured the window | about 11 on average |

Speed-ups, biggest first:
1. Turn EEVEE shadows off, and shadows off on rim and fill lights. Contact shadows can be faked with a soft dark plane.
2. Keep only the shell Blended; inner parts opaque (Dithered).
3. Convert finished text to meshes; draw leader lines as cylinders that scale in length.
4. Fast GI off, shadow resolution 0.5, no volumes.
5. Instances instead of copies for crowds, stacks and cities.
6. `scene.render.preview_pixel_size = '2'` helps when fill rate is the limit, at the cost of softer edges.

## 3. Play at half speed, speed up in Subclip

Screen capture costs the machine time too, so plan for it: set the playback rate low enough that every frame is drawn, record, then speed the clip up in Subclip.

1. `scene.sync_mode = 'NONE'` (Play Every Frame, so no frame is dropped).
2. `scene.render.fps = 15` for a 30 fps shot (half speed). Put it back to 30 after recording.
3. Play once from the first frame before recording, so every shader is compiled.
4. Start the recording, wait about 1 second on the first frame, then play once and stop automatically on the last frame with a timer:

```python
import bpy

def _stop_at_end():
    scene = bpy.context.scene
    screen = bpy.context.window_manager.windows[0].screen
    if scene.frame_current >= scene.frame_end or not screen.is_animation_playing:
        if screen.is_animation_playing:
            win = bpy.context.window_manager.windows[0]
            area = [a for a in win.screen.areas if a.type == "VIEW_3D"][0]
            with bpy.context.temp_override(window=win, area=area):
                bpy.ops.screen.animation_cancel(restore_frame=False)
            scene.frame_set(scene.frame_end)
        return None
    return 0.01

scene = bpy.context.scene
scene.frame_set(scene.frame_start)
win = bpy.context.window_manager.windows[0]
area = [a for a in win.screen.areas if a.type == "VIEW_3D"][0]
with bpy.context.temp_override(window=win, area=area):
    bpy.ops.screen.animation_play()
bpy.app.timers.register(_stop_at_end, first_interval=0.2)
result = {"playing": True}
```

5. Wait until `frame_current` equals the last frame, hold about a second, then stop the recording.

## 4. Record with the Subclip recorder

- `recording_status` first: if another recording runs, wait.
- `list_app_windows`, find the Blender window by app and title, and check `onScreen` is true. A window on another desktop cannot be captured: `start_recording` answers "The selected capture source is no longer available". Do not move other apps around; ask the creator to bring Blender's desktop to the front if needed.
- `start_recording` with `windowId`, a clear `name` (not starting with "QA-"), `clickEmphasis: "none"`, and no `cameraId`, `microphoneId` or `systemAudio`. The recording is screen only and silent.
- `stop_recording` when the last frame has held for a second.
- `get_recording`: the screen track is the full Retina size of the window (2940x1672 in our test).

## 5. Bring it into the project

- Import with `import_recording_to_project` and **`version: "raw"`**. The default edited version applies automatic wait cuts for agent recordings: in our test it cut the whole 16 s of playback down to 1.8 s, because nobody clicked or typed while the animation played.
- Find where playback starts and ends: `get_media_context` with `inspectAtSeconds` on a few moments, or a `get_timeline_contact_sheet` across the item. The first second is the held first frame; the end is where the last frame holds.
- `trim_media_item` with `sourceStartTime` at the first moving frame, `sourceEndTime` where the last frame is reached (plus any hold you want), and `playbackRate` = recorded playback span divided by the intended shot length. Our 180 frame shot took 16.3 s to play while recording; a rate of 2.33 gave a 7 s shot plus a 1 s hold of the last frame.
- `update_media_item` with `cropTop` (title bar), `cropLeft` and `cropRight` (camera margins), `fitMode: "cover"` and `muted: true`.
- Look at a contact sheet at 1 second steps. Check that the recording shows Blender's viewport and nothing else (no other window, no cursor, no splash).

## Limits to tell the creator

- The picture is EEVEE in the viewport: no Cycles path tracing, and soft shadows only if the machine can afford them.
- Timing can wobble slightly when the playback rate varied while recording. For slow camera moves it does not show; for precise beats on a voice, put the beat on the hold frames or nudge the trim.
- The output resolution is the window size. A 1470 point wide window on a Retina screen gives about 2860 pixels across after cropping, enough for a 1080p or 4K export.
- To change the shot, change the .blend and record again; then use `replace_media_item_source` on the timeline item so the cut and framing stay.
