# The measured style numbers

The original kit measured 14 popular true story shorts frame by frame (about 32,000 frames and 586 camera moves) and the audio of each. These are its results, restated as targets. Treat them as ranges to aim for, not as rules to hit to the decimal.

## The format in brief

Vertical 9:16, 60 to 105 s. A calm male narrator starts on the first frame. 2D inked caricature characters in painted worlds that the camera moves through. A new picture about every 2 seconds. Yellow captions of 1 to 3 words low in the frame. A few short acted character lines. One comic beat in a dark story. A twist on the last line, then the video ends. No intro, no title card first, no call to action, no watermark.

## Timing

| measure | target |
| --- | --- |
| length | 76 to 106 s, about 95 s typical |
| words | about 200 to 290, 235 typical |
| pace | 146 to 170 words a minute, about 160 (2.7 words a second) |
| first word | at 0.00 s |
| tail after the last word | 0.5 to 3 s, about 1 s typical; aim for 1 s or less |
| pauses longer than 0.3 s | 24 to 42 per video, about one every 2.5 s; the longest (1 to 2.4 s) sit before punchlines |
| picture changes | 30 to 55 per video; median shot 1.8 s, mean 2.2 s, short ones 0.7 s, long ones about 4 s |
| hard cuts between generated clips | 10 to 25 per video, about every 4 s, at most about 13 s apart |
| soft cuts inside a clip | 16 to 38 per video (whips, crash zooms, crane ups) |

## Camera moves (share of screen time)

| move | share |
| --- | --- |
| lateral track left or right | 41% |
| crane or tilt up | 20% |
| push in | 16% |
| whip or fast move (each under 1 s) | 11% |
| tilt or crane down | 6.5% |
| pull out | 4% |
| almost static | 1.4% |

9 of the 14 opened on a lateral track. 6 of 14 ended on a crane up. Moves last 0.5 to 2 s, almost never repeat back to back, and are joined by whips that hide the joins. One long slow dolly does not read as this style.

## Shot grammar, most used first

1. Push in on a face for every emotional or turning line.
2. Extreme close-up reactions: eyes pop, mouth open, a sweat drop, a tear. Often the hook.
3. Low angle walk toward camera for heroes and villains.
4. Top-down view for crowds, scale, piles of money, being surrounded.
5. Over the shoulder for scheming and threats.
6. Macro insert of the object that carries the story.
7. Wide establishing shot with tiny figures, 1 to 2 s only, never first.
8. Point of view shots.
9. Symmetrical one-point perspective, often the last shot.

## Transitions

Whip pan with a few frames of motion streak (the most common), crash zoom into a face that fills the frame, crane up into a top-down view, an action that fills the frame (fire, smoke, dust, water) and opens the next shot, match cuts (a dark barrel or an eye into the next scene), and hard cuts at clip boundaries on a sentence start. Dissolves only for time passing. No shake, no blur plugins.

## Colour

- Blue shadows with pink, peach or orange light in almost every frame.
- Night: navy or indigo with one warm light (a lantern, a fire, a doorway).
- Each location keeps one colour key for the whole video (desert red orange, underwater teal, palace crimson and gold, snow with an orange sky).
- Gold for money and royalty, red for danger, always cartoon.
- The caption yellow is the brightest thing on screen.

Palette for prompts: navy #212631, deep blue #2f3c59, salmon skin #e4a19a, coral #d8797a, cobalt #2c4d87 and #476db0, sky #9aaecf, cream #e1cdcb, gold #dfa24e, red #ca5243, near black #0c0f10.

## On-screen text

Only the captions plus, sometimes, a place and year card in white at the top over an establishing shot, or a small stat card. Short in-world signs (a price, a number on a board) can be part of the picture. Add any card with `add_text_overlay`, never baked into a generated frame.

## Sound

| measure | target |
| --- | --- |
| narrator | about -16 LUFS, dry, no reverb |
| character lines | same level as the narrator, give or take 1 dB |
| music bed | 6 to 9 dB under the voice, steady, ducked a further 3 dB under character lines |
| effects | peaks 3 to 10 dB under the voice |
| cuts with a sound | about 75% of cuts have a sound within 60 ms |
| music stop-downs | 1 to 3 per video, 0.3 to 1.6 s of silence before a punchline |
| master | about -16 LUFS integrated, -1 dBTP peak, very steady |

## Final checklist

- [ ] First frame is the most dramatic picture and already moving; first word at 0.00 s
- [ ] A new picture every 1 to 2.5 s; nothing static; push in on every emotional line
- [ ] At least 3 extreme close-up reactions, 1 top-down, 1 macro insert, 1 low angle walk toward camera
- [ ] Blue shadows and warm light in every frame; each location keeps its colour key
- [ ] Every character matches its sheet in every clip: ink outline, flat fill, blush, dot pupils
- [ ] Captions yellow, outlined, 1 to 3 words, at about 80% height, punctuation kept
- [ ] Character lines short, each with its own voice
- [ ] One comic beat in the middle
- [ ] Twist on the last line, video ends 1 s or less after it
- [ ] Music under the voice with 1 to 3 stop-downs; most cuts carry a sound
- [ ] Title Case plus one emoji
