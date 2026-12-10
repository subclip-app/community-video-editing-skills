# The parts and the apps

Everything is in `kit/`. Positions are in screen units: the virtual screen is 1920 x 1080 whatever
the layer size, and later children sit on top (Subclip's exporter ignores `z-index`, so order is
JSX order). Times are absolute frames at 30 fps from the layer's start.

## Files and how they join

| File | What it holds | Size |
|---|---|---|
| `kit/00-core.tsx` | The imports, easing, timing, fonts, theme, typing, icons, Window, Wallpaper, MenuBar, Dock, Cursor, Camera, overlays and Desktop. Always first. | 50 KB |
| `kit/app-chrome.tsx` | Google Chrome with a captured page. | 8 KB |
| `kit/app-claudecode.tsx` | Claude Code in a Terminal window. | 11 KB |
| `kit/app-finder.tsx` | Finder icon view. | 5 KB |
| `kit/app-notion.tsx` | A Notion page with to-dos. | 8 KB |
| `kit/app-claudechat.tsx` | The Claude desktop app. | 20 KB |
| `kit/app-blender.tsx` | Blender with a render in the viewport. | 16 KB |
| `kit/app-resolve.tsx` | DaVinci Resolve's edit page. | 15 KB |
| `kit/scene-subclip-demo.tsx` | The worked scene: the only part with `export default`. Always last. | 7 KB |
| `kit/desktop-kit-demo-layer.tsx` | core + Chrome + Claude Code + the scene, already joined. It passed `validate_runtime_layer_source` and is the exact source of our test. | 76 KB |

One layer takes the core plus **two or three apps**. Measured with `validate_runtime_layer_source`:
core + Chrome + Claude Code + Notion (83 KB) and core + Chrome + Claude Code + Claude app (96 KB)
pass; core + all seven apps (139 KB), core + Chrome + Claude Code + Notion + Blender (99 KB) and
core + Claude app + Resolve + Blender (107 KB) fail with "The Remotion component is too
structurally complex". When a scene needs more apps, split it into one layer per beat (see
SKILL.md).

## The scene's skeleton

```tsx
<Camera keys={portrait ? PORT : LAND} bg="#FFFFFF" size={{ w: layerWidth, h: layerHeight }}>
  <Desktop wallpaper="cloud" app={frontAt(f)} dock={{ running, bounce, label, press }} cursor={CURSOR} overlays={...}>
    <Chrome rect={...} open={{ at, from: dockIcon('chrome') }} ... />
    <ClaudeCode rect={...} ... />
  </Desktop>
</Camera>
```

`dockIcon(id)` gives an icon's rect and centre (`cx`, `cy`), for the pointer and for `open.from`.

## The parts (in `00-core.tsx`)

| Part | What it does |
|---|---|
| `Desktop` | Wallpaper, windows, overlays, menu bar, Dock and pointer, back to front. `app` names the menu bar; `time` sets its clock. |
| `Wallpaper` | Silk-band wallpapers drawn in SVG, sharp at any zoom: `cloud` (light, white to pale blue with a Subclip blue front band, added for Subclip), `ember`, `midnight`, `signal`, `dune`, `graphite`. Add a palette to `WALLPAPERS`; `shade` sets how dark the band shadows are. |
| `Dock` | Finder first, Trash last. `items` (default `DEFAULT_DOCK`, `'\|'` is the divider), `running` (dots, `true` or from a frame), `bounce` (a launch, from a frame), `bounces`, `label` (the name tooltip, `[from, to]`), `press`. |
| `MenuBar` | The Apple menu, the front app's menus (`MENUS`), status icons and the time. |
| `Window` | A rounded window with a hairline, a shadow and traffic lights. `open {at, from}` grows it out of the Dock over 16 frames with a settle; `close {at, to}` sends it back. |
| `Cursor` | Keys `{f, x, y, click?, kind?}`. The pointer arrives at `f` on a slight arc; for a click it arrives 5 frames early and hesitates. `kind: 'text'` is the I-beam. |
| `Camera` | Keys `{f, x, y, w, h?, fit?, tiltX?, tiltY?, ease?}`: the screen area to frame. Zooms move on a log scale. Tilt lays the screen back in 3D (16:9 only in Subclip, see SKILL.md). `drift={false}` stops the slow drift. `size` takes the layer's pixel size. |
| `Highlight`, `Spotlight`, `ClickRing` | A marker sweep over a rect, a dim around a rect, a ring where a click lands. |
| `typed()`, `typeFrames()`, `streamed()`, `caretOn()` | Typing like a person (seeded jitter, a beat after each word, 15 characters a second by default), how long a text takes, an AI reply streaming word by word, a blinking caret. |
| `track()`, `prog()`, `settle()`, `rng()` | Keyframes, eased progress between two frames, a damped spring with a 4% overshoot, seeded random. |
| `APPS`, `AppIcon`, `AppMark`, `Glyph` | Each app's name and drawn Dock icon, an app's bare mark, small toolbar glyphs. |
| `DESK_MEDIA`, `DESK_ICONS` | Filled by the scene from props: pictures by name (`viewport`, `clip0` to `clip3` for Blender and Resolve) and your own icons by app id (`chrome`, `chrome-logo`, `apple`). Values are library URLs from `list_editor_assets`. |
| `Pic` | An image, or a quiet placeholder when the scene gave none. |
| `SANS`, `MONO`, `MONO_ADVANCE` | Inter (for SF Pro) and JetBrains Mono (for SF Mono) from Remotion's Google Fonts loader. Claude Code's wrapping uses `MONO_ADVANCE` (0.6). |

