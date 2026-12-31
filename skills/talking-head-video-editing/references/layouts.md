# Layouts for a vertical talking head short

All sizes are on a 1080x1920 canvas.

| Layout | Use it for | How in Subclip |
| --- | --- | --- |
| Full face | The opener, opinions, the hook and the payoff | `set_media_framing` cover, face upper middle, eyes about y 640 |
| Face plus card | A list item, a number, a name said aloud | Face lowered (`add_media_keyframe` position), a text card or `add_html_motion_graphic` above the head between y 250 and the forehead |
| Split | Comparing two things, showing a screen or app | Face in the bottom half, screen or picture in the top half, each cropped to fill |
| Picture in picture | A screen recording the viewer must read | Screen fills the frame, the face in a rounded box bottom corner, above y 1470 |

Rules:

- Change layout on a jump cut with a hard switch; elsewhere a move of about 0.25 s.
- Vary layouts every 4 to 8 seconds so the picture never sits still for long.
- A layout change replaces the framing: re-check the face and captions on a frame after each one.
- The opener is always full face. The raw screen recording never opens a short.
