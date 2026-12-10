# Prove it moves the same: side by side in Subclip

Adapted from the original's `verify.md` (kept in `upstream/reanimate/references/`). The original records the clone in a headless browser and diffs pixels with scripts. In Subclip both sides play on one timeline, so the editor's own renders show them at the same instant.

## Where to compare

Use a free stretch of the target timeline, or a separate project for the comparison (`create_project`, named `Test-<date>-<topic>` for tests). When the rebuild passes there, add it to the target project from its source (`read_layer_source`, then `add_runtime_layer` there) and delete the comparison items.

## The layout

Both sides get the same start time, the same length and the same pixel size. On a 1920 by 1080 canvas, two 16:9 panels of 912 by 513 px with a 32 px margin and gap:

| Item | Tool and fields | Values |
|---|---|---|
| Reference video (left) | `place_source_range`, then `update_media_item` | place: `fileId`, `sourceStartTime` and `sourceEndTime` at the window in the file, `startTime: T`, `muted: true`. Then: `fitMode: "contain"`, `positionX: 0.0296`, `positionY: 0.2625`, `width: 0.8444`, `height: 0.475`, and `cropLeft`, `cropTop`, `cropRight`, `cropBottom` (fractions) around the widget |
| Rebuild layer (right) | `add_runtime_layer` or `update_runtime_layer` | `startTime: T`, `duration: window`, `x: 74.58`, `y: 50`, `width: 47.5`, `height: 47.5` |

Media item position and size are fractions of the canvas's shorter side (1080 on a 1920 by 1080 canvas), measured from the top-left corner. Runtime layer `x` and `y` are the centre in percent of the canvas, `width` and `height` percent of the canvas. For a crop that is not 16:9, keep the panel width at 912 px and set the height to 912 / (crop width / crop height) on both sides. Wide crops (more than about 2:1) read better stacked: reference on top, rebuild below.

Read the timeline back (`read_project_section`) and look at one frame (`view_frame`) before comparing: the two panels must have the same size and the same at-rest crop.

To frame the panels on a white canvas, give the reference item `shadow` and `roundness` rather than a border: in our test a `borderWidthPx` border on a contained video lost its right and bottom edges. The rebuild layer can draw the same card itself: make the root a little larger than the reference crop (for example 2000 by 1160 around a 1920 by 1080 card with a soft `box-shadow`) and scale the item rectangle by the same ratio so the card keeps the panel's size.

## The three views

1. **Same instants, one image.** `get_timeline_contact_sheet` with `times` one project frame apart (1/30 s on a 30 fps project) from T to T + window (up to 200 times; a sheet holds 42 tiles, so long windows come back as several sheets). Off-frame times snap to the nearest frame, so a 0.04 s step on a 30 fps project skips frames. Use `detail: "balanced"` when small parts matter. Each tile is the reference and the rebuild at the same instant.
2. **Each side alone.** `get_item_contact_sheet` with `isolate: true` and the same `times`, once with the reference item and once with the layer. Same labels on both sheets, so tile 12 on one is tile 12 on the other.
3. **Close looks.** `view_frame` with up to 8 `times` where the last round was worst; `view_current_frame` for one full-size frame at the end.

Optional, when the creator's plan allows exports: export the comparison window (`export_video` with `startTime` and `endTime`, then `get_export_status`) and run `get_media_contact_sheet` on the exported file with the right panel as `crop` and the same `everySeconds` as the reference sheet. Both sheets then come straight from files at the same frame rate.

## Pass criteria

Motion-faithful, per spec row, read one frame per tile:

- start and end within 80 ms (2 tiles at 25 or 30 fps); duration within 80 ms
- the same easing family: the rebuild covers about the same share of its travel at one third and at two thirds of the duration
- stagger order the same and gaps within 40 ms (1 tile)
- travel within 10 percent relative to the element size, in the same direction
- nothing moves on one side that is still on the other
- at every tile, the same visual state, allowing for different words and colours

Pixel-faithful adds: the same fonts (check a frame, not the family name), colours, sizes, radii, shadows and assets, and at-rest frames you cannot tell apart at full size.

Mixed: the recreated part passes one of the above; the additions are shown on a sheet and described.

## Failure and the usual fix

| What the sheets show | Usual cause | Fix |
|---|---|---|
| everything late or early by the same amount, same shape | a missing or extra delay | move the timeline position of the tweens |
| rebuild shorter and front-loaded | ease too strong (expo where quint), or a duration read from the visible window only | use the measured duration; step the ease down |
| rebuild ends on time but starts late | delay too long and duration too short | fix both together |
| even change per tile where the reference is quick then slow | linear or in-out where the reference eases out | change the easing family |
| a word or group shrinks on time but the rebuild looks smaller for a few frames after | the reference keeps a long ease-out tail on the whole group | scale the whole row with a strong ease out (for example `power4.out` over about 0.45 s) after the fast part |
| reference overshoots, rebuild does not | bezier where the reference springs | use `springEase` or a back ease tuned to the overshoot |
| stagger gaps differ | the per-item step or the order | `start + index * step`; check which item is index 0 |
| motion in the rebuild where the reference is still | a stray tween or an extra element | remove it |
| only the last tiles differ | end state or rounding | check the final values and that nothing resets at the end |
| differences at rest | crop, size or layout | fix the panels first, then the layer's static layout |

Change one cause per round. Keep the round number and the result in the director brief so the report can show the progress.

## When to stop

- Every row passes and the latest sheets show the same state tile by tile. Say so with the numbers.
- Five rounds without progress on a row, or a difference outside your control (a font the creator does not have, an asset they may not copy, a spring you approximated). Report the row, its last numbers and the reason. Never loosen a threshold quietly; if a looser bar seems fine, say which and why.
- A reference that differs between two recordings of the same thing (random content, A/B variants): compare the two recordings first. That difference is the noise floor.

## Report block

```markdown
## Verification (round N of M)
| element / property | timing (start / end / duration) | easing (reference -> rebuild) | result |
| title y + opacity | +0 / -1 / -1 tiles | expo out 720 ms -> expo out 720 ms | pass |
Sheets: <paths from get_timeline_contact_sheet>
Residuals: none | <row, numbers, reason>
```
