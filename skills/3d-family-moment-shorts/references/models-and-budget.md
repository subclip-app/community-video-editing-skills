# Models and budget in Subclip

The original format names no image or video model. It asks for the best video model you have, because faces and hands must be clean. Below is how that maps to Subclip. Model IDs and prices are from Subclip's catalog in December 2026 and are examples only: always call `list_ai_models` and `estimate_ai_generation` with the exact inputs before spending, the live catalog wins.

## Before any paid step: the creator's own generators

- Images: if the creator's Codex CLI is signed in and working, offer it first for the style lock and the key frames (no Subclip credits). Read `read_subclip_skill` for `subclip-ai-generation`, file `references/creator-cli-generators.md`, for the check and the commands. Bring each file in with `import_external_media`. A Codex CLI signed in with an API key only (no ChatGPT login) has no image tool: check first, and fall back to Subclip.
- Video: the Grok CLI may be offered when it is signed in and working. Otherwise use Subclip.
- Ask once, then respect the choice.

## Stage table

| Stage | Default in Subclip | Alternatives | Rough price |
| --- | --- | --- | --- |
| Style lock and character sheets | `generate_ai_media` image, `nano-banana-2.1`, 9:16, 2K (takes many reference images, holds faces well) | `gpt-image-2.5-flare`, `seedream-5-lite` (cheaper) | about 3 to 5 credits an image |
| Key frames (one per shot) | same image model, every character sheet attached as `reference` | skip them when the video model takes reference images (Seedance) | about 3 to 5 credits each |
| Final shots | `generate_ai_media` video, `kling-v3`, 9:16, key frame as `start_frame`, no sound | `seedance-2.5` 720p with the style lock and sheets as `reference` images (no key frames needed), `veo-3.1-fast` | Kling 3 about 14 credits a second; Seedance 2.5 720p about 20 a second |
| Drafts and tight budgets | `wan-3` at 480p or 720p from the key frame | `p-video-2` draft or base | Wan 3 about 2 (480p) to 4.25 (720p) credits a second; P-Video 2 about 1.3 to 2.6 |
| Music bed | `generate_music`, `lyria-3-pro`, instrumental | `elevenlabs-music` with an exact `music_length_ms`; free: `search_public_audio` | about 7 credits a track; free tracks cost nothing |
| Room sound | `search_public_audio` (cup, rain, fire crackle) | `generate_music` with `elevenlabs-sound-effects` | free |
| Narration (optional) | `generate_local_speech` for tests and drafts (free) | cloud: `get_voice_samples`, `set_approved_voice`, `generate_speech` | local is free |
| Captions | `transcribe_project`, `mode: "local"` | `mode: "cloud"` | free locally |

Why these: Kling 3 animates from an exact start frame, so the key frame made from the style lock decides the face. Seedance 2.5 accepts several reference images at once, which keeps the cast steady without key frames but costs more per second. Wan 3 and P-Video 2 are good enough to judge timing and acting in drafts.

## Video settings

- `aspectRatio: "9:16"`, `durationSeconds` 4 to 6, one action per shot.
- `generateAudio: false` (music and room sound come later), unless the creator wants model room sound.
- `sourceAssets`: the reference file must be in the project first (`import_external_media` with `addToTimeline: false`, or an imported generation), then pass its `sourceFileId`. For start-frame models `[{ sourceItemId: <key frame>, role: "start_frame" }]`; for reference models the style lock first, then the character sheets, each `role: "reference"`.
- Video models may return a clip with a sound track even with `generateAudio: false`; mute the clip on the timeline.
- Never submit a duplicate for a slow job. Keep the operation ID and check `get_ai_operation` every 15 to 30 seconds.

## What our test cost

A 19 s test film (style lock, 4 key frames at 1K on `nano-banana-2.1`, 3 clips of 5 s on `wan-3` at 480p, one still with a push in, local voice, free music) cost 46.2 credits in December 2026: 5 images at 2.86 and 3 clips at 10.63. Its cloud render on the saver tier at 720p cost 1 more. At 480p the clips are soft on a 1080 x 1920 export; use 720p or Kling 3 for a film you will post.

## Budget formula

`(sheets + key frames) x image price + final seconds x video price + retakes + music`

Example, 20 s organic film, 5 shots of 4 s, Kling 3 finals, one retake on the payoff, Lyria music: 2 sheets and 5 key frames at about 4 = 28, 20 s at about 14 = 280, a 4 s retake = 56, music 7. About 370 credits. The same film on Wan 3 720p: 28 + 85 + 17 + 7, about 137 credits. With Codex images the image part is 0 Subclip credits.

Quote model, number of outputs, durations, settings, the estimate and a retry allowance before the first paid call, and get approval for that scope. A larger bill needs a new decision.
