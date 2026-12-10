# Bring the reference in and write the motion spec

Goal: the exact thing to rebuild, read at a known frame rate from a little before the motion starts to a little after it settles, turned into rows you can check. Adapted from the original's `capture.md` and `analysis.md` (kept in `upstream/reanimate/references/`).

## Getting the reference into the project

- **A file the creator has.** Attachments: `import_attachment_to_project_media`. A path or public HTTPS file: `import_external_media` with `addToTimeline: false`. Then `list_editor_assets` for its file ID.
- **A public post.** `fetch_linked_media` with the link. It returns `originalPath` and storyboard sheets. Import `originalPath` with `import_external_media`; never import the storyboard folder.
- **A live website.** Use the Subclip recorder. Size the browser window once and keep it for every take. `start_recording` (the area picker lets the creator choose the region), reload or scroll or hover once, wait until the motion settles, `stop_recording`. Then `import_recording_to_project` with `version: "raw"` and `destination: "media"`. The edited version adds click zooms and cuts; they would become part of what you measure. For hover or pointer motion, move the pointer the same way in every take and write the path down.
- **A Lottie file.** Read the JSON: `fr` is the frame rate, `ip` and `op` the in and out points, each layer's `ks` holds its keyframes with bezier handles. Those are the spec rows. Measure pixels only for what the file does not say.
- **A gif.** Its timing is quantised to its frame delays and often slowed by the exporter. Treat its times as plus or minus one frame.

If a reference is behind a login or cannot be fetched, ask for a screen recording and carry on with everything else.

## Reading it

1. `get_media_context` with `includeContactSheet: true`. If the file has no context yet, `generate_media_context` in an editing run, then `describe_media` with what you actually saw.
2. Find the window and the crop: `get_media_context` with `fileId` and up to six `inspectAtSeconds`, or `get_media_contact_sheet` with `everySeconds: 0.5`.
3. Read the window one frame apart: `get_media_contact_sheet` with `everySeconds` = 1 / the file's frame rate (0.0333 for 30 fps, 0.04 for 25 fps), `from` and `to` a little outside the motion, and `crop` around the widget (source pixels, or four fractions from 0 to 1). Keep the crop at least about a third of the frame tall, or the tile labels cover the content. One call returns up to 96 tiles, 42 per sheet. Lower `tileSize` when a sheet gets too dense; raise it to read small text.
4. `extract_video_frames` with exact `timesSeconds` and `maxDimension` up to 1920 for the frames that decide a row.

A screen recording of a browser has a non-integer scale (Retina, zoom). Note it: distance in CSS pixels = distance in the video times (reference viewport width / crop width).

## The spec

Put this in the director brief, or in `set_project_data` under `reanimate-spec` when it is long.

```markdown
# <name> motion spec

Target: <file + time range | url + section>   Crop: x,y,w,h   Read at: the file's frame rate
Destination: <layer name> on <project>, <x,y,w,h on the canvas>, HyperFrames | Remotion
Fidelity: motion-faithful | pixel-faithful | mixed (additions: ...)
t = 0 is <the first frame before the trigger, at 0:12.36 in the file>

## Structure (at rest)
| element | role | box at rest (x,y,w,h in the crop) | notes (clipping, z-order, origin) |

## Timeline
| # | element | property | from -> to | start ms | duration ms | easing | stagger / repeat | source |
| 1 | title | opacity | 0 -> 1 | 200 | 720 | expo out | | frames 5 to 23 |
| 2 | title | y | 40 px -> 0 | 200 | 720 | same | | frames 5 to 23 |
| 3 | cards | y, opacity | 32 px -> 0, 0 -> 1 | 440 | 600 | quint out | +80 ms each | frames 11 to 26 |

Total length: <ms>   Last visible change: <ms>

## Style facts (pixel-faithful: all of them)
fonts, sizes, colours, radii, shadows, gaps, assets and whether the creator may use them

## Additions (mixed only)
what is new, which layer holds it, why it does not change the recreated timing
```

## Numbers from frames

- First and last changed frame per element and property. start = first / fps. duration = (last minus first plus 1) / fps.
- Easing from where the midpoint lands: more than half the travel at one third of the time is ease out (expo or quint when very front-loaded, cubic when mild); less than a quarter is ease in; symmetric is in-out; equal steps are linear.
- Overshoot past the end value then back: back or spring. Write the overshoot percent and the settle time.
- Staggers: the gap between siblings' first changed frames. Constant, growing, or per word or letter.
- Things that are easy to miss: a backdrop that fades, a shadow that grows, letter spacing that tightens, a blur that clears, a border that appears, an icon that turns.
- Things that do not move. A rebuild that animates something the reference keeps still fails as much as one that misses a move.

The original's pattern table (fade-up stagger, text reveal, clip reveal, scale-in, marquee, spring, loader pulse, page transition and more, with typical numbers) is in `upstream/reanimate/references/analysis.md`. Naming the pattern early saves rounds.
