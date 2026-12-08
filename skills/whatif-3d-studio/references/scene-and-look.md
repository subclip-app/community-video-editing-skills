# Build the scene and look at stills

These sections are copied from the original `whatif_guide.md` by theoardley (MIT), sections 5 and 6, with small changes for Subclip: the timing comes from Subclip's transcript (see [subclip-assembly.md](subclip-assembly.md)), and the kit's sound cues become Subclip audio items. Paths: `kit/` is [kit/](kit/), the worked example is [kit/examples/pond/scene.py](kit/examples/pond/scene.py).

## Build the scene: `story/scene.py` (the main work, 45 to 90 min)

`scene.py` has one function, `build(W, T)`. `W` is the kit (`kit/world.py`), `T` is the timing. It builds the 3D world, animates it on the narration, and returns the camera shots. The pond example ([kit/examples/pond/scene.py](kit/examples/pond/scene.py)) is a complete, working scene: read it fully before writing yours. It shows every technique below.

### The world
- **Units and axes.** Metres, Z up, the lawn at z = 0.
- **The cut face is the plane y = 0.** The camera always stays at y < 0 and looks toward +y. Underground things show only when they touch the cut face (y between 0 and about 0.05) or sit inside an open hole. A pipe meant to be seen in the soil runs at y = 0.02. A tank cut open shows its inside when it starts at y = 0.
- `W.yard()` builds the standard set:
  - the soil block, 30 x 16 x 16 m, cut open at y = 0;
  - the striped lawn;
  - the two-storey house (front wall at y = 9.8, spanning x -5.2 to 6.3);
  - the patio at y 7 to 9.7;
  - the neighbours, the back fence, trees, shrubs, a gnome and pots.

  Keep your build between x -6 and 6, y 0 and 6.
- **Holes.**
  - `W.hole(name, ("box", (sx, sy, sz)), loc=(x, y0, 0), t0, t1)` digs a box hole from the lawn down, opening through the cut face.
  - `("prism", profile, depth)` digs any cross-section, e.g. a stepped pit. A profile is a list of (x, z) points going around the outline, with the top points at z = 1.0 so the cut starts above the lawn.
  - With `t0`/`t1` it's dug on screen, with flying dirt clods and a growing dirt pile: `extra=dict(pile=(x, y), start=0.3, arc=1.3)`.
    - `start` makes frame 1 show a hole already part dug.
    - `arc` is how high the clods fly, in metres. Keep it low, so they visibly come out of the hole and not past the upstairs windows.
- **Organic holes** (ponds, craters, sinkholes, anything natural). A rectangle reads as a man-made pool, so keep box holes for built things (tanks, footings, basements).
  - `OUT = W.blob(cx, cy, rx, ry)` is a natural outline. Put its centre close behind the cut face (`cy` about 0.6), so the cut passes through the deep middle.
  - `W.pit(name, OUT, levels, t0, t1, extra)` digs it, with levels = `[(scale, depth), ...]`, e.g. `[(1.0, -0.04), (0.95, -0.38), (0.72, -0.42), (0.6, -1.3)]` for a plant shelf and a deep middle.
  - `W.pit_shell(name, OUT, levels, thick, mat, inset=)` is a lining (sand, rubber, concrete). `W.pit_liquid(name, OUT, levels, mat, keys, inset=)` is the water: it returns body, level box and shape.
  - `W.pit_cap(name, OUT, z, thick, mat)` is ice or a lid. `W.inside(OUT, scale, n)` gives spread-out points (lilies, plants), `W.outline_points(OUT)` gives the edge (stones), and `W.clip_to(layer, shape)` keeps a cut-face layer inside the water.
  - The example pond uses all of these.
- **Things.**
  - `W.box`, `W.cyl`, `W.sphere` and `W.prism` make shapes. Box and cylinder pivots sit at the bottom by default.
  - `W.pipe(name, points, r, mat, t0, t1)` makes a pipe through 3D points, growing along its path during t0 to t1.
  - `W.instance("asset", loc, scale, rot_z)` places a Poly Haven model. Real sizes: `rock_09` is a 14 cm pebble, so scale it 4 to 10; `rock_moss_set_01` is an 8 m rock garden, so scale it 0.3; `grass_medium_01` is a 5.6 m row of grass clumps; `island_tree_01` and `tree_small_02` are 5 m trees; `garden_gnome` is 0.6 m.
  - `W.lining(name, profile, back, thick, mat, t=)` is a shell lying on a hole's walls: a sand bed, a liner, a concrete shell. `W.inset(profile, d)` shrinks a profile.
  - `W.liquid(name, profile, back, W.M("water"), [(t, surface_z), ...])` fills a container. The level moves between keys, and the cut face shows the water in section.
  - `W.overlay(name, (x0, x1, z0, z1), mat, t0, t1, how, cut=hole)` lays a tinted patch on the cut face: wet soil, groundwater, heat, cold layers. `cut=` keeps it off an open hole.
