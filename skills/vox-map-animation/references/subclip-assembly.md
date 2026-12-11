# Building the film in Subclip

| Original kit step | In Subclip |
| --- | --- |
| Outside cloud narration with a key | `generate_local_speech` (free) or `generate_speech` with `elevenlabs-v3` (credits, quote first) |
| Silence detection for timing | `transcribe_project` with `purpose: "reference"`, then `get_reference_transcript` (word times) |
| Stitching tiles into one image with a shell tool | `kit/vox-map-kit.mjs tiles`: a grid of tile images inside the layer |
| Natural Earth shapes compiled to a script | `kit/vox-map-kit.mjs shapes`: clipped, simplified SVG paths pasted into the layer |
| Wikimedia photo fetch script | Search Wikimedia Commons, check the license, then `import_external_media` |
| Three.js page rendered frame by frame in a browser | One HyperFrames layer per cut, CSS 3D camera, GSAP timeline, exported by Subclip |
| Synthesized music bed and foley | `search_public_audio` (free music and the Subclip sound catalog) or `generate_music` |
| Final encode | `export_video` |

## Project

`create_project` with `canvasPreset: "landscape"`. Pass the same `projectId` on every call. One edit call at a time; re-read with `get_project_outline` after a batch.

## The layer contract

- One complete HTML document, root `#scene` with `data-composition-id`, `data-duration`, `data-width="1920"`, `data-height="1080"`.
- GSAP 3.15.0 from jsDelivr, one paused timeline registered as `window.__timelines['<id>']`.
- No other scripts, no `innerHTML`, no setting `src` or `style.top` from script. Build everything in the stored HTML: tile `<img>` tags, SVG paths, pins.
- Images: open tile URLs (`tiles.maps.eox.at` for Sentinel-2 cloudless 2016, `gibs.earthdata.nasa.gov` for NASA relief) and project media URLs from `list_editor_assets`. Prefer HTML `<img>` over SVG `<image>`: SVG images may still be loading when a frame is captured. To clip a tile grid to land, give the grid `clip-path: url(#landclip)` and define `#landclip` in the SVG with `<use>` of each country path.
- Camera: one plain object `{fx, fy, pitch, s}` tweened by GSAP; an `onUpdate` sets the plane's `transform-origin` to the focus pixel and its transform to `translate3d(960 - fx, 540 - fy, 0) rotateX(pitch) scale(s)`. Pins sit in the plane and get `translateX(-50%) rotateX(-pitch) scale(1/s)` in the same update. Animate a pin's entrance on an inner element, never on the element the camera transforms.
- Rings and markers that scale: use HTML elements, not SVG shapes (GSAP scales SVG shapes around a different origin).
- Keep the plane at least as wide as `1920 / s` around the focus point. At steep tilts add an extra row or two of tiles to the north (a second tile grid at a negative `top` works) and a sky gradient behind the plane.
- Credit line bottom right, 13 px.

`templates/` holds the six layers of our Gibraltar film as written by `kit/build-example.mjs`; replace `PHOTO_URL` with the project media URL before validating the photo cut.

## Timing from word times

Cut starts come from sentence starts. Inside a cut, element times are word start minus cut start. Keep the layer's `data-duration` equal to the item length.

## Map tools in Subclip

- `plan_globe_route` gives props for the Cesium `map-explainer` Remotion template (`add_runtime_layer`, `kind: "remotion"`, `templateId: "map-explainer"`). Good for world-scale routes. Prove it renders with `view_frame` first; in our 2026-12-11 test it returned "Cesium map tiles did not settle" and we replaced it with a satellite cut.
- `create_route_map_geometry` returns a flat world route scene on Natural Earth 110m land: fine for continents, too coarse for a strait.

## Checks

- `get_timeline_contact_sheet` with `every: 1` over the whole film.
- `view_frame` at each cut's start, peak and end; the widest and most tilted moment of each map cut.
- Listen: the voice is on top, music about 0.2, sounds short.

## Our test run (2026-12-11)

Project `Test-1211-vox-map-animation`, topic: the Strait of Gibraltar and the Messinian salinity crisis. Voice: local `jean`, 23.5 s. Six cuts: tilted satellite of Iberia and Morocco with a ring on the strait; paper atlas zoom to a 14 km measurement with Spain and Morocco filled on the word; ships moving through the strait at zoom 9 with a "300 ships a day" stat; the ISS photo split with boxed words; a grey map where a red bar closes the strait and the sea turns to salt; and "6 million years ago" as the climax. Music: Journey of Discovery by ViraMiller (CC BY 4.0, Freesound); sounds from the Subclip catalog and the Remotion page turn.

Imagery change (2026-12-11): the first render used Esri tiles; we moved every cut to Sentinel-2 cloudless 2016 by EOX (CC BY 4.0) and the paper relief to ASTER GDEM via NASA GIBS, because Esri's terms do not suit commercial videos. The open mosaic shows a lighter band where coastal and deep-water scenes meet, so the satellite cuts got the kit's flat sea overlay.

What we learned: start every camera scale high enough that the plane fills the frame; SVG tile images loaded late, HTML images did not; the 50m shapes need clipping or they cost thousands of points; and pins must be animated on an inner element.
