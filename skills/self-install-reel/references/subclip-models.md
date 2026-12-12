# Models and budget in Subclip

The original kit ran on outside generators. Here every paid step runs through Subclip's `generate_ai_media`, or through the creator's own Codex CLI for images. Model IDs and prices below are from Subclip's catalog in December 2026 and are examples only: always call `list_ai_models` and `estimate_ai_generation` with the exact inputs before spending. The live catalog wins.

## The creator's own generators first

- Images: if the creator's Codex CLI is signed in and its image tool works, offer it first for the first photo and every step edit (no Subclip credits). Read `read_subclip_skill` for `subclip-ai-generation`, file `references/creator-cli-generators.md`, for the check and the commands. Give it the previous photo as the input image for an edit. Bring each file in with `import_external_media`. A Codex CLI signed in with an API key only has no image tool: check first and fall back to Subclip.
- Video: the Grok CLI may be offered when it is signed in and works, but its clips take no end frame, so the joins will not land. Prefer Subclip for the clips.
- Ask once, then respect the choice.

## What the kit picked, and what Subclip offers

| Step | Kit's pick | In Subclip | Why |
| --- | --- | --- | --- |
| First photo (no real one) | GPT Image 2.6, medium | `gpt-image-2.6-flare`, `resolution: "medium"`, `aspectRatio: "9:16"` | The kit's own model, now in Subclip's catalog. Our test ran on `gpt-image-2.5-flare` before 2.6 arrived; it is still a fine fallback. |
| Step edits | Seedream 5.0 Flash, 2K | `seedream-5-lite`, `resolution: "2K"`, `aspectRatio: "9:16"`, the previous photo as the only `reference` (2.98 credits) | Seedream 5.0 Flash is not in the catalog; Seedream 5 Lite is the same family and kept the room steady. `nano-banana-2` (2.5 credits) is the fallback. |
| Clips | Wan 3.0, 480p, start + end frame | `p-video`, `resolution: "720p"`, `generateAudio: false`, `start_frame` + `end_frame` (2 credits a second) | Subclip's `wan-3` takes a start frame only (`supportsEndFrame: false`), and the whole format depends on the end frame. P-Video takes both, is the cheapest end-frame model in the catalog and renders 720p. |
| Clips, heavy rigid parts | | `seedance-2.5`, `resolution: "480p"`, `aspectRatio: "adaptive"`, start + end frame, no reference images | Use it when P-Video bends a bracket or board. It replaces Seedance 1.5 Pro, which Subclip retired. First and last frame mode needs `adaptive` (the clip follows the photos' 9:16) and cannot be mixed with reference images, videos or audio. |
| Clips, other end-frame models | | `p-video-2`, `seedance-2.5-flash` (480p, 4 s minimum), `ltx-2.5-fast`, `veo-3.1-lite`, `pixverse-v6`, `kling-v3` | The kit found that Kling melted rigid metal parts; avoid it for brackets. Hailuo takes no end frame. |
| Music | a free library track or a music made on the computer | `search_public_audio` (free; CC0 first) or `generate_music` | No voice: the format is music only. |
| Crop and paste | local image scripts | `edit_screenshot` (`crop`, and an `image` annotation to paste back) | Free, exact, no model. |

Check `supportsEndFrame: true` in `list_ai_models` before you pick a clip model. If a model's `duration` is fixed, pick the nearest allowed value.

## Video settings

- `aspectRatio: "9:16"`, `durationSeconds` 5 (one change) or 6 (a camera move plus a change).
- `sourceAssets: [{ sourceFileId: <start photo>, role: "start_frame" }, { sourceFileId: <end photo>, role: "end_frame" }]`. Both photos must be project files first: `import_external_media` with `addToTimeline: false`, or an imported generation.
- `generateAudio: false`. A clip may still carry a silent or model sound track: mute every clip on the timeline.
- Never submit a duplicate for a slow job. Keep the operation ID and check `get_ai_operation` every 15 to 30 seconds.

## Budget formula

`first photo + (photos - 1) x edit price + clip seconds x video price + one retry clip + one retry photo + render`

Examples at December 2026 prices:

- Test reel, 4 photos, 3 clips of 5 s on `p-video` 720p: 4 + 3 x 2.98 + 15 x 2 = about 43 credits, plus a retry allowance of about 13.
- Full reel, 8 photos, 7 clips of 5 to 6 s (about 38 s): 4 + 7 x 2.98 + 38 x 2 = about 101 credits, plus retries.
- With the creator's real photos the image part is 0. With Codex images it is 0 Subclip credits.

Quote model, number of outputs, durations, settings, the estimate and a retry allowance before the first paid call, and get approval for that scope. A larger bill needs a new decision.
