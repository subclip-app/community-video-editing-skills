---
name: riddle-studio
description: Make one 40 to 60 second animated riddle Short. Invent a brand-new logic riddle, prove in code that it has exactly one answer, then animate it with a public-domain cast (the Hatter, the Cheshire Cat and the Queen of Hearts by default) in painted storybook scenes, with hand-lettered clues on their word, a countdown clock, a "pause now, ANSWER IN 3-2-1" beat and a step-by-step reveal. Voice, captions, mix and export in Subclip. Use for a riddle video, a "can you solve it" Short, a logic puzzle animation or an animated riddle lesson.
---

# Riddle Studio

One riddle nobody has seen (you invent it), played by a cast everyone knows, as a 40 to 60 s vertical Short at 1080x1920. The riddle is written as a small Python model and proved to have exactly one answer before anything is drawn. The creator's canvas renderer (`paint.js` in headless Chrome, CPU only) draws every frame; Subclip makes the voice, times the words, captions, mixes and exports.

The creator's prompt, which still works as the trigger:

```text
make a riddle video
```

Add a setting and how hard you want it, or say "you pick".

## When to use it

- A "can you solve it" riddle Short with a pause-and-solve beat and a reveal.
- The agent has a shell (Claude Code, Codex, Cursor) on a computer with Python 3.10+, ffmpeg and Chrome, Edge or Chromium. No graphics card, no accounts, no API keys.
- Not for: a quiz with real footage, a trivia list, or a riddle you only want read aloud (use a plain caption edit).

Ask once, in one message: the cast and world (Wonderland is ready, see [references/casts.md](references/casts.md), or the dark `temple` guardians), and how hard (easy, medium, hard). On "you pick", choose, say which in one line, and skip the checkpoints below.

## Hard rules

