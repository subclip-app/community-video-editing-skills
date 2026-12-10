# Worked example: a title sequence rebuilt in four rounds

Our test of this skill in Subclip, on 2026-12-10, edited by Claude Opus 5.5 over MCP. 0 credits for the rebuild and the checks; one cloud render for the hero.

## The reference

3.5 s of our own motionmaxxing preview (the Knotwork sting), file time 9.20 to 12.70 s, 1280 by 720 at 30 fps. A big "Find" fades in, shrinks, the words "the brand idea" join one by one while the line recentres, then a hard cut to a pale background where "Timing" fades up. Motion-faithful, with the same words and colours because the film is ours.

## Steps

1. `create_project` (16:9), `import_external_media` with `addToTimeline: false`.
2. `get_media_contact_sheet` every 0.25 s over 5 to 15.75 s to pick the window, then one frame apart over the window, and `extract_video_frames` at 9.5, 9.9, 10.6 and 12.6 s for sizes and positions.
3. The spec below went into the director brief.
4. `validate_runtime_layer_source`, then `add_runtime_layer` (HyperFrames, root 1920 by 1080, right panel) and `place_source_range` plus `update_media_item` for the reference (left panel), both at project time 0.5.
5. Each round: `get_timeline_contact_sheet` one frame apart over the moving part and the cut, then `edit_layer_source` with the fix.

## Spec (t = 0 is 9.20 s in the file)

| # | element | property | from -> to | start s | duration s | easing |
|---|---|---|---|---|---|---|
| 1 | Find | opacity | 0 -> 1 | 0.00 | 0.22 | power1.out |
| 2 | Find | scale | 2.25 -> 1.4 | 0.50 | 0.067 | linear |
| 3 | whole line | scale | 1.4 -> 1 | 0.567 | 0.45 | power4.out |
| 4 | the | opacity, x | 0 -> 1, 40 px -> 0 | 0.645 | 0.10 | power2.out |
| 5 | brand | opacity, x | same | 0.75 | 0.12 | power2.out |
| 6 | idea | opacity, x | same | 0.92 | 0.12 | power2.out |
| 7 | line | x, recentre on each new word | | with each word | 0.10 to 0.14 | power2.out |
| 8 | background | white -> #f2f7fc | cut | 2.95 | | |
| 9 | Timing | opacity, y | 0 -> 1, 24 px -> 0 | 3.00 | 0.24 | linear |

The word positions for the recentring are measured once when the layer loads (`offsetLeft`, `offsetWidth`), never inside a tween.

## Rounds

| Round | What the sheets showed | Fix |
|---|---|---|
| 1 | line 16 percent too small, "Timing" 14 percent too small, fade too front-loaded, shrink 2 frames late, cut 1 frame late. Sampled every 0.04 s, which skipped frames on the 30 fps project | font sizes up, fade to power1.out, shrink earlier, sample one frame apart |
| 2 | shrink 1.5 frames early and too abrupt; the reference line stays a little larger for about 0.4 s after the shrink | split the shrink: a fast part on "Find", then a long power4.out tail on the whole line |
| 3 | every word and the cut on the same frame; shrink 1 frame late | shrink 1 frame earlier |
| 4 | all rows within 1 frame (33 ms), widths within about 3 percent | pass |

Residual: the typeface weight differs slightly from the reference type. Accepted for motion-faithful work.

## What we changed in the skill after the test

- Sample one frame apart at the project's frame rate, not a fixed 0.04 s.
- Keep a crop tall enough that the tile labels do not cover the content.
- Watch for long ease-out tails on whole groups.
- Frame the reference panel with shadow and roundness, not a border.
- Re-read the project after a timeout before retrying an edit.
