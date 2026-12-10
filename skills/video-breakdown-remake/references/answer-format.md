# Answer format

Modified file (Apache-2.0 section 4b): translated from Chinese and adapted for Subclip from `skills/rea-video/references/output-template.md` in JuneYaooo/rea-video at commit e8aa322. Changes: output files, PDF and vision model lines removed; the plan points to Subclip tools; English template.

## Principles

- Two parts, never mixed:
  - **Breakdown:** one-line verdict, two or three lines of content and cast, the story line, the shot list, packaging, sound, real material, open questions. One row per shot. Do not merge shots because the remake will generate them together.
  - **Remake plan:** for the model the creator chose. If there are AI shots and no model is chosen yet, ask which one before you plan.
- The plan starts with "do this", one sentence per step, so the creator can start. Measurements stay in the breakdown.
- Organise the plan the way it will be made, not cut by cut:
  - AI shots: **generation units**. Which neighbour shots go in one call, the model, references (product or character images, a clip of the creator's own footage), the combined prompt, how units join.
  - Live action: **shooting setups**. Shots from the same scene and camera position together, the light per setup, wide before close.
  - People acting: the emotion, visible expressions, gestures and tone per shot, and how the remake gets them (start frame sets the face, voice first then picture, or the creator acts it).
  - Code render: how many runtime layers, the elements and motion per shot.
  - Still pans: native keyframes.
- Prompts in the plan are drafts. Rewrite them for the chosen model's prompt style before generating.
- Say which parts are judgments and which are measured.
- Reply in the creator's language.

## Template

**Verdict:** Mixed. Base picture: AI video 62%, code template 30%, live action 8%. Captions are a code overlay. Two real screenshots. Female TTS voice, 110 BPM pop bed, cuts on the beat.

**Content and cast:** a 4-shot story short. Character A, a yellow cartoon hippo in a pink onesie with a pink cross-body bag (all shots); B, her boyfriend in the same colours (shots 3 to 4). Place S1, a city street by day. Lock one reference image each for A and B across every generation unit.

**Story line:** 1 hook (wave and title), 2 context, 3 turn, 4 payoff. Keep this line and put the creator's own case and material in it, not just a new lead character.

**Shot list**

| # | Time | What you can see | Overlays | Method (judgment, confidence) | Why | Source | Remake route |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | 0:00 to 0:02.5 | The hippo waves on a street; left hand fingers deform | Caption, title | AI video (86%) | 24 fps cadence, finger deformation at 0:01.8 | AI generated | Generation unit G1, start frame |

"What you can see" holds only what a frame confirms (content, camera move, giveaways). Cadence and other clues go in "Why". Say so when they disagree.

**Camera, light and cutting** (live action only): form (talking head, tabletop, vlog), shot size and angle, handheld or tripod, number of setups; light plan (key direction and height, ratio, hard or soft, colour temperature, fill, rim, practicals); cutting (jump cuts on breaths, punch-ins, inserts). End with a short gear list.

**Packaging:** captions (lines, position, colour, outline, box, highlight, entrance); titles, chapter cards, follow labels (time, text, style, motion); stickers, GIFs, picture in picture (time, position, what, loops); which effects land on pop-ups; which overlays hang on which script line; which layers stay across cuts.

**Sound:** voice (TTS or human, timbre), music (style, BPM, key, likely source and licence risk, sections), effects (time and the event), mix (is the bed ducked).

**Real material you must supply:** the GitHub page screenshot in the middle of shot 4, ...

**Remake plan:** do this (steps), then units and setups.

> Example: 8 AI shots become 3 generation units and 3 Seedance 2.5 calls with reference images, instead of 8 single-shot calls. G1, shots 1 to 5 (9.0 s): product image 1 plus the creator's own clip as video reference, one multi-shot prompt. Quote: from `estimate_ai_generation`, plus one retry.

**Open questions:** shot 7, live or AI to confirm (leaning AI 64%): no hands or text to check. Suggest ...

**Where it lives:** the Subclip project name, the shot items on the timeline and the summary saved with `update_video_summary`.
