# Build a scene and match it to the reference

## Layer per scene

One runtime layer per scene keeps revisions small and lets the creator move a scene on the timeline. Each layer:

- has the canvas size (or the reference's proportions inside it) and the scene's duration
- places elements in the reference's own pixels, scaled by canvas width / reference width when the sizes differ
- is driven only by the seek time: no timers, no `Date.now()`, no unseeded randomness
- is checked with `validate_runtime_layer_source` before `add_runtime_layer`, and revised with `read_layer_source` and `edit_layer_source`

HyperFrames: one paused GSAP timeline registered on `window.__timelines`; each breakdown move becomes one tween with its start, duration and ease. Remotion: compute every value from the current frame with `interpolate` or `spring`. Read Subclip's `subclip-hyperframes-layer` or `subclip-remotion-layer` skill for the exact contract.

## Times from frame numbers

Inside a scene layer, time 0 is the scene's first frame. For a move from F72 to F96 in a scene that starts at F60, at 30 fps:

```text
start    = (72 - 60) / 30 = 0.40 s
duration = (96 - 72) / 30 = 0.80 s
```

Do not round to tidy numbers. 0.40 and 0.80 stay 0.40 and 0.80; 0.433 stays 0.433.

## Easing families

| You read | HyperFrames (GSAP) | Remotion |
| --- | --- | --- |
| linear | `none` | `Easing.linear` |
| gentle ease out | `power2.out` | `Easing.out(Easing.quad)` |
| strong ease out | `power3.out` or `expo.out` | `Easing.out(Easing.cubic)` or `Easing.out(Easing.exp)` |
| ease in-out | `power2.inOut` | `Easing.inOut(Easing.quad)` |
| a small overshoot | `back.out(1.4)` | `spring` with damping about 12 |
| a bounce that settles | `elastic.out(1, 0.5)` | `spring` with low damping |

Pick the family from the sheet, then tune with the compare loop below.

## Positions and sizes

1. Put the element in at your best reading.
2. Compare the same frame on both sides with a cropped sheet: `get_item_contact_sheet` with `isolate: true` on each, or `get_media_contact_sheet` with the same `crop` on the reference.
3. Move it by the difference of the centres; scale a font by reference height / our height. One more round usually lands within a pixel or two.

Text boxes include line height and side bearings, so correct by looking, not by calculation.

## Fonts

Ask first. Otherwise compare the letters a, g, R, t, y and 1 at full size with candidates from `list_fonts`. Common free stand-ins: a neutral grotesk for SF Pro or Helvetica; a geometric sans for Circular, Gilroy or Product Sans; a display serif for serif titles; a mono for code. Say which font you used and why. A font file the creator owns can be used exactly.

## The compare loop

Layout: the reference as a muted media item (`place_source_range`) at the same start time and the same size as the build, beside it or on a lower lane you hide between rounds with `update_media_item`.

Each round:

1. `get_timeline_contact_sheet` with `times` one frame apart across the scene, or at the key moments (entrances, mid-moves, landings, cuts).
2. `get_item_contact_sheet` with `isolate: true` on the reference and on the layer at the same `times`.
3. Find the biggest difference, fix only that, compare again.

Passes when:

| Check | Target |
| --- | --- |
| cuts | same frame |
| first frame of each entrance or word | within 1 frame |
| move end | within 2 frames, same easing family |
| position at rest | within a few pixels |
| holds | same length within 1 frame |
| motion blur | present where the reference has it, absent where it does not |

Expect two to five rounds per scene. If a row does not improve after five rounds, stop and report it with the number and the reason.

## Common slips

- Judging from the first and last frame only: the easing lives in the middle frames.
- A scene one frame early: check the first frame after every cut on both sides.
- A move riding on a camera push: measure the camera on something still, then the element.
- Text that reflows as it counts or types: reserve its width.
- A tool call that timed out may still have been applied. Re-read with `get_project_outline` before you retry, so you do not add a layer twice.
