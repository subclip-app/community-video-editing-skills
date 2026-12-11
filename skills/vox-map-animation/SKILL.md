---
name: vox-map-animation
description: Make a Vox or Johnny Harris style map animation explainer in Subclip, 20 to 40 s at 1080p. Real satellite imagery tilted in 3D with a soft depth of field, a printed-atlas paper map with real hillshade, an archival photo split with words that pop in on the narration, a monochrome map with thin glowing routes, and one giant climax number. Everything is code (HyperFrames layers), the voice is local or cloud speech, and no AI image or video model is needed. Use when asked for a map animation, an animated map explainer, a Vox style map video, a geography explainer, "explain this strait / border / river / canal on a map", or a documentary map in the style of Vox Borders or Johnny Harris.
---

# Vox map animation (Subclip edition)

One topic in, one 20 to 40 second documentary map explainer out. The look is the one Vox and Johnny Harris made famous: a calm narrator, real satellite maps that tilt and drift, an old atlas page with relief shading, a framed archival photo with words that land on the voice, thin white routes over a grey map, and a giant number at the end. In Subclip every cut is a short HyperFrames layer built from static HTML, so it renders the same way in the preview, in a local export and in the cloud.

```
TOPIC -> 1 Script (65 to 95 words) -> 2 Voice + word times -> 3 Beat table -> 4 Map data (tiles, shapes, points)
      -> 5 One HyperFrames layer per cut -> 6 Check frames -> 7 Music + sound -> 8 Export
```

Read first: [references/visual-grammar.md](references/visual-grammar.md) (the five looks and the rules), [references/subclip-assembly.md](references/subclip-assembly.md) (tools, kit and layer contract, step by step). [references/topic-starters.md](references/topic-starters.md) has topics that suit the format.

Which skill is right? This one is for map-led explainers with real geography. For a paper-collage Vox explainer with no maps use `vox-explainer` or `vox-director`. For a fast comic history on a spinning globe use `history-i-guess`.

## The format this copies

The visual language is Vox's map explainers (for example the Vox Borders series, youtube.com/@Vox) and Johnny Harris's documentary maps (youtube.com/@johnnyharris). We link to them and never copy or re-host their videos.

