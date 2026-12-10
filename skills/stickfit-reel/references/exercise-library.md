# Exercise library and the study rule

## The rule: real studies only

A StickFit reel shows a study's result. The bars, the week count and the source line are claims, and viewers save these reels to train by them.

1. Find the study that tested the claim. Search PubMed or the journal for the comparison ("low load vs high load hypertrophy trained men", "partial vs full range of motion calf"). Read the abstract at least; the full text when the abstract gives no numbers.
2. Use the paper's own numbers: percent change per group for each outcome you show, the length in weeks, who was tested. Round only the way the paper rounds.
3. The chip follows the paper's statistics, not the gap between the bars: "Tie" when the paper found no significant difference, "X wins" only when it found one. A trend that did not reach significance is not a win.
4. The source line names the first author, "et al.", the year, the length and the group ("Schoenfeld et al., 2015: 8 weeks, 18 trained men, sets to failure"). Put the full citation in the post caption and the project brief.
5. **Never invent a number, a week count or a winner.** If there is no study, make the reel without weeks, bars and source: a plain verdict ("Go deep.") or reps and tempo only, and tell the creator.
6. One study per reel. Do not mix numbers from two papers on one set of bars.

Our test used Schoenfeld BJ et al. (2015), J Strength Cond Res 29(10):2954-63, PMID 25853914: 18 trained men, 8 weeks, 25 to 35 reps vs 8 to 12 reps per set, every set to failure. Quadriceps thickness +9.5% (light) vs +9.3% (heavy), no significant difference; back squat 1RM +8.8% vs +19.6%, heavy significantly better; bench press endurance at 50% 1RM +16.6% vs -1.2%, light better.

## Showing the difference in motion

The motion carries the message when the sound is off. Make the difference big.

| The comparison | Show it with |
| --- | --- |
| Range: full vs half, top half vs bottom half | the side's `range`: `[0, 1]` full, `[0, 0.5]` top half, `[0.5, 1]` bottom half |
| Speed or load: fast vs slow, light vs heavy | the tempo `[down, hold at bottom, up, hold at top]` in seconds. Light, 25 to 35 reps: about `[0.26, 0, 0.26, 0.04]`. Heavy, 8 to 12 reps: about `[1.0, 0.12, 0.88, 0.25]` |
| Load you can see | plates: one small plate vs a fanned stack of three |
| Squeeze or pause | a longer hold at the bottom or the top |
| The muscle that won | a glow: tint that muscle's parts in the winner's color for about a second around its verdict line (a second material on those parts, its strength keyed) |

## The eight moves in the creator's rig

The kit's `scripts/rig.py` describes each move as a pose at a point `a` of the rep, from 0 (start, top) to 1 (end of the range), with planted feet and hands held by two-bone IK. Our stage code calls it per frame inside Blender.

| Move | Main settings | Props |
| --- | --- | --- |
| squat | depth 0 to 1, stance width, lean at top and bottom, barbell on or off (off = bodyweight, arms forward), plates, how far the bar sits below the neck | barbell |
| pushup | depth, hand width | mat in the 3/4 look |
| plank | hip angle (piked or sagging), breathing | mat in the 3/4 look |
| lunge | step length, depth, which leg is in front | |
| curl | elbow angle at top and bottom, dumbbell size | two dumbbells |
| jumping_jack | how wide, hop height (turned to face the camera) | |
| glute_bridge | hip angle at the top | mat in the 3/4 look |
| stand | breathing idle | |

Muscles that can glow: quads, hamstrings, glutes, calves, biceps, triceps, forearms, chest, back, abs, core, shoulders. Floor moves (push-up, plank, bridge) are shifted so the body sits in the middle of its light cone.

Machines (leg curl, leg press, bench) need a static prop: a few boxes and cylinders added once in Blender, not keyed.

## A new move without the kit

Write one Python function per move that returns, for a given `a`: the pelvis position, the trunk lean, the ankle targets, the hand targets (or fixed arm angles) and where any prop sits. Solve each leg and arm with two-bone IK (hip to ankle, shoulder to hand, with a pole direction for the knee or elbow), then place one capsule per limb segment between the solved joints. Check it at five values of `a` in the viewport before keying all frames. Keep the reach under the limb's full length, or the feet slide.

## Gotchas

- A plate stack that hides the head: lower the bar on the back, use smaller plates or less forward lean at the bottom.
- Feet sliding: the pose asks the legs to reach further than they are long. Less depth or a longer step.
- Two figures in sync look like one: give the heavy side a slower tempo or a small `offset` in seconds.
- A move that only reads from the front (jumping jacks): turn that figure to face the camera.
