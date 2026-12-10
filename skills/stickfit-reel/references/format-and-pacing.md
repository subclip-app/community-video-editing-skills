# The format, beat by beat

What makes these reels work, in our words, from watching the reference account's posts and the creator's examples.

## What the viewer sees

1. **0 to 2 s: the question.** A short two-tone headline in the middle of the top third, the two sides' names painted in their colors ("Light vs heavy." with Light in blue and heavy in orange, the rest white). The question line ("Which builds more muscle?") fades in under it at about 0.9 s. The figures are already moving.
2. **2 s to the last week: the study runs.** "Week 1 of 8" replaces the headline, with a row of dashes under it that fill one per week. The result bars appear below the figures and grow one step per week, eased, toward their final values. Nobody explains anything; the bars and the motion do it.
3. **The verdict.** About 0.3 s after the last week the counter fades and a short verdict title lands ("Same muscle."). Then one line per result, about one second apart, each in the winner's color ("Heavy: more strength."). Each line brings its chip under the matching bar row (TIE in white, HEAVY WINS in orange) and the bar values (+19.6%).
4. **The source.** With the last line, the study in small grey type at the bottom: authors, year, length, who was tested.
5. **The loop.** About 1 s before the end everything but the side labels fades and the headline returns, so the last frame reads like the first.

The two figures never stop. They rep in their own tempo the whole time, so the difference (speed, depth, load) is plain with the sound off.

## The look

- Background: near black with a faint radial glow behind the figures (about `#191A20` at the centre to `#0B0D11` at the edges).
- Each figure under its own soft light cone with a faint floor pool.
- Figures: faceless, chunky, white with grey edge shading and a dark grey outline, seen from the side and turned a few degrees so both legs read.
- Barbell plates: flat near-black discs with a light hub; three heavy plates are fanned slightly so the stack reads from the side.
- Type: Inter (SIL Open Font License), semi-bold, tracked tight. Colors: white, light grey `#D3D5DB` for small lines, dim grey `#8E9199` for the source, bar tracks `#22252B`.
- No logo, handle or watermark anywhere.

## The plan

Both the Blender build and the overlay layer read these fields.

| Field | What it is | Light vs heavy example |
| --- | --- | --- |
| duration, fps | length and frame rate | 16, 30 |
| colors.a, colors.b | side A and B colors | `#85D3FA`, `#F2742F` |
| title | `{a:words}` and `{b:words}` paint words in a side's color | `{a:Light} vs {b:heavy}.` |
| subtitle | the question line | Which builds more muscle? |
| sides[] | label, sub (reps line), color, exercise, params, tempo, optional range and offset | Light, 25-35 reps, squat, light plates, tempo [0.26, 0, 0.26, 0.04] |
| timeline | subtitleAt, titleOut, verdict, outro, end | 0.9, 2.0, 10.6, 15.0, 16.0 |
| weeks | start, each, count | 2.0, 1.0, 8 |
| metrics[] | name, the two values, chip text, chip color, the second it lands | Strength, [8.8, 19.6], Heavy wins, b, 11.8 |
| verdict | title plus lines (text, color, second) | Same muscle. / Heavy: more strength. at 11.8 |
| source | the study line and its second | Schoenfeld et al., 2015: 8 weeks, 18 trained men, sets to failure at 13.4 |

Pacing rules:

- Weeks at 1 s each for 8 weeks, 0.7 s each for 10 or more.
- The verdict about 0.6 s after the last week starts; the counter fades 0.3 s before it.
- One verdict line and its chip about every second; the first chip can land 0.3 s after the verdict title when its line is the title itself (a tie).
- Keep the whole reel 15 to 17 s.
- A negative result (endurance -1.2%) shows as a thin sliver, not a bar.
- Bars scale to the largest value times about 1.27, so the longest bar leaves room for its value label.

## Layout on a 1080x1920 frame

Baselines in pixels from the top. The figures' floor sits at about y 1150.

| Element | y | size |
| --- | --- | --- |
| Headline | 368 | 122 |
| Question line | 436 | 44 |
| "Week n of N" | 345 | 94 |
| Week dashes (52 x 12, gap 11.5) | top 377 | |
| Verdict title | 363 | 112 |
| Verdict lines | 440, then +58 each | 56 |
| Side labels | 603 | 74 |
| Reps lines | 657 | 36 |
| Light cones | top about 700, floor about 1150 | |
| First bar row (name at x 80, bars from x 330 to 850, 20 high, 10 apart) | top 1197, then +94 per row | name 38, values 34 |
| Chips (height 32) | row top + 41 | 22, uppercase |
| Source | 1494 | 28 |

The bottom fifth stays empty for the platform's own captions and buttons.

## Titles that worked for the reference account

Light vs heavy. / Full vs half squat. / Half reps vs full reps. / Fast vs slow curls. / Lift the weight vs squeeze the muscle. / Failure vs 2 in the tank. / Seated vs lying leg curls. / No days off vs 6 weeks off. / 3 sets vs 1 drop set.

Keep a headline under about 16 characters at size 122, or lower the size.
