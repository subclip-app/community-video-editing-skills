# Quality check for a talking head short

Run it on every short before calling it done. Look at `get_timeline_contact_sheet` at 1 s, then `view_frame` at every time a check names. Fix the cause, never hide it.

| Check | Level | Meaning | Usual fix |
| --- | --- | --- | --- |
| Captions on face | FAIL | A caption covers any part of the face in a frame | `place_captions_off_faces`, shorter caption pages |
| Captions safe zone | FAIL | A caption leaves the safe zone: top 220, bottom 450, sides 64 px | Lower the card above the head, smaller zoom, a card layout |
| Face under top bar | FAIL | The forehead goes above y 220 | Lower the face in the framing or that zoom |
| Text safe zone | FAIL / WARN | Headline text (60 px or more) under the top bar or bottom buttons | Move the overlay, smaller scale, fewer words |
| Captions on graphic | FAIL | A caption sits on a card or label | End the graphic sooner, start it after the phrase, hide captions for that span |
| Captions sync | FAIL | The word said is not in the caption on screen | Re-transcribe after the cut, fix with `update_caption_words` |
| Captions linger | WARN | A caption stays 1 s or more after the words stop | Shorter caption pages |
| Text size | FAIL / WARN | Caption letters under 28 px (FAIL) or 34 px | A bigger caption preset |
| Text contrast | FAIL / WARN | Caption hard to read on the picture | A preset with a box or dark outline |
| Overlay on face | WARN | A graphic covers a quarter of the face for 0.5 s or more | Move it above or below the face |
| Format | FAIL | Not 9:16, under 3 s, over 3 min | `set_canvas_properties`, trim |
| Audio | FAIL / WARN | Silence before the first word, a pause over 1.5 s, loudness more than 4 LU from -14 LUFS, true peak above -0.5 dBFS | Trim the head, cut the pause, `normalize_audio_loudness` |
| Picture | WARN | Black frames, or nothing moves for 2 s or more | A punch-in, a layout change or a graphic |
| Graphics | FAIL / WARN | Graphic text under 48 px or the face shrunk under half the width to make room (FAIL); an explainer short over 20 s with no motion graphic, or a graphic cut off or showing a figure nobody said (WARN) | A template from `list_motion_graphics_templates` on the beat, fill its keys with the spoken words |
| Sound effects | FAIL / WARN | An effect louder than the voice or a long swell not trimmed to its hit (FAIL); no effects at all, the same sound repeated, or two within 1.5 s (WARN) | Trim to the hit, lower to 8 to 12 dB under the voice, vary and space them |
| Music | WARN | No bed, or the bed masks the voice (gapDb under 18) | `duck_audio_under_speech`, lower the bed |
| Static picture | WARN | Nothing changes on screen for more than 2 s, or no B-roll in a short over 20 s | A punch-in, B-roll insert, cutout scene or big word |

Subclip's own checkers can disagree with this table: on a screen recording source `check_text_layout` reports `double-captions` because it reads the screen's text as burned-in captions, and it counts full-frame backdrop words behind a cutout as text collisions; confirm both on frames. `check_cuts_and_zooms` flags hard punch-ins on jump cuts (intended here) and cut-mid-word from Whisper spans; `check_text_layout` flags captions near its neck margin. Judge those on frames and name them in the report.

PASS means no FAIL (warnings allowed, and named in the report). After 5 rounds without a pass, stop and explain the trade off to the creator.

Based on Blotato's `quality-check` skill (`blotato/quality-check/SKILL.md`), with its pipeline jobs replaced by Subclip frame checks.
