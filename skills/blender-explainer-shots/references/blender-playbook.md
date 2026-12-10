# Blender playbook for explainer shots

Craft rules for making a Blender shot look filmed rather than like a 3D demo, written in our own words from the fuckscales kit and from our own test. Everything here runs through the Blender MCP (`execute_blender_code` for building, `get_screenshot_of_window_as_image` for looking, `get_objects_summary` for checking the scene).

## Work in small calls

- One `execute_blender_code` call per step: scene setup, backdrop, subject, materials, lights, camera, element animation, labels. Small calls are easy to check and redo.
- Return a small dict as `result` from each call. Some Blender MCP builds refuse anything else.
- Helper functions do not always survive between calls. Keep them in one helper file in the scratch folder and `exec` it at the top of each call, so every call starts with the same `mat`, `key`, `ease`, `pop_in`, `text` and `line` helpers.
- Save the .blend early and after every stage. Work in a new file or a saved copy, never in the creator's only copy.
- Look after every stage: a window screenshot at the key frame. Successful code is not proof that the picture is right.

## Start of every shot

1. New scene, objects cleared, 1920x1080 (or 1080x1920 for vertical, recomposed rather than cropped), 30 fps, frame range from the brief.
2. Colour: AgX with a medium-high contrast look for realistic shots; Standard for flat, cartoon, voxel and UI looks (AgX washes flat colours out). Hex colours are sRGB; convert them to linear before typing them into Base Color.
3. EEVEE for this workflow. The shot is captured from the viewport, so what you see in Rendered shading is the final picture.

## Looks filmed, not like a demo

- **Never a pure black world.** Use a curved backdrop (a cyclorama: floor that bends up into a wall) lit dimly, with a soft gradient that brightens upward, plus one clear key direction.
- **Light with jobs.** Key (large soft area, about 45 degrees to the side and 30 up), rim behind the subject (1.5 to 3 times the key, often cool), a weak fill opposite the key (10 to 20 percent), practicals for lamps and screens. Every light named in the brief must visibly do its job in the check screenshot.
- **Watch the key power.** A strong warm key desaturates a coloured subject under AgX. In our test a 650 W key turned a blue battery beige; 280 W kept it blue.
- **Texture beats perfection.** Noise into roughness and a little bump on paper, wood, concrete and metal; smudges on glass. Clean uniform surfaces read as fake.
- **Glow with a rim, not a halo.** Use a rim light, or a shell whose emission follows the viewing angle (Layer Weight Facing), instead of a flat glow around everything.
- **Haze** makes light beams visible and puts the subject in air. Keep it thin; it greys the frame and costs speed. In a recorded viewport, skip volumetrics unless the shot needs beams.
- **Depth of field** on an empty at the subject. Check that every label the brief needs sharp is sharp.

## Glass and x-ray bodies

- **EEVEE (this workflow):** set the shell material's render method to Blended, mix an opaque material and a clear one (Transparent plus a faint tinted glass plus a Fresnel rim emission), and keyframe the mix factor for the reveal. Keep inner parts opaque (Dithered) so the viewport stays fast.
- **Cycles (only if the creator renders the final in Cycles):** glass casts near-solid shadows, so things behind it go dark. Mix Glass and Transparent by the Light Path "Is Shadow Ray" output, and raise transparent and transmission bounce limits so the inside does not turn black.

## Text, callouts and panels

- A callout is three parts: a small glowing dot on the surface, a thin line, a two-line label (bold name, lighter detail line).
- Labels sit on an empty with a Copy Rotation constraint to the camera, so they stay square to the lens during an orbit. Labels that follow a moving subject ride on an empty that follows the subject, not on the camera.
- Cap height of at least about 2 percent of the frame height, or labels become unreadable at 1080p. Small detail lines are better said by the voice or added as Subclip text.
- Load real installed fonts for each role (clean sans for interface text, light serif over bold sans for titles, a pixel font for retro game text). Handwriting must be real handwriting, from a handwriting font or an image texture.
- Interface panels are thin slabs at different distances from the camera, some in front of the subject and some behind, so the camera move gives parallax.
- For viewport speed, convert finished text objects to meshes, and draw leader lines as thin cylinders scaled along their length from the dot (origin at the dot, keyframe the length scale from 0 to 1) instead of animating curve bevels.

## Animation

