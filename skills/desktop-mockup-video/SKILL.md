---
name: desktop-mockup-video
description: Make a desktop mockup video in Subclip without a screen recording. A Mac desktop rebuilt in code (Google Chrome with a real page capture, Claude Code in Terminal, Finder, Notion, the Claude app, Blender, DaVinci Resolve) with the Dock, the menu bar, windows that open out of their icons, a pointer that moves like a hand, human typing, streamed AI replies and a camera that frames any detail in 16:9 or 9:16, built as an editable Remotion layer. Use for an app demo video, a SaaS demo video, a product demo animation, a fake desktop or mac desktop mockup, an animated browser or screen mockup, "show me typing this prompt into Claude Code", "the site loading in Chrome" or "a screen recording without recording".
---

# Desktop mockup video

A screen recording is stuck at the size and speed it was filmed. This skill draws the screen
instead: every window, menu and line of text is rebuilt in code, so the camera can push into a
single word and stay sharp, the pointer lands exactly where it should, and typing never has a typo
you did not plan. You write the scene as a list of beats; the kit plays it. In Subclip the whole
desktop is one editable Remotion layer on the timeline, so the creator can retime it, reframe it
and export it like any other item.

- `kit/` holds the parts as plain TSX: `00-core.tsx` (the desktop), one `app-*.tsx` per app and
  `scene-subclip-demo.tsx` (the worked scene). `kit/desktop-kit-demo-layer.tsx` is the joined,
  validated source of our test.
- `references/parts.md` lists every part and app with the props that move it, the layer size
  limit and what changed from the original kit. Read it before writing a scene.
- `scripts/capture.mjs` is the original kit's optional page capture (see step 3).

Read the Subclip skills first with `read_subclip_skill`: `subclip-video-editor`, then
`subclip-remotion-layer` and its `references/authoring-contract.md` and
`references/client-side-rendering.md`. They win where they differ from this file.

## 1. Agree the moment

Unless the user has already said, ask:
- what happens on screen, beat by beat, and in which apps;
- how long it runs, and what voiceover it sits under, if any (beats should land on words);
- which formats: 16:9, 9:16 or both.

Write it back as a short beat list with rough times (`0:00 Chrome opens from the Dock`,
`0:02 types subclip.app`, ...) and get a yes before building. Everything on screen (prompts,
replies, file names, page content) comes from the user's real work. Do not invent a result they
would show as real, like a benchmark score, a client's name or a number the tool never printed.

This skill uses no AI generation and no credits. Ask before adding anything that would.

## 2. Set up the project

`list_projects` first and reuse the user's project when it exists. Otherwise `create_project`
with `canvasPreset: "landscape"` (or `"vertical"`). Pass the same `projectId` on every
project-scoped call and send one edit at a time. Start with `get_project_outline` and
`list_editor_assets`.

For both formats, build the 16:9 project first, then `clone_project` and
`set_canvas_properties` with `preset: "vertical"` on the copy, and switch the layer to the
portrait key list (step 5).

## 3. Gather the real material

The kit is only as convincing as what is inside its windows. Every picture goes into the project
library first; the layer then uses the URL `list_editor_assets` returns (Subclip stores it as
`subclip-media://asset/<id>` and remaps it when the project reopens). Use stills only: project
video files fail inside Remotion layers.

- **A web page for Chrome.** Pick one:
  - `inspect_public_website` with the URL. It returns up to three real PNG captures (1440 x 900 at
    2x, at the top, middle and end of the page) in the project folder. Import one with
    `import_generated_media_to_timeline`, or with `import_external_media` (`path`,
    `addToTimeline: false`). A single capture shows the page without much scroll.
  - For a page that scrolls, the user can run the original kit's capture on their own computer. It
    uses only their installed Chrome over its DevTools port and writes one tall image:
    `node scripts/capture.mjs https://example.com page.jpg --scale=2 --max=3600 --tiles --settle=1200`.
    It prints the page's CSS width; pass it as `page.width`. Pinned (sticky) sections come out
    blank, so stop above them with `--max`. Look at the image before you use it, then
    `import_external_media` with its `path` and `addToTimeline: false`. Run it only with the
    user's yes; Subclip itself never runs it.
- **Pictures for Finder, Blender and Resolve:** stills of the user's footage and renders. To pull
  a frame from their video, use `extract_video_frames` or `export_current_frame`, then import it.
- **Icons:** the kit ships no logos; each app has a plain drawn stand-in. If the user wants real
  icons, import their files and pass them in the `icons` prop (see "Icons"). App names and logos
  are their owners' trademarks. Showing the apps a video is about is normal; do not make a video
  look endorsed by them.

## 4. Write the scene

Copy `kit/scene-subclip-demo.tsx` and keep its layout:

1. **Where things are:** window rects on the virtual screen, 1920 x 1080 units at any layer size.
2. **When things happen:** one constants block `T`. Derive later beats from earlier ones, and get
   typing lengths from `typeFrames(text, opts)` so a submit lands when the typing ends.
3. **The pointer:** cursor keys, plus a `ClickRing` on each click.
4. **The camera:** one key list per format (`LAND` and `PORT`).
5. **The scene:** the JSX, ending in one `export default function`.

Media come in as props (`pageSrc`, and for other apps a `media` map you copy into `DESK_MEDIA`).
Frames are absolute from the layer's start at 30 fps; keep the project at 30 fps.

