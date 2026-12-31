# Layouts for a vertical talking head short

All sizes are on a 1080x1920 canvas.

| Layout | Use it for | How in Subclip |
| --- | --- | --- |
| Face card | The opener on a tight camera box, and graphic beats | The face in a rounded card at 86% to 90% width, the face filling most of it, hook title or graphic above, captions below on the canvas. Never smaller |
| Full face | Opinions, the hook and the payoff | `update_media_item` cover with `sourceZoom` and `focusX`/`focusY`, face upper middle, eyes about a third down |
| Face plus card | A list item, a number, a name said aloud | Face lowered (`add_media_keyframe` position), a motion graphics template from `list_motion_graphics_templates` (imported with `add_runtime_layer`) above the head between y 250 and the forehead |
| Split | Comparing two things, showing a screen or notes that say what is spoken | `apply_two_way_split_scene` with `direction: "vertical"`: screen on top, face below, each framed with `update_media_item` |
| Picture in picture | A screen recording the viewer must read | Screen fills the frame, the face in a rounded box bottom corner, above y 1470 |

Rules:

- Change layout on a jump cut with a hard switch; elsewhere a move of about 0.25 s.
- Vary layouts every 4 to 8 seconds so the picture never sits still for long.
- A layout change replaces the framing: re-check the face and captions on a frame after each one.
- The opener is the face: full face on a wide source, a face card with the hook above it on a tight camera box. The raw screen recording never opens a short.
- Split from one tutorial recording: pass the same item id as tutorial and presenter to `apply_two_way_split_scene`; it clones the scene and mutes the copy.