- **Materials.** `W.M(key)` has:
  - photo materials: soil, grass (with a SNOW factor), plaster, roof, concrete, gravel, pavers, wood, brick, mud, sand, rock, rust, steel;
  - water: water (depth-shaded, with moving caustics and ripples, and an ALGAE factor that turns it murky green), ice (frosted and cracked), flow (water droplets), falls, foam;
  - pipes and fabrics: drainpipe (black corrugated with holes), fabric, fabric_black;
  - plastics and paints: pvc, green_plastic, blue_plastic (textured), glass, trim, black_rubber, tar, copper, red, orange, white, leaf;
  - helpers: arrow, arrow_blue, arrow_red, groundwater, wet, air.

  Make your own with `W.plastic_mat(name, (r, g, b))` (tanks, boxes, pumps), `W.foam_mat(name, (r, g, b))` (sponges, insulation), `W.tex_mat(name, folder, size, tint=)` (any Poly Haven texture in assets/tex) or, for small parts only, `W.flat(name, (r, g, b), ...)`.
- **Gravel.** `W.gravel(name, ((x0, x1), (y0, y1), (z0, z1)), t=)` makes a gravel bed with hundreds of real 3D stones on its cut face and top. Never show gravel as a flat textured box.

### Animation: every line gets an event that lands on its key word
- **Timing.**
  - `T["id"]["start"]` and `T["id"]["end"]` give a line's start and end.
  - `T.word("id", "word")` gives the moment that word is spoken. Key events to words: the liner drops on "sand", the fish arrive on "fish".
  - `T.end` is the video's end.
- **Arrivals.** `W.appear(obj, t, how)` with `pop | grow_z | rise | drop | slide_x | slide_y`. Nothing should just appear; `drop` adds a thud sound by itself. `W.vanish(obj, t, "pop" | "sink")` takes it away. `W.hide_from` / `W.show_from` toggle it.
- **Moves.**
  - `W.move(obj, t0, t1, loc=, rot=, scale=)` glides it.
  - `W.follow(obj, t0, t1, fn, face="xy")` drives it along any path you write as `fn(s) -> (x, y, z)`: swimming fish, a rolling ball, a truck. `face="xy"` keeps it level while it turns; `face=True` also pitches it up and down.
  - `W.level(obj, [(t, fraction)])` raises or lowers anything with its pivot at the bottom (fill, a coat of tar, ice).
- **Explaining forces.** These are the format's signature: white or blue block arrows that push, and water that streams through pipes.
  - `W.arrows(name, [starts], direction, t0, t1)`
  - `W.flow(name, points, t0, t1, n, size)` streams droplets stretched along their path. For a pour, use 10+ drops of size 0.025 to 0.04. For air, use `mat="air"`.
- **Effects.**
  - `W.bubbles`, `W.swarm` (insects, bacteria), `W.rain`, `W.chunks` (a cave-in).
  - `W.key_value(material_or_world, node, [(t, value)])` animates a factor: `W.M("water")` "ALGAE", `W.M("grass")` "SNOW", the world's "SKY" brightness.
- **Sound.** `W.sfx(kind, t, vol, dur)` with dig, thud, pop, splash, pour, bubble, whoosh, click, hum and chime. Use 5 to 15 cues; digging adds its own. `build.py` writes them to `story/sfx.json`; in Subclip each cue becomes a short audio item at its time (see subclip-assembly.md). The original synthesized these sounds in code.

### Camera: cut every 1.5 to 2.5 s, always moving
- `W.view(kind, F, t0, t1, push=0.1, slide=0.4)` is one shot around a focus point `F`, gliding in by `push` and sideways by `slide`. The kinds:
  - **wide:** the house, lawn and section, the classic frame;
  - **section:** the cut face head-on;
  - **close:** near the action;
  - **left / right:** three-quarter views;
  - **high:** looking down into the hole;
  - **house:** lawn level, looking at the house and sky.
- Return a list of shots that covers 0 to `T.end` with no gaps. Give each line 1 to 3 shots, new framing on each new action, and alternate the slide direction. Most shots should show the lawn edge with the section below and the house above. Close shots are for details.
- **The first shot** is `wide`, with the dig (`start=0.35`) already throwing dirt in frame 1. Put the dirt pile in frame (`pile=(x, y)` within about 4 m of the hole), so the clods fly out of the hole and onto it.
- **The last shot** starts on "Congratulations". Make it a push-in on the finished thing that ends within 1 to 2 s of the last word: the video ends 1.0 s after the voice.