Follow these rules, which make it read as a real person at a real Mac:
- Everything runs on absolute frames, with no Sequences.
- The pointer travels to whatever gets clicked and arrives before the click.
- A window opens out of its Dock icon (`open: { at, from: dockIcon(id) }`). The Dock's bounce,
  running dot and name label sit on the same frames.
- The app in front names the menu bar (`app`), and only its window is `active`.
- One camera move per beat, held long enough to read: about a second for every three words of
  text on screen.
- 16:9 frames windows (`w` 760 to 1920 units).
- 9:16 cannot show a whole window and still fill the height. It follows the detail with a crop at
  most about 600 units wide (the scene's `P()` helper keeps it on the screen). Where a window must
  read whole in 9:16, give it a narrower rect for that format, as the scene does for Chrome and
  Claude Code.
- Keep tilts small, 2 to 8 degrees, and in 16:9 only. Use no blur and no depth of field: a
  rebuilt screen reads best sharp edge to edge.
- Light look for our videos: the `cloud` wallpaper and a white camera background, with Subclip
  blue `#153592` only as an accent (click rings, highlights). The app windows keep their own
  dark-mode look.

## 5. Assemble one layer and add it

A Remotion layer is one source file. Join, in this order: `00-core.tsx`, the app files the scene
uses, then your scene. Keep it to the core plus **two or three apps**: all seven apps in one layer
fail validation as "too structurally complex" (sizes in `references/parts.md`).

1. `validate_runtime_layer_source` with `kind: "remotion"`, the joined source and the props. Fix
   every error and every "Export can't draw this" warning.
2. `add_runtime_layer` with `kind: "remotion"`, the source, `startTime: 0`, the scene's
   `duration`, `x: 50, y: 50, width: 100, height: 100` (a full-frame scene), `fitMode: "cover"`,
   `intrinsicWidth`/`intrinsicHeight` 1920 x 1080 (1080 x 1920 for 9:16) and props such as
   `{ "portrait": false, "pageSrc": "<library URL>" }`.
3. For the 9:16 copy, `update_runtime_layer` on the cloned item with `props` `{ "portrait": true,
   "pageSrc": ... }` (props are replaced, so send all of them), `intrinsicWidth: 1080`,
   `intrinsicHeight: 1920`, `width: 100, height: 100`.
4. Later changes: `read_layer_source` and `edit_layer_source` with the source hash for small
   fixes, or `update_runtime_layer` with the whole source.

**More apps than fit:** split by beat. Each layer gets the core plus the apps of its beat, placed
back to back on the timeline. Frames restart at 0 in each layer, so write the later layer's times
from its own start, and draw any window that stays on screen without `open` so it is already
there at the cut. Keep the wallpaper, Dock state and menu bar time the same across the cut.

## 6. Check it

Saved state is not visual proof. Check frames at every beat in both formats:
- `get_timeline_contact_sheet` with `from`, `to` and `every: 0.5` for the whole scene;
- `view_frame` at single moments while iterating (fast), and `view_current_frame` for a final
  full-size look.

Check that:
- the text is readable at the size it plays;
- nothing important is cut off at the crop's edge;
- the pointer is on its target before each click;
- no frame is blank. In our test, Subclip's renderer drew blank white frames in 9:16 whenever the
  camera used a perspective tilt, and also for a `perspective()` with no rotation. The core
  therefore skips perspective below half a degree of tilt, and the 9:16 key list stays flat;
- the app matches today's app. Compare with the live app or a current screenshot: apps change their
  layouts, and the kit was drawn in December 2026.

Fix what you find and check again.

## 7. Sound and export

Add a soft bed when it helps: `search_public_audio` (check the license; CC0 is simplest),
`import_public_asset_to_timeline` with `audioType: "music"` and a low `volume`, then
`update_audio_item` with `endTime` at the scene's end and short fades. Keep it at 48 kHz.

Export when the user asks: `list_render_queue` first (one render runs at a time; do not queue a
duplicate), then `export_video` per project and `get_export_status` until it finishes. Watch the
file once through. Record what was made with `update_project_director_brief` and
`write_session_summary`.

## Icons

Pass `icons` in the props as a map from name to library URL, and copy it into `DESK_ICONS` at the
top of the scene (`Object.assign(DESK_ICONS, icons ?? {})`). Names by app id: `finder`, `chrome`,
`notion`, `claude`, `terminal`, `blender`, `resolve`, plus `apple` for the menu bar's mark. Each
can be the whole macOS icon (`chrome`) or a bare logo set on a tile (`chrome-logo`). Pictures for
Blender and Resolve go the same way into `DESK_MEDIA` (`viewport`, `clip0` to `clip3`).

## Traps

- Fonts: Inter stands in for SF Pro and JetBrains Mono for SF Mono, loaded with
  `@remotion/google-fonts`. Apple's fonts cannot be shipped; do not copy them from the user's Mac.
- The exporter cannot draw `z-index`, `backdrop-filter`, blend modes, radial gradients, CSS
  background images or inset shadows. Use JSX order, opaque fills, linear gradients, `Img`/`Pic`
  and the `ring()` helper.
- Pictures inside the apps do not redraw sharper when the camera pushes in. Capture pages at 2x or
  more and give stills about 3200 px wide when the camera zooms far.
- `--tiles` in the capture hides fixed elements after the first screen so a pinned nav does not
  repeat; look at the joins anyway.

## Credit

Adapted for Subclip from https://github.com/kelano86/desktop-kit by kelano86, MIT
