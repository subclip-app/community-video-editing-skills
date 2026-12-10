# Shot recipe library

Our own notes on the shot types in the fuckscales Blender kit, grouped the same way so a request maps to a recipe fast. Each entry says what the shot is for, how long it runs at 30 fps, how to build it, the motion beats and the trap that ruins it most often. Swap in the creator's subject and words. These are starting points, not a fixed menu: if nothing fits, use the seven questions in [blender-playbook.md](blender-playbook.md) and borrow the closest structure.

Frame numbers assume 30 fps. In Subclip the shot is recorded from the viewport, so a clip of 4 to 8 seconds is the sweet spot; longer reveals are better split into two shots.

## 1. Objects and forensics

**Labelled hero object.** "Show me the parts of X" (a watch, an engine, a sneaker, a camera). 6 s.
- Build: the subject on a bevelled plinth in front of a curved backdrop. Three to five callouts, each a glowing dot on the surface, a thin line, and a two-line label (bold name, lighter detail). Labels sit on empties that copy the camera's rotation, so they stay square to the lens.
- Motion: slow orbit of about 25 degrees with a small push-in. First dot at about frame 20, its line draws over 12 frames, its label pops as the line lands; each next callout starts about 18 frames later. Everything holds for the last 2 s.
- Trap: a label drifts out of frame at the end of the orbit, or a line floats off the surface. Check the first, middle and last frame.

**X-ray cutaway.** "What is inside a battery, a jet engine, a heart." 6 s.
- Build: the outside is a shell whose material can fade from opaque to clear glass with a bright rim (Layer Weight Facing into emission). The inside is a set of separate parts with their own colours and a little emission. A thin glowing ring or plane is the scan line.
- Motion: opaque for the first second, shell fades to glass over the next second, inner parts brighten as it clears, the scan line travels the length of the body, labels arrive last. Keep a slow drift and a 15 degree orbit throughout.
- Trap: in Cycles the inside goes black behind glass (see the glass fix in the playbook); inner parts poke through the shell. Living creatures need a supplied model for the outside.

**Exploded view.** How a product goes together. 5 s.
- Build: every part a separate object. Store the assembled position, then an offset along one axis, with wider gaps near the middle.
- Motion: assembled for 20 frames, parts separate with a stagger of a few frames (outer parts first) and a slight turn each, small labels on three parts, hold, optional reassemble at the end.
- Trap: parts pass through each other halfway. Look at the midpoint frame.

**Globe with a highlighted region.** "Where is X", a sea lane, a spread. 8 s.
- Build: a smooth sphere with a land texture the creator supplies (or a generated stylised map), a slightly larger atmosphere shell with a soft edge glow, and the region as a mask that drives a coloured outline and fill.
- Motion: the globe turns about 20 degrees, the camera closes in on the region, the outline draws, then the fill brightens, then a label.
- Trap: borders drawn by hand look wrong. Use outline data the creator gives you.

**Product turntable.** A single hero reveal. 6 s.
- Build: the product on a glossy disc, a gradient backdrop, two strip lights as rims.
- Motion: the disc turns 60 to 90 degrees with easing, a small push-in, a light sweep crosses the product in the middle.
- Trap: blown highlights and a back side nobody modelled.

## 2. Archive and history

**Photo with depth.** An archive photo that seems to breathe. 5 s.
- Build: cut the photo into 2 to 4 layers (subject cut-outs plus a cleaned background plate) as image planes at different depths, using emission so the photo is not relit. Fill the hole behind each cut-out first.
- Motion: only the camera moves, a slow dolly with a little sideways drift. Optional floating dust.
- Trap: stretched edges when the move is too big.

**Front page reveal.** "The headline that changed everything." 5 s.
- Build: the page as an image texture with an invented paper name and the exact headline, on a plane with slight thickness and curl, on a wooden desk under a lamp.
- Motion: the page slides in and settles, the camera starts on the masthead and moves down to the headline, focus follows.
- Trap: a real paper's masthead, a misspelled headline, flat paper with no fibre.

**Period TV with footage.** The creator's clip shown "as broadcast at the time". 6 s.
- Build: an old television cabinet with a curved screen. In this workflow the screen can stay a plain glowing panel, and the creator's footage is placed over it in Subclip afterwards with corner pinning or a matched crop, which keeps the footage sharp and editable.
- Motion: a slow push from the room into the screen; the screen flickers on.
- Trap: the screen too dark to read.

