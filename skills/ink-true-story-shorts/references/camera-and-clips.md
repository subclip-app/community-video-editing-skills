# Camera and clips

In this style the camera never rests. It runs a fast chain of short, different moves (0.5 to 2 s each: a lateral track, a crane up, a push in) and hides each join with a whip. This file covers how to get that out of a video model in Subclip.

## One clip, one camera take

- A generated clip is 4 to 8 s and holds 2 to 5 shots, written with timings: `SHOT 1 (0.0 to 0.6 s): [shot] WHIP DOWN TO SHOT 2 (0.6 to 1.8 s): [shot]`.
- Group the shot list into unbroken camera takes. A glide from one face to another to a third is one take.
- Do not pack unrelated shots into one generation; the model then cuts between near-static framings. Pack only very short montage shots (under 0.5 s) and write their cut points.
- Write each move as direction, amplitude and speed with times: "tracks right with large amplitude at fast speed, 0.2 to 1.0 s".
- Write each move for the shot's real on-screen length, not stretched over the clip.
- Say "keeps moving until the last frame": video models tend to slow down at the end.
- Foreground objects pass beside the lens, never through it. A camera flying into a post smears the clip.

## Routes in Subclip

The kit used HappyWan and Seedance through Higgsfield. In Subclip, check `list_ai_models` and pick per clip:

| route | model | inputs | use when | price (Dec 2026, check live) |
| --- | --- | --- | --- | --- |
| Start frame | `wan-3` (closest to the kit's HappyWan, same Wan family) | one 9:16 start frame made from the sheets and the location, passed in `sourceAssets` with `role: "start_frame"` | default; the frame keeps the cast on model and the clip follows the action | about 2.1 credits/s at 480p, 4.3 at 720p |
| References | `seedance-2.5` | style key, location and sheets as reference images, no start frame | a character must appear from angles no start frame shows | about 8.7 credits/s at 480p, 19.7 at 720p |
| References plus camera video | `seedance-2.5` with one reference video | as above plus a 2 to 4 s camera-move clip the creator owns | only when words do not move the camera; about four times the price | about 36.6 credits/s at 480p |

On Subclip's Seedance 2.5 a start frame (`role: "start_frame"`) and reference images (`role: "reference"`) cannot be combined in one generation. The kit's tests found the same limit in HappyWan: without a sheet, start-frame-only clips redraw a recurring character from scratch, so make the start frame with the sheets as references first.

A camera reference video must be the creator's own footage or properly licensed, and look nothing like the shot (its people and objects get pasted in). Never use clips from another channel. Say in the prompt that the video is only for camera motion and list what not to take from it.

## Clip prompt skeleton

```
[Start frame route] The first frame is given. [Reference route] Image 1 is the style key, image 2 the location;
images 3 and on are character reference sheets, not frames: [names].

[Setting], 2D animated film. It opens on [what is happening]. The camera never stops.
SHOT 1 (0.0 to 1.2 s): [shot], the camera [move, direction, speed], [what passes beside the lens].
WHIP RIGHT TO SHOT 2 (1.2 to 2.6 s): [shot], the camera [move].
CRASH ZOOM TO SHOT 3 (2.6 to 4.0 s): [shot].
Characters keep acting the whole time. The camera keeps moving until the last frame.

Keep the flat cel look of the references: black ink outlines, scratchy ticks, flat matte colours,
flat rose pink skin, no glow, no gradients, never 3D rendered or photographic.
No music. No text, no captions, no subtitles.
```

Negative prompt (Wan 3 takes one): photorealistic, 3D render, anime, glossy shading, gradients, text, subtitles, watermark, static camera, morphing faces.

## Draft, check, finish

1. Quote the whole batch with `estimate_ai_generation`, get approval.
2. Generate clip 1 at 480p. Check it against the sheets frame by frame (it drifts most): faces, skin, clothes, ink look, camera moving in the last third, no text.
3. Generate the rest of the drafts. Independent generations can run together within the approved budget; timeline edits stay one at a time.
4. A miss gets one re-roll with the problem named. A second miss: switch route, or make the shot a still with a native move.
5. Keepers at 720p only when the creator approves the extra cost.

## Retiming and transitions in the edit

- Beats come back a little early or late. Trim each shot to its words with `trim_media_item` and `update_media_item` (start and end on the timeline). Import the same clip again for a second shot and trim that copy.
- Speed a stretch up or down with the media item's playback rate when the schema offers it; 0.6x to 2x looks natural.
- Shots between clips meet on a hard cut at a sentence start. Whips inside a clip come from the model. When a needed whip is missing, cover the cut with a whoosh and a short `add_media_keyframe` slide (x moves 8 to 12 percent in 0.15 s) on the outgoing shot.
- Shots you do not animate get a native move with `add_media_keyframe`: push in (`sourceZoom` from about 1.3 to 1.5) or a drift (`focusX` or `focusY` moving across the picture), linear or ease-out, never a still frame. Crop from a painted 9:16 start frame or a clip moment, not from a white-background sheet.

## What failed in the kit's tests (do not repeat)

- Reference clips with content like the shot: the model pasted their characters and props in, once even a face.
- Separately made keyframes for one move: the set morphed between them while the camera barely moved.
- Keyframes cropped from one big picture: stable sets, but it read as a flat still sliding across the frame, with no depth and no acting.
- One slow continuous dolly: right speed on average, wrong feel.
- Asking for "rim light" on characters: wrong for this look.

## Storyboard strip for big moves

When a shot needs a real change of perspective, draw the start, middle and end camera positions as three tall panels in one 16:9 image (same set, same cast). Split it into three 9:16 frames. Animate panel 1 to 2, then 2 to 3, as two clips, so characters cannot vanish mid-move. On Wan 3 use each panel as a start frame.
