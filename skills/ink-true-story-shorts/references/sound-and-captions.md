# Voice, captions and sound

## Voice casting

- Narrator: one calm, warm, low to mid male storyteller voice (the kit measured a median pitch around 100 to 125 Hz), close and dry, about 160 words a minute. The same narrator across a channel.
- Character lines: a different voice per speaker, cast by age, size and mood. Rulers and villains deep and slow, old men gravelly, wives and mothers warm, children high. Shouts are really shouted.
- The kit used ElevenLabs. In Subclip:
  - Test and free route: `list_local_voices`, then `generate_local_speech` once per line with the project ID, then `import_generated_audio_to_timeline`. Pick a low male voice for the narrator and other voices for characters. Local voices have a fixed delivery; tell the creator the cloud voice will act more.
  - Cloud route: `get_voice_samples` so the creator hears options, `set_approved_voice`, then `generate_speech` with an ElevenLabs model from `list_ai_models` (for example `elevenlabs-v3`, priced per character) and `import_speech_to_timeline`. One take per line. Do not regenerate for taste.

## Tightening the voice

The kit trimmed silence with a script. In Subclip it is a timeline edit:

1. Place each line's audio item right after the previous one with `update_audio_item` (`startTime`).
2. Trim leading and trailing silence of a line with `sourceStartTime` and `sourceEndTime` on the audio item. Never cut into a word: check the transcript word times first.
3. Gaps between lines: about 0.2 to 0.35 s. Before a line marked as a beat, leave about 0.8 s.
4. The first word starts at 0.00 s.

Then `transcribe_project` (local mode, one narration item per call). Fix spellings with `update_caption_words` so names read like the script.

## Caption spec (measured, mapped to Subclip)

| measure | target | Subclip setting |
| --- | --- | --- |
| font | heavy round geometric sans | `font: "Poppins"`, `fontWeight: 800` (check `list_fonts`) |
| colour | warm yellow #EEC10C, the brightest thing in frame | `textColor: "#EEC10C"` |
| outline | near black, about 11% of the text height | `strokeColor: "#151618"`, `strokeWidth` about 7 to 8 at 68 px |
| shadow | slight, soft | `shadowColor: "#000000"`, `shadowColorOpacity` about 40, `shadowBlur` about 6, `shadowOffsetY` about 3 |
| size | text height about 3.5 to 4.3% of the frame | `fontSize` about 68 on 1080 by 1920 |
| position | centred, block centre near 80% of the height | `positionX: 50`, `positionY` about 78, `verticalAnchor: "top"`, `textAlign: "center"` |
| words per page | 1 to 4, usually 2 or 3; one page lasts 0.4 to 1.2 s | `arrange_dynamic_caption_pages` with exact pages |
| breaks | after commas and full stops, before "and", "but", "so", "then", "because" | same |
| case | as spoken, punctuation kept | `textTransform: "none"` |
| numbers | digits with the unit ("12 days", "$40") | fix with `update_caption_words` |
| motion | a 2 frame pop in, no bounce, no karaoke colour, no emoji | `animationTextType: "pop"`, fast `animationSpeed`, `highlightMode: "none"`, `animationWordType: "noAnimation"` |
| character lines | captioned the same way, no quotes, no speaker colour | same style |

If a preset is applied later, it resets these fields; apply the preset first, then `update_caption_style`. Check `view_current_frame` at three caption moments: captions sit clear of faces and of any place card, inside the safe area.

## Effects on every cut

About three quarters of the cuts in the studied shorts carry a sound within 60 ms. Place each effect on the cut frame:

| picture | sound | placement |
| --- | --- | --- |
| whip pan | fast whoosh | starts about 3 frames before the cut, peaks on it |
| hard cut on a new beat, a reveal or a punchline | orchestral hit or stab | on the cut |
| scene turn, death, big reveal, place card | deep boom, thud or sub drop | on the cut |
| into a reveal or a flashback | reverse cymbal or riser | ends on the cut |
| small move, object flies, crash zoom | short swish | on the move |
| eyes pop, comic beat | cartoon pop | on the frame |
| glint on gold, a blade, glass | small sparkle | on the glint |

- Never stack two transition sounds on one cut, never the same file twice in a row.
- One quiet ambience per location (fire, crowd, sea, wind, night) only while it is on screen, about 14 dB under the voice. A gunshot or a scream is a hit.
- Search: `search_public_audio` with queries such as "whoosh transition", "cinematic hit", "orchestral stab", "trailer impact", "sub drop", "reverse cymbal", "riser", "cartoon pop", "sparkle". Use only CC0 or CC BY results and keep the attribution; import with `import_public_asset_to_timeline`. The kit asked for real recordings; Subclip's `elevenlabs-sound-effects` (through `generate_music`) can fill a gap after a quote, but say so in the notes.
- Model sound: the kit muted the video models' own audio and built the soundtrack in the edit. Generate clips with `generateAudio: false`, or mute each clip with `update_media_item` (`muted: true`).

## Music

- Style: hybrid trailer storytelling. Plucked pizzicato strings, orchestral percussion and a light modern pulse; tense minor keys for danger, warm major with piano or acoustic guitar for tender stories. About 76 to 148 BPM, no strict beat grid needed.
- Sections: the bed changes or builds at the story turns (context, escalation, climax, closer), 3 to 7 sections in a full short, with a swell at the climax.
- A new track for every video. Keep a list of tracks used in the project notes.
- Sources: `search_public_audio` (CC0 or CC BY) or `generate_music` with an instrumental prompt after a quote. You cannot hear the result; check the waveform and ask the creator to listen.
- Stop-downs: 1 to 3 per video, the music goes silent for 0.3 to 1.6 s right before a punchline or a turn. Split the music into two audio items with a gap (import twice and trim) instead of a volume dip.

## Levels

| layer | level |
| --- | --- |
| narrator | the anchor, about -16 LUFS, never ducked |
| character lines | the narrator's level, give or take 1 dB |
| music | about 9 dB under the voice (`volume` about 0.18 to 0.25), a further 3 dB down under character lines, up a little in gaps |
| effects | peaks 3 to 10 dB under the voice |
| ambience | about 14 dB under the voice |
| ending | music fades over the last 0.8 s; the video ends 1 s or less after the last word |

Master target about -16 LUFS integrated with peaks at -1 dBTP. Check the export's loudness if you can and tell the creator which moments to listen to.
