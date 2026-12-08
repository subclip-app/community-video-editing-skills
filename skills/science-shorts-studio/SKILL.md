---
name: science-shorts-studio
description: Make one 45 to 80 second animated science Short in the flat-vector explainer style, with every fact sourced first. A claim over a title card from the first frame, a chain of facts where every sentence is a picture, big numbers turned into everyday things ("this cloud weighs 100 elephants"), chunky labels that pop on their word and a new scene every 2 to 3 seconds. Scenes drawn in code by the creator's renderer; voice, captions, mix and export in Subclip. Use for a science explainer Short, a "how heavy / how big / what if / why does" fact video, or a flat vector cartoon explainer.
---

# Science Shorts Studio

One surprising science fact, explained as a 45 to 80 s vertical Short at 1080x1920 the way the big animated science channels do it: a short claim over a title card, a chain of facts where every sentence is a picture, big numbers turned into everyday objects, a twist and a short punchline. The pictures are flat-vector scenes drawn in SVG by the creator's renderer (`flat.js` in headless Chrome, CPU only); Subclip makes the voice, times the words, captions, mixes and exports. Every fact is sourced before it is written.

The creator's prompt, which still works as the trigger:

```text
make a science short about how heavy a cloud is
```

Or any fact or topic, or "you pick".

## When to use it

- One science fact with a number or a "what if", told as a fast flat-vector cartoon Short.
- The agent has a shell (Claude Code, Codex, Cursor) and can search the web, on a computer with Python 3.10+, ffmpeg and Chrome, Edge or Chromium. No graphics card, no accounts, no API keys.
- Not for: 3D or photoreal scenes, lip sync, real footage, or a topic without solid sources.

Ask once: the topic or fact, and anything the creator wants in it. On "you pick", choose a fact that is surprising, true, well sourced and drawable (a weight, a size, a speed, a "what happens if", a "why doesn't X"), say which in one line, and skip the checkpoints below.

## Hard rules

1. **Facts first.** Every fact in the voice, the captions or the picture comes from a source opened today, listed in `sources.md` with its read date. Anything unverified, or where sources disagree, stays out and goes under "Left out". Round only the way the sources do.
2. **Everything drawn and synthesized.** No footage, photos, stock art or AI images and video for the scenes. Music and effects are synthesized by `sound.py` unless the creator chooses otherwise.
3. **Your own characters.** Never another channel's characters, mascots or logos, or a real person's likeness. People are generic `F.person` figures; objects get faces with `F.face`.
4. **No brands or logos** on anything drawn.
5. English. No gore; dangers are explained, never shown graphically.

## Workflow

Copy [references/kit/](references/kit/) into a working folder (`KIT` below). `PY` is the computer's Python.

1. **Read first.** `read_subclip_skill` for `subclip-video-editor`, `subclip-tts`, `subclip-transcription` and `subclip-dynamic-captions`. Read [references/style.md](references/style.md) (the format, measured on 4 reference Shorts), [references/scenes.md](references/scenes.md) (how to draw with the library) and [references/subclip-assembly.md](references/subclip-assembly.md). [references/original-skill.md](references/original-skill.md) is the creator's full SKILL.md. The worked example is `KIT/examples/cloud_weight/` (55.9 s, 20 scenes, with sources, script, shot plan and scenes).
2. **Start the folder.** `PY KIT/scripts/new_short.py <folder> --slug how_hot_is_lightning --title "Lightning Is|5x Hotter Than The Sun"`. It writes `sources.md`, `script.json`, `shots.json` and a starter `scenes/scenes.js`.
3. **Facts.** Search the web and open the pages. Prefer agencies, universities, papers and science magazines. Fill the `sources.md` table (fact, used where, source with read date) and "Left out".
4. **Script (checkpoint 1).** Pick a shape from style.md section 2. Line 1 is the title, said out loud (4 to 10 words). Then 10 to 14 lines, 130 to 230 words in all, every sentence one drawable thing, "you" and a turn in it, a short last line. `|` cuts each line into 2 to 4 word chunks; numbers as hyphenated words in `say`, digits in `show`. `PY KIT/scripts/check_script.py` and fix every FAIL. Show the creator the lines and key sources.
5. **Voice in Subclip.** `create_project` (vertical), `get_voice_samples` and `set_approved_voice` unless the voice is chosen, `generate_local_speech` per line, `import_generated_audio_to_timeline` with exact start times (about 0.36 s gaps), `set_project_duration` (last word plus about 0.8 s). Aim for 165 to 180 words a minute.
6. **Word times.** `transcribe_project` (local), `get_transcription_status`, `update_caption_words` for misheard words, `read_project_section` (captions) saved as `build/captions.json`, `extract_timeline_audio` saved as `build/voice_mix.wav`, then `captions_to_words.py` and `import_voice.py` write `build/timing.json` (subclip-assembly.md section 3).
7. **Shot plan.** `shots.json`: a scene every 2.5 to 3.5 s, each starting on a chunk number or a spoken word, with `fn`, `what`, a `transition` (cut, slide, zoom, iris, whip, pop; never a crossfade) and `beats` for what pops in on which word. Something new on every chunk. `PY KIT/scripts/plan.py` and fix every WARN.
8. **Style board (checkpoint 2).** Write the title card and two key scenes in `scenes/scenes.js`, `PY KIT/renderer/render.py stills`, look at `build/stills/sheet.jpg`, show the creator.
9. **Every scene, then the render.** Write the rest, look at the still sheet again, fix, then `render.py frames` and join the frames into a silent `build/picture_9x16.mp4` with ffmpeg. Keep people's feet, labels and numbers above the caption line at 78%. Every scene drifts or pushes and something bobs.
10. **Assemble.** `import_external_media` with the picture at `startTime: 0`. Captions: Nunito 800, small, white, thin dark outline, 78% down, 2 to 4 words, no animation, line 1 hidden under the title card. Sound: `sound.py` music and effects imported as music, `duck_audio_under_speech` about 5 dB, `normalize_audio_loudness` to -12 LUFS.
11. **Check.** `get_timeline_contact_sheet` every 0.5 s over the whole video and `view_frame` where you doubt; one line per tile in `qa/tiles.md`. Fix the scene and render again, not the picture.
12. **Export** when the creator asks: `get_export_configuration`, `list_render_queue`, one `export_video`, `get_export_status`.
13. **Deliver and record.** The video, the fact table with what was left out, `qa/tiles.md`, how long it took; `update_project_director_brief` and `write_session_summary`. Tell the creator to listen once with sound on.

