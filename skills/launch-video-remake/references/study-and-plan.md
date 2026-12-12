# Study a reference and plan the remake

The study turns a video the creator likes into numbers you can build from. Every later step reads from it, so be exact.

## One clock

Pick one clock and keep it: the reference's own frame numbers, as printed on the tiles of `get_media_contact_sheet`. Write every time in the breakdown as a frame number and its seconds (`F84, 2.80 s` at 30 fps). Layers are placed in seconds, so convert with frame / frame rate. Never mix the reference's frame numbers with the project's.

## Passes

| Pass | Call | What you learn |
| --- | --- | --- |
| Context | `get_media_context` with `includeContactSheet: true` | size, frame rate, length, a first look |
| Overview | `get_media_contact_sheet`, `everySeconds: 0.5` | the scenes; the picture you share with the creator |
| Every frame | `get_media_contact_sheet`, `everySeconds` = 1 / fps, `from` and `to` per scene | cuts, entrances, holds, easing |
| Close up | `get_media_contact_sheet` with `crop` on one element, or `extract_video_frames` at exact times | positions, sizes, fonts, colours |
| Sound | reference on a scratch lane, `get_audio_analysis`; `transcribe_project` in local mode | beats, hits, the voice line and its words |

One contact sheet call returns up to 96 tiles. For a long scene, step through it in windows. Keep a crop at least a third of the frame tall, or the labels cover the content.

## What to mark

- **Cut**: the whole picture changes on one frame. A new scene starts there.
- **Jump**: one thing changes on one frame: a pop, a swap, or a cut between two similar layouts. If a new layout starts there, treat it as a scene start.
- **Hold**: six or more frames with nothing moving. A faint fade or a slow settle breaks a hold; a very slow drift may still read as one, so look closely when it matters.
- **Hit**: a sudden sound, such as a click, a whoosh or the first syllable of a word. `get_audio_analysis` lists them with times; check them against the picture.

Look at the first frame of every cut, every entrance and every word. Most mistakes hide there: a word half bright, a scene starting a frame early.

## Reading a move

From the frame-by-frame sheet of one move:

- start = first frame that differs; end = first frame where it stops changing
- more than half the distance covered in the first third of the time: an ease out; less than a quarter: an ease in; even on both sides: ease in-out; equal steps: linear
- passes its final place and comes back: a spring or back ease; note how far past and how long it takes to settle
- stagger = the gap between the first frames of sibling elements
- smeared along its path on fast frames: the reference has motion blur; crisp edges: it does not

## Breakdown template

Write one block per scene into the director brief, or into `set_project_data` with key `launch-remake-breakdown`.

```text
Scene 2  F60 to F149 (2.00 to 4.97 s)  cut in, cut out
Background  #0B0B0F
Elements
  headline   "Meet Orbit"  centre 960,420  sans, about 120 px, 800  #FFFFFF  first F66
             enters: rises 80 px from below a mask, F66 to F84, ease out; leaves: cut
  phone      product shot  centre 960,760  height 520 px  first F72
             enters: slides from y 1300 to 760, F72 to F96, spring, about 4 percent past
Moves
  camera     whole scene scales 1.00 to 1.06, F60 to F149, ease in-out
Holds        F97 to F120
Sound        whoosh hit F70, beat F90, voice "Meet Orbit" F64 to F92
Changes      headline -> creator's product name; phone -> creator's screenshot
```

## The plan you show

A short table, then the list of what you need:

| Scene | Frames | On screen | Copied exactly | Changes |
| --- | --- | --- | --- | --- |
| 1 | F0 to F59 | logo builds from four bars | bars, timing, easing | their logo replaces the mark |
| 2 | F60 to F149 | headline and phone | layout, moves, timing | their name, their screenshot |

"I need: your logo (SVG or PNG), one app screenshot, your product name, your brand blue as a hex code. Anything to change before I build?"

## The overview for the creator

Share the overview sheet with three to five plain lines, for example: "4 scenes. The logo builds (0 to 2 s), the name rises with a phone (2 to 5 s), three feature cards flip in (5 to 9 s), the end card with a web address (9 to 12 s). The music hits on every card." No frame numbers in what you tell a beginner unless they ask.