**Strategy table.** Plans, battles, heists. 6 s.
- Build: a map texture on a slightly curled sheet, wooden markers and small flags, arrows as curves that draw on, one hanging lamp.
- Motion: the camera lowers and orbits a little; markers slide along their paths; arrows draw in sequence.
- Trap: markers hovering above the map. Snap them to the surface.

**Terrain flyover.** A journey, a border, a valley. 6 s.
- Build: a displaced plane from a height map, low sun, mist that sits in the valleys, a route curve shrink-wrapped to the ground.
- Motion: the camera follows a path low over the ground while the route draws ahead of it.
- Trap: the edge of the terrain shows; mist hides the horizon.

## 3. Case files

**Dossier on a desk.** "The file on X." 6 s.
- Build: a folder with three or four sheets (image textures with the creator's text), a clip, an invented stamp.
- Motion: top-down camera, slow push and a small turn; the top sheet slides away to show the next; the stamp lands last.
- Trap: flipping a page that has objects on it. Slide it instead. Handwriting must be real handwriting, not a typed font.

**Evidence board.** Linking people, places and events. 6 s.
- Build: cork with a bumpy texture, 6 to 9 pinned items as image planes, strings as curves hooked to the pins on both ends.
- Motion: the camera slides along the board; strings draw one after another; a marker circle draws around the key item.
- Trap: strings that detach when things move.

**Light table.** Negatives, scans, transparencies. 5 s.
- Build: a glowing table top, film strips as semi-transparent image planes, a loupe.
- Motion: films slide in one by one, then the loupe moves over the key frame.
- Trap: an over-bright table that washes everything out.

**Figure with floating screens.** An analyst surrounded by data. 6 s.
- Build: a supplied character model or a plain silhouette, glowing panels at three or more depths in front of and behind the figure.
- Motion: orbit and push; panels pop in staggered and drift; one swings to the front near the end.
- Trap: panels that are really a flat overlay. They must move against the figure when the camera moves.

**Shattered glass title card.** Chapter titles. 4 s.
- Build: a glass pane cut into shards of varied size in front of a two-line title (light serif over bold sans).
- Motion: intact for half a second, shards fly outward in slow motion, the title is revealed and pushes in slightly.
- Trap: shards covering the title at the key moment. In Subclip, titles can also be a native title template over the recorded shards.

## 4. Maps and data

**Route on a map.** Journeys, escapes, trade routes. 6 s.
- Build: a paper map on a desk, the route as a curve whose bevel end is animated, a small icon riding the line head.
- Motion: the camera tracks the head of the line; labels pop as the route reaches them.
- Trap: icon and line head out of sync. Drive both from one value.

**Bar chart rise.** Comparing numbers. 5 s.
- Build: bevelled bars with their origin at the base, one accent bar, values on top. For counting numbers, make one text object per shown value and switch visibility by keyframe.
- Motion: bars rise one after another with a slight overshoot; values count with them; small push and orbit.
- Trap: bar heights that do not match the data. Compute them.

**Line graph.** A trend over time. 5 s.
- Build: a smoothed curve from the data points with a bright head, an area fill below, year labels.
- Motion: the line draws across; one annotation pops when the head passes the key point.
- Trap: a jagged line or labels that collide.

**Timeline rail.** Dates and events. 6 s.
- Build: a long glowing rail going into depth, markers along it, a small card above each.
- Motion: the camera dollies along the rail; each card pops as the camera reaches it.
- Trap: cards that pass too fast to read. Allow about 1.5 to 2 s per card.

**People as numbers.** "One in five people." 5 s.
- Build: one simple figure mesh instanced on a grid; a subset in the accent colour; a large number above.
- Motion: figures appear in a wave, the subset lights up, the number pops, the camera pulls back.
- Trap: copies instead of instances make the scene heavy and the viewport slow.

## 5. Brand and type

**Logo reveal.** The creator's own logo or an invented brand. 4 s.
- Build: the logo SVG extruded and bevelled, brushed metal.
- Motion: light fades up from black, a strip light sweeps across the bevel, a tiny push-in.
- Trap: a logo the creator does not own.

**Kinetic quote.** A line or hook, word by word. 5 s.
- Build: one text object per word at slightly different depths, the key word glowing.
- Motion: words appear on the voice timing, the camera drifts so the depth shows, the attribution comes last.
- Trap: depth so large that the sentence is hard to read; a quote given to someone who never said it.

**Lower third.** A name bar over footage. 4 s.
- In this workflow, make lower thirds as native Subclip text or title templates over the recorded shot instead of building them in Blender. They stay editable and need no transparent render.

**Phone screen.** An app shown on a floating phone. 5 s.
- Build: a rounded phone body with a glowing screen. For a real screen recording, Subclip's native 3D device layer (`list_3d_models`, `add_3d_layer`) is the better tool.
- Trap: real brand details on the phone.

**Versus.** A against B. 5 s.
- Build: two subjects on plinths, warm light on one, cool on the other, a glowing divider, a VS mark, one stat each.
- Motion: the divider draws, subjects slide in from their sides, VS lands with an overshoot, stats count up.
- Trap: one side visually heavier than the other.

## 6. Three-second UI widgets

All widgets run 3 s: pop in with overshoot by about frame 15, do one thing, shrink away in the last 8 frames. Clean sans text, one accent colour, thin strokes, two or three layers at slightly different depths. Build each widget in its own collection so you can hide the others while recording one.

- **Fingerprint scan:** arcs with gaps, a scan line that stays inside the card, a ring that fills, a status line that changes on success.
- **Radar sweep:** rings and a crosshair over a dark map, a rotating wedge, blips that flash only when the wedge passes them (compute their angles).
- **Code entry:** six boxes, digits arriving about 7 frames apart, the active box outlined, a flash and a check mark at the end. Centre the digits in both axes.
- **Lock to unlock:** a small shake, the shackle lifts, the ring changes colour, a status label. Change the icon as well as the colour, for colour-blind viewers.
- **Counter:** a big number with a progress bar. Make one text object per value and switch them by keyframe; frame-change handlers are fragile.

## 7. Worlds and metaphors

**City at night.** Scale, economy, "in a city of millions". 6 s.
- Build: blocks of random height, window grids where 30 to 60 percent of windows are lit, streets as thin glowing lines, one district in the accent colour.
- Motion: slow descent and forward drift; the accent district brightens.
- Trap: every window lit, or a repeating pattern.

**Glowing network.** AI, networks, ideas spreading. 5 s.
- Build: nodes in a loose cloud, three or four links per node at most, small pulses that travel along links.
- Motion: the camera drifts through; pulses fire in waves.
- Trap: too dense, everything at the same brightness.

**DNA or another science subject.** 6 s.
- Build: two backbones along a helix, base pairs as short cylinders between them, four soft colours.
- Motion: the helix turns about 90 degrees while the camera tracks along it.
- Trap: the wrong twist direction (DNA turns right-handed) or pairs that miss a strand.

**Domino chain.** Chain reactions. 6 s.
- Build: dominoes along a curve, growing in size, the last one huge. Prefer keyframed falls with a time offset per domino; a physics simulation must be baked to keyframes first.
- Motion: the camera tracks the fall; the last domino falls slowly.
- Trap: an unbaked simulation plays differently each time.

**Money stacks.** Wealth, cost, scale. 5 s.
- Build: one invented banknote design instanced into stacks; heights from the creator's numbers; slight random turns per note.
- Motion: stacks grow from the table; the camera cranes up with the tallest.
- Trap: real currency designs.

## 8. Figures and story beats

- **Astronaut adrift with a menu** (isolation, "game over"): a supplied astronaut model or a silhouette turning slowly on two axes, a retro menu in a pixel font at a different depth, a countdown digit changing. Trap: a stiff figure.
- **Collectible card flip** (introducing a person or item as a card): a thin bevelled card with original art on both sides and a foil sheen from a colour ramp driven by the viewing angle; it spins in, settles, then tilts. Trap: a blank back.
- **Puppet strings** (control, manipulation): a supplied hand model or a silhouette above, a wooden control bar, strings hooked at both ends, a small callout that follows the puppet. Trap: strings that detach.
- **Miniature room** ("inside the life of"): a room box with one wall and the ceiling removed, real props, very shallow depth of field for the tiny look; slow 30 degree orbit, a lamp flicks on. Trap: weak depth of field or an empty room.
- **Tiny figures in a huge set** (scale, being lost): a vast set from repeated modules, small simple figures with torches that stand and look around rather than walk, thin haze so the beams show. Trap: stiff walking.

## Shots that work better natively in Subclip

The kit builds everything in Blender. Here, prefer Subclip's own layers when they do the job better and stay editable: lower thirds, plain titles and captions (text overlays and title templates), phone or laptop screens showing real media (native 3D device layers), flat charts with no depth (HyperFrames layers). Keep Blender for depth, light, glass, materials and real camera moves.