- Every move is a keyframe on the timeline, so the creator can scrub it. Ease camera moves; constant speed reads robotic.
- **The camera always moves**, slowly: a push-in, a drift, or a 10 to 40 degree orbit. Parent the camera to an empty at the subject and turn the empty for orbits.
- Reveal elements one after another, 4 to 8 frames apart in the brief's order, never all at once. Pop-ins overshoot a little in the first half second; exits shrink away in the last quarter second.
- Lengths: UI widgets 3 s, cinematic shots 4 to 6 s, slow reveals 8 s.
- Flicker-on for lights and text: a few on and off keys with Constant interpolation, then hold.
- Figures should stand and look around rather than walk; light leads, the body follows a few frames later; offset the timing per figure.
- Anything attached (strings, cables, lines to a moving part) needs both ends driven by what it joins (hooks or constraints). Check several frames.
- Anything that turns shows its back. Design both sides.
- Simulations (rigid body, cloth) must be baked to keyframes before playback, or every playback differs.
- Counters: one object per shown value, visibility switched by keyframe. Frame-change handlers can break in other contexts.

## Supplied models

- Never model a hero animal, person or hand from scratch; it looks childish. Ask for a model (.blend, .fbx, .glb), or agree a treatment that hides the gap: silhouette, faceted statue, wireframe, x-ray shell. Props, rooms, paper and interfaces are fine to build.
- A model without an armature moves as one piece (tilt, turn, drift). A rigged one must be posed out of its rest pose first.
- Missing textures: relink them, or give the part a plain fitting material. Never leave the pink missing-texture look.

## Originality

Every logo, cover, headline, card, name and character is an original design. If a reference shows a real brand, mascot, game asset, person's name or ID details, take the style and leave the specifics. No real currency or newspaper mastheads.

## Blender 5.x notes

- Animation curves live in layered actions (`action.layers[].strips[].channelbags[].fcurves`); write helpers that read both the old and the layered layout.
- EEVEE's engine id is `BLENDER_EEVEE`; viewport pixel size takes `'AUTO'`, `'1'`, `'2'`, `'4'`, `'8'`.
- Compositor settings moved to a node group (`scene.compositing_node_group`); glare settings are sockets. The recorded viewport does not need the compositor: do glow with emission and rims.
- Look a property up before trusting memory: `get_python_api_docs` or `search_api_docs` from the Blender MCP.

## When a shot is not in the library

Answer seven questions before the brief:
1. What is the one idea a viewer must get?
2. What is the hero object or figure, and is there a model for it?
3. Where does text go, and what does every word say?
4. What moves: the camera (always) plus which elements, in what order?
5. What is the light: key direction, rim, practicals, haze?
6. What is the finish: grade, glow, vignette?
7. Which recipe has the closest structure (hero with labels, reveal, data drawing on, card, world flythrough, widget)?

## Reading a check screenshot, in this order

1. Composition and scale: does the idea read at phone size?
2. Text: spelling, size, inside the frame at the first, middle and last frame.
3. Light: direction, contrast, the subject separated from the background.
4. Materials and texture.
5. Finish.

Fixing the finish before the composition wastes rounds.

## Symptoms and fixes

| Symptom | Likely cause | Fix |
| --- | --- | --- |
| Looks like a 3D demo | Black world, flat light | Lit curved backdrop, one key direction |
| Plastic look | Uniform roughness | Noise into roughness and bump, wear, smudges |
| Flat colours washed out | AgX on a cartoon look | Standard view transform |
| Colours do not match the brief | sRGB typed as linear | Convert to linear |
| Coloured subject turned beige | Key light too strong | Lower the key, darken the base colour |
| Thing behind glass is black (Cycles) | Glass shadow | Shadow-ray mix on the glass |
| Milky frame | Haze too thick, glow too strong | Halve the density |
| Labels swim or leave the frame | No camera alignment, orbit too wide | Copy Rotation to camera, tighten the orbit |
| Everything appears at once | No stagger | Stagger 4 to 8 frames in brief order |
| Feels like a slideshow | Static camera | Move the camera every frame, add depth layers |
| Viewport playback slow | Shadows, curve text, heavy blended materials | See viewport-capture.md |

If two rounds of fixes fail, simplify: fewer elements, a closer camera, one light, a shorter move. Tell the creator what you simplified and why.
