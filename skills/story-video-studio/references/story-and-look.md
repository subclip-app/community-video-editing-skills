# Inputs, format, story, look and shots

These sections are copied from the original `story_video_prompt.md` (v7) by theoardley (MIT), sections 1 to 5 and 7, with small changes for Subclip: the narrator and character voices are Subclip voices, the scenes are HyperFrames layers ported from [engine/stage.js](engine/stage.js), and the captions are native Subclip captions. See [subclip-build.md](subclip-build.md) for the production steps.

## Inputs (the start gate)

Ask me in one message, with your defaults filled in:
- **The video idea:** one line is fine. Default: pitch 10 premises (section 3) and recommend the best.
- **The setting.** Rotate between episodes: apartment, subway, school at night, hospital, cabin, plane, office, motel. Fit the threat to the setting.
- **The length:** 60 to 90 s. Default 70.
- **The narrator.** "free" means a Subclip local voice, the default: a male storyteller like the original's Kokoro `am_michael`, chosen from samples. A cloud voice only after a price and a yes. It's never required.

**Then, before building anything, show me:**
1. the beat sheet and the full script;
2. after the shots are built, 6 stills of the key shots.

Only then build and export the full video. If I answer "you pick" at a gate, choose and keep going.

## Format

- **The hook:** "Imagine you..." with a time stamp, in the first 3 s. The camera starts close on you and pulls out to show where you are.
- **Frame 0 shows you AND the threat** (or its light under the door), with the first caption already on screen. A face alone reads as an empty circle at feed size.
- **The HUD:** DAY n and a clock that moves forward through the episode, monospace, top-left.
- **3 to 4 RULES,** each a short command on a tilted sticker, and each paid off on screen later.
- **A threat that escalates,** mostly shown, not told.
- **A twist that makes one rule impossible to keep.**
- **A two-choice ending** ("DO YOU OPEN IT?") with a green option and a red option, where both look bad. Then "COMMENT BELOW" and "FOLLOW FOR DAY 2".
- **Size:** 20 to 30 voice lines and a new shot every 1.5 to 3 s. The length can be 60 to 90 s, but 60 to 75 s works best; cut filler before going past 75.

## Story

**Pitch 10 premises and keep 1.**
- Each one names:
  - you, with a want, a fear and a flaw;
  - an everyday place with a number;
  - what's about to go wrong;
  - the hidden twist.
- Score each from 1 to 5 on five things:
  - "what would I do?";
  - a ticking clock;
  - a secret;
  - an everyday place made deadly;
  - a hero worth fearing for.
- Keep the top total, and save the table in `story.md`.

**Write the beat sheet, then the script, and show both.**
- One line is one visual. Rules are short commands.
- Open a new question every 10 s or so, and answer it only with a bigger one.
- Put the viewer in POV for the scary parts: through a door gap, a window, a phone, a peephole.

**The story checklist.** Print it as a table (the line number and the line), and rewrite until every row is filled:
1. **The cold open is a moment at a clock time,** never a setup.
2. **A real dilemma:** helping costs water, trust or safety, and both sides are voiced.
3. **A reversal 30 to 70% through:** what we believed flips.
4. **The rules and one fact with a number,** each paid off on screen. Use only facts you're sure of. A rule's catch goes in the post caption.
5. **A cost** that stays lost.
6. **False relief** just before the end.
7. **The last line is an image or a line of dialogue.**
8. **The choice splits viewers about 50/50,** and both options cost something.
9. **No filler:** every line raises the stakes, reveals something, or makes a choice.
10. **The 12-year-old test:** every choice makes sense with no explanation.

**Write numbers twice.** In `lines.json`, `text` is the caption form ("11:58 PM") and `say` is the spoken form ("eleven fifty-eight P M"). Subclip voices `say`; the caption words are then corrected to the `text` form with `update_caption_words`.

## Look

**Palette:** one per story, with the light doing the mood. Every set gets:
- one warm practical (`practical()`);
- one cold fill (`coldFill()`), so night shots don't go black after compression;
- one strong accent (`accent()`): a door gap, a screen or a siren.

