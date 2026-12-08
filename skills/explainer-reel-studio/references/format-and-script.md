# Format, script and look rules

These rules come from the original `explainer_prompt.md` by theoardley (MIT), which says its format is based on @finnardley's public prompt (https://x.com/finnardley/status/2116010421740007894), adjusted and tested. Most sections are kept close to the original wording. The install, voice, render, mix and check steps of the original are replaced by Subclip tools; see [subclip-build.md](subclip-build.md).

## Inputs (ask once, in one message)

| input | default |
|---|---|
| **The topic:** one usable thing the viewer can do today | none. If the creator says "you pick", choose one yourself (AI tools if they name no niche) and say what you picked in one line. |
| Handle shown | none (the format has no watermark) |
| Length | 45 to 60 s |
| Voice | a calm, clear, young male narrator. The original used a 50/50 mix of the Kokoro voices `am_liam` and `am_puck` at speed 0.97; in Subclip pick an approved local voice that sounds like that (see subclip-build.md). |

The creator sees three checkpoints: **the script and its sources, then key stills, then the finished video.** If they said "you pick" or "go", do not wait at a checkpoint.

## The feel

A calm, clear lecture. One point at a time. The teacher talks the whole time, and each point is acted out on the "slide" while it is said.

## Page and colour

- 1080x1920, cream paper `#EBE7E1` with a fine grain.
- Ink `#1E1C1A`, accent red `#D7372C`, grey `#8A857E`, soft grey `#BDB7AE`, card `#F8F6F2`.
- Nothing else is coloured, except the folder blue in the payoff card (`#7FA6E0`, front `#8DB3EA`) and the presenter.

## Type

- **Titles:** Anton, upper case, about 190 px. Usually two words: the first in ink, the second in red with a hand-drawn red swash under it. They slam in (scale 1.6 to 1, 0.26 s, `power4.in`), then the swash draws (0.35 s). At most two short words plus `+`; they shrink to fit, but a long word looks small.
- **Labels:** JetBrains Mono, 30 px grey, top left: `// 01`, a small dot, then the label (`the problem`). Top right a stat (`TOKENS 100`, the number in red). The number counts up when it is said.
- **Captions:** Instrument Sans, 58 px, top left under the label (about 252 px from the top).
  - One line of 2 to 5 words, split by meaning. Never more than one line; never one word left alone.
  - Unsaid words are light grey and turn ink as they are spoken.
  - One key word per line is set in red Instrument Serif italic.

All four fonts are Google Fonts under the SIL Open Font License.

## Cards

Off-white `#F8F6F2`, a 3 px ink border, radius 16, and a halftone dot shadow offset down-left. Kinds: chat, file tree, code, terminal, compare bars, checklist, split, counter, and a folder that paper cards drop into. A black terminal bar under the card types a command with a red `$` and a red block caret. The card zone is about 570 px tall including the terminal bar: cut a row if it does not fit.

## Marks

- **Stamps:** red, Anton, a 7 px border, tilted -6 degrees, slam in (scale 1.9 to 1, 0.28 s). 1 to 3 short words. Put it on the left when the card's right side holds the key text.
- **Badges:** a red `#N` circle on the card corner for each numbered point.
- **Strike:** a red strike-through line through a card row.
- **Ring:** a hand-drawn red circle around a number.
- **Wipes between points:** halftone dots grow from the centre, cover the page, then shrink away (0.65 s).

## The presenter (the teacher)

- An original cartoon person, bottom right, cropped at the chest, about a third of the frame (the original box is 640x660 px at left 440, top 1290).
- Flat colours with dark outlines and a halftone dot shadow.
- The kit's character has curly black hair, red headphones and a mustard sweater, with no glasses. Its SVG is in [kit/reel.html](kit/reel.html).
- **Never draw a real person.**
- The mouth is lip-synced to the voice. The eyes blink and glance at what lands. The head nods on stamps and titles.
- One hand rises to point at each new point, and the other waves at the start and at the end.

