# Script and timing

## Writing

- 75 to 95 words for 30 to 36 s. About 2.6 words a second.
- Short declarative sentences. No hype words ("insane", "crazy"), no questions to the viewer, no "in this video".
- Open with the place and date, or the thing everyone believed. Then the defences (what made it impossible), the method in three or four concrete steps, the number, and a dry twist as the last line.
- Concrete beats adjectives: "four iron hooks" beats "heavily secured".
- Numbers as the narrator should say them ("twenty eight months"); the stat card shows the digits.
- Every fact is checked against two sources. Keep a source list in the director brief.

Our test script (82 words): "Paris, August 1911. The Louvre held the most famous painting in the world. It hung on four iron hooks, behind glass, in a guarded room. On a Monday, while the museum was closed, a former glazier walked out with it under his smock. He had spent the night in a storage closet. The stairwell door was locked, so a passing plumber let him out. Nobody noticed for more than a day. The Mona Lisa stayed missing for twenty eight months. It turned up in a hotel room in Florence."

## Timing

1. Voice the script and place it at 0.3 s.
2. Transcribe it locally with `transcribe_project`. The word list gives start times in project seconds.
3. Write a cue table before building anything:

| Cut | Starts on | Reveals |
| --- | --- | --- |
| 1 Aerial | 0.0 | place tag 0.6 s after the start |
| 2 Hook pill | first word of line 2 | pill in over 0.4 s |
| 3 Cutaway | first word of the defences line | one layer per keyword |
| 4 Board | first word of the method line | one slap per keyword |
| ... | ... | ... |

4. Pass reveal times to each layer as variables in layer-local seconds (keyword time minus the layer's start time).
5. Land the stat on the end of the number word, not its start.
6. Leave about 2 s after the last word for the closing pill.

Local speech can mishear words ("led" for "let"); fix the captions with `update_caption_words`.
