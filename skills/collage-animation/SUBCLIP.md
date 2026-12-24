# Make a paper collage film with Subclip

Written by Subclip, not by Ayomide Adeji. His kit in [aygramm/](aygramm/) is unchanged.

His engine draws the film in three.js and saves every frame with Playwright. That is the craft, so it stays a creator-run step in a terminal agent. Subclip's in-app agent stores the kit's scripts as reading material and never runs them. Subclip makes the pictures and the voice with the models he named, then takes the finished picture and sound as editable items for the mix, the checks and the export.

Keep one explicit `projectId` on every project call and make one edit call at a time.

## 1. Story and script

Follow his step 1. A true story with one object in the middle, 40 to 55 s, plain lines and a planned silence before the biggest line. Show the sources and the script, and wait for the creator's OK.

## 2. Pictures (optional)

He made the pieces the archives did not have with GPT Image 2.6, high quality, transparent background, one subject type per image, people four at a time with wide gaps. That is his choice. Two ways to follow it:

1. **His model, GPT Image.** If the creator has a working Codex CLI with image generation, use it first: it is GPT Image and costs no Subclip credits. In Subclip the same model is `gpt-image-2.6-sunburst` in `list_ai_models` (`kind: "image"`).
2. **The cheaper Subclip route: Nano Banana 3.** `nano-banana-3` costs about a third of GPT Image 2.6 per picture (2.36 credits at 1K, 3.53 at 2K at the time of writing; read the live price). It takes `settings.transparent_background: true`; if a cut-out still comes back on a background, cut it out with his own tool: `python scripts/mask.py raw/x.png raw/x_cut.png cut`. Our test film used this route for the wave, the rivets and the signing hand.

Either way:

1. Write each prompt in his form: the subject, then his shared ending with the place and year changed (his PDF, page 6). Cut-outs get a transparent background; rooms and full backgrounds are opaque.
2. `estimate_ai_generation` for one picture, multiply by the count, tell the creator the total and wait for a yes. Use the higher resolution for the hero and crowds only.
3. `generate_ai_media`, then `get_ai_operation` until it is done. Never resubmit a job that is only slow.
4. Save the files into the film folder's `raw/` and run his `prep.py` and `collage.py` on them, as his SKILL.md shows. A full-colour hero needs its colour kept: cut it with a border but skip the halftone.

With no image budget, use archive photos only (`commons.py find` and `get` in his kit) and change the shot to fit what exists. When Commons search is busy, list a category instead (for example `Category:Boston Molasses Disaster`) and read each file's licence before using it.

## 3. Voice

His film uses one ElevenLabs take, model eleven_v4, voice Brian, timed by its word times.

1. `list_ai_models` with `kind: "audio"`: `elevenlabs-v4` offers the voice `Brian`. Quote with `estimate_ai_generation` (about 5.6 credits per 1,000 characters at the time of writing; read the live price) and wait for a yes.
2. `generate_speech` with the whole script as one take, `settings.voice: "Brian"`. Use his `speak` pairs from `script.json` (like "1911" to "nineteen eleven") in the text you send.
3. Free route, like his Kokoro option: `generate_local_speech`, no credits.
4. Put the file in the film folder as `audio/vo/take.mp3`. His engine needs word times in `audio/vo/words.json` as `[{"w": word, "s": start, "e": end}]`. Get them with the alignment half of his `vo.py free` (faster-whisper against `script.json`) or from a local Subclip transcription of the voice item (`transcribe_project`, then read the word timings), then run `python scripts/vo.py join` to make `vo.wav` and `words_final.json`.
5. The planned silence before the biggest line: cut the voice inside its measured pause and insert the gap (about 1.4 s), then shift the word times after it by the same amount.

## 4. Build and render

Follow his steps 2, 3, 5 and 6 in the terminal agent: the look test of the main shot first (wait for OK), the storyboard (wait for OK), then set after set with `cap.cjs still` and `check.py`. Render with `cap.cjs seq` and `final.sh`. Vertical: `W=1080 H=1920` before `cap.cjs`, and pull the camera back.

## 5. Sound

He used paper sounds (rip, slap, page turn, door, flash, pencil) and a quiet plucked-string track that stops dead at the reveal, about 20 dB under the voice.

- Free: `search_public_audio` for "paper rip", "page turn", "newspaper", "book slap", "low impact" and a pizzicato track; keep the returned attribution.
- Made: `generate_music` with `elevenlabs-sound-effects` for one-off effects, or a music model from `list_ai_models` for the track. Quote first.

Either mix with his `sound.py` before the render, or bring the stems into Subclip in step 6 so each one stays editable.

## 6. Finish in Subclip

1. `create_project` with a 16:9 canvas (or vertical for 9:16), named "collage - <story>". `get_project_outline`.
2. `import_external_media` with the absolute path of the rendered film, `startTime: 0`. `set_project_duration` to its length.
3. If you mixed in Subclip: `set_all_video_audio` muted, then import the voice with `audioType: "voiceover"`, the music with `audioType: "music"` and each effect at its action time. `duck_audio_under_speech` and `normalize_audio_loudness` to about -14 LUFS.
4. Optional captions: `transcribe_project` (local) and small white captions clear of the ransom words; `check_text_layout`.
5. `get_timeline_contact_sheet` across the film, then `view_frame` at every key word, at every join and on the last frame. Check his list of mistakes: words cut off at the edge, pictures that miss their word, dead stretches, pieces that blink out.
6. Only when the creator asks for the file: `get_export_configuration`, `list_render_queue`, one `export_video`, `get_export_status`.
7. Record the story, sources, credits spent and open points with `update_project_director_brief` and `write_session_summary`. Nobody has listened yet: say what to listen for.
