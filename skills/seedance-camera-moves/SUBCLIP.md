# Shoot the camera moves in Subclip

Written by Subclip, not by Andy Han or Simone Ferretti. Their guides in [andyhan/](andyhan/) and [sferro21/](sferro21/) are unchanged.

1. **Pick the models.** Call `list_ai_models`. Both guides use Seedance 2.6 for video, and Andy uses Seedream 5.5 for portraits, on Higgsfield. In Subclip use the newest Seedance in the catalog for the shot and the image model the creator prefers for the portrait. Say which models you used.
2. **Quote first.** Call `estimate_ai_generation` for the portrait and for each shot (Andy: 5 s, or 6 s for moves 11 and 12, 16:9, 720p, with audio; Simone: 16:9, the length the move needs), tell the creator the total and wait for a yes.
3. **Portrait (Andy's moves).** `generate_ai_media` with his portrait prompt. Change face, clothes and place to make it the creator's own, and update the same details in the video prompt.
4. **Shot.** `generate_ai_media` with the whole video prompt, headings included, and the portrait as the image reference. For Simone's moves, rewrite the context block for the creator's story and keep the camera block word for word. Keep the operation ID, check it with `get_ai_operation`, and never resubmit a job that is only slow.
5. **Block it first (optional).** Build the move as a grey three.js scene in a Remotion layer (`add_runtime_layer`, `ThreeCanvas` from `@remotion/three`, camera driven by the frame), with the same lens in mm. The `camera-blocking-previs` skill has the full method and a dolly zoom to start from. Use the render to set the seconds in the CAMERA section, or pass it as the motion reference when the chosen model takes a reference video.
6. **Edit.** `import_ai_operation_to_timeline`, then `view_frame` at 0 s, the arrival time and the last frame. If the reveal or face is missing, change one section of the prompt and try again.
7. **Reel layout like theirs.** On a 9:16 canvas, put the blocking on top and the shot below (Andy), or the shot on top and a camera map with the lens below (Simone), the move name as a label, and a short hook title. Export with `export_video` when the creator asks.