## The apps

Every app takes `rect`, `active` (dims the traffic lights when another app is in front), `open` and
`close`.

| App | The props that move it |
|---|---|
| `Finder` | `folder`, `items` (folders, videos and images with `thumb` pictures), `select: [[frame, index]]`. |
| `Chrome` | `tabs`, `url`; `typeUrl {at}` types the URL into the omnibox and `go` is Return (spinner, progress bar, then the page fades in). `page {src, width, scroll}` is a captured page that scrolls on keys in page pixels; `pageToScreen()` aims highlights and the pointer at a point on it. `profile` is the letter on the profile button. |
| `ClaudeCode` | `dir`; `prompts [{text, at, submit}]` type into the input box and move into the transcript; `entries`: `say` (streams), `tool` (runs until `doneAt`, with result lines), `todos` (tick at `doneAt`), `think` (spinner and token count until `until`). Wrapping is computed from the window's column count. `fontSize`. |
| `ClaudeChat` | `compose {text, at, send}` types and sends; `messages` (user bubbles, and assistant replies that stream after a thinking spark, with light markdown). `user`, `model`, `plan`, `recents`; `sidebar={false}` for a narrow window. Optional `compose.attach`, `tools` and `enabled`, and replies built from `blocks` (text, tool rows, a grid of pictures). Clips in a grid show as stills in Subclip. |
| `Notion` | `workspace`, `path`, `pages`, `title`, `blocks`: `props`, `h1` to `h3` and `text` (can type in), `todo` (ticks at `doneAt`), `bullet`, `callout`, `divider`. `Tag` makes select pills. |
| `Blender` | `file`, `viewport` (a render, drifting as if orbiting), `playhead` keys (frame numbers), `objects`, `selected`. |
| `Resolve` | `project`, `clips` (on V1, V2, A1 and A2, in seconds), `pool`, `playhead` keys (seconds). |

## What changed from the original kit

- One file instead of modules: no imports between parts, one `export default` at the end.
- Fonts: Remotion's Google Fonts loader instead of bundled font files (Subclip layers have no
  `public/` folder).
- Media and icons: library URLs passed in props instead of `staticFile()`.
- Export-safe CSS for Subclip's client-side exporter: inset box-shadows became inner borders
  (`ring()`), `backdrop-filter` and blend modes became more opaque fills, `z-index` became JSX
  order, Blender's radial gradients became linear ones, the camera's CSS `perspective` became a
  `perspective()` transform, the spotlight's spread shadow became a wide border.
- Claude app clips (`OffthreadVideo`) became stills: project videos fail inside Remotion layers.
- A light `cloud` wallpaper and a `size` prop on the camera.
- UI strings keep the shapes of the real apps but use a hyphen where the apps print a dash or a
  middle dot.