## Cost

- Free route (default): the creator's renderer, local speech, local transcription, synthesized sound. 0 Subclip credits.
- Optional paid steps: a cloud voice (`generate_speech`) or `generate_music`. Quote with `estimate_ai_generation`, say the total, wait for a yes. Never generate images or video for the scenes: the kit draws them.
- Time: the creator measured 3 to 4 hours per Short, most of it drawing and fixing scenes; the render is about 5 minutes for 56 s with 6 Chrome workers on a 6-core CPU.

## Verification

- `sources.md` backs every fact in the voice, captions and pictures, with read dates and a "Left out" list.
- Labels pop on their word, not before; a new picture lands on every caption chunk; nothing holds still for over 1 s.
- No double exposures (no crossfades), nothing cut off at the edge, no brand or logo drawn.
- Captions are 2 to 4 words, clear of faces, numbers and feet; line 1 is not doubled under the title card.
- Loudness checked with `normalize_audio_loudness`; tell the creator to listen once with sound on. Never claim a check you did not run.

## Reference

Our example, made by following this skill in Subclip on 2026-12-08: [our-sunlight-reference.mp4](examples/our-sunlight-reference.mp4), "The Sunlight On Your Face Is 8 Minutes Old!", a short 16.5 s cut of the 45 to 80 s format (shipped at 720x1280). Light covers about 300,000 km every second, the Sun is about 150 million km away, so sunlight takes about 8 minutes 20 seconds to reach you, and if the Sun vanished you would not know for 8 minutes. The [contact sheet](examples/our-sunlight-contact-sheet.jpg) shows one frame per second.

- Facts: NIST (speed of light), the Smithsonian and NASA (distance and travel time) and NRAO (the Sun vanishing), each opened on the day; the orbit's 490 to 507 s spread and the light's trip out of the Sun's core were left out.
- Picture: five scenes drawn by the kit's `flat.js` and rendered with `render.py` (title card, light speed, Sun to Earth, the travel time, the twist).
- Voice: 5 lines in Subclip local speech; word times from local transcription; captions in Nunito, small, white, 78% down, line 1 hidden under the title card.
- Sound: `sound.py` bed and effects imported as music, ducked about 5 dB, rendered in the Subclip cloud.
- No AI model.

The creator's example in `examples/` was made end to end by the original skill.

## Credit

Science Shorts Studio by Theo, [@theoardley](https://x.com/theoardley): [creator page](https://theoardley.orderly-oak.workers.dev/r/science-shorts-studio/). MIT licence in [LICENSE](LICENSE). The kit files, references and example are the creator's, with the changes listed in README.md.

Adapted for Subclip from https://theoardley.orderly-oak.workers.dev/r/science-shorts-studio/ by theoardley, MIT