### Look rules: what blind raters called "cheap" in earlier runs (all are fixable)
1. **Anything bigger than a hand needs a real material:** a photo texture, `plastic_mat`, `foam_mat` or water. A flat colour on a tank, a box, a slab or a pipe is the most common reason a run failed.
2. **Water is always `W.M("water")`, inside `W.liquid` or `W.pit_liquid`** (they keep it inside its hole and behind the cut face). A free water plane pokes through the section, and raters count that as a fault. Puddles on the lawn are a darker, glossier patch of grass, not glass discs. Never show water as an opaque grey or white slab. Show muddy water with the ALGAE factor or a brown `W.tex_mat` on a liquid, not a flat colour.
3. **Streams are `W.flow` droplets, never white balls.** Bubbles stay small (`W.bubbles`, 2 to 4 cm).
4. **Don't tint the whole soil block** (blue for groundwater, dark for wet). Use `W.overlay` on a band, with a clear top edge (the water table) and arrows. Most of the photo soil stays visible.
5. **Debris and stones are irregular:** `W.instance("rock_09", ...)` at scale 3 to 8, `W.gravel`, or the dig's clods. No smooth pills, cubes or spheres standing in for leaves or droppings: if you can't make it look real, show it with arrows and a word instead.
6. **Animals and people only if they hold up at full size.**
   - Give each one its own lane, so no two ever touch, and keep them level with `face="xy"`.
   - Build fins and tails into the body mesh as shaped triangles, like the koi in the example. Never stick thin boxes or planes on as fins: they render as opaque squares, and raters count that as a fault.
7. **Keep the key detail out of the caption band.** Captions sit at 52% of the height, so frame each shot with the subject above or below that line.
8. **Natural things get natural shapes:** a pond is a `W.blob` pit with sloped shelves and stones on its edge, not a rectangle.
   - Lily pads and leaves get the notch, a leaf texture and a random turn each.
   - Water stays subtle: faint caustics, murk you can see into, and particles only inside the water volume. Keep a swarm's radius smaller than the water it sits in.
9. **Frame 1 is the thumbnail.** Start the dig well along (`start=0.5`), and scatter loose clods (small `W.sphere(..., "soil", noise=0.7)`) on the pit floor until the first lining goes in. A smooth, empty pit reads as a clay dish.
10. **Everything connects.** Every pipe ends in something: a tank wall (add a short collar, `W.cyl`, where it enters), a pump, a pit or the open air above the lawn. Never end a pipe in mid-soil. Every lid has a riser down to its tank. Raters take 2 points off for each floating or unconnected part.
11. **Rain and effects stay above ground and behind the cut face.** `W.rain` already does this; keep your own particles at y > 0.3 when they fall from the sky.

## Look at stills before rendering anything long (loop until right)

```
BLENDER -b --factory-startup --python kit/build.py -- story --stills 0.5,4,9,15,22,30,38,46,55,63,70
```
Look at every still (open each JPG, or tile them into one sheet if the computer has Pillow). Check every tile:
- [ ] The main subject is big enough to read on a phone, and the section (cut face) is visible in most frames.
- [ ] Nothing important is hidden inside the soil (y > 0.05 underground is invisible unless a hole is open there).
- [ ] No grey or pink untextured objects, nothing floating or sinking through something else, no flickering stripes where two surfaces overlap (move one by 1 to 2 cm).
- [ ] The water reads as water and the arrows point the right way.
- [ ] It looks as real as a game render: photo textures, soft light, contact shadows. A toy look fails.

Fix `scene.py`, render the stills again, and repeat. When it's right, run a fast half-size preview (`--preview`) to check the motion. Use 5 to 10 stills at different times; a full-size still takes 2 to 5 s.

### The two-line smoke test
`story_test/timing.json`:
```json
{"voice_end": 4.0, "engine": "test", "lines": [{"i": 0, "id": "a", "text": "test", "start": 0, "end": 4, "words": []}]}
```
`story_test/scene.py`:
```python
def build(W, T):
    W.yard(); W.hole("pit", ("box", (4, 3, 1.5)), loc=(0, 0, 0))
    return [W.view("wide", (0, 1.2, -0.5), 0, T.end)]
```


Save these as `story_test/timing.json` and `story_test/scene.py` (they are also in [kit/examples/smoke/](kit/examples/smoke/)), then run:

```
BLENDER -b --factory-startup --python kit/build.py -- story_test --stills 0.5
```

One JPG of the yard should appear in `story_test/stills/`. Open it. If it fails, the assets are usually missing or in the wrong folder: see [blender-kit-setup.md](blender-kit-setup.md).
