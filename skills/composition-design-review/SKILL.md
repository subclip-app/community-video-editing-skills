---
name: composition-design-review
description: A final design review for a finished Subclip edit before you show or share it, used for product demos, promos, launch videos, motion graphics and community skill heroes. Read the whole timeline in one contact sheet, open the opening frame and every risky frame at full size, then return one batch of findings tagged blocker, fix or polish, each with a time, the evidence and the smallest repair. Adds the checks Subclip's built-in review does not run on its own (opening frame as a cover, repeated layouts, forced all caps, slideshow instead of motion, reference images kept as intended) and never calls an unseen frame clean.
---

# Composition design review

Use this after the edit is built and after `subclip-self-critique` (and `subclip-layout-verifier`) have run, before you show the creator a preview or export a version to share. It is a design check, not a renderer and not a general craft checklist: it looks for the problems a viewer sees first, and it returns all of them at once so the creator gets one round of fixes, not five.

Do not run it for a plain trim, a caption-only pass or text-to-speech work unless something on screen already looks wrong (a weak first frame, flat type, the same card again and again, motion that hides the words).

## 1. See every frame you will judge

1. `get_project_outline`, then `read_project_section` for the lanes you need, with the explicit `projectId` on every call.
2. `get_timeline_contact_sheet` with `at: "auto"` (opening, every scene change, caption pages, the busiest moment, the last frame). For a video over 30 s add `from`/`to` with `every: 2`. Read every tile.
3. Open at full size, with `view_frame` (`width` 1280 or more) or `export_current_frame`:
   - frame 0 (time 0, and again at 0.5 s if the video starts with a title animation),
   - every tile with small text, a crowded UI capture, text near an edge, overlap or an empty-looking area,
   - the thumbnail moment you would pick for a cover.
4. If a reference image or video drove the look, open it next to the frame it was meant to shape.

Never assume a frame you did not open is clean. If a frame cannot be rendered (a layer fails, the editor cannot show it), say so in the review instead of passing it.

## 2. Tag every finding

Look at the whole set first, then write findings. Each one has a time or tile number, what you saw, and the smallest repair.

**Blocker** (fix before anyone sees it):
- The opening frame is blank, a blur, a fragment of a word, or unreadable. Frame 0 is the cover: it should show the promise, one dominant subject, and at least two recognisable signals of what the video is about.
- Text that carries the message or the call to action is unreadable: too small for a phone, outside the safe area, covered, overlapping other text, or too low in contrast.
- The look contradicts the style source the creator gave, or drops required brand colours or type.
- A reference image lost what it was meant to keep (the face, the product shape, the layout) or changed something it was not allowed to change.
- The creator asked for motion graphics and the result reads as a slideshow of still cards.
- Motion hides the message, pulls the eye away from the focal point, or breaks the timing of the narration.
- An asset the creator excluded, or one you have no right to use, is on screen.

**Fix** (should be fixed, but the message still lands):
- The opening frame is readable but generic: it would not work as a thumbnail.
- Text has a safe-area, size, overlap or contrast problem but stays readable.
- The same layout, card or transition three or more times in a row.
- More colours than the palette allows.
- Flat type hierarchy, or labels that look like leftover UI instead of video graphics.
- English titles, captions or calls to action forced into all caps. Restore natural casing and use size, weight, colour or spacing for hierarchy. Keep all caps only when the creator typed it that way or a brand requires it.
- Too much in one scene to read on a phone.
- A style source copied in mood words only, without its concrete type, colour and spacing.

**Polish** (optional):
- Easing, stagger, spacing, shadow or texture could fit the tone better.
- A stronger thumbnail frame or a longer hold on the payoff.
- A small token mismatch that does not hurt reading.

A finding is not a blocker just because the design could be more original.

## 3. Repair once, then review again

Fix the highest-level cause, not the pixel:
- Wrong idea, palette, type scale, timing or scene order: change the director brief (`update_project_director_brief`) and the layers it drives.
- Type, layout, motion or scene variety inside a motion layer: `read_layer_source` and `edit_layer_source` (or `update_runtime_layer`), keeping manual edits.
- Text and captions: `update_text_item`, `update_caption_style`; check placement with `check_text_layout`.
- Opening frame: start the first scene on a readable, finished state (or put a hold of a few frames on the title before its entrance), or move the strongest frame to time 0.
- "Too generic": change the signature device or scene grammar. "Too dense": remove or split content.

Make one repair pass that covers every blocker, then render a new contact sheet and open the changed frames again. Never show a revision you only half reviewed.

## 4. Record and report

- `record_segment_review` (if your app has it) for the range, with each finding as an issue (`time`, `problem`, `fix`) so the creator and the next agent can see it; otherwise `update_project_director_brief` and `write_session_summary`.
- Tell the creator: the frames you opened, every blocker and what you changed, the fixes left, and any polish you suggest. No score is needed; `subclip-self-critique` owns the scores.

## Worked example (Subclip test, 2026-12-28)

A 15 s skill hero: an animated title, then three code-drawn styles in a list-and-card reel. `review_segment` rated the hook strong (motion and text from 0 s) and flagged the silence, a title that was too short to read, a full stop in a title and 10 s with nothing new. This review opened frame 0 at full size and found a blocker the scores missed: the title's first frame is a blurred fragment of one letter, with no promise and no subject. The same intro opened six of eight community hero videos checked. It also tagged the three identical card layouts as a fix that was intentional for this reel. See `examples/`.

Adapted for Subclip from [Orkas-AI/Orkas-VideoStudio](https://github.com/Orkas-AI/Orkas-VideoStudio/tree/main/packages/skills/composition-design-review) by Orkas-AI, MIT.