Finn Ardley ([@finnardley](https://x.com/finnardley)) turned that look into a free Claude kit, "finn-vox-maps", shared in [this post](https://x.com/finnardley/status/2131019245681050075) with a 34 s demo and offered through [finnardley.com/kits](https://finnardley.com/kits). This skill is our own rewrite of that kit for Subclip; see the credit at the end.

## Rules for every film

- **Cut every 2.5 to 5.5 seconds** and change the look on each cut. Never hold one flat map for 8 seconds.
- **Real geography only, openly licensed.** Satellite from Sentinel-2 cloudless 2016 by EOX (CC BY 4.0), relief from NASA's ASTER GDEM shaded relief (NASA GIBS), borders from Natural Earth (public domain), places from verified coordinates. Never draw a coastline by hand.
- **Never show the edge of the map.** Pad every map area well past what the camera sees (6 to 15 degrees on wide shots), keep the camera scale high enough that the plane fills the frame, and check the widest, most tilted moment of each cut.
- **Every word on screen lands on the spoken word**, from real word times, never guessed. Pins, labels, country fills and boxed words start on the syllable (within about 0.05 s).
- **No sci-fi HUD.** No fake clocks, coordinates in corners or scanning lines. Thin crisp lines, not thick neon.
- **Calm, curious, no hype.** No exclamation marks in the script.
- **Credit the map data on screen** in a small line. CC BY 4.0 requires it: "Imagery: Sentinel-2 cloudless 2016 by EOX, CC BY 4.0 (contains modified Copernicus Sentinel data 2016)", and "Relief: ASTER GDEM (METI and NASA) via NASA GIBS. Borders: Natural Earth". `node kit/vox-map-kit.mjs sources` prints the line for each source.

## Step 1: Ask what is missing, in one message, then wait

Skip what the creator already gave.

1. **Topic** and the one surprising fact it builds to.
2. **Length**: 20 to 25 s for a short, 30 to 40 s for a full explainer.
3. **Voice**: free local voice (default for drafts) or a cloud voice. The original kit used a calm American ElevenLabs narrator; in Subclip that is `elevenlabs-v3` through `generate_speech` (check `list_ai_models`, quote the price first).
4. **Photos**: any archival photo the creator owns, or we find public domain or CC photos on Wikimedia Commons.
5. **Music**: a free track from `search_public_audio` (default) or `generate_music`.

## Step 2: Script

65 to 95 words, 5 to 8 beats. A shape that works: hook on the map, scale or contrast, ground-level zoom, the proof (photo and a stat), the bigger stakes, the turn, the climax number. Check every fact and keep the sources in the director brief.

## Step 3: Voice and word times

- `generate_local_speech` (`jean` reads calmly) or `generate_speech`, then `import_generated_audio_to_timeline` (`audioType: "voiceover"`). Start it at about 0.4 s.
- `transcribe_project` with `purpose: "reference"` on that audio item, then `get_reference_transcript`. These times are already project times.
- Write the beat table: cut, start, end, look, and the word times that trigger each pin, label, fill and boxed word. Cut on the first word of each sentence.

## Step 4: Map data

The layers cannot load map libraries or build DOM at run time, so map markup is written once, as static HTML. Use the kit:

- `node kit/vox-map-kit.mjs tiles --z 7 --bbox lonMin,latMin,lonMax,latMax` prints the satellite tile grid (default source `s2cloudless-2016`; `--source aster-relief` for hillshade).
- `node kit/vox-map-kit.mjs sea --z 7 --bbox ... --names Spain,Portugal,Morocco` prints a flat dark sea over the water. Open imagery has visible seams between coastal and deep-water mosaics; this hides them and gives the dark Vox sea.
- `node kit/vox-map-kit.mjs shapes --z 8 --bbox ... --names Spain,Morocco` prints country shapes from Natural Earth (world-atlas 50m), clipped and simplified, in the same pixel space.
- `node kit/vox-map-kit.mjs point --z 7 --bbox ... <lon> <lat>` gives the exact pixel of a place, for pins, routes and the camera.

If you cannot run Node (for example inside the Subclip app, which keeps kit scripts as reading material), copy the closest file in `templates/` and change its numbers by hand, using the tile maths in the kit as the guide.

Zoom guide: 6 for a whole sea, 7 for a country pair, 8 to 9 for a strait or a city region. `kit/build-example.mjs` writes all six layers of our Strait of Gibraltar film from these functions; copy it and change the places, words and times.

## Step 5: One HyperFrames layer per cut

Read Subclip's `subclip-hyperframes-layer` skill first. For each cut: `validate_runtime_layer_source` (`kind: "hyperframes"`), then `add_runtime_layer` full frame (`x: 50, y: 50, width: 100, height: 100`, intrinsic 1920 x 1080) at the beat's start and length. One edit call at a time, same `projectId` on every call. Fix small things with `read_layer_source` and `edit_layer_source`, not a full re-send.

The five looks (details in the visual grammar):

1. **Tilted satellite** with a shallow depth of field and upright pins.
2. **Printed-atlas paper map**: ivory land, pale blue sea, muted fills, real hillshade multiplied on the land, bold black label strips.
3. **Archival photo split**: framed photo with a slow push in, words appearing on the voice, key words in ivory boxes.
4. **Monochrome relief with a thin glowing route** and a serif italic header.
5. **Climax typography**: crimson-washed tilted map, a dashed ring, a giant number, two boxed tags.

Photos go into the project first: `import_external_media` (`addToTimeline: false`), then use the URL from `list_editor_assets` in the layer.

Subclip's map tools: `plan_globe_route` with the Cesium `map-explainer` template is the built-in way to fly a route across the globe, and `create_route_map_geometry` makes a flat world route scene. They suit world-scale routes. In our test on 2026-12-11 the Cesium globe did not render ("Cesium map tiles did not settle"), and the flat route map uses 110m land that is too coarse at strait scale, so all six cuts were built with the kit. Try the globe for a world-scale route beat and prove it with `view_frame` before you build on it.

## Step 6: Check frames

`get_timeline_contact_sheet` every 1 s, and `view_frame` at the start, middle and end of each cut. Look for: a map edge or sky gap, tiles that did not load, a label or pin off screen, text on top of the key place, a word before it is said, two cuts that look the same. Fix in place and look again. Successful tool calls are not visual proof.

## Step 7: Music and sound

A calm documentary bed from `search_public_audio` at about 0.2 volume, fade in 0.5 s and out 1.5 s. A page turn on the paper map and photo cuts, a short whoosh on satellite cuts, a cinematic whoosh into the climax. Keep the voice clearly on top. Credit CC BY music.

## Step 8: Export

`set_project_duration` to end just after the last word. Export only when asked: `export_video` (local, or cloud when the creator chooses it). Cloud renders cost credits; report them. Then `update_project_director_brief` and `write_session_summary` with the topic, sources, voice, map data and anything unchecked.

## Cost

- Free route (default): local voice, kit, HyperFrames layers, free music and sound. 0 Subclip AI credits. A cloud render is charged by length (6 credits for our 25 s film at 1080p on the saver tier).
- Cloud voice: `elevenlabs-v3` or another speech model, priced per 1,000 characters (a 90 word script is about 500 characters). Quote with `list_ai_models` first.

## Limits

- Default imagery is openly licensed and free for commercial videos with the on-screen credit: Sentinel-2 cloudless 2016 by EOX (CC BY 4.0; only the 2016 and 2017 layers are CC BY, later years are non-commercial unless you buy an EOX license) and NASA GIBS layers (NASA Earthdata data use policy, no restrictions). Tiles load from tiles.maps.eox.at and gibs.earthdata.nasa.gov while the layer renders.
- Sentinel-2 cloudless is 10 m imagery: sharp to about zoom 13. NASA Blue Marble (`bluemarble`, `bluemarble-relief`) stops at zoom 8.
- Esri World Imagery and World Shaded Relief (`esri-imagery`, `esri-relief`) are listed as optional sources only. They are not open: Esri's terms restrict exporting tiles and commercial basemap use needs an ArcGIS account. Use them only if you hold that license yourself.
- Natural Earth 50m borders are good to city scale, not street scale.
- Disputed borders: say whose line you show, and record the source in the brief.

## Reference

Our test film: [Strait of Gibraltar, 25 s](examples/gibraltar-vox-map-reference.mp4) and its [one second contact sheet](examples/gibraltar-vox-map-contact-sheet.jpg). All six looks, a local `jean` voice, Sentinel-2 cloudless 2016 imagery by EOX (CC BY 4.0), ASTER GDEM relief via NASA GIBS, Natural Earth borders, a public domain NASA photo, CC BY music. No AI image or video model.

---

Adapted for Subclip from the free finn-vox-maps kit by Finn Ardley (@finnardley, https://x.com/finnardley), shared in https://x.com/finnardley/status/2131019245681050075 and offered at https://finnardley.com/kits. No license is stated for the original; this skill is written in our own words and its code is new. The visual style it copies is by Vox and Johnny Harris.
