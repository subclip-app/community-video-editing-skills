# Story and hook

How to pick a true story and write it so the first second holds the viewer and the last line lands. The numbers come from the original kit's study of 14 popular true story shorts; the examples here are our own and only show the shape of a line. They are not facts; your story must be.

## Pick the story

- Real events only: history, survival, crime and justice, heroism, money and business, strange science.
- Start from a recent outlier in the niche: a short whose views are far above its channel's average. Write down why it spread (a paradox, cute plus dark, revenge, a money twist) and keep that pull in your new story. Do not reuse its story.
- The story needs four things: one protagonist, one situation that looks impossible, one ironic twist or reveal at the end, and one small funny moment you can put in the middle.
- If you cannot say the opening moment in one present tense sentence, drop the story.
- Facts: two independent sources for every name, date and number. A true story channel loses trust after one wrong fact.

## Title

Title Case, 8 words or fewer, one emoji at the very end that sets the feeling. No names, no years. Four shapes work:

| shape | our example |
| --- | --- |
| He or She did an extreme thing, with a paradox | She Sold Her House To Save A Stranger 🥹 |
| How an unlikely person got a huge result | How A Night Watchman Stopped A Flood 😮 |
| Irony or contrast | The Safest Ship Ever Built Sank First 😨 |
| An absurd fact | He Ate One Meal A Week For A Year 🤔 |

## The hook (line 1)

Drop the viewer into the most extreme second of the story, as if the video started in the middle. Picture and first word arrive together at 0.00 s.

- 15 words or fewer (about 11 is typical, under 4 seconds spoken).
- Present tense. "He", "She" or "They", no name.
- One concrete object or number that does not make sense yet.
- Never a question to the viewer, never "Did you know", "Imagine" or "This is the story of".

Six hook shapes:

1. Climax snapshot: the biggest second, frozen. "She is hanging from a crane hook, forty floors up, and she is laughing."
2. A shocking act with a hidden good reason, flipped by line 2. "He smashes the only radio on the island."
3. Paradox: an action that fights its own goal. "He bought every umbrella in town, and it never rains there."
4. Tiny absurd detail, then a 2 or 3 word punch. "He licks the stamp, slowly, twice. That's lunch."
5. Status irony: a top person, a bottom mistake. "The best locksmith in the city is locked out of his own shop."
6. Against the crowd: everyone runs one way, the hero goes the other.

Line 2 has one job: raise the stakes with a number, reveal the betrayal or irony, punch in 2 or 3 words, or show the odds.

Test it: read line 1 aloud and time it. Would a viewer ask "wait, why?" If the first picture alone, with the sound off, does not show danger or absurdity, change the shot. Write 5 hooks in different shapes and keep the strangest concrete one.

## Beat map for a 95 s short

| time | beat | job |
| --- | --- | --- |
| 0 to 5 s | hook | climax snapshot or paradox |
| 5 to 10 s | stakes | a number, a betrayal or the odds |
| 10 to 20 s | context | the time and place ("It's 1911."), the setup in 3 or 4 short lines |
| 20 to 55 s | escalation | obstacles stacked in short beats, a ladder or countdown |
| 40 to 60 s | comic beat | exactly one small absurd laugh inside the dark story |
| 55 to 85 s | climax | the hook picture comes back, 1 to 3 character lines |
| last 5 to 10 s | closer | twist, name reveal, irony or moral, then the video ends within 1 s |

For a 20 to 25 s cut keep hook, stakes, one escalation beat and the closer.

## Devices that keep it moving

- The ladder: "Then a clerk. Then a manager. Then the owner."
- The countdown: "Day 3. Day 8. Day 12."
- Stacked failures: "It won't start. It won't turn. It's stuck."
- Question and answer from the narrator: "The plan? Wait for low tide."
- Fragments as punches: "No map. No light. No way back."
- A child or side character asks the viewer's question.
- Callback ending: the last line repeats a word from the hook.

## Sentence rules

- 3 to 12 words, about 8 on average, with many 1 to 3 word fragments.
- Present tense almost always. Simple words a child knows.
- Numbers as digits so captions show "12 days", "$40", "300 people".
- One sentence, one picture. Split a sentence that needs two.
- No moral until the last line.

## Character lines

- 3 to 8 per full short, each 10 words or fewer. Orders and shouts work best.
- Every speaker has a different voice (deep and slow for a ruler, gravel for an old man, warm for a wife, high for a child).
- No speech tags. The narrator never says "he said": the cut to the face does it.

## Closers

Pick one and stop:

- Name reveal: "His name was [full name].".
- Cold irony: "Forty years later, nobody has been charged."
- A moral that turns the hook around.
- A comic last line spoken by the hero.
- A callback to the hook's object.

## Script check

- [ ] Word count fits the length (about 160 words a minute)
- [ ] Hook 15 words or fewer, present tense, no name
- [ ] Time and place within the first 20 s, never first
- [ ] A ladder, countdown or stacked failures
- [ ] Exactly one comic beat
- [ ] Character lines short, each with its own voice
- [ ] The hook picture returns at the climax
- [ ] The closer is the last sentence
- [ ] Every fact checked against 2 sources

## Script format

Keep the script as a list of lines the agent can voice one by one:

```json
{"title": "The Safest Ship Ever Built Sank First 😨",
 "look": "cinematic-lit",
 "voices": {"narrator": "<voice id>", "captain": "<voice id>"},
 "lines": [
  {"who": "narrator", "text": "Water is pouring into the engine room, and the captain is smiling."},
  {"who": "narrator", "text": "His ship cannot sink. The papers said so."},
  {"who": "captain", "text": "Keep the band playing.", "beat": true}
 ]}
```

`beat: true` marks a punchline: keep a 0.8 s pause before it and mute the music there.
