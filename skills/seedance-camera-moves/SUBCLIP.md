# Shoot the six camera moves in Subclip

Written by Subclip, not by Andy Han. His guide in [andyhan/](andyhan/) is unchanged.

1. **Pick the models.** Call `list_ai_models`. His guide uses Seedance 2.6 for video and Seedream 5.5 for portraits on Higgsfield. In Subclip use the newest Seedance in the catalog for the shot and the image model the creator prefers for the portrait. Say which models you used.
2. **Quote first.** Call `estimate_ai_generation` for the portrait and for a 5 second 16:9 720p shot with audio, tell the creator the total and wait for a yes.
3. **Portrait.** `generate_ai_media` with his portrait prompt (change face, clothes and place to make it the creator's own, and update the same details in the video prompt).
4. **Shot.** `generate_ai_media` with the whole video prompt, headings included, and the portrait as the image reference. Keep the operation ID, check it with `get_ai_operation`, and never resubmit a job that is only slow.
5. **Block it in Blender first (optional).** With a Blender MCP connection, place gray stand-ins and animate the camera along the path, then record the viewport with the Subclip recorder. Use the recording to set the seconds in the CAMERA section, and show it next to the result like his reel does.
6. **Edit.** `import_ai_operation_to_timeline`, then `view_frame` at 0 s, the arrival time and the last frame. If the reveal or face is missing, change one section of the prompt and try again.
7. **Reel layout like his.** On a 9:16 canvas, put the Blender blocking on top and the shot below, the move name as a label, and a short hook title. Export with `export_video` when the creator asks.
