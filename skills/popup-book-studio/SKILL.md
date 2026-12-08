---
name: popup-book-studio
description: Make one paper pop-up book Short about any subject (26 to 41 s, 1080x1920). A book lies on a wooden table, its cover opens, and 5 to 8 places or things fan open out of the spine as cut-paper layers with each page turn, each with a hand-lettered tag carrying one checked fact, a paper plane flying through every spread and a synthesized music box. The creator's three.js engine renders it on the CPU; Subclip imports, mixes, reviews and exports. Use for a pop-up book video, a paper pop-up Short or "a pop-up book about X".
---

# Pop-up Book Studio

One film: a paper pop-up book about the creator's subject. The engine (the table, the book, the page turns, the way every scene opens sideways out of the spine, the camera, the paper plane, the sound, the encode and the checks) is finished and tested by the creator. The agent's work is the book itself: the facts, `book.json` and the paper art of each spread, drawn with the toolkit in [references/art_guide.md](references/art_guide.md). Subclip takes the rendered film, keeps its sound as its own track, and exports.

The creator's prompt, which still works as the trigger:

```text
make a pop-up book about the solar system
```

Any subject with 5 to 8 places or things, or "you pick".

## When to use it

- A short, gentle "tour" film: wonders, planets, extreme places, animals, cities, one checked fact each.
- The agent has a shell (Claude Code, Codex, Cursor) and can search the web, on a computer with Python 3.10+, numpy, Pillow, Playwright, ffmpeg and Chrome or Edge. No graphics card, no accounts, no API keys. 5 to 7 GB free disk for the frames while it renders.
- Not for: a narrated explainer (see the `science-shorts-studio` skill), real footage, or more than 8 places.

## Hard rules

1. **Everything drawn or synthesized.** No photos, downloaded textures, pictures, 3D models, fonts, music or sound effects. No AI images or video. No logos or brands. No real person's face (people are tiny paper figures without faces).
2. **Every fact checked.** One fact with a number per spread, at least two independent sources opened for it, written into `sources.md`, and the number on the tag exactly as the sources give it. What cannot be verified stays out.
3. **At most two questions up front.** Then work until the stills are ready.
4. **Stills before the render.** Show the contact sheets and the fact list and wait for a go. The render takes 25 to 60 minutes of CPU.
5. **The checks pass** (`check/report.md`) and the check sheets were looked at before the film is called done. Say plainly that nobody has listened to the sound.
6. **Leave `engine/` alone** unless a check fails for a reason inside the engine. A new book is `book.json` + `art/` + `sources.md`.
7. **One render at a time.** Before a render, make sure no other heavy job runs on the computer.

## Workflow

Copy [references/kit/](references/kit/) somewhere on the computer (`KIT` below). `PY` is the computer's Python.

1. **Read first.** [references/look.md](references/look.md) (with the stills in `references/look/`), [references/art_guide.md](references/art_guide.md), [references/gotchas.md](references/gotchas.md) and [references/subclip-assembly.md](references/subclip-assembly.md). [references/original-skill.md](references/original-skill.md) is the creator's full SKILL.md with every engine command, the page-turn direction (`"turn"`), the scene opening (`"wing"`) and what to do when things break. For Subclip, `read_subclip_skill` for `subclip-video-editor`.
2. **Ask, once.** The theme and its 5 to 8 spreads (if only a theme, propose 6 or 7 with spares; on "you pick", pitch 3 themes and take the first), and a 1 to 3 word cover title. Say that everything is free, the film renders on the CPU, and stills and sourced facts come before that render.
3. **Start the folder.** `PY KIT/scripts/new_book.py <folder> --title "EXTREME EARTH"`, `cd <folder>`, `PY engine/make.py doctor`, and open `check/doctor/still_01_*.png`: a paper Great Wall means the toolchain works.
4. **Facts first.** One surprising true fact with a number per spread, two sources each, read yourself. `sources.md` with the read date, one `## N. Name` section per spread: the tag fact as printed, each source (who, title, read or search excerpt, the quoted sentence, the link), a note on what the number counts and what was left out.
5. **Plan `book.json`.** Per spread: `name`, `fact`, `tag` (2 or 3 short lines, one `"big": true` with the number), `colors`, `ground`, and 8 to 14 `layers` back to front with exactly one `"landmark": true`. A sky piece of its own per spread. `PY engine/make.py plan` and fix every FAIL (missing art fails until drawn).
6. **Draw one spread at a time.** One file per spread in `art/`, one function per layer, listed in `art/index.js`. Landmark silhouette first, then the layers behind and in front. `PY engine/make.py still 3` and open both stills (9:16 and 7:8): the landmark reads at thumbnail size, nothing important under the tag or cut by the frame, every layer visible, real depth, the plane clear of the landmark.
7. **Cover.** `art/cover.js` with the book's landmarks in miniature in the cover window.
8. **Stills and scan, then STOP.** `PY engine/make.py stills` and `PY engine/make.py scan`. Look at every tile of the four sheets, fix, then show the creator the two contact sheets and the fact list with sources, and wait for a go.
9. **Render (creator-run).** `PY engine/make.py all` in the background. Read `check/report.md` (every line PASS) and the sheets it names. Fix a spread with `make.py render --spread N`, then `encode`, `check`, `stills`.
10. **Into Subclip.** `create_project` (vertical), `import_external_media` with `out/<slug>_9x16.mp4`, `set_all_video_audio` muted, `import_external_media` with `out/<slug>_audio.wav` as music, `set_project_duration`. Optional, only on request: a local narrator per spread from the tag's words, captions, a closing text card (subclip-assembly.md sections 3 and 4).
11. **Loudness and review.** `normalize_audio_loudness` to -14 LUFS, `get_timeline_contact_sheet` every 0.5 s, `view_frame` on each spread with its tag up.
12. **Export** when the creator asks: `get_export_configuration`, `list_render_queue`, one `export_video`, `get_export_status`. The 7:8 X cut is the engine's own `out/<slug>_x_7x8.mp4`.
13. **Hand over and record.** The video paths, cover, contact sheet, the check verdict with loudness, the facts with sources, and what nobody verified (the sound was measured, not listened to; any source seen only as a search excerpt). `update_project_director_brief` and `write_session_summary`. Tell the creator `make.py clean` deletes the frames once they are happy.

