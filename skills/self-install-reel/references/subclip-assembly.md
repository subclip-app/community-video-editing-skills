# Native assembly in Subclip

The kit stitched clips, drew the hook box and mixed music with local scripts. Here every step is a native, editable Subclip edit. One edit call at a time, the same `projectId` on every call, and re-read state (`get_project_outline`, `read_project_section`) after each edit. If a call times out, re-read before you retry: it may have applied.

## 1. Project and photos

1. `get_project_outline`. Create a vertical project with `create_project` (`canvasPreset: "vertical"`, 1080 x 1920) or reuse the creator's.
2. Import photos with `import_external_media` (`addToTimeline: false`) so their `fileId` can be a `start_frame` or `end_frame`. Look at them with `get_media_context` before describing them.
3. Crop trick: `edit_screenshot` with `filePath` = the wide photo, `crop: { x, y, width, height }` in source pixels, a 9:16 box (width = height x 0.5625), and `frame: { backgroundOn: false }`. Write down the box. Import the saved file and run the step edit on it.
4. Paste trick: `edit_screenshot` with `filePath` = the wide photo, `annotations: [{ type: "image", imagePath: <edited close-up>, x, y, width, height }]` = the same box, `frame: { backgroundOn: false }`. Import the saved file and run the next edit on it, so the seam blends.

## 2. Clips back to back with no gaps

1. Import each finished clip with `import_ai_operation_to_timeline` at the running start time (clip 1 at 0, clip 2 at the end of clip 1, and so on). Mute each with `update_media_item` (`muted: true`).
2. Every clip but the last ends on the same photo the next one starts on. Trim one frame off the end of each with `trim_media_item` (`sourceEndTime` = clip length minus one frame: 0.042 s at 24 fps, 0.033 s at 30 fps), then move the next clip to the new end (`timelineStartTime`). The steps then flow with no frozen frame and no gap.
3. Dead time: trim a still second at the start or end with `sourceStartTime` / `sourceEndTime`. A slow clip: `playbackRate` 1.1 to 1.2.
4. Hold the finished job about 1 s: import the last photo as a still right after the last clip (`import_external_media` with `startTime` and `durationSeconds: 1`), or slow the last half second of the last clip.
5. Fit and fill: set `fitMode: "cover"` on every clip and still (imports default to `contain`). `p-video` returns 704 x 1280, a hair narrower than 9:16, so `contain` leaves thin bars.

## 3. Hook box, exactly 3 seconds

Two text items so each line gets its own black box, like the original:

```
add_text_overlay { projectId, text: "How to install", look: "card", cardColor: "#000000", textColor: "#FFFFFF",
                   font: <a bold sans from list_fonts>, fontSize: 84, x: 50, y: 20, startTime: 0, duration: 3 }
add_text_overlay { projectId, text: "A floating shelf", look: "card", cardColor: "#000000", textColor: "#FFFFFF",
                   font: <same>, fontSize: 84, x: 50, y: 25.5, startTime: 0, duration: 3 }
```

Then adjust with `update_text_item` if needed (`backgroundBorderRadius` about 18, `backgroundPadding` about 22, bold weight). The two boxes sit close, one under the other, in the upper third. Keep them inside x 11% to 89% and y 12% to 77% (the Instagram safe zone). They end at 3.0 s with a hard cut, no fade.

## 4. Music

1. `search_public_audio` with a query like "upbeat hip hop instrumental" or "lofi beat"; prefer CC0, else CC BY and credit the author in the post. Or `generate_music` for an instrumental of the reel's length.
2. Import with `import_public_asset_to_timeline` (or import the completed `generate_music` operation), `startTime: 0`.
3. `update_audio_item`: volume so the peak stays under -1 dB, a 1 s `fadeOut`, end at the reel's end.
4. No voice and no captions: the format is music only.

## 5. Length and checks

1. `set_project_duration` to the end of the last item. No blank tail.
2. `get_timeline_contact_sheet` over the reel.
3. `view_current_frame` (with `timeSeconds`) at 0.1 s before and after every join. The two frames must match. A jump means: trim more, redo the clip with a sharper end-state prompt, or add a step photo.
4. `view_current_frame` at 0.5 s (hook readable) and 3.1 s (hook gone).
5. Tell the creator to check the music level by ear.

## 6. Export

Only when asked: `get_export_configuration`, `list_render_queue` (no duplicate exports), then `export_video` at 1080 x 1920. Record the plan and results with `update_project_director_brief` and `write_session_summary`.
