# 07. Checklist

![Checklist rebuilt in Subclip: our reference frame for this shot](../frames/07-checklist.jpg)

Reference frame: `references/frames/07-checklist.jpg` (our rebuild, one frame near the moment the effect reads best; for the zoom-through cut that is the streak peak on the cut). In the original reel this shot runs at 5.5-6.5 s (https://www.instagram.com/reel/Dgof1l7QWvy/); open it and pause there to compare.

## What the viewer sees

A dark translucent card at the top (rgba(38,38,40,.86), radius 44): a small tracked header, a counter 0 of 3 to 2 of 3, a thin yellow progress bar, rows that type in and tick yellow.

## Timing

One shot of 1.0 s inside the effects reel. Everything finishes by about 70 % of the shot so the settled state is on screen before the cut.

## Build it in Subclip

1. Words: the header is a short uppercase label for what the speaker is talking about, in their words (ours: WHAT YOU NEED TO DO style, 3 to 5 words); the two rows are two short steps or points from the transcript, 2 to 4 words each.
2. HTML motion graphic, CSS keyframes only (frame synced). Font Inter. Card left 70 px, right 70 px, top 150 px, height from content, padding 44 52 40 px, radius 44, background rgba(38,38,40,.86), shadow 0 30px 80px rgba(0,0,0,.35); it enters from -40 px and scale .94 over 0.25 s.
3. Header row: label 30 px bold, tracking .08em, rgba(255,255,255,.55), counter at the right in the same style (0 of 3, 1 of 3, 2 of 3 swapped with steps(1) keyframes at the tick times).
4. Bar: 10 px tall, radius 10, track rgba(255,255,255,.14), fill #ffe14d, margin 26 px above and 30 px below; width 0, then 33 % at 0.40 s, 66 % at 0.80 s (linear keyframes).
5. Rows: 84 px tall, 48 px bold white, gap 26 px. Tick circle 50 px, 4 px border rgba(255,255,255,.45); when ticked it fills #ffe14d with a dark check mark, and the row text turns #ffe14d. Third row: an empty circle and a 300 x 22 px bar rgba(255,255,255,.18).
6. Typing: each row text is a nowrap, overflow-hidden inline-block whose width animates from 0 to its full width with steps(N), N = number of characters. Row 1 types 0.04 to 0.32 s and ticks at 0.36 s; row 2 types 0.42 to 0.72 s and ticks at 0.76 s.

## Check before moving on

- Card bottom stays above the eyebrows.
- `view_frame` at the start, middle and end of the shot and compare with the reference frame: same layout, same reading order, nothing on the eyes or mouth.
- For any cutout or HTML shot, export the shot as a segment once and look at a frame of the file: preview and export can differ.

## What changed while we wrote this

- First build matched the reference frame; card touches the hair top on a tight close-up.
- Fresh-agent test: most sizes and colours, the card height, how to type text in CSS and how to pick the words were missing; the agent had to read them off the picture. Added.
