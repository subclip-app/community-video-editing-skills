# Finish the Blender scene in Subclip

Written by Subclip, not by Brandon Lerry. His files in [lerry/](lerry/) are unchanged.

His skill builds and lights the scene in Blender. Subclip takes it from there: record the animation, cut it, add titles and sound, and export.

## 1. Build in Blender

Follow his skill stage by stage. Drive Blender with a Blender MCP connection or with his helper scripts in background Blender. His helpers were tested on Blender 4.5. On Blender 5.x they still run but print a `World.use_nodes` deprecation warning, which you can ignore.

## 2. Record the viewport, do not render frames

For a quick video, skip the long frame render.

1. Set the viewport to Material Preview or rendered EEVEE, look through the scene camera and hide overlays.
2. Start the Subclip recorder on the Blender window with `start_recording`, muted.
3. Play the animation once (the push-in, the levitation or the vortex), then call `stop_recording`.
4. Bring the recording into your project with `import_recording_to_project`.

A full Cycles render from his rendering stage is still the right choice for a final film. The viewport recording is for drafts, demos and social clips.

## 3. Or bring the scene in as 3D

For a short object shot, export one embedded `.glb` from Blender and place it with `add_glb_3d_layer`. Subclip renders the 3D layer itself, and you can key the camera with `set_3d_keyframe_sequence`.

## 4. Cut and finish

1. Trim with `trim_media_item` and order shots with `update_media_item`.
2. Titles from the text templates, `add_text_overlay` for labels.
3. Sound: a riser and whoosh for the vortex beat from `search_public_audio`, music with `generate_music` if the creator wants it.
4. Check the cut with `get_timeline_contact_sheet` and `view_frame` at each cut.
5. Export with `export_video`.

## Props from images

His stage 3 makes a prop image and turns it into a 3D model with Tripo. Subclip can make the prop image (`generate_ai_media` with an image model, after `estimate_ai_generation`). Generate the 3D model in Tripo or another image to 3D service with the creator's own account and budget, then import it into Blender and check it the way his asset review asks.
