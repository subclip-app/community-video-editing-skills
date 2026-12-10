# Subclip models for each step

Everything runs through Subclip's MCP tools and the creator's Subclip AI credits. No outside account or key. Model ids and inputs below were checked against Subclip's model catalog source on 2026-12-10. Always re-check with `list_ai_models` and quote with `estimate_ai_generation`: the live catalog wins over this file.

## Step table

| Step | Default | Alternatives | Rough price (credits) |
|---|---|---|---|
| Character portrait and sheet | The creator's Codex CLI image tool (no Subclip credits) | `generate_ai_media` image with `nano-banana-2.1` (used in our test) or `gpt-image-2.5-sunburst` / `gpt-image-2.5-flare` at quality `medium`. gpt-image 2.6 from the kit was not listed on 2026-12-10 | 2.86 for nano-banana-2.1 at 1K; 4 per gpt-image 2.5 image at medium |
| Face swap on a filmed clip | `p-video-replace`, 720p | `seedance-2.5` reference mode, 720p | 2.55 per output second (7.65 for a 3 s clip, quoted 2026-12-10); Seedance with a video input is about 82 per second |
| Reaction with no clip | `wan-3` image-to-video, 480p (used in our test) or 720p | `seedance-2.5` with the portrait as first frame | 2.125 per second at 480p (8.5 for 4 s), 4.25 per second at 720p |
| Sound under the hook | A sound the creator owns, or `search_public_audio` | `generate_music` for a short bed | free from the public library |
| Captions and AI tag | `add_text_overlay` | none needed | free |

Prices are credits from the catalog rates at the time of writing. Quote live before spending.

## Why not Wan for the swap

The kit swapped faces with Wan 3.0 Prime in reference-video mode: a reaction clip as Video 1, the sheet and the portrait as Image 1 and Image 2, 9:16, 720p, duration rounded up to a whole second. That mode works like Wan Animate's character replacement. Subclip's `wan-3` exposes only `prompt`, an optional first-frame `image`, `duration` (2 to 30 s), `resolution` (480p, 720p, 1080p), `aspect_ratio` (ignored when an image is given) and `negative_prompt`. It has no reference-video input, so it cannot copy motion from a clip. If a later catalog adds a Wan reference-video or Wan Animate model, prefer it and update this file.

## p-video-replace (default swap)

Our 2026-12-10 test did not run this model (no consented reaction clip). The inputs below come from the catalog; check them with `list_ai_models` and quote before the first run.

Inputs, as Subclip passes them:

- `sourceAssets`: the reaction clip with `role: "source_video"` (motion and sound source), plus 1 to 3 identity images with `role: "reference"`. Use the sheet and the portrait.
- `prompt`: sent as the model's placement instruction. Use the swap prompt in `prompts.md`.
- `resolution`: `720p` (default) or `1080p` (twice the price). 720p is enough.
- `settings`: `save_audio` (default true), `ignore_audio`, `target_fps` (`original`, `24`, `48`; keep `original`), `turbo` (faster, slightly lower quality; fine for drafts), `seed`.

Output length follows the source clip, so trim the clip to 2 to 3 seconds before you send it. A shorter source is also cheaper.

## seedance-2.5 (fallback swap)

- `sourceAssets`: the clip with `role: "source_video"` and the sheet and portrait with `role: "reference"`. Refer to them in the prompt as [Video1], [Image1] and [Image2].
- `aspectRatio: "9:16"`, `resolution: "720p"`, `generateAudio: false`, `durationSeconds` = the clip length rounded up to a whole second.
- Reference videos may total up to 30 seconds. The video-input rate is several times the plain rate: quote it every time.

## wan-3 (no clip yet)

- `sourceAssets`: a 9:16 version of the portrait with `role: "start_frame"` (or the legacy `sourceFileId`).
- `resolution: "480p"` (enough for a phone look, 8.5 credits for 4 s) or `"720p"`, `durationSeconds` 4, prompt and negative prompt from the reaction motion section of `prompts.md`.
- Set `settings: { "enable_prompt_expansion": false }` so the model does not add actions you did not ask for. In our test the hand rose to the mouth exactly as written.
- Frame 0 is the start image. With a calm portrait, trim about 0.5 s off the start so the hook opens mid-reaction.
- The output carried a sound track although `generateAudio` was false. Mute it on the timeline.
- The listing's price label shows the 720p rate; `estimate_ai_generation` with `resolution: "480p"` gives the real, lower quote.

## Operations

Keep each operation id. In-app agents end the turn after an accepted job and resume on its completion event. External clients check `get_ai_operation` at sensible intervals. Never submit a duplicate because a job looks slow. Import with `import_ai_operation_to_timeline`.
