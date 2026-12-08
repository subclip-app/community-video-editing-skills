---
name: history-i-guess
description: Make one fast, deadpan "history of <anything>, i guess" vertical video in Subclip, 20 to 90 s. A spinning globe (Subclip's Cesium globe) dives to every place the story goes, big lowercase misprinted text builds word by word in the picture, saturated colour cards flash between maps, held words stretch, the narrator shouts one jingle word, and every fact is sourced first. Use when the creator asks for a "history of X, i guess" video, or a fast funny history of something on a globe.
---

# History, I Guess

One vertical video, 20 to 90 s, that tells the history of one thing as a string of tiny deadpan jokes. Subclip's Cesium globe is the stage and dives to each place; the creator's 2D drawing library (`guess.js`) draws the big misprinted text, the year box, colour cards, held words and little gags in HyperFrames layers on top. Subclip makes the voice, the word times, the sound and the export.

The creator's prompt, which still works as the trigger:

```text
make a history of coffee, i guess video
```

Or any thing, or "you pick".

## When to use it

- A fast, funny history of a food, an invention, a habit or a word, with a clear trail across the map.
- The agent has a shell and Python 3 on the creator's computer (Claude Code, Codex, Cursor) to run the small kit scripts beside Subclip.
- Not for: a serious documentary, a talking-head edit, or a topic with no places to dive to.

Ask once, in one message, what the history is of and anything they want in it. On "you pick", choose something with a clear trail across the map, say which in one line, and do not wait at the checkpoints.

## Hard rules

1. **Facts first.** Every fact, date, place and number in the voice or the picture comes from a source opened today, listed in `sources.md` with the read date. Where sources disagree, the line hedges ("apparently", "kind of", "legend says") or the fact stays out under "Left out".
2. **Your own jokes.** Write every line yourself with the devices in [references/style.md](references/style.md). Never use another creator's lines, lyrics, melodies or voice.
3. **Drawn, not found.** No footage, photos, stock art or AI images or video. The globe is Subclip's (or the kit's flat map, drawn in code on Natural Earth land, public domain); everything else is drawn in code.
4. **No brands or logos** on anything drawn, and no real person's likeness. Generic labels ("a physics lab", "the big video site", "a guy").
5. **English. No swearing, no gore.**

## The three things that make it read as the format (measured by the creator)

- **Colour cards, not black space:** a new full-frame card or pattern about every second.
- **Held words:** 3 to 5 a minute, the letters spreading apart while the word is held.
- **Phrases that build word by word** as they are said.

## Workflow

`PROJECT/` is the video's folder on the creator's computer, `kit/` a copy of [references/kit](references/kit/). Read [references/style.md](references/style.md) (the format and the checks), [references/library.md](references/library.md) (every drawing call) and [references/subclip-assembly.md](references/subclip-assembly.md) before writing anything. The worked examples in `kit/examples/` (internet, coffee, space, olympics) have their sources, scripts, sound cues and scenes; the olympics one is the creator's pick for the look.

1. **Read first.** `read_subclip_skill` for `subclip-video-editor`, `subclip-hyperframes-layer`, `subclip-map-explainer`, `subclip-tts` and `subclip-transcription`.
2. **Start.** `python kit/new_video.py PROJECT --topic "<thing>"`.
3. **Facts to `sources.md`:** the fact table, the places with latitude and longitude, "Left out". Six to twelve dated beats is plenty for a Short.
4. **The script (checkpoint 1).** Lowercase, short, fast, one picture per sentence, years said as words, a running joke, the last line lands on "i guess."; 1 to 3 jingles, held words, `title_at` for a cold open inside 5 to 8 s. `python kit/check_script.py PROJECT`, fix every FAIL. Show the lines and key sources.
5. **Voice.** `create_project` (vertical), `get_voice_samples` and `set_approved_voice` unless chosen, `generate_local_speech` per line, `import_generated_audio_to_timeline` with tight gaps and the title card gap, then `PROJECT/clips.json` from the audio lane, `set_project_duration`.
6. **Word times.** `transcribe_project` (local), `get_transcription_status`, `read_project_section` (captions) saved as `PROJECT/captions.json`, `python kit/timeline_from_captions.py PROJECT`, `python kit/check_cues.py PROJECT`. Hide the caption track: this format's words are in the picture.
7. **Globe beats.** For each dive or route: `plan_globe_route` with verified coordinates, then `add_runtime_layer` with the `map-explainer` template and the returned props, full frame, at the beat's time. Export one short segment around a beat to prove the globe renders; if it does not (our 2026-12-08 run: "Cesium map tiles did not settle" locally, a failed cloud render), use the flat map instead: `PROJECT/map.json`, `python kit/flat_map.py PROJECT`, one HyperFrames layer under the text (see [references/subclip-assembly.md](references/subclip-assembly.md)).
8. **Style board (checkpoint 2).** The cold open and two other scenes in `scenes.js`, `python kit/build_layer.py PROJECT --from <s> --to <s> --name style-board`, `validate_runtime_layer_source`, `add_runtime_layer` full frame above the globe, `view_current_frame` on each. Show the creator.
9. **Every scene.** Write the rest, build the video as 2 or 3 layers split at scene starts, validate and add one at a time, delete the style board. A 3D object: `list_3d_models` and `add_3d_layer` if one fits, else draw it in 2D.
10. **Sound.** Effects at the `sounds.json` cues with `search_public_audio` and `import_public_asset_to_timeline`; jingle stings from the library or `generate_music` with a quote; `normalize_audio_loudness` to -14 LUFS.
11. **Check.** `get_timeline_contact_sheet` every 0.5 s and the first 6 s frame by frame; one line per tile in `qa/tiles.md`. Fix `scenes.js` or the globe props, never cover a problem.
12. **Export** when the creator asks: `get_export_configuration`, `list_render_queue`, one `export_video`, `get_export_status`.
13. **Deliver and record.** The video, the fact table with what was left out, `qa/tiles.md`, the time it took. Tell the creator to listen once. `update_project_director_brief` and `write_session_summary`.

