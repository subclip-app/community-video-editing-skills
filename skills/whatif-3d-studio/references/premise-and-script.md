# Premise, script and fact rules

These rules come from the original `whatif_guide.md` by theoardley (MIT), sections 2, 3 and 8, kept close to the original wording. The voice, caption and finishing steps of the original are replaced by Subclip tools; see [subclip-assembly.md](subclip-assembly.md).

## The format

- A suburban house and a striped lawn sit above a block of soil cut open like a cake, so we see underground in cross-section.
- A calm male narrator "builds" an everyday thing step by step: "If you dig a hole in your yard and fill it with water, you have a pool. But... So you... This is a ___."
- One word of caption at a time, mid-screen.
- 60 to 75 s, vertical 1080x1920. The original notes that the format comes from the "You Built It" page (TikTok, YouTube, Instagram) and that the guide is an independent rebuild: none of their videos or assets are used.

## Hard rules

1. **One video.** No series, no "part 2", no channel plan.
2. **True facts only.** Every "But" and every "This is a ___" must be real engineering. If you are not sure a fact is right, cut it.
3. **Never paint over problems.** If a frame looks broken, fix the scene and render it again. Captions and music do not hide anything.
4. **Original work.** Use none of the "You Built It" page's videos, scripts or assets; skip the topics it already made (list below).

## Pick the premise

Pitch **10** everyday things that can be "built" in or under a backyard, then score each 1 to 5 on:

- **Everyone has one or has seen one**, and has wondered how it works. Toilets and pools beat bank vaults.
- **There are 5 to 7 real "But" problems**, each with a real fix that has a name ("This is a hydrostatic valve").
- **There is one "huh" fact**, the kind people repeat to a friend. "That pipe on your roof is not a chimney, it's how your toilet breathes."
- **It can be shown with the kit:** holes, boxes, pipes, water, layers, arrows, flows, moving parts. Things that happen underground or in the yard work best.
- **The last shot is satisfying:** a finished, pretty thing.

Skip what the original page already made: swimming pool, toilet, septic tank, running water (well), refrigerator, fireplace, road, roof, air conditioner, washing machine, stove, shower, dishwasher, clothes dryer, central heating, house electricity, garage door, foundation, hot tub, front door, vending machine, water tower, car wash, gas station, sprinkler system, escalator, fire hydrant, roller coaster, storm shelter, bank vault, bowling alley, traffic light, ATM, railroad crossing, claw machine, tower crane, soft-serve machine, automatic door, garbage truck, ice rink, elevator, airport baggage system, concrete mixer truck, airplane toilet, water slide. Also skip the pond: it is the kit's worked example.

Ideas that fit: a basement, a rainwater cistern, a compost heap, a root cellar, a geothermal heat pump, a French drain, a fence post (frost heave), a driveway that does not crack, a sinkhole repair, a wildlife pond, a retaining wall, a buried oil tank, a lightning rod and ground. Write your 10, keep the top scorer, and give the reason in one line.

## Write the script: `story/script.json`

The engine of every video in this format:

1. **Line 1:** "If you [the naive way], you have a [thing]." The naive way is concrete and a bit funny: dig a hole, fill it with a hose.
2. **5 to 7 rounds** of
   - "But [a real failure, said as a picture]." (by morning the water has soaked into the dirt)
   - "So you [the real fix]." (lay a rubber sheet over a bed of sand)
   - "This is a [named part]." (a liner)

   Each failure is caused by the last fix or by nature, never random. Not every round needs the "This is" line, but at least 4 do.
3. **One twist:** "And that [everyday sign] is not [what people think]. It is [the truth]." Or an equally surprising "because" fact (water is heaviest at four degrees).
4. **The end:** "Add [2 small finishing touches]. Congratulations, you have built a [thing]."

**Length: 240 to 270 words** for 64 to 76 s with the original voice (Kokoro at speed 1.22). Subclip's local voice may run at a different pace: measure the voiced length and cut words if it runs long. Words only: say numbers the way they are spoken ("four degrees", "two feet"). Short plain sentences. No "imagine", no "let's", no questions.

Then a **fact-check pass.** List every claim, mark each one sure or unsure, and rewrite or cut every unsure one. Keep the list, with the page that backs each claim, in `story/facts.md`.

Four rules from blind ratings of earlier runs:

- **Every fix solves its own problem.** "Roots grow in, so you flush it with a hose" fails: a hose does not stop roots.
- **Name the part in at least 4 rounds** ("This is a first-flush diverter"). Give those lines `"pause": 0.3`, so the name lands before the next sentence.
- **Keep the last line short and on topic:** "Add [one finishing touch]. Congratulations, you have built a [thing]." No tangents and no fragments.
- **No round without a picture.** If you cannot show it with the kit, cut it.

Format: one beat per line, each with a short unique `id` (the animation is keyed to it):

```json
{ "title": "How a Hole in Your Yard Becomes a Pond", "voice": "<Subclip voice id>",
  "lines": [ {"id": "open", "text": "If you dig a hole in your yard and fill it with a hose, you have a pond."},
             {"id": "leak", "text": "But by morning, the water has soaked into the dirt, and the hole is empty again.", "pause": 0.08} ] }
```

`voice` and `pause` are notes for the voice step in Subclip; the kit reads only the lines and their ids. The full worked example is [kit/examples/pond/script.json](kit/examples/pond/script.json).

## The creator's own score sheet (before the rater)

Score the video the way a harsh viewer would, each row 0 to 10. **Done means every row is 7 or more.**

1. **Hook:** frame 1 shows action in the yard (dirt flying), and the first word is on screen at 0 s.
2. **Premise:** 5+ real problem and fix rounds with named parts, plus one "huh" fact.
3. **Look:** as real as the reference: photo textures, soft light, no toy-like flat shapes on the main subject, no render faults.
4. **Motion:** the camera moves in every shot, and things arrive with animation.
5. **Captions:** one word at a time, 3 to 4% of the frame high, readable everywhere, in sync.
6. **Voice and sound:** a calm male narrator from 0 s to within 3 s of the end, 190 to 260 words a minute, -14 LUFS, no gaps.
7. **Pacing:** 4+ cuts per 10 s, no still over 1 s, 55 to 75 s long.

Any row under 7: fix the cause and re-render the affected seconds. Then run the blind rater in [rater/RATER_PROMPT.md](rater/RATER_PROMPT.md).

The original's proof: its own pond video rated 59/70 blind, against 55 and 61 for two videos of the reference page. Look was the one row that stayed under 7 (6/10): the fish and lily pads read as simpler than the yard. Treat look as the row to work hardest on.

A post caption, when the creator asks: the title plus one hashtag line (#engineering #howitworks).
