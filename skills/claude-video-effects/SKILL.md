---
name: claude-video-effects
description: Rebuild 17 short-form video effects on a creator's own talking head footage in Subclip, shot by shot, from a reference frame and written instructions for each, then wrap them in the "N video effects Claude can create" showcase reel (title, effect chips, a card playing every effect, karaoke outro and a follow card). Effects: orbit, couch wall, UI world, frame break, digital zoom, phone mockup, checklist, headline wall, zoom-through cut, chart grow, pull-back reveal, green screen, paper cut, doodle boil, vertigo (dolly zoom), cover story and glass type. Use when the creator says "make these video effects with Claude", "recreate this effect", "do the 17 effects reel with my video", "add a dolly zoom / text behind me / paper cut / doodle effect", or shares a reel of effects and asks for the same with their footage.
---

# Claude video effects (Subclip edition)

Seventeen one-second effects for a person talking to camera, each written as a reference frame you can look at plus instructions you can follow, and a showcase frame that plays them all inside a card on the speaker's chest. The format copies a viral reel by Charlie Cumming (credit at the end). Every reference frame in this folder is our own rebuild on our own footage; the original reel is included only as a credited example.

How the skill was written: each shot was rebuilt in Subclip, rendered, compared with the original frame side by side, and the instructions were corrected until a rebuild matched. `references/iteration-log.md` lists what changed. Keep doing that when you use it: build, look, compare, fix.

```
footage -> 1 Prepare a 9:16 face source -> 2 Effects reel project (17 shots) -> 3 Export it -> 4 Showcase project (frame + card + audio) -> 5 Check -> export
```

## Before you start