Mouth shapes used by the kit: 0 rest, 1 closed (m b p), 2 f/v, 3 round (o u w), 4 wide (a), 5 smile (e i), 6 mid (schwa), 7 teeth (t d s n l k and the like). Lips stay shut for at least 2 frames on m, b, p; the mouth opens fast and closes a little softer.

## Sound

- One short effect per on-screen event: wipe, card, title slam, typing, tick (count-ups), check, cross, badge, stamp, strike, ring.
- A quiet instrumental bed about 18 dB under the voice, no vocals.
- The mix at about -14.5 LUFS, true peak about -1.5 dBFS (never above -1.0).

## Structure: 10 to 12 beats, 140 to 170 words, 45 to 60 s

| beat | job | on screen |
|---|---|---|
| 1 | **The hook:** the biggest true number or a surprising claim, said in the first second, plus the problem it solves ("Under two hundred lines. That's Anthropic's target for your CLAUDE.md."). A familiar setup with no number is not a hook: a blind rater scored one 6. | frame 0 is the thumbnail: a two-word title that carries the number ("24 HOURS", "200 LINES"; a digit in a title must be spoken within the first second), a card showing the problem, then a **strike-through** on the bad part and a red **stamp** by about 1.5 s |
| 2 | **The fix**, landing by about 3 s | label `the fix`, title, the **folder card** (2 to 4 small paper cards drop in) with a pill that counts up, and a red **ring** around the number |
| 3 to 8 | **The points**, one per beat. Numbered points start "Step one." / "Two." | a halftone **wipe**, then a title slam and swash, a card that builds on the spoken words, a `#N` **badge**, the **terminal bar** typing the real command, a **count-up** when a number is said, and a **stamp** with the takeaway |
| 9 | **Why it works**, the mechanism in a line or two | a compare or checklist card, numbers counting up as they are said |
| 10 | **Use it** | the command or the first thing to try, typed out |
| last | **Loop line:** 6 to 9 words, a recap that flows back into line 1, its landing word 1 to 2 s before the end (keep it short: nothing else is cued in this beat) | at that word, the screen snaps back to beat 1's frame 0 (rows cued later stay hidden, the wave comes back up), so the reel loops |

## Lines

- One idea per beat, 8 to 20 words, plain spoken English.
- **Numbers as words** in the spoken line ("one thousand and twenty four"), digits on screen ("1,024").
- **Code and paths in spoken form** ("skill dot M D", "slash weekly report"), mapped back for the captions (`"captions": {"skill dot M D": "SKILL.md"}`).
- Banned: greetings, "in this video", "let's dive in", "like and subscribe", "imagine", hype words, any claim you did not verify today.
- Aim for 45 to 60 s and 165 to 185 words a minute. Too long: cut words, never speed the voice.

## Facts and rules

- Every number and fact comes from a primary source you opened today, and goes into `story.json` under `"sources"` (`"url (read YYYY-MM-DD): the fact it backs"`).
- Never draw a real app's logo or copy its interface.
- Never clone or imitate a real voice.
- At checkpoint 1 show the creator a table: beat, what is said, what is on screen, then the sources.

## story.json (the plan the layers are built from)

The original renderer read this file. Keep writing it: it is the beat plan the HyperFrames segments are built from, and the record of sources. [kit/claude_skills_story.json](kit/claude_skills_story.json) is the creator's rated example (GOOD 65/80).

```text
{
 "topic": "...", "slug": "file_name", "voice": "<Subclip voice id>", "tail": 0.8,
 "captions": {"spoken words": "screen text"},
 "keys": ["words", "set", "in", "red", "italic"],
 "sources": ["url (read YYYY-MM-DD): the fact it backs"],
 "beats": [ {beat}, ... ]
}
```

A beat:

