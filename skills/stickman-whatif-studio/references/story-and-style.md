# Story, script, cast and look rules

These rules come from the original `stickman_guide.md` by theoardley (MIT), shortened and adapted to Subclip. The voice, timing, caption and finishing steps of the original are replaced by Subclip tools; see [subclip-assembly.md](subclip-assembly.md).

## Hard rules

1. **One video.** No series, no "part 2", no channel plan.
2. **Original cast and story.** The style is free to use. Other channels' characters, scripts, names and logos are not. Draw your own cast with `kit/chars.py` and write your own story.
3. **True facts only.** Check every fact on the web and write it into `story/sources.md`: the claim, the page, and what the page says. If a fact cannot be backed, cut it. One short invented reaction line is fine when it is clearly the gist, not a quote.
4. **Never paint over problems.** If a frame looks broken, fix the scene and render it again. Captions never hide a fault.
5. **Headless Blender.** Blender runs with `-b` (no window).

## Pick the story

Pitch 8 true stories (or what-ifs) and score each 1 to 5 on:

- **A strange act with a reason.** Someone did something that looks crazy, or a rule exists that sounds silly. The reason is the payoff.
- **A turn.** People doubted, laughed or ignored it, then something proved the point.
- **It can be shown** with flat people and simple 3D sets: streets, rivers, bridges, rooms, fields, ships, towers. Big physical moments (a crack, a fall, a splash, a crowd) beat abstract ones.
- **The facts are checkable** on Wikipedia or a museum, university or newspaper page.
- **It ends on a punch line** you can say in one sentence.

Pick the top one, then write `story/sources.md` before the script.

## Write the script: `story/script.json`

The shape, in this order:

1. **Hook, 0 to 3 s, one sentence.** The strange act or rule, said as plain fact. No "did you know", no question, no "in this video".
2. **"You see,"** and the setup: who, where, what is at stake.
3. **The turn:** people doubt or mock it, with one short quoted line in a second voice (`"voice"` and `"who"` on that line).
4. **The middle:** short, time-marked steps that build ("Then...", "Weeks later...").
5. **The payoff, the last 15 to 20 s:** what happened, then the mechanism in one plain sentence.
6. **The ending:** the last line is the punch, and the video stops on it. No call to action.

Rules:

- **198 to 238 words** for a full 55 to 66 s Short (at 200 to 225 words a minute). For a short test, about 60 words.
- Short, concrete, visual sentences. Lots of "And", "But", "Then", "So". Spell numbers as they are said.
- Every line gives the scene something to show. If a line cannot be drawn, rewrite it.
- No dashes, semicolons or brackets. Commas and full stops only (the voice reads them as pauses).

```json
{"title": "Big Ben Runs on Pennies", "voice": "marius",
 "lines": [{"text": "The most famous clock in London is fixed with old pennies."},
           {"text": "You fix it with pennies?", "voice": "javert", "who": "tourist"}]}
```

`voice` is the Subclip local voice id of the narrator; a quoted line names its own. They are notes for the voice step, not read by the kit.

## Cast: `story/cast.json`, then `python kit/chars.py story`

Every person is drawn as flat PNG parts (head, faces, body, arms, legs) by `kit/chars.py` (needs Python with Pillow). Describe them like this:

```json
{"chars": {"keeper": {"outfit": "#c0392b", "hat": "flat_cap", "hat_color": "#3b3f4a", "hair": "short",
                      "extras": ["apron", "buttons"], "facial": "mustache", "glasses": true}},
 "groups": {"rifleman": {"count": 12, "seed": 4, "base": {"outfit": "#2c4a30", "hat": "shako"},
                         "vary": {"facial": ["none", "mustache", "stubble"]}}},
 "crowd": {"count": 6, "seed": 5}}
```

- **Hats:** none flat_cap bowler top_hat shako crown hard_hat police_cap chef beret helmet tricorn straw_hat headscarf.
- **Hair:** none short side_part spiky curly bun long ponytail. **facial:** none mustache beard stubble. **glasses:** true.
- **extras:** buttons belt cross_straps vest tie bowtie apron lab_coat sash collar badge epaulettes dress stripes.
- **height:** 1.0 is an adult (1.6 m), 0.72 a child.
- **groups** make `name_01` to `name_NN`; **crowd** makes `crowd_01` to `crowd_NN` in mixed bright clothes.
- Main characters must be told apart by hat and outfit colour at phone size. Give the hero the strongest colour.

Open `story/cast/lineup.jpg` and check everyone reads clearly.

## Build the scene: `story/scene.py`

`scene.py` starts with `from studio import *` and builds the whole Short in code with `kit/studio.py`. Read `kit/examples/bridge/scene.py` (the full 64 s worked example) and `kit/examples/big-ben-test/scene.py` (the 17 s Subclip test) before writing a line.

### Sets

