# How this differs from nearby skills

This skill starts from a finished video someone else (or the creator) made and answers two questions: how was each shot made, and how do I recreate it with Subclip. No other skill in this repo does a shot-by-shot production breakdown.

| Skill | What it does | Difference |
| --- | --- | --- |
| `reanimate` | Recreates one animation from a video as an editable HyperFrames layer and checks it frame by frame side by side | Goes deep on one animated or code-rendered shot; this skill covers every shot and its method first. Hand a `code_render` or `anim_2d` shot to reanimate when the remake must move the same |
| `video-shotcraft` | Product promos built from 124 shot recipe cards and beat-aligned cuts | Designs new shots from recipes; this skill reads the shots out of a reference first. Use shotcraft recipes when the remake needs a new shot the reference does not have |
| `higgsfield-to-subclip` | Relight or swap the background of the creator's own footage with video-to-video | One technique for live footage; this skill may route a `bg_replace` or `restyle` shot to it |
| `camera-angle-prompts-guide` | Camera angle names and prompts | Vocabulary for the shot sizes and angles this skill writes in the shot list |
| `trendjack-animator` | Trending animated ad formats with audio-first timing | Fixed formats; this skill copies the structure of any one reference |
| `moment-reel` | One famous sports moment as a cartoon story reel | A story format, no reference video breakdown |
| `cut-to-the-beat` | Cutting to music beats | Use it when the breakdown shows the cuts lock to the music |
| Subclip built-in `subclip-style-sampling` | Borrows the look and pacing of a reference for new original scenes | Only a style brief; no shot list, no per-shot method, no remake plan |
| Subclip built-in `subclip-creator-style` | Learns the creator's own channel style | For their own back catalogue, not one reference video |

Frame-exact rebuilds: `reanimate` and some HyperFrames tools rebuild a whole video as HTML frame by frame and check it against the original with a diff. That is a different goal (a pixel-matching copy). This skill plans a remake with the creator's own material and Subclip models and keeps the timeline editable.