- `say` (required): the line.
- `label`: the text after the beat number (the number counts up by itself).
- `stat`: `{"label": "TOKENS", "value": 100, "at": "hundred"}`, top right; the number counts up on the word.
- `title`: two words, the red one in `*stars*`: `"ONE *FOLDER*"`. Use `+` for a plus sign. A beat without a title keeps the last one. A digit in a title counts as a number on screen: the line must start with that number.
- `card`: the card (types below). A beat without a card keeps the last one.
- `point`: n. A numbered point: halftone wipe, `#n` badge, the hand points up.
- `term`: `{"cmd": "mkdir ~/.claude/skills/weekly-report", "at": "make"}`, the black terminal bar. Under 40 characters. Only for a real command: if the topic has none, leave it out and never invent one.
- `strike`: `[row, "cue"]`; `ring`: `[row or "pill", "cue"]`; `focus`: `[row, "cue"]`.
- `stamp`: `{"text": "AGAIN", "at": "cue"}`, over the card's lower right edge; `"left": true` puts it on the left.
- `keys`: more caption words for red italic in this beat.
- `loop`: true on the last beat, with `loopAt`: the word where beat 1's frame comes back. Stamps, rings and strikes are ignored on the loop beat.
- `pause`: extra seconds of silence after this line.

Story-level timing: `gap` (0.28 s between lines), `step_gap` (0.45 s before a numbered point), `max_pause` (0.32 s, the longest pause kept inside a line), `tail` (0.8 s after the last word). Words a minute a little high? Raise `gap` before cutting words.

**Cues.** Anything with `at` or `cues` lands on a word of its own line: `"at": "hundred"`, or `"hundred#2"` for the second time it is said; a fraction of the line (`0.5`); or `null` for "with the card". A row can wait for a later beat's word with `"beat": n`.

**Cards:**

| type | fields |
|---|---|
| `chat` | `msgs: [{"from": "you" or "ai", "text": "..."}]`, `cues` |
| `files` | `rows: [["~/.claude/", 0, "folder"], ["SKILL.md", 3, "file"]]` (text, indent, icon), `cues`, `hl` (row in red) |
| `code` | `lines: ["---", "name: weekly-report"]`, `cues` (one per line; they type in). Lines under 30 characters. |
| `terminal` | `cmd`, `out: ["ok: done", "..."]`, `cues` (command first, then each output line) |
| `folder` | `name`, `items: ["name", "description", "steps"]` (paper cards that drop in on `cues`), `pill: {"label": "AT STARTUP", "value": 100, "at": "hundred"}` |
| `compare` | `items: [{"label": "at startup", "value": 100, "unit": "tokens", "at": "hundred", "show": "startup", "note": "name + description", "note_at": "name"}]` |
| `counter` | `value`, `unit`, `label`, `at` |
| `checklist` | `items: ["text", {"text": "...", "mark": "x"}]`, `cues` |
| `split` | `left: {"title": "BEFORE", "lines": [...]}`, `right: {...}`, `cues` |

Any card can also take `tab` (the small grey label at its top), `extra: [{"kind": "chip" or "msg", "text": "...", "ok": true, "at": "cue"}]` and `focus`.

## Gotchas (each one cost the creator a render or a rating)

- **Something new every 1.5 to 2 s.** The original check listed every stretch over 1.8 s where nothing arrives and failed anything over 2.4 s. To fill a gap, cue a row, an extra, a stamp, a ring, a focus or the terminal on a word inside it. A spoken word that is written on a visible row makes that row pulse.
- **No empty cards.** The first row lands within 1.5 s of the card. Use `null` cues for rows that should be there from the start. Counter cards still need something at the start.
- **Numbers land when they are said.** Every number on screen (stat, pill, compare, counter, title digits, `#N` badges) must appear within 0.3 s of its spoken word and stay at least 1.2 s after. When the next beat starts a numbered point, put the number early in its line, because the wipe covers the screen. Keep step numbers and data numbers in separate sentences.
- **Never clip the last syllable.** Keep about 60 ms after each line and 0.8 s after the last.
- **Captions follow meaning.** One line, broken at sentence and clause ends, never one word alone. Too wide: shorten the words or add a comma.
- **Titles:** at most two short words plus `+`.
- **Every frame depends only on time.** No `Math.random()`, no `Date`, no CSS transitions or `@keyframes`. Use the GSAP timeline or compute from `t`. (This is also the HyperFrames rule.)
- **The 7:8 version for X** is the full 9:16 frame scaled into 1008x1152 with plain black bars. Never fill the sides with a blurred copy.
