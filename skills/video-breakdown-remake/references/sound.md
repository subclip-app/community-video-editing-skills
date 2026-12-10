# Sound breakdown and rebuild

Modified file (Apache-2.0 section 4b): translated from Chinese and adapted for Subclip from `skills/rea-video/references/audio.md` in JuneYaooo/rea-video at commit e8aa322. Changes: the stem splitter, pitch measures and outside TTS and music tools are replaced by Subclip's transcript, audio analysis and native audio tools; source priors and pitfalls are kept.

## What Subclip measures

| Question | Tool | How far to trust it |
| --- | --- | --- |
| Words and their times | `transcribe_project` with `purpose: "reference"`, then `get_reference_transcript` | High for clear speech |
| Speech segments, speakers | `get_audio_analysis` speech part (from the transcript, else voice activity) | Medium; two similar voices can merge |
| Music BPM, beats, downbeats, energy sections | `get_audio_analysis` music and beats parts | High for music with drums; none for pads with no beat |
| Cuts on beats | `get_audio_analysis` `cutSync` and `get_pacing_analysis` beat sync, after the shot splits | Medium high |
| Loudness | `get_audio_analysis` levels | High |
| Light sound effects in a full mix | Nothing reliable | Low: list them as "possible" with the picture event they would hit |
| Human or TTS voice, AI or library music | Your judgment, to confirm by listening | Mark "to confirm" |

Subclip does not split a finished mix into stems, and you cannot hear. Say what a person should listen for.

## Where the sound came from

| Video type | Voice | Music | Effects |
| --- | --- | --- | --- |
| Music video or song piece | The song's own singing | Mostly AI made | Effects library |
| AI video with native audio | Made by the video model | Added in the edit | Made by the video model |
| Live action | Live sound or human voice-over | Ready-made track | Live sound |
| Narration or talking head with a bed | TTS or human voice-over | Mostly library (AI workflows also use AI music) | Effects library |
| Music only | None | Library | Effects library |

**Step 1, the form.** A video that is one sung song from start to end (music over almost the whole length and the voice sings, holding notes and repeating a chorus) leans AI song. A video with speech or no voice over a bed leans library music.

**Step 2, adjust with evidence.**

| Evidence | Points to | Weight |
| --- | --- | --- |
| The lyrics sing about this video's characters, product or plot | AI custom song | Strong |
| You recognise the song | Known track, needs a licence or a replacement | Strong |
| The platform's music tag names a song | Ready-made track | Strong |
| The platform tag says "original sound by the creator" | Not the platform library; music videos are often AI songs | Medium |
| Music cut hard at full volume at the end | A ready-made track trimmed | Weak |
| Music and video end together | Made or cut to length (either) | Very weak |

Below about 45% for the top answer, write "to confirm" with the leaning.

**Known pitfall, always say it.** Videos made with AI workflows often use AI generated background music too. Listening and measurement cannot tell AI instrumentals from library instrumentals. Write "leaning library, to confirm" and give ways to confirm:

1. The music tag on the original post.
2. A song recognition app: a match means a known track; no match does not prove AI.
3. Listening: AI songs slur words, highs sound thin and metallic, lyrics hug the picture; AI instrumentals keep one structure, end abruptly or loop.

**Voice and effects.** A room tone that jumps at every cut means the sound travels with each clip: native audio from an AI video model, or live sound. Effects are mostly from effect libraries.

## Checking

1. Read the speech segments and music sections next to the shot list: do sections change where shots change?
2. For a doubtful effect, look at that moment's frames for an event (text pop, transition, action).
3. A known song in the reference: the remake plan says "needs a licence or a replacement".

## Rebuild in Subclip (three separate tracks)

- **Voice:** tests and drafts with `generate_local_speech`, then `import_generated_audio_to_timeline`. For the final, `get_voice_samples`, `set_approved_voice`, then `generate_speech` and `import_speech_to_timeline`. Keep the tone of each line from the transcript. To fit a line into the original window, shorten the words before you speed up the voice.
- **Music:** `generate_music` with the measured BPM, mood, sections and length; or a licensed bed through `search_public_audio` and `import_public_asset_to_timeline`. Line up section changes with the shot changes. Never reuse the reference track.
- **Effects:** `search_public_audio` per listed moment and place each one on its picture event. Pitched effects should sit in the music's key.
- **Mix:** `update_audio_item` for levels and fades, `duck_audio_under_speech` for the bed, then `get_audio_analysis` (mix around -14 to -16 LUFS, peaks under -1 dBTP). Tell the creator what still needs a listen.