1. **Proof first.** Nothing is scripted until `prove.py` says PASS: exactly one answer among every possible world. If it fails, change the riddle, never the checker.
2. **New riddles only.** Never re-skin a famous one (river crossings, three gods, prisoner hats, bridge and torch, green eyes, lockers, Einstein's zebra). Change the mechanism, not the costumes.
3. **Fair.** Every clue the viewer needs is said and shown before the pause. No trick wording, no outside knowledge.
4. **Everything drawn and synthesized.** No footage, photos, stock art or AI images and video for the scenes. Music and effects are synthesized by `sound.py` unless the creator chooses otherwise.
5. **Public-domain casts only**, drawn as the original book and its old illustrations show them. Never a film, TV or game version, never a modern owned character, never another channel's characters or a real person's likeness.
6. English. No gore; danger is suggested, never shown.

## Workflow

Copy [references/kit/](references/kit/) into a working folder (`KIT` below). `PY` is the computer's Python. The Short's own files live in a folder made by `new_short.py`.

1. **Read first.** `read_subclip_skill` for `subclip-video-editor`, `subclip-tts`, `subclip-transcription` and `subclip-dynamic-captions`. Read [references/style.md](references/style.md) (the format), [references/casts.md](references/casts.md), [references/scenes.md](references/scenes.md) (every drawing call) and [references/subclip-assembly.md](references/subclip-assembly.md). [references/original-skill.md](references/original-skill.md) is the creator's full SKILL.md for detail. The worked examples are in `KIT/examples/` (wonderland, sinking_temple, moon_gem).
2. **Start the folder.** `PY KIT/scripts/new_short.py <folder> --slug tea_party --title "Can you solve the|tea party riddle?" --world wonderland`.
3. **Invent and prove (checkpoint 1).** Three candidate riddles in `riddle/notes.md` (style.md section 6 lists the families that work), pick one, write its insight and its trap. Write it as code in `riddle/model.py` (every unknown, including who lies, in `worlds()`; every sentence a check in `rules()`), then `PY KIT/scripts/prove.py --show` until PASS. Show the creator the riddle in plain words, the answer and the trap.
4. **Script.** Fill `script.json` in the format's shape: stakes, choice, rule, one line per clue, the question, "Pause now and solve it yourself." with `"pause": 3.6`, 3 to 5 solution steps, the payoff, a wry punchline. 100 to 170 words, numbers as words in `say`, `|` cuts every line into 2 to 4 word chunks. `PY KIT/scripts/check_script.py` and fix every FAIL.
5. **Voice in Subclip.** `create_project` (vertical), `get_voice_samples` and `set_approved_voice` unless the voice is chosen, `generate_local_speech` per line, `import_generated_audio_to_timeline` with exact start times (0.22 s gaps, the pause beat after "Pause now"), `set_project_duration`.
6. **Word times.** `transcribe_project` (local), `get_transcription_status`, `update_caption_words` for misheard words, `read_project_section` (captions) saved as `build/captions.json`, `extract_timeline_audio` saved as `build/voice_mix.wav`, then `captions_to_words.py` and `import_voice.py` write `build/timing.json` (subclip-assembly.md section 3).
7. **Shot plan.** `shots.json` in the shape of `KIT/examples/sinking_temple/shots.json`: one shot per clue, a board shot on the question, the pause shot with the countdown beats (0.3 s after the pause line ends, then +1 s, +2 s), one shot per solution step. `PY KIT/scripts/plan.py` and fix every WARN.
8. **Style board (checkpoint 2).** Edit `scenes/scenes.js` (`CLAIM`, `LABEL`, `RULE`, `QUESTION`, `room()`, the shot functions), then `PY KIT/renderer/render.py stills --at 0.85` and look at `build/stills/sheet.jpg`. Show the creator the hook, a clue close-up and the board.
9. **Every scene, then the render.** Fix every still first: the board holds the whole riddle, faces, marks and lettering sit above the caption line at 78%. Then `render.py frames`, and join the frames into a silent `build/picture_9x16.mp4` with ffmpeg.
10. **Assemble.** `import_external_media` with the picture at `startTime: 0`. Captions: Nunito 800, small, white, thin dark outline, 78% down, 2 to 4 words, no animation, line 1 hidden under the title card. Sound: `sound.py` music and effects imported as music, `duck_audio_under_speech`, `normalize_audio_loudness` to -12 LUFS.
11. **Check.** `get_timeline_contact_sheet` every 0.5 s over the whole video and `view_frame` on the hook, each clue, the board, the pause and each step; one line per tile in `qa/tiles.md`. Fix the scene and render again, not the picture.
12. **Export** when the creator asks: `get_export_configuration`, `list_render_queue`, one `export_video`, `get_export_status`.
13. **Deliver and record.** The video, the riddle with answer and trap, `riddle/proof.md`, `qa/tiles.md`, and how long the run took; `update_project_director_brief` and `write_session_summary`. Suggest the post caption ask the question ("can you solve it before the timer hits 0?") and never give the answer.

## Cost

- Free route (default): the creator's renderer, local speech, local transcription, synthesized sound. 0 Subclip credits.
- Optional paid steps: a cloud voice (`generate_speech`) or `generate_music`. Quote with `estimate_ai_generation`, say the total, wait for a yes. Never generate images or video for the scenes: the kit draws them.
- Time: the creator measured 3 to 4 hours for a new riddle Short, almost all of it agent work. The full render is about 11 minutes for 55 s with 6 Chrome workers on a 6-core CPU.

## Verification

- `riddle/proof.md` says PASS with exactly one answer, and every solution step agrees with it.
- Every clue is said and lettered before the pause; each clue appears on its word, not before.
- The board frame holds every clue, the rule and the question, readable on a phone.
- The countdown (3, 2, 1) sits in the voice's silence after "Pause now", and the clock stops on the answer.
- Captions are 2 to 4 words, clear of faces, clues and the clock; line 1 is not doubled under the title card.
- Loudness checked with `normalize_audio_loudness`; tell the creator to listen once with sound on. Never claim a check you did not run.

## Not test-rendered

This adaptation was not test-rendered end to end in Subclip. We checked the kit pieces it relies on: `prove.py` passes the Wonderland example, `captions_to_words.py` and `import_voice.py` build `timing.json` from caption words, `plan.py` plans the 18 shots, and `render.py` drew stills with the shipped fonts. The example video is the creator's.

## Credit

Riddle Studio by Theo, [@theoardley](https://x.com/theoardley): [creator page](https://theoardley.orderly-oak.workers.dev/r/riddle-studio/). MIT licence in [LICENSE](LICENSE). The kit files, references and examples are the creator's, with the changes listed in README.md.

Adapted for Subclip from https://theoardley.orderly-oak.workers.dev/r/riddle-studio/ by theoardley, MIT