1. Load the official skills with `read_subclip_skill`: `subclip-video-editor` and `subclip-hyperframes-layer` (with its `references/authoring-contract.md`); add `subclip-background-removal` before the first cutout. Follow their current tool schemas where they differ from this file. Where an official skill prefers HyperFrames for every graphic, the shot files win: each says HTML motion graphic or HyperFrames on purpose, and both were checked in an exported file.
2. Pass the same `projectId` on every call. One editor mutation at a time; re-read the lane after a change.
3. Read media context first (`get_media_context` with `includeContactSheet: true`). Never describe footage from its file name.
4. Look at the pictures. Every shot has a frame in `references/frames/` and instructions in `references/shots/`. Open the image before you build the shot, and again when you check it.
5. Cost. Ten shots need a cut-out of the speaker: `remove_media_background` on a 1 second clip is cloud video matting at about 0.35 credits each (about 3.5 credits for all ten). Each job reserves about 9.5 credits while it runs and releases the rest when it finishes; say so, so the creator is not alarmed by the number. Everything else is free. Tell the creator the estimate before the first matte. Music or voice are not needed.
6. Audio. The showcase is voiced: the speaker names each effect as it appears. Use the creator's own voice recording of the effect names. Only use someone else's audio (for example the original reel's) for a private test, and say so; never publish it.

## 1. Prepare the face source

- The effects assume a vertical 1080 x 1920 talking head. If the face is a camera box inside a screen recording, measure the box on a frame, make sure it does not resize inside the ranges you use, and crop to it (a 9:16 crop inside the box). A close-up crop leaves little room around the head; the shots below say how to make room.
- Pick 17 short ranges (0.75 to 1 s) where the speaker is mid-sentence with some expression, plus one continuous range as long as the whole reel for the outer frame. Use the creator's own words from those ranges for the small captions inside the shots (transcribe first; never invent a claim or a number).

## 2. Effects reel project

Create a vertical project for the 17 shots. Put the base clips on lane 0 with `place_source_ranges` (muted). Shot lengths and order:

| # | Effect | Length | Needs a cutout |
| --- | --- | --- | --- |
| 1 | Orbit | 0.75 s | no |
| 2 | Couch wall | 1.0 s | yes |
| 3 | UI world | 0.75 s | no |
| 4 | Frame break | 1.0 s | yes |
| 5 | Digital zoom | 1.0 s | no |
| 6 | Phone mockup | 1.0 s | no |
| 7 | Checklist | 1.0 s | no |
| 8 | Headline wall | 1.0 s | yes |
| 9 | Zoom-through cut | 1.0 s (two clips) | no |
| 10 | Chart grow | 1.0 s | yes |
| 11 | Pull-back reveal | 1.0 s | no |
| 12 | Green screen | 1.0 s | yes |
| 13 | Paper cut | 0.75 s | yes |
| 14 | Doodle boil | 1.0 s | yes |
| 15 | Vertigo | 1.0 s | yes |
| 16 | Cover story | 1.0 s | yes |
| 17 | Glass type | 0.85 s | yes |

Placement snaps to frames and can leave one-frame gaps between clips: read the returned times and extend the earlier clip's `endTime` (and source end) to close every gap. A shot that ends up a frame longer is fine. When you build only a few shots to test, skip the counter pill; the reference frames show it because they come from the full reel.

For every cutout shot: place a second copy of the same range on lane 1, run `remove_media_background` on it (one job at a time; a failed job can be retried once), then `import_ai_operation_to_timeline` with `replaceItemId` so it keeps its slot and gets its colour key. Set `layerPlacement: "above-motion"` so graphics can sit between the room and the person. The one exception is frame break, where the cutout must also sit above its own base clip: that shot uses `above-text`.

Then build each shot from its file:

| # | Shot | Reference frame | Instructions |
| --- | --- | --- | --- |
| 1 | Orbit | `references/frames/01-orbit.jpg` | `references/shots/01-orbit.md` |
| 2 | Couch wall | `references/frames/02-couch-wall.jpg` | `references/shots/02-couch-wall.md` |
| 3 | UI world | `references/frames/03-ui-world.jpg` | `references/shots/03-ui-world.md` |
| 4 | Frame break | `references/frames/04-frame-break.jpg` | `references/shots/04-frame-break.md` |
| 5 | Digital zoom | `references/frames/05-digital-zoom.jpg` | `references/shots/05-digital-zoom.md` |
| 6 | Phone mockup | `references/frames/06-phone-mockup.jpg` | `references/shots/06-phone-mockup.md` |
| 7 | Checklist | `references/frames/07-checklist.jpg` | `references/shots/07-checklist.md` |
| 8 | Headline wall | `references/frames/08-headline-wall.jpg` | `references/shots/08-headline-wall.md` |
| 9 | Zoom-through cut | `references/frames/09-zoom-through-cut.jpg` | `references/shots/09-zoom-through-cut.md` |
| 10 | Chart grow | `references/frames/10-chart-grow.jpg` | `references/shots/10-chart-grow.md` |
| 11 | Pull-back reveal | `references/frames/11-pull-back-reveal.jpg` | `references/shots/11-pull-back-reveal.md` |
| 12 | Green screen | `references/frames/12-green-screen.jpg` | `references/shots/12-green-screen.md` |
| 13 | Paper cut | `references/frames/13-paper-cut.jpg` | `references/shots/13-paper-cut.md` |
| 14 | Doodle boil | `references/frames/14-doodle-boil.jpg` | `references/shots/14-doodle-boil.md` |
| 15 | Vertigo | `references/frames/15-vertigo.jpg` | `references/shots/15-vertigo.md` |
| 16 | Cover story | `references/frames/16-cover-story.jpg` | `references/shots/16-cover-story.md` |
| 17 | Glass type | `references/frames/17-glass-type.jpg` | `references/shots/17-glass-type.md` |

Shared rules for all shots:

- Three ways to make room around a close-up face: (a) cutout at scale 0.8 with `positionY` 0.178 (bottom on the frame edge) over a designed backdrop that hides the room; (b) cutout at full size so graphics pass behind the head (text behind subject, lines, doodles); (c) move or zoom the base clip. Each shot file names which one it uses.
- Media position is in canvas widths: `positionY` 0.1 moves a clip down 108 px on a 1080 wide canvas.
- Graphics: HTML motion graphics (CSS keyframes, frame synced) for pure shapes and text; HyperFrames layers for anything that uses an image (a sprite of the creator's stills imported into the project and used as `img`; CSS `url()` is refused) or needs a clock (counters, typed text, jitter). Native text items for captions that must sit above a cutout.
- Keyframes at start + 0.01 s leave the item's own values on its very first frame. Set the item's base scale, blur and position to the first keyframe's values, or the export shows a one-frame pop.
- The counter pill that shows "01/17" belongs inside this project (a HyperFrames layer across the whole reel, top left, 70 px). In the showcase the card is a clip above the motion plane, so anything drawn there would be hidden under it.
- No em dash, middle dot or ellipsis in on-screen text. Keep every word and number the speaker's own.

## 3. Export the effects reel

`export_video` locally, 1080p MP4, loudness off (it is silent). Then look at the file, not only the preview: make a contact sheet at 2 frames a second. Preview and export can differ (see `references/subclip-gotchas.md`); fix and re-export until every shot matches its reference frame.

## 4. Showcase project

Follow `references/showcase-frame.md`. In short: the speaker's continuous range full frame and muted, the voice track, one HyperFrames layer for the title, the 17 chips (the current one yellow) and the card's white border, the effects reel as a clip at scale 0.3111 on the chest with `layerPlacement: "above-motion"` and rounded corners, then a HyperFrames outro with a karaoke caption and a profile card whose Follow button turns into Following. Time the chips to the shot starts of your effects reel, and the outro words to the voice.

## 5. Check

- `get_timeline_contact_sheet` every second over the whole showcase: chip highlight matches the card, counter matches the chip, nothing covers the eyes or mouth, no text outside the 5 % margins.
- Listen: the voice names each effect while its chip is lit. Tell the creator what you could not hear.
- Export 1080 x 1920 with loudness mastering on. Record what you did with `update_project_director_brief` and `write_session_summary`.

## Files

- `references/shots/` one file per effect: what the viewer sees, how to build it, what to check, what changed while writing it.
- `references/frames/` our rebuilt frame for each effect (540 x 960).
- `references/showcase-frame.md` the outer reel: layout, sizes, timing, outro.
- `references/subclip-gotchas.md` editor behaviour that cost us iterations.
- `references/iteration-log.md` every correction made while writing the instructions.

---

Format and effect names from a reel by Charlie Cumming (@charliecumming_), https://www.instagram.com/reel/Dgof1l7QWvy/. No license is stated for the original; this skill is written in new words from watching it, and every reference frame is our own rebuild on our own footage. His reel is included as a credited example, and our test example uses his audio.