**Sets:** real 3D low-poly, made from `stage.js` pieces:
- `room()` with real holes for doors and windows;
- `door()`, `box()`, `tower()`, `wallWithHoles()`.

Build every set once at load as a `THREE.Group` in `stage.sets`, and switch between them with `stage.use(name)`.

**The stickman** (`new Stickman({mark})`) is flat and 2D-looking:
- a light body with a thick dark outline, round strokes, dot eyes and no mouth;
- the main character gets one mark (`cap`, `scarf`, `band` or a colour) so doubles and callbacks read;
- pose with joint angles (`pose({lean, armL: [shoulder, elbow], legL: [hip, knee], facing})`);
- walk with `walk(t, {speed})`, whose 2-bone IK keeps the planted foot still;
- each figure is a plane that faces the camera and casts a real shadow.

**Animals and props** are drawn the same way: 2D canvas strokes on a plane that faces the camera, the same model in every shot.

**The overlay**, drawn on the 2D canvas after `stage.draw(t)`:
- `hud(c, day, clock)`;
- **Captions** (native Subclip captions in this adaptation, see subclip-build.md) are chunked by meaning: 1 to 3 chunky words, broken at punctuation and before a phrase starts, never ending on a function word (of, the, your, to...), with a time ("2:14 AM") or a number and its unit ("150 liters") kept together. The original's `chunkCaptions` in stage.js shows the exact rules; never accept a page that ends on a function word.
- `ruleSticker(c, n, lines, k)`;
- `phone(c, draw)`: phone screens are drawn in 2D;
- `endCard(c, t0, t, question, greenOption, redOption, nextDay)`.

**Banned:** AI frames, glossy 3D characters, emojis, music with vocals, captions longer than 3 words.

## Shots (a library to adapt; never use all of them)

**Opening and outside:**
- **The opener:** tight on you, pulling out to show where you are.
- **Outside chaos from above** (balcony, bridge, window): physics vehicles or debris from `recordPhysics()`, a running crowd, something falling or burning.

**In the room:**
- **Third-person action:** walking with planted feet, reaching, hesitating, barricading.
- **POV interaction:** throwing, holding a torch, opening something.
- **Knocks, shakes and things falling.**

**Close and POV:**
- **A POV phone in your hands:** a 2D phone UI with two stick thumbs.
- **A macro** on the one detail that matters.
- **A close-up of your face** for the reaction.
- **A low angle on a door or vent:** light leaking in, shadows moving.
- **A fisheye peephole, camera or window view** of the threat stepping closer: `stage.draw(t, {fisheye: 1})`.

**The ending:** the choice screen and the end card.

## Gotchas

- **Field of view:** a normal lens sees very little sideways. Indoors use 60 to 75 degrees, and keep the subject close to the aim point.
- **Glass behind a solid frame is invisible.** Build windows and mirrors as a frame around a real hole (`wallWithHoles`).
- **Dust spread everywhere reads as stars.** Keep it inside light beams.
- **Night shots go black after compression.** Every set gets a cold fill.
- **Fog swallows distant things.** Keep fog far for exteriors.
- **Never judge from one frame every few seconds.** Check motion at the full frame rate around every cut.
- **Check before every full export:** the cuts, the captions (every caption word within 120 ms of its voice, no page ending on a function word) and the audio joints (no hole inside a spoken line).
- **Captions read by meaning:** "never open / the door / after dark", not "never open the / door after / dark".
- **Counters must land.** Every counter (a value, a clock, a percentage) reaches its final value no later than the word that says it, and stays on screen at least 0.5 s after. A card that fades mid-count shows a wrong number.
- **Never use `ctx.filter` blur** on the 2D canvas: it crashes long renders.
- **Keep `seek(t)` pure:** no `Date.now()`, no unseeded random, no animation loops. Physics is recorded once with `recordPhysics` and sampled by time.