## Cost

- Free route (default): the creator's engine on the CPU, its synthesized sound, Subclip import and export. 0 Subclip credits.
- Optional: a local narrator (free) or a cloud voice (`generate_speech`, quote first with `estimate_ai_generation` and wait for a yes). Never generate images or video for the book: the engine draws it.
- Time: the creator measured 1.5 to 2.5 hours per book, almost all of it agent work and the render; the render was 28 minutes for 6 spreads on a 12-core desktop, an hour or more on a laptop.

## Verification

- `make.py plan` passes: every tag number is in that spread's `sources.md` section, two source sites per fact.
- `check/report.md` is all PASS (black, frozen and flicker frames, file checks, loudness), and the check sheets were opened.
- Every landmark reads at thumbnail size, every tag is readable, no card pokes through a turning page, the book closes on the back cover.
- In Subclip, the contact sheet matches the engine's sheets and the mix sits at -14 LUFS. Never claim a check you did not run.

## Reference

Our example, made by following this skill on 2026-12-08: [our-lighthouses-reference.mp4](examples/our-lighthouses-reference.mp4), "4 Lighthouses", 21.6 s at 1080x1920. The cover opens and four spreads fold out of the spine: the Tower of Hercules (55 m, a Roman lighthouse still in use), Bell Rock (first lit in 1811, the oldest working sea-washed lighthouse), Cape Hatteras (moved 2,900 ft in 1999) and Ile Vierge (82.5 m, the tallest traditional lighthouse), then the book closes. The [contact sheet](examples/our-lighthouses-contact-sheet.jpg) shows one frame per second.

- Facts: each tag number checked against two or more sources (UNESCO, the A Coruna city council, the Northern Lighthouse Board, the US National Park Service, Guinness World Records) and written into `sources.md` first.
- Picture: the creator's engine, unchanged in what it draws, rendered on the CPU of our Mac as a draft (render scale 0.667, supersampling 1.25, only the 9:16 cut), 648 frames in about 10 minutes. On a busy computer the engine's 240 s wait for the first page ran out; a longer wait in `render.py` fixed it. `check/report.md`: every 9:16 frame check passed (no black, blank, frozen or flicker frames).
- Sound: the engine's synthesized music box, page swishes and pops at -14 LUFS, imported as its own track, the picture muted; exported from Subclip.
- 4 spreads is under the tested 5 to 8 to keep the example short. Nobody listened to the sound; it was measured.

## Credit

Pop-up Book Studio by Theo, [@theoardley](https://x.com/theoardley): [creator page](https://theoardley.orderly-oak.workers.dev/r/popup-book-studio/) and [post on X](https://x.com/theoardley/status/2120561850802929711). MIT licence in [LICENSE](LICENSE); three.js is included unchanged under its own MIT licence.

Adapted for Subclip from https://theoardley.orderly-oak.workers.dev/r/popup-book-studio/ by theoardley, MIT