- **One set per story beat, 1000 m apart**, so each shot sees only its own set: `A, B = V(0, 0, 0), V(1000, 0, 0)`. Sets come back 2 to 3 times.
- **Every outdoor set is a full place:** ground (`terrain`, or banks with `box`), something behind (`house_row`, trees, a wall), props in front (`bench`, `barrel`, `crate`, `cart`, `fence`, `lamp_post`, `sign`), ground detail (`scatter`), and `mountains` plus `clouds` for the sky. An empty green plane looks cheap.
- **Indoor sets** get a floor, two or three walls, a window, furniture (`table`, `chair`, `shelf`, `candle`) and their own lights (`light("AREA", ...)`), with `look="indoor"` on their shots.
- **The hero object is the most detailed thing in the video.** Build it from `box`, `cyl`, `ball`, `tube`, `chain`, and group moving parts with `group([...], at=pivot)` so you can animate them.
- Colours: saturated and warm. Materials have a kind that adds texture: `M("#8a6440", "planks")`, `"wood"`, `"brick"`, `"stone"`, `"cobble"`, `"grass"`, `"metal"`, `"gold"`, `"water"`, `"glow"` (with `emit=`).

### People

- `p = char("name", at, face=1)` puts a cast member on the ground at `at`, always turned to the camera. `face=1` looks right on screen, `-1` left.
- Verbs (seconds): `p.walk(t0, t1, to)`, `p.march(t0, t1)`, `p.move(t0, t1, to)`, `p.bounce(...)`, `p.turn(t, face)`, `p.expr(t, "shocked")`, `p.say(t0, t1)`, `p.gesture(t0, t1, "point")`, `p.tilt(t0, t1, deg)`, `p.gag(t0, t1, "steam")`, `p.hide(t)`, `p.show(t)`.
- **Expressions:** neutral happy grin smug angry shocked worried sad laugh sleep determined whistle dizzy. **Gestures:** point raise wave shrug hips hold scratch fist facepalm reach salute cover. **Gags:** steam sweat question exclaim zzz stars sparkle heart notes cross.
- **Every face changes on its key word.** Static faces read as cheap.

### Timing: tie everything to the words

- `T.at("word")` is when a word starts, `T.end("word")` when it ends, `T.line(i)` a line's start and end, `T.dur` the video length. They read `story/timing.json`, which this adaptation writes from Subclip's transcript.
- **A word said more than once needs `after=`**: `T.at("So", after=14)`. The kit stops with an error rather than guess. Our test hit this on "So" and the error message named both times.
- Every line gets at least one event on its key word: a face change, a gesture, a prop moving.
- Prop helpers: `key_move`, `pop_in`, `show_at`, `wobble`, `prop_bounce`, `splash`.

### Camera: a cut every 1.5 to 2.5 s, always moving

- `shot(t0, t1, target, yaw=(a, b), pitch=(a, b), dist=(a, b), lens=(a, b), target_b=None, look="day", fstop=4, shake=0)`. Every value is a start and end pair, so every shot moves. `yaw` 0 puts the camera south of the target looking north. Negative `pitch` looks up at a tall thing.
- Cut on the words: `shot(T.at("crack"), T.at("An"), ...)`. Shots must cover 0 to `T.dur` with no gaps.
- Mix the moves: a fast push-in on the hook, low tracking shots, slow orbits round the hero object, high wides for crowds, close-ups at `fstop=2.0`.
- `lens` 22 to 26 for wides, 28 to 38 for close-ups. `look`: day, golden, dusk, night, overcast, indoor.

### Look rules

- **Check where the camera is.** A camera inside a wall shows one flat colour.
- **Keep people out of props.** Feet go on the floor height.
- **People 1 to 4 m from the camera for faces, 5 to 15 m for groups, 20 to 40 m for wides.**
- **Never leave the sky empty:** `mountains()` and `clouds()` in every outdoor set.
- **The first frame already moves:** the hook shot starts mid-action.
- **Metal can render black.** In our indoor set the iron pendulum bob (`M("#3a3d44", "metal")`) came out as a flat black disc and the rater called it a hole. Give hero metals a mid-tone colour (brass, bronze, light steel), roughness 0.5 or more, and a light that reaches them; check the stills for any pure-black shape.
- **Decorations need visible support.** Thin gold gear discs on the back wall read as coins flying into the wall. Mount wall props on a plate or bracket, or leave them out.
- **Keep heads above the caption band.** Captions sit about 70% down. In every shot, frame the faces in the upper 60% of the picture (aim the camera at the waist or legs, not the head). Our test had the tourist's head right on the caption at 13.9 s; aiming lower and moving closer fixed it.
- **Keep the hero object and the face in the same hook frame.** In our test the first draft framed the coin stack without the keeper; moving the keeper beside the pendulum and widening the shot fixed it.

## Look at stills before rendering anything long

```text
BLENDER -b --factory-startup --python kit/render.py -- story --stills auto
```

It renders one half-size still from the middle of every shot into `story/stills/`. Tile them into one sheet and look at every tile:

- Is the subject of the line in frame and in focus?
- Is anything inside anything else?
- Does each set look like a full place, with something behind and in front?
- Do the faces show the right expression for the line?

Use `--stills 12.5,30.2` for exact moments (full size, slower), including a still just after each cut and in the middle of any fast move. Do not render the full video until every still is right.