## Gotchas (from the original)

- Years are said as words but heard as digits: cue "1971" as `G.w("L8", "1971")`. "two thousand" can come back as "2" and ",000". Copy the words exactly as heard from `build/timeline.json`.
- A word said twice: `G.w("L1", "the", 2)`.
- Keep everything between `G.TOP` and `G.BOT` (y 343 to 1577); big text needs `maxw: 1010` and a few degrees of tilt at most.
- Stamps collide with bottom-row text: move the year box when a phrase sits bottom-left.
- `G.flash` goes last in a scene so it covers everything.
- Subclip only: over a globe beat, draw no background so the globe shows; `G.globe`, the other globe calls and `G.prop` draw nothing in the layer. In `scenes.js` avoid `innerHTML`, credential-like names, and the words "process", "require", "electron" or "top." even in comments.

## Cost

- Free route (default): kit scripts, local speech, local transcription, the Cesium globe, the HyperFrames layers and library sounds. 0 Subclip credits.
- Optional paid steps: `generate_music` for jingle stings or a bed, or a cloud voice with `generate_speech`. Quote each with `estimate_ai_generation`, say the total, wait for a yes. Never generate images or video for the picture: the format is drawn in code.
- Time: the creator measured 45 to 90 minutes for a 20 to 30 s video and 2.5 to 4 hours for 70 s, almost all of it writing and drawing.

## Verification

- `sources.md` backs every claim, with read dates and a "Left out" list; hedged lines where sources disagree.
- 220 to 260 words a minute while speaking; the title card lands inside 5 to 8 s; the last line ends on "i guess."
- A colour card or a globe dive about every second, 3 to 5 held words a minute, phrases that build word by word, no two text styles the same in a row.
- No word on screen before it is said; no text cut off or over the year box; no flat or frozen stretch.
- -14 LUFS after `normalize_audio_loudness`. Never claim a listen or a check that was not done.

## Credits

History, I Guess (`history-i-guess`) by Theo, @theoardley: creator page https://theoardley.orderly-oak.workers.dev/r/history-i-guess/ and post https://x.com/theoardley/status/2118107664874177009. MIT, see [LICENSE](LICENSE). The 2D library `guess.js`, the four examples, the style and library references and the small scripts are the creator's, with the changes listed in [README.md](README.md). The original describes its format as a genre of internet history video and rebuilds it from scratch; every line, drawing, melody and sound in it is new. Its globe used NASA Earth Observatory maps (public domain); this adaptation uses Subclip's globe instead.

## Reference

Our example, made by following this skill in Subclip on 2026-12-08: [our-paper-reference.mp4](examples/our-paper-reference.mp4), "history of paper, i guess", 24 s at 1080x1920. Around 105 a court official in China makes sheets from bark, rags and fishing nets and shows the emperor; in 751 legend says war prisoners bring the recipe to Samarkand ("historians: probably nooot"); Baghdad builds a paper mill around 794; the jingle shouts "paaaper!"; around 1450 a guy in Mainz prints with metal letters; and this video uses zero paper, i guess. The [contact sheet](examples/our-paper-contact-sheet.jpg) shows one frame per second.

- Facts: Britannica and Wikipedia pages on Cai Lun, the history of paper, Samarkand paper and Gutenberg, read that day; the Talas prisoner story is hedged as a legend, the Baghdad date as "or so".
- Picture: the kit's `guess.js` and our `scenes.js` in one HyperFrames layer (colour cards, words building as they are said, a held "nooot", stick figures, the year box), over the flat map layer from `kit/flat_map.py` (a dive to Luoyang, then arcs to Samarkand, Baghdad and Mainz). The Cesium globe was tried first and did not render, see step 7.
- Voice: 8 lines in Subclip local speech, word times from local transcription, captions hidden.
- Sound: whoosh, pop and ding effects from Subclip's sound library at the cues.
- No AI model. Rendered with Subclip cloud export.

The creator's examples in `examples/` were made with the original skill.

Adapted for Subclip from https://theoardley.orderly-oak.workers.dev/r/history-i-guess/ by theoardley, MIT
