# Layer recipes

Each cut is one full-frame HyperFrames layer (the globe is a Remotion template). Starter files in `assets/layers/` are the exact layers from our test; copy one, change its defaults or pass `variables`, and add it with `add_runtime_layer`:

```json
{
  "projectId": "<id>", "kind": "hyperframes", "name": "Cut 3 Cutaway",
  "startTime": 5.6, "duration": 3.5,
  "width": 100, "height": 100, "intrinsicWidth": 1920, "intrinsicHeight": 1080,
  "variables": {"tag1": "4 IRON HOOKS", "t1": 0.72},
  "source": "<the whole HTML file>"
}
```

Set the root `data-duration` in the file to the layer's duration. Revise a layer in place with `read_layer_source` and `edit_layer_source`, or `update_runtime_layer` (it replaces variables unless you pass `mergeBindings: true`).

| File | Cut | Engine | Variables |
| --- | --- | --- | --- |
| `01-night-aerial.html` | Night aerial dive | Three.js | `placeName`, `coordinates` |
| `02-pill.html` | Hook pill and closing pill | GSAP | `phrase` |
| `03-cutaway.html` | 3D cutaway | Three.js | `tag1` to `tag3`, `t1` to `t3` |
| `04-evidence-board.html` | Torn-paper board | GSAP | `photo1`, `photo2`, `tape1`, `tape2`, `subject`, `subjectNote`, `t1` to `t3` |
| `05-pov-walk.html` | First-person walk | Three.js | `tagNear`, `tagFar` |
| `06-node-graph.html` | Node graph | GSAP | `name`, `role`, `n1` to `n4`, `s1` to `s4`, `t1` to `t4` |
| `07-blueprint-stat.html` | Blueprint stat | GSAP | `heading`, `value`, `unit`, `subline`, `countFrom`, `landAt` |

The 3D props (gallery, frame, hooks, corridor) are examples. Swap them for the story: a vault door and dial, a server aisle, a reactor hall, a tunnel. Keep the structure: build once, render only from the seek time.

## Rules Subclip enforces

- Three.js only from `https://cdn.jsdelivr.net/npm/three@0.181.2/+esm` (or the pinned import map for addons). GSAP from `https://cdn.jsdelivr.net/npm/gsap@3.15.0/dist/gsap.min.js`.
- Three.js layers: `WebGLRenderer({alpha: true, antialias: true})`, `setPixelRatio(1)`, `setClearColor(0x000000, 0)`, render from a `renderAt(time)` called on the `hf-seek` event and once with `window.__hfThreeTime || 0`. No `requestAnimationFrame`, clocks or wall time. Dispose everything on `pagehide`.
- GSAP layers: one paused timeline stored in `window.__timelines[<composition id>]`.
- Randomness only from a seeded generator, so every frame renders the same way.
- Do not write to a DOM element's `.top` property in script (the validator reads it as the parent window). Position world-locked tags with `style.transform = translate(x, y)`.
- An image `src` set in script must be a literal public HTTPS URL or a value read straight from `window.__hfVariables`. Import archival photos with `import_external_media` (`addToTimeline: false`), then pass `subclip-media://asset/<fileId>` as a variable.
- Keep all text inside 1920 x 1080 with `overflow: hidden` on the root.

## Tags in 3D

Project a world point to the screen each frame: `v.set(x, y, z).project(camera)`, then `px = (v.x * 0.5 + 0.5) * 1920`, `py = (-v.y * 0.5 + 0.5) * 1080`. Hide the tag when `v.z > 1` (behind the camera). Fade it in over 0.25 s from its reveal time.

## Soft light cones

An open `ConeGeometry` with a small shader: alpha rises toward the apex and fades toward the rim, additive blending, `depthWrite: false`. Pair it with a coloured `SpotLight` aimed the same way so the floor picks up the light.

## Globe route

`plan_globe_route` with verified coordinates (`cameraMode: "overview"`, short holds for a 2 to 3 s cut), then `add_runtime_layer` with `kind: "remotion"`, `templateId: "map-explainer"` and the returned props plus `accent: "#34d399"`, `background: "#05070a"`. Frame previews of this template can time out while the globe loads (`Cesium map tiles did not settle`); check it in the export. The globe surface is the daytime Natural Earth basemap, so this cut is brighter than the rest; keep it short (2 to 3 s) or skip it.

## Checks per layer

After each add or edit, `view_frame` at the start, at each reveal and at the end. A layer that renders black usually threw an error: validate the source with `validate_runtime_layer_source`.
