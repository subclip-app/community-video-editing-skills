# Subclip workflow and costs

The original kit ran its images and clips through the Higgsfield MCP and its voice, timing, captions, sound and final render through local scripts and an ElevenLabs key. This edition does every step with Subclip tools and the creator's Subclip credits. No outside key, no scripts.

## Map from the kit to Subclip

| kit step | Subclip |
| --- | --- |
| Topic research from outliers | the agent's own research; the creator picks |
| Script and hook | text in chat, approved before any generation |
| ElevenLabs voice, one take per line | `generate_speech` with an ElevenLabs model from `list_ai_models` after `get_voice_samples` and `set_approved_voice`, or free `generate_local_speech`; import with `import_speech_to_timeline` or `import_generated_audio_to_timeline` |
| Silence trimming script | audio item placement and source trims with `update_audio_item` |
| Whisper word timing | `transcribe_project` in local mode, `get_transcription_status`, `update_caption_words` |
| Shot list file | a shot table in chat and in `update_project_director_brief` |
| Nano Banana 3 style key, sheets, sets, start frames | Codex CLI images first (`import_external_media`), else `generate_ai_media` kind image with the newest Nano Banana in `list_ai_models` (for example `nano-banana-2.1`), earlier images as `sourceAssets` references |
| HappyWan clips | `generate_ai_media` kind video with `wan-3` (closest model), the start frame in `sourceAssets` with `role: "start_frame"` |
| Seedance 2.5 fallback | `generate_ai_media` kind video with `seedance-2.5`, reference images only |
| Strip music from clip audio | generate without audio, or mute clips with `update_media_item` |
| Caption file and burn-in | native dynamic captions: `update_caption_style`, `arrange_dynamic_caption_pages` |
| Sound effect bank | `search_public_audio` and `import_public_asset_to_timeline`; `generate_music` with `elevenlabs-sound-effects` only to fill a gap |
| Music from a stock site | `search_public_audio` or `generate_music` (instrumental) |
| Assembly script, loudness, export | native timeline, `update_audio_item` levels, `export_video` when asked |

## Tool order for one short

1. `read_subclip_skill` (`subclip-video-editor`, then generation, TTS, captions, music, export skills).
2. `get_ai_credit_status`, `list_ai_models`.
3. `create_project` (1080 by 1920). Keep its ID for every call.
4. Voice lines, imported and placed. `transcribe_project`, fix words.
5. Style key, sheets, sets: generate, import, show the creator.
6. Start frames, then clips. Poll `get_ai_operation`; import with `import_ai_operation_to_timeline`; place and trim with `update_media_item` and `trim_media_item`; native moves with `add_media_keyframe`.
7. Captions: `update_caption_style`, `arrange_dynamic_caption_pages`.
8. Sound: `search_public_audio`, `import_public_asset_to_timeline`, `update_audio_item`.
9. `set_project_duration` to the last word plus 1 s at most.
10. `get_timeline_contact_sheet`, `view_current_frame`.
11. Export on request: `get_export_configuration`, `list_render_queue`, `export_video`, `get_export_status`.
12. `update_project_director_brief`, `write_session_summary`.

One timeline edit at a time. Independent generations may run together inside the approved budget. Re-read the lane after each edit and use the returned item IDs.

## Budget formula

Prices move; quote with `estimate_ai_generation` for the exact inputs. December 2026 catalog values:

| item | credits |
| --- | --- |
| Nano Banana 2.1 image, 2K | about 4.3 (1K about 2.9) |
| Wan 3 video, per second | about 2.1 at 480p, 4.3 at 720p, 8.5 at 1080p |
| Seedance 2.5 video, per second, image references | about 8.7 at 480p, 19.7 at 720p |
| Seedance 2.5 video, per second, with a reference video | about 36.6 at 480p, 82 at 720p |
| ElevenLabs v3 speech | about 8.5 per 1,000 characters |
| Local voice, local captions, public sound effects, Codex images | 0 Subclip credits |

`sheets and sets x 4.3 + start frames x 4.3 + animated seconds x video rate + music (if generated) + speech (if cloud)`

A full 95 s short with 6 sheets and sets, 15 start frames, 15 Wan 3 clips of 5 s at 480p and a local voice: about 26 + 64 + 160 = 250 credits. A 20 s test with one sheet, two start frames and two Wan 3 clips of 5 s at 720p: about 4.3 + 8.6 + 42.5 = 55 credits.

Add about 15 percent for re-rolls to the quote. A larger bill needs a new approval.

## Operations

- Generation returns an operation ID. External clients poll `get_ai_operation` every 15 to 30 s; in-app agents wait for the completion event. Do not submit a duplicate because a job is slow.
- Images must be in the project (library or timeline) before they can be used as `sourceAssets`.
- Do not store temporary signed URLs in notes.
- Video items that replace a still: `import_ai_operation_to_timeline` with `replaceItemId`.
- A Wan 3 job shows a reserve (about 10.6 credits for a 4 s 480p clip) while it runs; the charge on completion was the estimate (8.5).
- A cloud render can finish and still fail on download. Do not pay twice: call `export_video` again with the same settings; when it offers the finished render, the creator's answer `whenFinished: "use"` fetches that file without a new render.
- `generate_local_speech` and `import_public_asset_to_timeline` can time out under load. Check the project (or the output folder) before you retry, so you do not import twice.

## Test run (December 2026)

A 23.6 s cut of the Violet Jessop story (Olympic 1911, Titanic 1912, Britannic 1916) in project `Test-1210-ink-true-story-shorts`:

- One Nano Banana 2.1 character sheet (1K, 16:9, 2.86 credits) and one hook start frame (2K, 9:16, the sheet as a reference, 4.29 credits).
- Two more painted 2K stills (4.29 credits each) with the sheet and the hook start frame as references: a Titanic 1912 flashback on the tilted boat deck and a name reveal portrait in the rescue boat, each with a slow `sourceZoom` and focus push.
- Two Wan 3 clips of 4 s at 480p from that start frame (8.5 credits each): a fast push-in to her shocked face, and the jump with a whip up to the propellers.
- Local voice `javert`, one call per line, tightened on the timeline; local Whisper captions in the yellow spec; a CC0 pizzicato bed with one stop-down before the name reveal; whooshes, a whip and an impact on the cuts.
- Generation total 32.73 credits, plus the saver cloud renders.
- What we changed after the test: tighten local speech by importing one copy per sentence, and put punctuation back into captions. The first cut used crops of the white character sheet for two shots; they broke the painted look, so we replaced them with the two painted stills above. Never show the sheet itself in the film.
