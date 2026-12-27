# Re-angle an existing clip

Written by Subclip. The idea comes from the Higgsfield blog post "25 Camera Moves With Seedance 2.5" by @adilinthewildtempo ([blog](https://higgsfield.ai/@adilinthewildtempo/blogs/25-camera-moves-with-seedance-2-5), [reel](https://www.instagram.com/reels/DgG5-6qiBBP/)). That page is all rights reserved, so nothing from it is copied here: read it there for their own 25 prompts. Below is our own way to do the same job in Subclip.

The still frame route in SKILL.md invents a new moment for every angle. This mode keeps the moment the creator already filmed, and only changes where the camera is and how it moves. Use it when the performance, the timing or the lip movement in the clip must stay.

## What you need

- One continuous clip with no cuts, about 4 to 15 seconds. Longer clips cost more and drift more.
- A video model in `list_ai_models` that takes a source video (`acceptedInputs` includes `video` and `operations` includes `video_to_video`). Today that is Seedance 2.6 or 2.5 in Subclip. Name the model you use.
- The same length and aspect ratio for the new shot as the source.

## Build the prompt in four parts

1. **The rule of the reshoot.** Say in one short paragraph that the clip is the same moment seen by a second camera, not a new scene. Everything inside it keeps its place, path, speed and timing: people, vehicles, animals, props, gestures, blinks, mouth movement, light, weather and colour. Only the camera is new, and the original framing is to be ignored.
2. **One camera line.** Name the move, then give the rig (locked tripod, rail, pedestal, crane, drone, handheld, gimbal), the opening framing, the closing framing, and when the move ends in seconds. Short moves read best: finish in about 1 to 1.5 seconds and hold. Then say what does not move ("no zoom", "the subject keeps its height").
3. **One take.** One continuous shot in real time with natural motion blur, no cuts, no dissolves, no speed ramps.
4. **Keep out.** A short list of what must not appear: the old framing, cuts, slow motion, extra or missing people, bent geometry, new text or logos.

Change only part 2 between versions. Parts 1, 3 and 4 stay word for word, so every version reads as the same moment.

## Camera lines to start from

Our own wording. Adjust the framing words to the clip.

| Move | Camera line |
| --- | --- |
| Tilt up | Locked tripod, the lens only pivots up. Open on the subject's hands or base, end with the face on the upper third by 1.3 s, then hold. |
| Pan | Locked tripod, the lens only turns sideways. Open on empty space beside the subject, land on the subject by 1 s, then hold. |
| Dolly in | Camera rolls straight forward on a rail with a fixed lens, from medium wide to a medium close-up by 1.1 s, then hold. |
| Dolly out | Camera rolls straight back on a rail with a fixed lens, from a medium close-up to medium wide by 1.1 s, revealing the room, then hold. |
| Truck | Camera slides sideways on a level track without turning, near objects crossing faster than the subject, settled by 1.2 s. |
| Tracking follow | Camera travels beside the subject at its speed, keeps it the same size in frame through every turn it makes in the clip. |
| Arc | Camera curves about 30 degrees around the subject at the same distance, keeping it centred, settled by 1.3 s. |
| Boom up | Camera rises straight up on a pedestal by about 30 cm over 1.2 s with the angle almost unchanged; the subject stays at its own height. |
| Low angle | Camera placed near the floor looking up at the subject, locked, the ceiling or sky behind the head. |
| High angle | Camera placed well above eye level looking down at the subject, locked. |
| Top down | Camera straight above the subject looking down, locked or turning slowly. |
| Dutch angle | Camera tilted about 15 degrees on its lens axis, locked, the horizon clearly slanted. |
| Handheld | Operator at chest height, constant small shake, one sway and a late correction, the subject always in frame. |
| Zoom in | Camera stays put; only the focal length grows, framing tightens to a close-up by 1.2 s. Perspective stays flat, nothing moves closer. |

## Run it in Subclip

1. `get_media_context` on the source clip; look at the contact sheet and note who is where and when.
2. If the clip has cuts, `trim_media_item` or `split_timeline_item` to one continuous part, then export that part, or pick a clean range.
3. `estimate_ai_generation` with the model, the source length, resolution and audio choice, and the source video as an asset. Quote the creator and wait for a yes. A pack of moves is one quote per move; offer 3 to 5 first.
4. `generate_ai_media` with `sourceAssets: [{ sourceFileId, role: "source_video" }]`, the four-part prompt and the source's length and aspect ratio. Keep each operation ID; never resubmit a slow job.
5. `import_ai_operation_to_timeline`, then `view_frame` at the start, the end of the move and the last frame. Check that people still do the same thing at the same time as in the source. If the model invented a cut or changed the action, shorten the clip or simplify the camera line.
6. Cut the versions to the beat as in SKILL.md step 4. The original clip and its new angles cut together like a multi camera shoot.
