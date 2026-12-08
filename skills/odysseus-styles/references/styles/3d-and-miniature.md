# 3D and miniature

97 styles. Each style lists its look, its signature move, what makes it this style, its video recipe and story shape, and its own negative prompt. Add the shared negative from `references/image-prompt.md` to every negative.

## Section rules

- Shape language: forms are modelled, not painted; construction is plausible from behind
- Line and edges: bevels, seams and thickness are real for the material at this scale
- Viewpoint: lens matches the scale: macro depth for miniatures, calm product lens otherwise
- Material: physically true roughness, translucency, fibre and fingerprints; contact shadows everywhere
- Colour: material colour under one soft key, a cooler fill and a small rim only if needed
- Keep out: floating parts, melted geometry, noisy render, uniform gloss, wrong scale dust, infinite blur, untextured grey, flat illustration

## Digital, retro and technical

Group rules. Palette: device or engine colour limits. Staging: simple scene built by that technique. Details that prove it: voxels, wireframe, dither or scan structure exact. Keep out: mixed techniques, smooth upscaling.

### Low-Poly `low-poly`
- Look: visible faceted polygon planes, simplified geometric anatomy, angular hair masses, matte color, geometric environments
- Palette: flat-shaded color per facet, soft atmospheric light
- Best for: games, isometric scenes, minimal 3D
- Avoid: smooth subdivision, high-poly detail
- Signature move: facets flip colour as a fox turns its head
- What makes it this style: flat-shaded planes, angular, few hues
- Recipe: `lowpolygame` (code). Story: `loop`
- Negative: smooth skin, outlines, smooth subdivision, high-poly detail, mixed techniques, smooth upscaling, smooth gradients, anti-aliasing, mixed pixel sizes, modern shaders, smooth surfaces, modern lighting, floating parts, melted geometry, noisy render, uniform gloss, wrong scale dust, infinite blur, untextured grey, flat illustration

### Voxel `voxel`
- Look: small cubic forms, block-built scenery, soft global light, miniature scale
- Palette: bright clean block color, ambient occlusion
- Best for: game worlds, crafting aesthetics
- Avoid: curves, realism
- Signature move: cubes drop in and a small house lights its window
- What makes it this style: blocks, soft bounce, tilt blur
- Recipe: `lowpolygame` (code). Story: `loop`
- Negative: curves, fine texture, realism, mixed techniques, smooth upscaling, smooth gradients, anti-aliasing, mixed pixel sizes, modern shaders, smooth surfaces, modern lighting, floating parts, melted geometry, noisy render, uniform gloss, wrong scale dust, infinite blur, untextured grey, flat illustration

### Pixel Art `pixel-art`
- Look: carefully clustered pixels, limited palette, dithering, layered parallax, tiny expressive sprites
- Palette: limited indexed palette, sunset gradients via dithering
- Editing: Creative and handmade
- Best for: retro games, cozy loops, nostalgia
- Avoid: anti-aliasing blur, smooth gradients
- Signature move: a sprite breathes on two frames while three skies slide
- What makes it this style: clustered pixels, dither, small palette
- Recipe: `pixel` (code). Story: `loop`
- Negative: anti-aliased blur, anti-aliasing blur, smooth gradients, mixed techniques, smooth upscaling, anti-aliasing, mixed pixel sizes, modern shaders, half pixels, smooth rotation, floating parts, melted geometry, noisy render, uniform gloss, wrong scale dust, infinite blur, untextured grey, flat illustration

### Vector / Flash Animation `vector-flash-animation`
- Look: crisp scalable shapes, symbol-based joints, flat gradients, clean outlines
- Palette: flat bright color, simple gradients
- Best for: web cartoons, explainers
- Avoid: painterly texture
- Signature move: a symbol arm swings on its pivot and eases past
- What makes it this style: clean shapes, joints, gradient
- Recipe: `flat` (code). Story: `loop`
- Negative: hand texture, boil, painterly texture, mixed techniques, smooth upscaling, photographic texture, mixed icon sets, extra fingers, stock clip art look, random gradients, text, stock office people, everything moving at once, floating parts, melted geometry, noisy render, uniform gloss, wrong scale dust, infinite blur, untextured grey, flat illustration

### Flat Corporate Vector `flat-corporate-vector`
- Look: flat geometric figures, oversized limbs, tiny heads, no outlines, simple gradients, abstract plants
- Palette: brand blues, coral, purple, mint, flat light
- Best for: apps, websites, explainers
- Avoid: texture, realism, heavy shading
- Signature move: a tiny-headed figure strides and the next block colour follows
- What makes it this style: long limbs, no outline, few hues
- Recipe: `flat` (code). Story: `loop`
- Negative: faces detailed, realism, texture, heavy shading, mixed techniques, smooth upscaling, photographic texture, mixed icon sets, extra fingers, stock clip art look, random gradients, text, stock office people, everything moving at once, floating parts, melted geometry, noisy render, uniform gloss, wrong scale dust, infinite blur, untextured grey, flat illustration

### Isometric Illustration `isometric-illustration`
- Look: isometric 30° projection, clean geometric buildings, tiny figures, diorama cutaways
- Palette: bright clean pastels, soft shadows
- Best for: infographics, city builders, tech
- Avoid: perspective distortion
- Signature move: a street lifts tile by tile and a van loops it
- What makes it this style: thirty-degree view, tiny people
- Recipe: `iso` (code). Story: `loop`
- Negative: perspective, perspective distortion, mixed techniques, smooth upscaling, perspective convergence, random angles, depth blur, off-axis parts, floating parts, melted geometry, noisy render, uniform gloss, wrong scale dust, infinite blur, untextured grey, flat illustration

### Motion Comic `motion-comic`
- Look: panel-like framing, selective parallax, inked figures, restrained camera drift, print texture
- Palette: comic-print color, halftone shadows
- Best for: comic adaptations, trailers
- Avoid: full animation, smooth CGI
- Signature move: ink layers drift apart and the panel pushes in
- What makes it this style: parallax, panel frame, held pose
- Recipe: `comic` (code). Story: `loop`
- Negative: full animation, smooth cgi, mixed techniques, smooth upscaling, gibberish balloons, muddy panels, same face on all people, 3d render, over-rendered skin, mouth flapping over still art, floating parts, melted geometry, noisy render, uniform gloss, wrong scale dust, infinite blur, untextured grey, flat illustration

### Machinima / Real-Time Engine `machinima-real-time-engine`
- Look: engine-rendered environments, virtual cinematography, avatar gesture, real-time lighting
- Palette: game-engine color, volumetric fog, bloom
- Best for: game stories, virtual production
- Avoid: HUD, UI elements
- Signature move: an avatar crosses, glances too long, and the camera glides
- What makes it this style: game shading, loop idle
- Recipe: `gameplay` (model). Story: `loop`
- Negative: film grain, known game, hud, ui elements, mixed techniques, smooth upscaling, film poster, real game character, nonsense hud, mixed resolutions, unreadable numbers, film camera, real game assets, floating parts, melted geometry, noisy render, uniform gloss, wrong scale dust, infinite blur, untextured grey, flat illustration

### Synthwave / Retrowave `synthwave-retrowave`
- Look: neon grid floors, chrome text-free shapes, wireframe mountains, palm silhouettes, sunset stripes
- Palette: hot magenta, cyan, purple, sunset orange, neon glow
- Editing: Look and era
- Best for: music, 80s nostalgia, retro tech
- Avoid: daylight, naturals
- Signature move: a car rides the grid into a sliced sun
- What makes it this style: neon grid, wire hills, chrome
- Recipe: `wave` (code). Story: `loop`
- Negative: daylight, texture, naturals, mixed techniques, smooth upscaling, generic collage, random neon, too many symbols, text, mixed aesthetics, glossy stock photo, mixed palettes, modern phones, floating parts, melted geometry, noisy render, uniform gloss, wrong scale dust, infinite blur, untextured grey, flat illustration

### Vaporwave `vaporwave`
- Look: classical statues, retro computer windows, glitches, checkerboard floors, surreal juxtaposition
- Palette: pastel pink, teal, lavender, gradient skies
- Editing: Look and era
- Best for: surreal edits, aesthetic posts
- Avoid: gritty realism
- Signature move: a bust rotates as windows open behind it
- What makes it this style: checker floor, pink-teal, glitch
- Recipe: `wave` (code). Story: `loop`
- Negative: realism, brand, gritty realism, mixed techniques, smooth upscaling, generic collage, random neon, too many symbols, text, mixed aesthetics, glossy stock photo, mixed palettes, modern phones, floating parts, melted geometry, noisy render, uniform gloss, wrong scale dust, infinite blur, untextured grey, flat illustration

### Y2K Chrome / Futurism `y2k-chrome-futurism`
- Look: liquid chrome, bubbly blobs, translucent plastics, lens flares, futuristic UI shapes
- Palette: iridescent silver, icy blue, lime, pink
- Best for: fashion, music, tech nostalgia
- Avoid: matte naturals
- Signature move: a chrome blob stretches and snaps to a star
- What makes it this style: liquid metal, flare, clear plastic
- Recipe: `retroui` (code). Story: `loop`
- Negative: matte, earthy, matte naturals, mixed techniques, smooth upscaling, real brands, lorem ipsum, broken windows, random icons, tiny text, modern parts in old screens, modern icons, smooth cards, floating parts, melted geometry, noisy render, uniform gloss, wrong scale dust, infinite blur, untextured grey, flat illustration

### Cyberpunk Neon `cyberpunk-neon`
- Look: dense vertical cities, holographic signs, rain-slick streets, cybernetic detail
- Palette: neon magenta and cyan against deep blue-black, wet reflections
- Light: Colour of light
- Best for: sci-fi noir, night cities
- Avoid: daylight pastoral
- Signature move: rain falls through a hologram and the crowd walks under
- What makes it this style: stacked signs blank, wet neon
- Recipe: `punk` (model). Story: `loop`
- Negative: sunlit, clean street, daylight pastoral, mixed techniques, smooth upscaling, generic collage, random neon, too many symbols, text, mixed aesthetics, glossy stock photo, random gears, floating parts, melted geometry, noisy render, uniform gloss, wrong scale dust, infinite blur, untextured grey, flat illustration

## Rendered looks

Group rules. Palette: material-led palette, studio or sky light. Staging: one hero form, clean ground, clear contact. Details that prove it: roughness, bevel, bounce light, depth. Keep out: random neon, floating debris, noise.

### Claymorphism `claymorphism`
- Look: Puffy soft plastic objects and pastel shadows
- Signature move: a puffy button sinks and springs
- What makes it this style: soft plastic, double shadow, pastel
- Recipe: `toon3d` (model). Story: `loop`
- Negative: sharp edge, random neon, floating debris, noise, uncanny skin, dead eyes, existing characters, noisy background, harsh shadow, realistic skin, motion blur on toys, floating parts, melted geometry, noisy render, uniform gloss, wrong scale dust, infinite blur, untextured grey, flat illustration

### Thick glass 3D `thick-glass-3d`
- Look: 3D render of thick clear glass shapes, chunky layered letterforms or blocks, strong refraction bending the colours behind, bright rim highlights on edges, caustic light patterns on the floor, soft pastel gradient backdrop
- Signature move: a thick letterform turns and bends the colour behind it
- What makes it this style: refraction, rim, caustic
- Recipe: `cg` (model). Story: `loop`
- Negative: matte, random neon, floating debris, noise, gore, wrong anatomy, toy look unless named, garbled labels, extra parts, plastic float, constant orbit, floating parts, melted geometry, noisy render, uniform gloss, wrong scale dust, infinite blur, untextured grey, flat illustration

### Isometric room `isometric-room`
- Look: Cutaway miniature room on clean field
- Signature move: the wall lifts off and the lamp clicks on
- What makes it this style: cutaway, small props, plain field
- Recipe: `iso` (code). Story: `loop`
- Negative: full house, random neon, floating debris, noise, perspective convergence, random angles, depth blur, perspective, off-axis parts, floating parts, melted geometry, noisy render, uniform gloss, wrong scale dust, infinite blur, untextured grey, flat illustration

### Floating island `floating-island`
- Look: Tiny complete world suspended in air
- Signature move: an island bobs and its waterfall leaves the edge
- What makes it this style: tiny world, underside rock
- Recipe: `toon3d` (model). Story: `loop`
- Negative: ground plane, random neon, floating debris, noise, uncanny skin, dead eyes, existing characters, noisy background, harsh shadow, realistic skin, motion blur on toys, floating parts, melted geometry, noisy render, uniform gloss, wrong scale dust, infinite blur, untextured grey, flat illustration

### Papercraft render `papercraft-render`
- Look: Folded paper forms with creases
- Signature move: a sheet folds along creases into a whale
- What makes it this style: paper fibre, fold, tabs
- Recipe: `papercut` (code). Story: `loop`
- Negative: gloss, random neon, floating debris, noise, smooth vector look, shadows in different directions, crowded scraps, digital glow, glossy 3d, floating shadows, floating parts, melted geometry, noisy render, uniform gloss, wrong scale dust, infinite blur, untextured grey, flat illustration

### Knitted 3D `knitted-3d`
- Look: 3D render of knitted characters, visible yarn loops and stitches, soft fuzzy fibre halo, wool in warm red, cream and mustard, rounded plush forms, soft studio light, shallow depth, cosy toy scale
- Signature move: loops stretch as a knitted bear waves
- What makes it this style: yarn loops, fuzz
- Recipe: `fiber` (model). Story: `loop`
- Negative: plastic, random neon, floating debris, noise, cg smoothness, human scale depth of field, perfect symmetry, melted edges, floating pieces, plastic smoothness, realistic water, floating parts, melted geometry, noisy render, uniform gloss, wrong scale dust, infinite blur, untextured grey, flat illustration

### Wood toy 3D `wood-toy-3d`
- Look: 3D render of simple carved wooden toy animals, smooth rounded edges, visible wood grain in beech and walnut, painted dots for eyes, soft daylight, plain pale backdrop, chunky block shapes on a tabletop
- Signature move: a carved elephant rolls over a book
- What makes it this style: grain, rounded edge
- Recipe: `toon3d` (model). Story: `loop`
- Negative: fur, random neon, floating debris, noise, uncanny skin, dead eyes, existing characters, noisy background, harsh shadow, realistic skin, motion blur on toys, floating parts, melted geometry, noisy render, uniform gloss, wrong scale dust, infinite blur, untextured grey, flat illustration

### Porcelain figurine `porcelain-figurine`
- Look: Glossy ceramic scene and soft shadow
- Signature move: a porcelain deer turns and a highlight slides
- What makes it this style: gloss, soft shadow, hairline
- Recipe: `toon3d` (model). Story: `loop`
- Negative: rough clay, random neon, floating debris, noise, uncanny skin, dead eyes, existing characters, noisy background, harsh shadow, realistic skin, motion blur on toys, floating parts, melted geometry, noisy render, uniform gloss, wrong scale dust, infinite blur, untextured grey, flat illustration

### Gold statue render `gold-statue-render`
- Look: 3D render of a polished gold statue figure, mirror-like metallic surface with warm reflections, dark museum gallery background, single spotlight, glints on curves, black plinth, deep shadow around
- Signature move: light climbs a gold figure in the dark
- What makes it this style: polish, reflections
- Recipe: `cg` (model). Story: `loop`
- Negative: colour, random neon, floating debris, noise, gore, wrong anatomy, toy look unless named, garbled labels, extra parts, plastic float, constant orbit, floating parts, melted geometry, noisy render, uniform gloss, wrong scale dust, infinite blur, untextured grey, flat illustration

### Marble statue render `marble-statue-render`
- Look: White carved figure with soft light
- Signature move: a shadow passes over marble and the lips seem to part
- What makes it this style: white stone, soft subsurface
- Recipe: `cg` (model). Story: `loop`
- Negative: gold, paint, random neon, floating debris, noise, gore, wrong anatomy, toy look unless named, garbled labels, extra parts, plastic float, constant orbit, floating parts, melted geometry, noisy render, uniform gloss, wrong scale dust, infinite blur, untextured grey, flat illustration

### Balloon animal 3D `balloon-animal-3d`
- Look: 3D render of twisted balloon animal forms, glossy mirror-like silver or candy-coloured skin, tight knots and bulging segments, sharp reflections of a studio, clean white or pastel floor
- Signature move: a silver dog twists itself up and floats
- What makes it this style: taut knots, mirror
- Recipe: `toon3d` (model). Story: `loop`
- Negative: matte, random neon, floating debris, noise, uncanny skin, dead eyes, existing characters, noisy background, harsh shadow, realistic skin, motion blur on toys, floating parts, melted geometry, noisy render, uniform gloss, wrong scale dust, infinite blur, untextured grey, flat illustration

### Jelly 3D `jelly-3d`
- Look: 3D render of a transparent jelly dome, glossy wobbly surface with subsurface glow, bright specular gleams, a cherry suspended inside, red or green translucent colour, soft shadow on a white plate
- Signature move: a jelly dome drops, wobbles, holds a cherry
- What makes it this style: clear, jiggle, gleam
- Recipe: `toon3d` (model). Story: `loop`
- Negative: rigid, random neon, floating debris, noise, uncanny skin, dead eyes, existing characters, noisy background, harsh shadow, realistic skin, motion blur on toys, floating parts, melted geometry, noisy render, uniform gloss, wrong scale dust, infinite blur, untextured grey, flat illustration

### Candy 3D `candy-3d`
- Look: Sugary glossy landscape and spheres
- Signature move: sugar falls on gummy hills
- What makes it this style: gloss, crystals, hot hues
- Recipe: `toon3d` (model). Story: `loop`
- Negative: grey, random neon, floating debris, noise, uncanny skin, dead eyes, existing characters, noisy background, harsh shadow, realistic skin, motion blur on toys, floating parts, melted geometry, noisy render, uniform gloss, wrong scale dust, infinite blur, untextured grey, flat illustration

### Fur 3D `fur-3d`
- Look: 3D render of a dense groomed fur creature, thousands of soft strands in bright pink, teal or orange, fluffy rounded body, big glossy eyes, soft studio light catching fibre tips, plain colour backdrop
- Signature move: fur ruffles in a wave as it sneezes
- What makes it this style: dense strands, bright
- Recipe: `cg` (model). Story: `loop`
- Negative: bald smooth, random neon, floating debris, noise, gore, wrong anatomy, toy look unless named, garbled labels, extra parts, plastic float, constant orbit, floating parts, melted geometry, noisy render, uniform gloss, wrong scale dust, infinite blur, untextured grey, flat illustration

### Cloth simulation `cloth-simulation`
- Look: 3D cloth simulation render, a sheet of fabric draped over an invisible form, realistic folds and weight, soft satin or cotton texture, neutral grey studio, single soft key light, clean shadows
- Signature move: a sheet falls and finds a chair nobody sees
- What makes it this style: folds, weight
- Recipe: `simulation` (code). Story: `loop`
- Negative: stiff, random neon, floating debris, noise, wrong equations, random symbols, decorative grid, lens flare, colours without a legend, floating parts, melted geometry, noisy render, uniform gloss, wrong scale dust, infinite blur, untextured grey, flat illustration

### Destruction simulation `destruction-simulation`
- Look: 3D destruction simulation still, an object shattering into chunks, fine dust clouds and small secondary debris, frozen mid-break, dramatic side light, grey studio floor, sharp fracture edges
- Signature move: a vase meets the floor and dust outruns it
- What makes it this style: chunks, secondary debris
- Recipe: `simulation` (code). Story: `loop`
- Negative: clean cut, random neon, floating debris, noise, wrong equations, random symbols, decorative grid, lens flare, colours without a legend, floating parts, melted geometry, noisy render, uniform gloss, wrong scale dust, infinite blur, untextured grey, flat illustration

### Particle assembly `particle-assembly`
- Look: 3D render of glowing particle points swirling and gathering into an object such as a horse, thousands of tiny cyan and gold dots, dark background, faint trails, partial form half assembled
- Signature move: dots swirl, hesitate, and are a horse
- What makes it this style: glow points, dark
- Recipe: `simulation` (code). Story: `loop`
- Negative: solid start, random neon, floating debris, noise, wrong equations, random symbols, decorative grid, lens flare, colours without a legend, floating parts, melted geometry, noisy render, uniform gloss, wrong scale dust, infinite blur, untextured grey, flat illustration

### Wireframe 3D `wireframe-3d`
- Look: Glowing mesh exposing structure
- Signature move: edges draw and the form turns in lines
- What makes it this style: mesh glow, hidden none
- Recipe: `hud` (code). Story: `loop`
- Negative: shading, random neon, floating debris, noise, real brands, lorem ipsum, broken windows, random icons, tiny text, modern parts in old screens, meaningless numbers, full-screen clutter, floating parts, melted geometry, noisy render, uniform gloss, wrong scale dust, infinite blur, untextured grey, flat illustration

### Clay render `clay-render`
- Look: 3D clay render, neutral matte grey material with no textures, visible soft sculpt marks, single soft lamp from above, ambient occlusion in creases, plain grey backdrop, turntable view of a head or object
- Signature move: a grey head spins under one soft lamp
- What makes it this style: matte, sculpt marks
- Recipe: `toon3d` (model). Story: `loop`
- Negative: colour, random neon, floating debris, noise, uncanny skin, dead eyes, existing characters, noisy background, harsh shadow, realistic skin, motion blur on toys, floating parts, melted geometry, noisy render, uniform gloss, wrong scale dust, infinite blur, untextured grey, flat illustration

### Normal-map view `normal-map-view`
- Look: 3D normal-map pass render, surfaces coloured by direction in blue-violet, pink and mint green, flat unlit look, smooth gradients across curved forms, black background, technical viewport framing
- Signature move: light does not move but blue-violet slides over the form
- What makes it this style: normal colours
- Recipe: `sensor` (code). Story: `loop`
- Negative: realistic light, random neon, floating debris, noise, random rainbow, decorative glow, ordinary photo with a tint, film grain on clean data, floating parts, melted geometry, noisy render, uniform gloss, wrong scale dust, infinite blur, untextured grey, flat illustration

### Depth pass `depth-pass`
- Look: 3D depth-pass render, scene shown as greyscale distance, near objects white and far objects black, smooth gradient tones, no texture or colour, flat technical image, clear silhouette layering
- Signature move: white comes forward, black stays far
- What makes it this style: depth greys
- Recipe: `sensor` (code). Story: `loop`
- Negative: texture, random neon, floating debris, noise, random rainbow, decorative glow, ordinary photo with a tint, film grain on clean data, floating parts, melted geometry, noisy render, uniform gloss, wrong scale dust, infinite blur, untextured grey, flat illustration

### Painterly shader `painterly-shader`
- Look: 3D render with a painterly shader, forms covered in directional brushstroke dabs that follow the surface, oil-paint colours, soft edges, warm light, a turning apple or still life, canvas texture
- Signature move: strokes slide over a turning apple
- What makes it this style: directional dabs
- Recipe: `hybrid` (model). Story: `loop`
- Negative: crisp texture, random neon, floating debris, noise, off-model face, extra fingers, muddy line, 3d plastic skin, existing characters, text, smooth plastic, floating parts, melted geometry, noisy render, uniform gloss, wrong scale dust, infinite blur, untextured grey, flat illustration

### Ink shader `ink-shader`
- Look: 3D line art with spotted black shadow
- Signature move: ink pools in the shadow side as it turns
- What makes it this style: brush line, spot black
- Recipe: `hybrid` (model). Story: `loop`
- Negative: soft shade, random neon, floating debris, noise, off-model face, extra fingers, muddy line, 3d plastic skin, existing characters, text, smooth plastic, floating parts, melted geometry, noisy render, uniform gloss, wrong scale dust, infinite blur, untextured grey, flat illustration

### Halftone shader `halftone-shader`
- Look: 3D form shaded by comic dots
- Signature move: dots grow where light leaves
- What makes it this style: dot shade, flat hue
- Recipe: `hybrid` (model). Story: `loop`
- Negative: gradients, random neon, floating debris, noise, off-model face, extra fingers, muddy line, 3d plastic skin, existing characters, text, smooth plastic, floating parts, melted geometry, noisy render, uniform gloss, wrong scale dust, infinite blur, untextured grey, flat illustration

### X-ray 3D `x-ray-3d`
- Look: 3D x-ray render, translucent outer shell revealing glowing inner layers, gears or organs lit in cyan and orange, fresnel edge glow, dark background, layered transparency
- Signature move: the shell fades and a glowing heart of gears beats
- What makes it this style: layered glow
- Recipe: `sensor` (code). Story: `loop`
- Negative: opaque, random neon, floating debris, noise, random rainbow, decorative glow, ordinary photo with a tint, film grain on clean data, floating parts, melted geometry, noisy render, uniform gloss, wrong scale dust, infinite blur, untextured grey, flat illustration

### Stylized avatar `stylized-avatar`
- Look: Large eyes, smooth skin and clean outfit
- Signature move: an avatar tilts, blinks, changes jacket
- What makes it this style: big eyes, smooth, clean
- Recipe: `cg` (model). Story: `loop`
- Negative: known avatar, random neon, floating debris, noise, gore, wrong anatomy, toy look unless named, garbled labels, extra parts, plastic float, constant orbit, floating parts, melted geometry, noisy render, uniform gloss, wrong scale dust, infinite blur, untextured grey, flat illustration

### Metaverse lobby `metaverse-lobby`
- Look: Plastic avatars and bright social space
- Signature move: avatars hop in and wave in a bright hall
- What makes it this style: plastic, floating panels blank
- Recipe: `gameplay` (model). Story: `loop`
- Negative: real brand, random neon, floating debris, noise, film poster, real game character, nonsense hud, mixed resolutions, unreadable numbers, film camera, real game assets, floating parts, melted geometry, noisy render, uniform gloss, wrong scale dust, infinite blur, untextured grey, flat illustration

### CAD render `cad-render`
- Look: CAD engineering render, grey shaded mechanical part with crisp black edge lines, dimension arrows and measurements, plain white or light grey background, isometric view, no texture, precise geometry
- Signature move: a part rotates and its sizes pull out
- What makes it this style: grey, edges, marks
- Recipe: `exploded` (code). Story: `loop`
- Negative: material, random neon, floating debris, noise, perspective drift, floating wrong parts, melted geometry, nonsense text, painterly shading, parts passing through each other, non-stop orbit, floating parts, noisy render, uniform gloss, wrong scale dust, infinite blur, untextured grey, flat illustration

### Archviz `archviz`
- Look: Photoreal unbuilt room with natural light
- Signature move: sun crosses an empty room and the curtain lifts
- What makes it this style: natural bounce, real materials
- Recipe: `building` (model). Story: `loop`
- Negative: people crowd, random neon, floating debris, noise, extra floors, repeated broken windows, leaning walls, mixed periods, empty game render, drone angle unless needed, impossible flying through walls, changing columns, floating parts, melted geometry, noisy render, uniform gloss, wrong scale dust, infinite blur, untextured grey, flat illustration

### Medical CGI `medical-cgi`
- Look: medical CGI render, translucent body with glowing organs and a lit pathway, calm blue and teal palette with a warm highlight, soft volumetric light, clean dark background, educational clarity
- Signature move: a pathway lights through a clear body
- What makes it this style: translucent, calm
- Recipe: `medical` (model). Story: `loop`
- Negative: gore, random neon, floating debris, noise, wrong anatomy, toy look unless named, garbled labels, extra parts, sparkling magic, floating parts, melted geometry, noisy render, uniform gloss, wrong scale dust, infinite blur, untextured grey, flat illustration

### Molecular ribbon `molecular-ribbon`
- Look: molecular ribbon render of a protein, coiled helices and flat arrow sheets in rainbow or pastel colours, smooth glossy tubes, soft studio light, white or dark background, scientific structure view
- Signature move: a helix uncoils and locks to its fit
- What makes it this style: ribbons, colours
- Recipe: `medical` (model). Story: `loop`
- Negative: balls only, random neon, floating debris, noise, gore, wrong anatomy, toy look unless named, garbled labels, extra parts, sparkling magic, floating parts, melted geometry, noisy render, uniform gloss, wrong scale dust, infinite blur, untextured grey, flat illustration

### VFX breakdown `vfx-breakdown`
- Look: VFX breakdown frame, the same shot shown side by side as raw plate, grey wireframe mesh, lighting pass and final composite, split panels with labels, film production look
- Signature move: wipe: plate, mesh, light, final
- What makes it this style: side by side
- Recipe: `exploded` (code). Story: `loop`
- Negative: one stage, random neon, floating debris, noise, perspective drift, floating wrong parts, melted geometry, nonsense text, painterly shading, parts passing through each other, non-stop orbit, floating parts, noisy render, uniform gloss, wrong scale dust, infinite blur, untextured grey, flat illustration

### Motion capture view `motion-capture-view`
- Look: Marker suit beside simple character
- Signature move: dots jump and the puppet jumps with them
- What makes it this style: marker suit, grid floor
- Recipe: `sensor` (code). Story: `loop`
- Negative: real actor face, random neon, floating debris, noise, random rainbow, decorative glow, ordinary photo with a tint, film grain on clean data, floating parts, melted geometry, noisy render, uniform gloss, wrong scale dust, infinite blur, untextured grey, flat illustration

### 1990s CGI `1990s-cgi`
- Look: 1990s computer graphics render, shiny plastic spheres and chrome balls on a black and white checkerboard floor, raw ray-traced hard shadows and reflections, flat blue sky gradient, aliased edges
- Signature move: a mirror ball rolls over checks with hard shadows
- What makes it this style: raw rays, plastic
- Recipe: `cg` (model). Story: `loop`
- Negative: soft light, random neon, floating debris, noise, gore, wrong anatomy, toy look unless named, garbled labels, extra parts, plastic float, constant orbit, floating parts, melted geometry, noisy render, uniform gloss, wrong scale dust, infinite blur, untextured grey, flat illustration

### Early 2000s CG cartoon `early-2000s-cg-cartoon`
- Look: early-2000s CG cartoon render, simple shading, plastic-looking skin, big rounded heads and wide grins, bright primary-coloured room, flat lighting, low-poly props, soft shadow
- Signature move: a plastic-skinned kid grins too wide and slips
- What makes it this style: simple shade, bright
- Recipe: `lowpolygame` (code). Story: `loop`
- Negative: known film, random neon, floating debris, noise, smooth gradients, anti-aliasing, mixed pixel sizes, modern shaders, smooth surfaces, modern lighting, floating parts, melted geometry, noisy render, uniform gloss, wrong scale dust, infinite blur, untextured grey, flat illustration

### Product render hero `product-render-hero`
- Look: 3D product hero render, object on a round plinth, smooth gradient background, crisp studio reflections, rim light ring sweeping the edges, clean soft shadow, premium commercial look
- Signature move: a plinth turns and a light ring sweeps the product
- What makes it this style: gradient ground, crisp
- Recipe: `cg` (model). Story: `loop`
- Negative: real logo, random neon, floating debris, noise, gore, wrong anatomy, toy look unless named, garbled labels, extra parts, plastic float, constant orbit, floating parts, melted geometry, noisy render, uniform gloss, wrong scale dust, infinite blur, untextured grey, flat illustration

### Surreal pastel 3D `surreal-pastel-3d`
- Look: surreal pastel 3D scene, arches, stairs and spheres floating by a soft pink sea, peach, lilac and mint palette, smooth matte surfaces, soft dreamlike light, long gentle shadows, empty calm space
- Signature move: a ball rolls down stairs to a pink sea
- What makes it this style: arches, pastel
- Recipe: `cg` (model). Story: `loop`
- Negative: people, realism, random neon, floating debris, noise, gore, wrong anatomy, toy look unless named, garbled labels, extra parts, plastic float, constant orbit, floating parts, melted geometry, noisy render, uniform gloss, wrong scale dust, infinite blur, untextured grey, flat illustration

### Abstract looping 3D `abstract-looping-3d`
- Look: abstract looping 3D animation still, soft satin tubes and balls sliding through each other, smooth pastel or candy colours, soft studio light, glossy subtle reflections, seamless loop composition
- Signature move: tubes slide through tubes and the loop has no seam
- What makes it this style: soft, satin
- Recipe: `cg` (model). Story: `loop`
- Negative: cuts, random neon, floating debris, noise, gore, wrong anatomy, toy look unless named, garbled labels, extra parts, plastic float, constant orbit, floating parts, melted geometry, noisy render, uniform gloss, wrong scale dust, infinite blur, untextured grey, flat illustration

## Physical miniatures and installations

Group rules. Palette: practical light, real material colours. Staging: model or room installation with scale cue. Details that prove it: seams, dust, supports, shallow focus. Keep out: CGI finish, no gravity.

### Model railway `model-railway`
- Look: model railway layout photograph, landscaped track with flock trees, painted hills and tiny figures, small station and crossing, train leaving a tunnel, macro view with shallow focus, warm room light
- Signature move: the train leaves the tunnel and a tiny crossing drops
- What makes it this style: flock trees, figures
- Recipe: `miniature` (model). Story: `tour`
- Negative: full scale, cgi finish, no gravity, cg smoothness, human scale depth of field, perfect symmetry, melted edges, floating pieces, human-scale physics, floating parts, melted geometry, noisy render, uniform gloss, wrong scale dust, infinite blur, untextured grey, flat illustration

### Architectural model `architectural-model`
- Look: architectural scale model, white foam and card buildings, clean crisp edges, tiny figures and trees for scale, hard sunlight casting long shadows, plain base board, overhead three-quarter view
- Signature move: sun wheels and foam towers throw long shade
- What makes it this style: white, crisp
- Recipe: `miniature` (model). Story: `tour`
- Negative: colour, cgi finish, no gravity, cg smoothness, human scale depth of field, perfect symmetry, melted edges, floating pieces, human-scale physics, floating parts, melted geometry, noisy render, uniform gloss, wrong scale dust, infinite blur, untextured grey, flat illustration

### Diorama lightbox `diorama-lightbox`
- Look: layered diorama lightbox, cut-out scene in stacked paper or wood layers inside a box frame, warm backlight glowing through, forest silhouettes, a small fox between layers, strong depth
- Signature move: light fades up behind layers and the fox is between
- What makes it this style: box frame, depth
- Recipe: `miniature` (model). Story: `tour`
- Negative: open set, cgi finish, no gravity, cg smoothness, human scale depth of field, perfect symmetry, melted edges, floating pieces, human-scale physics, floating parts, melted geometry, noisy render, uniform gloss, wrong scale dust, infinite blur, untextured grey, flat illustration

### Wargame miniature `wargame-miniature`
- Look: painted wargame miniatures on terrain, tiny armoured adventurers with brush highlights, textured bases, ruined stone and rubble, macro lens, shallow focus, warm tabletop light
- Signature move: a knight's shadow crosses painted rubble
- What makes it this style: brush highlights, base
- Recipe: `miniature` (model). Story: `tour`
- Negative: cgi finish, no gravity, cg smoothness, human scale depth of field, perfect symmetry, melted edges, floating pieces, human-scale physics, floating parts, melted geometry, noisy render, uniform gloss, wrong scale dust, infinite blur, untextured grey, flat illustration

### Snow globe `snow-globe`
- Look: snow globe still, tiny complete scene inside a curved glass dome, white flakes floating, reflections on the glass, wooden or ceramic base, warm cosy light, dark soft background
- Signature move: a shake, and snow hides the house
- What makes it this style: glass curve, flakes
- Recipe: `miniature` (model). Story: `tour`
- Negative: open air, cgi finish, no gravity, cg smoothness, human scale depth of field, perfect symmetry, melted edges, floating pieces, human-scale physics, floating parts, melted geometry, noisy render, uniform gloss, wrong scale dust, infinite blur, untextured grey, flat illustration

### Bottle world `bottle-world`
- Look: world inside a glass bottle, tiny landscape or sailing ship sealed inside, bottle curve distorting the view, cork stopper, warm candle light, reflections and dust on glass, wooden shelf
- Signature move: a ship's sail is pulled up by thread
- What makes it this style: bottle distortion, cork
- Recipe: `miniature` (model). Story: `tour`
- Negative: open sea, cgi finish, no gravity, cg smoothness, human scale depth of field, perfect symmetry, melted edges, floating pieces, human-scale physics, floating parts, melted geometry, noisy render, uniform gloss, wrong scale dust, infinite blur, untextured grey, flat illustration

### Terrarium world `terrarium-world`
- Look: miniature terrarium world, moss, ferns and tiny rocks inside a glass jar, a small cottage and snail, condensation beads on the glass, soft green light, macro shallow focus
- Signature move: mist beads and a snail passes the cottage
- What makes it this style: moss, glass
- Recipe: `miniature` (model). Story: `tour`
- Negative: desert, cgi finish, no gravity, cg smoothness, human scale depth of field, perfect symmetry, melted edges, floating pieces, human-scale physics, floating parts, melted geometry, noisy render, uniform gloss, wrong scale dust, infinite blur, untextured grey, flat illustration

### Anatomical model `anatomical-model`
- Look: plastic anatomical teaching model, removable organs in red, pink and beige with visible seams and pegs, glossy plastic surface, museum or classroom light, neutral backdrop, cutaway torso
- Signature move: a liver lifts out and clicks back
- What makes it this style: plastic, seams
- Recipe: `miniature` (model). Story: `tour`
- Negative: gore, cgi finish, no gravity, cg smoothness, human scale depth of field, perfect symmetry, melted edges, floating pieces, human-scale physics, floating parts, melted geometry, noisy render, uniform gloss, wrong scale dust, infinite blur, untextured grey, flat illustration

### Marble run `marble-run`
- Look: marble run machine, glossy coloured glass marbles rolling on wooden and plastic tracks, lifts, spirals and chutes, bright primary colours, macro view, soft table light
- Signature move: a marble drops, triggers the lift, returns
- What makes it this style: track, colour balls
- Recipe: `pupmech` (model). Story: `tour`
- Negative: still object, cgi finish, no gravity, cg smoothness, human scale depth of field, perfect symmetry, melted edges, floating pieces, free-floating parts, floating parts, melted geometry, noisy render, uniform gloss, wrong scale dust, infinite blur, untextured grey, flat illustration

### Domino mural `domino-mural`
- Look: domino mural, thousands of standing dominoes forming a large picture on a floor, coloured tops, a wave of fallen tiles crossing the image, overhead view, gym or hall light
- Signature move: the first tips and the picture runs across the floor
- What makes it this style: falling wave
- Recipe: `pupmech` (model). Story: `tour`
- Negative: stop midway, cgi finish, no gravity, cg smoothness, human scale depth of field, perfect symmetry, melted edges, floating pieces, free-floating parts, floating parts, melted geometry, noisy render, uniform gloss, wrong scale dust, infinite blur, untextured grey, flat illustration

### Automaton `automaton`
- Look: mechanical automaton, carved wooden figures above an exposed brass gear and cam box, crank handle, warm wood tones, workshop light, a carved bird mid-flap, visible linkages
- Signature move: a crank turns and a carved gull flaps
- What makes it this style: gears seen, wood
- Recipe: `pupmech` (model). Story: `tour`
- Negative: motor hidden, cgi finish, no gravity, cg smoothness, human scale depth of field, perfect symmetry, melted edges, floating pieces, free-floating parts, floating parts, melted geometry, noisy render, uniform gloss, wrong scale dust, infinite blur, untextured grey, flat illustration

### Chain-reaction machine `chain-reaction-machine`
- Look: chain-reaction machine across a room, household objects linked into one causal path, strings, spoons, dominoes, ramps and a fan, wide shot, warm home light, clear single route
- Signature move: a match burns a string that drops a spoon that wakes a fan
- What makes it this style: single chain
- Recipe: `pupmech` (model). Story: `tour`
- Negative: cuts hiding links, cgi finish, no gravity, cg smoothness, human scale depth of field, perfect symmetry, melted edges, floating pieces, free-floating parts, floating parts, melted geometry, noisy render, uniform gloss, wrong scale dust, infinite blur, untextured grey, flat illustration

### Mirror infinity room `mirror-infinity-room`
- Look: infinity mirror room, endless repeated points of light reflected in mirrored walls, floor and ceiling, dark space, warm or coloured dots receding forever, a lone silhouette inside
- Signature move: a lamp sways and a million sway
- What makes it this style: mirrors, points
- Recipe: `generative` (code). Story: `tour`
- Negative: plain wall, cgi finish, no gravity, random noise, many effects, extra text, photorealistic scenery, muddy blur, random colour change, more than one rule, floating parts, melted geometry, noisy render, uniform gloss, wrong scale dust, infinite blur, untextured grey, flat illustration

### Light installation `light-installation`
- Look: large light installation, person in silhouette before a huge glowing plane of warm orange or white light, dark gallery, soft haze, vast scale, minimal composition
- Light: Stage and screen genres
- Signature move: a body stops and the wall of light warms
- What makes it this style: vast glow, silhouette
- Recipe: `fxlight` (code). Story: `tour`
- Negative: detail, cgi finish, no gravity, random noise, many effects, extra text, photorealistic scenery, muddy blur, glow without source, floating parts, melted geometry, noisy render, uniform gloss, wrong scale dust, infinite blur, untextured grey, flat illustration

### Wrapped architecture `wrapped-architecture`
- Look: wrapped architecture, a whole building covered in silver or pale fabric folds tied with rope, soft sheen on the cloth, clear daylight, wide street-level view, ghostly shape of the structure
- Signature move: cloth falls from the roof and the palace is a ghost
- What makes it this style: folds, rope
- Recipe: `miniature` (model). Story: `tour`
- Negative: bare building, cgi finish, no gravity, cg smoothness, human scale depth of field, perfect symmetry, melted edges, floating pieces, human-scale physics, floating parts, melted geometry, noisy render, uniform gloss, wrong scale dust, infinite blur, untextured grey, flat illustration

### Found-object sculpture `found-object-sculpture`
- Look: found-object sculpture, a figure such as a heron assembled from rusty bolts, gears, springs and scrap metal, welded joints, orange rust and grey steel, plain studio backdrop
- Signature move: scrap crawls together and stands as a heron
- What makes it this style: bolts, rust
- Recipe: `miniature` (model). Story: `tour`
- Negative: smooth, cgi finish, no gravity, cg smoothness, human scale depth of field, perfect symmetry, melted edges, floating pieces, human-scale physics, floating parts, melted geometry, noisy render, uniform gloss, wrong scale dust, infinite blur, untextured grey, flat illustration

### Paper sculpture `paper-sculpture`
- Look: white paper sculpture, folded and curled sheets forming waves or figures, crisp cast shadows, no colour, side lighting revealing depth, clean pale background
- Signature move: white sheets lift into a wave
- What makes it this style: shadow only
- Recipe: `papercut` (code). Story: `tour`
- Negative: colour, cgi finish, no gravity, smooth vector look, shadows in different directions, crowded scraps, digital glow, glossy 3d, floating shadows, floating parts, melted geometry, noisy render, uniform gloss, wrong scale dust, infinite blur, untextured grey, flat illustration

### Wire sculpture `wire-sculpture`
- Look: Continuous bent wire forming figure
- Signature move: a wire bends on and becomes a cyclist
- What makes it this style: one line, wall shadow
- Recipe: `line` (code). Story: `tour`
- Negative: filled form, cgi finish, no gravity, shading, gradients, realistic anatomy, muscles, fingers, 3d, background clutter, thick outlines on thin figures, extra colours, busy scenes, floating parts, melted geometry, noisy render, uniform gloss, wrong scale dust, infinite blur, untextured grey, flat illustration

### Wax museum `wax-museum`
- Look: wax museum scene, slightly glossy invented figures posed in a dressed set, waxy skin with too-perfect sheen, glass eyes, spotlighting, velvet rope, still unnatural poses
- Signature move: light passes a wax king and the eyes do not follow
- What makes it this style: gloss skin, set
- Recipe: `miniature` (model). Story: `tour`
- Negative: cgi finish, no gravity, cg smoothness, human scale depth of field, perfect symmetry, melted edges, floating pieces, human-scale physics, floating parts, melted geometry, noisy render, uniform gloss, wrong scale dust, infinite blur, untextured grey, flat illustration

### Shop window display `shop-window-display`
- Look: shop window display behind glass, staged product scene with props and backdrop, street reflections across the pane, warm interior lighting, evening, frontal framing
- Signature move: a blind rises and the window's clockwork starts
- What makes it this style: glass reflections, staged
- Recipe: `miniature` (model). Story: `tour`
- Negative: street focus, cgi finish, no gravity, cg smoothness, human scale depth of field, perfect symmetry, melted edges, floating pieces, human-scale physics, floating parts, melted geometry, noisy render, uniform gloss, wrong scale dust, infinite blur, untextured grey, flat illustration

### Museum habitat diorama `museum-habitat-diorama`
- Look: museum habitat diorama, taxidermy animals posed in front of a curved painted landscape backdrop, real foreground grass and rocks, glass front, warm dusk lighting, dark gallery edge
- Signature move: dusk is dialled in and the painted herd stays
- What makes it this style: curved backdrop, posed
- Recipe: `miniature` (model). Story: `tour`
- Negative: live wild, cgi finish, no gravity, cg smoothness, human scale depth of field, perfect symmetry, melted edges, floating pieces, human-scale physics, floating parts, melted geometry, noisy render, uniform gloss, wrong scale dust, infinite blur, untextured grey, flat illustration

## Blender shots

Group rules. Palette: one dark moody base with one accent, a single grade over the frame, a clear key with a rim and a little fill, thin haze. Staging: one idea and one hero subject per shot, a lit backdrop behind it, real objects and panels at different depths. Details that prove it: worn surfaces (paper fibre, wood grain, scratched metal, smudged glass), dust in the light, a thin bright rim instead of a glow halo. Keep out: black void behind the subject, uniform outer glow, heavy grain, real logos or names.

### War room table `war-room-table`
- Look: a 3D strategy table seen from above at an angle: a lit relief map with carved wooden unit markers, brass pointers, paper orders and a hanging lamp pooling warm light, haze over the edges
- Signature move: a marker slides across the map and a thin route draws on behind it
- What makes it this style: relief map, wooden counters, lamp pool, haze
- Recipe: `blendershot` (blender). Story: `mapled`
- Negative: flat 2d map, real army insignia, black void behind the subject, uniform outer glow, heavy grain, real logos or names, gore, wrong anatomy, floating debris, toy look unless named, garbled labels, extra parts, a 3d demo on black, a uniform glow halo, a hand-modelled hero animal or person, labels drifting out of frame, floating parts, melted geometry, noisy render, uniform gloss, wrong scale dust, infinite blur, untextured grey, flat illustration

### Terrain flyover `terrain-flyover`
- Look: a 3D camera glides low over rendered mountains and valleys built from real elevation data, distance haze, slope-and-height materials, a thin route line on the ground
- Signature move: the camera crests a ridge and the valley opens below
- What makes it this style: layered ridges, distance haze, height-based colour
- Recipe: `blendershot` (blender). Story: `mapled`
- Negative: tabletop look, invented coastline, black void behind the subject, uniform outer glow, heavy grain, real logos or names, gore, wrong anatomy, floating debris, toy look unless named, garbled labels, extra parts, a 3d demo on black, a uniform glow halo, a hand-modelled hero animal or person, labels drifting out of frame, floating parts, melted geometry, noisy render, uniform gloss, wrong scale dust, infinite blur, untextured grey, flat illustration

### Case file desk `case-file-desk`
- Look: a dark wooden desk lit by one lamp in 3D: a case folder, photos, typed and handwritten notes, a magnifier, dust in the light; a top page slides away to show the next
- Signature move: the top page slides off and the hidden photo is revealed
- What makes it this style: paper fibre, lamp pool, handwriting, dust
- Recipe: `blendershot` (blender). Story: `reveal`
- Negative: typed handwriting, page flips with objects on them, black void behind the subject, uniform outer glow, heavy grain, real logos or names, gore, wrong anatomy, floating debris, toy look unless named, garbled labels, extra parts, a 3d demo on black, a uniform glow halo, a hand-modelled hero animal or person, labels drifting out of frame, floating parts, melted geometry, noisy render, uniform gloss, wrong scale dust, infinite blur, untextured grey, flat illustration

### Detective HUD `detective-hud`
- Look: a lit 3D figure stands in a dim room while translucent interface panels float around them at different depths, thin lines tying each panel to a clue
- Signature move: the panels drift with parallax as the camera circles the figure
- What makes it this style: real panels at depth, scan lines, one accent colour
- Recipe: `blendershot` (blender). Story: `reveal`
- Negative: flat overlay, diagonal wireframe faces, black void behind the subject, uniform outer glow, heavy grain, real logos or names, gore, wrong anatomy, floating debris, toy look unless named, garbled labels, extra parts, a 3d demo on black, a uniform glow halo, a hand-modelled hero animal or person, labels drifting out of frame, floating parts, melted geometry, noisy render, uniform gloss, wrong scale dust, infinite blur, untextured grey, flat illustration

### Giant set, tiny figures `giant-set-tiny-figures`
- Look: a vast 3D set (a maze, a machine, a city of shelves) with tiny figures carrying flashlights, seen from high above with haze and long beams
- Signature move: the flashlight beams sweep and the figures pause, look, move on
- What makes it this style: scale, haze cones, tiny lights
- Recipe: `blendershot` (blender). Story: `journey`
- Negative: stiff walking, figures in step, black void behind the subject, uniform outer glow, heavy grain, real logos or names, gore, wrong anatomy, floating debris, toy look unless named, garbled labels, extra parts, a 3d demo on black, a uniform glow halo, a hand-modelled hero animal or person, labels drifting out of frame, floating parts, melted geometry, noisy render, uniform gloss, wrong scale dust, infinite blur, untextured grey, flat illustration

### Price band object `price-band-object`
- Look: a single valuable object (a statue, a watch, a painting) on a lit plinth in a dark gallery, a slim price band and estimate tag floating beside it
- Signature move: the price counts up in steps and lands as the light tightens
- What makes it this style: plinth, spotlight, numerals, slim band
- Recipe: `blendershot` (blender). Story: `case`
- Negative: real auction-house names, black void behind the subject, uniform outer glow, heavy grain, real logos or names, gore, wrong anatomy, floating debris, toy look unless named, garbled labels, extra parts, a 3d demo on black, a uniform glow halo, a hand-modelled hero animal or person, labels drifting out of frame, floating parts, melted geometry, noisy render, uniform gloss, wrong scale dust, infinite blur, untextured grey, flat illustration

### Pulp magazine stack `pulp-magazine-stack`
- Look: a 3D spread of invented pulp magazines and comics on a table, painted covers, worn paper, the story told cover by cover as the camera moves
- Signature move: the camera travels the covers as each one catches the light
- What makes it this style: painted covers, worn paper, bold old type
- Recipe: `blendershot` (blender). Story: `story`
- Negative: real magazine titles or logos, black void behind the subject, uniform outer glow, heavy grain, real logos or names, gore, wrong anatomy, floating debris, toy look unless named, garbled labels, extra parts, a 3d demo on black, a uniform glow halo, a hand-modelled hero animal or person, labels drifting out of frame, floating parts, melted geometry, noisy render, uniform gloss, wrong scale dust, infinite blur, untextured grey, flat illustration

### Light table evidence `light-table-evidence`
- Look: layered evidence on a glowing light table seen from above: negatives, translucent photos, maps and notes stacked so the light shines through
- Signature move: a new transparent layer slides on and lines up with the one below
- What makes it this style: backlit film, overlaps, loupe, grease pencil
- Recipe: `blendershot` (blender). Story: `reveal`
- Negative: opaque layers, flat lighting, black void behind the subject, uniform outer glow, heavy grain, real logos or names, gore, wrong anatomy, floating debris, toy look unless named, garbled labels, extra parts, a 3d demo on black, a uniform glow halo, a hand-modelled hero animal or person, labels drifting out of frame, floating parts, melted geometry, noisy render, uniform gloss, wrong scale dust, infinite blur, untextured grey, flat illustration

### Shattered glass title `shattered-glass-title`
- Look: a 3D title card behind a pane of glass that cracks and bursts into slow shards, the words staying sharp and readable as the pieces fly
- Signature move: the glass bursts outward and the title holds steady behind it
- What makes it this style: slow shards, rim light, steady type
- Recipe: `blendershot` (blender). Story: `loop`
- Negative: text that breaks or blurs, black void behind the subject, uniform outer glow, heavy grain, real logos or names, gore, wrong anatomy, floating debris, toy look unless named, garbled labels, extra parts, a 3d demo on black, a uniform glow halo, a hand-modelled hero animal or person, labels drifting out of frame, floating parts, melted geometry, noisy render, uniform gloss, wrong scale dust, infinite blur, untextured grey, flat illustration

### Figure adrift `figure-adrift`
- Look: a lone 3D figure in a suit floats slowly through dark space with a glowing menu or caption hanging beside them at depth
- Signature move: the figure turns slowly and the glowing words fade up beside them
- What makes it this style: vast dark, thin rim light, glowing type at depth
- Recipe: `blendershot` (blender). Story: `loop`
- Negative: flat caption overlay, hand-built faces, black void behind the subject, uniform outer glow, heavy grain, real logos or names, gore, wrong anatomy, floating debris, toy look unless named, garbled labels, extra parts, a 3d demo on black, a uniform glow halo, a hand-modelled hero animal or person, labels drifting out of frame, floating parts, melted geometry, noisy render, uniform gloss, wrong scale dust, infinite blur, untextured grey, flat illustration

### Collectible card reveal `collectible-card-reveal`
- Look: a single invented trading card spins up out of dark space, foil catching the light, both faces designed, stats and art crisp
- Signature move: the card flips to its back and settles square to the camera
- What makes it this style: foil glint, card edge, two designed faces
- Recipe: `blendershot` (blender). Story: `reveal`
- Negative: blank back, real card brands, black void behind the subject, uniform outer glow, heavy grain, real logos or names, gore, wrong anatomy, floating debris, toy look unless named, garbled labels, extra parts, a 3d demo on black, a uniform glow halo, a hand-modelled hero animal or person, labels drifting out of frame, floating parts, melted geometry, noisy render, uniform gloss, wrong scale dust, infinite blur, untextured grey, flat illustration

### Puppet master hand `puppet-master-hand`
- Look: a large 3D hand above with taut strings running down to a small figure or object, a callout card following the puppet as it moves
- Signature move: the hand tilts and the puppet below jerks into a new pose
- What makes it this style: taut strings, hand from above, following callout
- Recipe: `blendershot` (blender). Story: `reveal`
- Negative: strings that detach, hand-built realistic hands, black void behind the subject, uniform outer glow, heavy grain, real logos or names, gore, wrong anatomy, floating debris, toy look unless named, garbled labels, extra parts, a 3d demo on black, a uniform glow halo, a hand-modelled hero animal or person, labels drifting out of frame, floating parts, melted geometry, noisy render, uniform gloss, wrong scale dust, infinite blur, untextured grey, flat illustration

### Crowd statistic `crowd-statistic`
- Look: a statistic shown as a field of tiny 3D figures, a counted share of them lighting up in one accent colour while the camera rises
- Signature move: the counted figures light up one row after another
- What makes it this style: instanced figures, one accent, exact count
- Recipe: `blendershot` (blender). Story: `data`
- Negative: rounded or invented numbers, black void behind the subject, uniform outer glow, heavy grain, real logos or names, gore, wrong anatomy, floating debris, toy look unless named, garbled labels, extra parts, a 3d demo on black, a uniform glow halo, a hand-modelled hero animal or person, labels drifting out of frame, floating parts, melted geometry, noisy render, uniform gloss, wrong scale dust, infinite blur, untextured grey, flat illustration

### Data made physical `data-made-physical`
- Look: numbers built as physical 3D objects (bars, a drawn line, stacks) on a lit table, heights computed from the data, long lens, labels on the objects
- Signature move: the bars rise in reading order and the key one pauses at its height
- What makes it this style: true ratios, long lens, one accent
- Recipe: `blendershot` (blender). Story: `data`
- Negative: perspective that exaggerates a value, black void behind the subject, uniform outer glow, heavy grain, real logos or names, gore, wrong anatomy, floating debris, toy look unless named, garbled labels, extra parts, a 3d demo on black, a uniform glow halo, a hand-modelled hero animal or person, labels drifting out of frame, floating parts, melted geometry, noisy render, uniform gloss, wrong scale dust, infinite blur, untextured grey, flat illustration

### Kinetic quote 3D `kinetic-quote-3d`
- Look: a quotation built as real 3D type in a lit, hazy space, words arriving one after another at different depths as the camera drifts
- Signature move: the key word lands last, larger, and catches the rim light
- What makes it this style: real type at depth, haze, rim light
- Recipe: `blendershot` (blender). Story: `loop`
- Negative: flat 2d type, misspelt words, black void behind the subject, uniform outer glow, heavy grain, real logos or names, gore, wrong anatomy, floating debris, toy look unless named, garbled labels, extra parts, a 3d demo on black, a uniform glow halo, a hand-modelled hero animal or person, labels drifting out of frame, floating parts, melted geometry, noisy render, uniform gloss, wrong scale dust, infinite blur, untextured grey, flat illustration

### UI scan widget `ui-scan-widget`
- Look: a 3-second interface widget in 3D: a fingerprint, face or map being scanned, thin sweeping line, progress ring, a result that locks in
- Signature move: the scan line sweeps, the ring closes and the result pops with a small overshoot
- What makes it this style: sweep line, progress ring, pop-in with overshoot
- Recipe: `blendershot` (blender). Story: `loop`
- Negative: cluttered panels, real app logos, black void behind the subject, uniform outer glow, heavy grain, real logos or names, gore, wrong anatomy, floating debris, toy look unless named, garbled labels, extra parts, a 3d demo on black, a uniform glow halo, a hand-modelled hero animal or person, labels drifting out of frame, floating parts, melted geometry, noisy render, uniform gloss, wrong scale dust, infinite blur, untextured grey, flat illustration

### Code entry widget `code-entry-widget`
- Look: a 3-second 3D interface panel where a six-digit code is entered digit by digit and the lock opens
- Signature move: each digit drops in with a click and the lock shape opens on the last
- What makes it this style: digit slots, lock, overshoot pop
- Recipe: `blendershot` (blender). Story: `loop`
- Negative: real bank or app names, black void behind the subject, uniform outer glow, heavy grain, real logos or names, gore, wrong anatomy, floating debris, toy look unless named, garbled labels, extra parts, a 3d demo on black, a uniform glow halo, a hand-modelled hero animal or person, labels drifting out of frame, floating parts, melted geometry, noisy render, uniform gloss, wrong scale dust, infinite blur, untextured grey, flat illustration

### Callout hero object `callout-hero-object`
- Look: one hero object in a dark, hazy, lit set with thin white leader lines running to small labels (bold line over a lighter one), revealed in turn
- Signature move: each leader line draws on and its label pops in, one after another
- What makes it this style: thin leaders, two-line labels, rim light, haze
- Recipe: `blendershot` (blender). Story: `how`
- Negative: labels leaving the frame, a 3d demo on black, black void behind the subject, uniform outer glow, heavy grain, real logos or names, gore, wrong anatomy, floating debris, toy look unless named, garbled labels, extra parts, a uniform glow halo, a hand-modelled hero animal or person, labels drifting out of frame, floating parts, melted geometry, noisy render, uniform gloss, wrong scale dust, infinite blur, untextured grey, flat illustration

### X-ray anatomy 3D `x-ray-anatomy-3d`
- Look: an animal, body, machine or product with a tinted-glass outer shell and its insides visible, thin labels, one inner part that lights up on cue
- Signature move: the camera circles and one inner part glows with its label
- What makes it this style: glass shell, readable insides, one glowing part
- Recipe: `blendershot` (blender). Story: `how`
- Negative: black patches in the glass, hand-built animals, black void behind the subject, uniform outer glow, heavy grain, real logos or names, gore, wrong anatomy, floating debris, toy look unless named, garbled labels, extra parts, a 3d demo on black, a uniform glow halo, a hand-modelled hero animal or person, labels drifting out of frame, floating parts, melted geometry, noisy render, uniform gloss, wrong scale dust, infinite blur, untextured grey, flat illustration

### Globe region highlight `globe-region-highlight`
- Look: a slowly turning 3D globe with thin atmosphere, one region lifting into a glowing outline with a label as it comes round
- Signature move: the region lights up as it turns into view
- What makes it this style: atmosphere rim, real borders, one glowing region
- Recipe: `blendershot` (blender). Story: `mapled`
- Negative: invented borders, a planet cut off at the edge, black void behind the subject, uniform outer glow, heavy grain, real logos or names, gore, wrong anatomy, floating debris, toy look unless named, garbled labels, extra parts, a 3d demo on black, a uniform glow halo, a hand-modelled hero animal or person, labels drifting out of frame, floating parts, melted geometry, noisy render, uniform gloss, wrong scale dust, infinite blur, untextured grey, flat illustration

### Neural network glow `neural-network-glow`
- Look: a dark 3D space of instanced nodes joined by thin lines, pulses of light travelling along paths, haze and depth of field
- Signature move: a pulse races along one path and lights the node it reaches
- What makes it this style: instanced nodes, travelling pulses, depth of field
- Recipe: `blendershot` (blender). Story: `system`
- Negative: lamp per node, uniform halo, black void behind the subject, uniform outer glow, heavy grain, real logos or names, gore, wrong anatomy, floating debris, toy look unless named, garbled labels, extra parts, a 3d demo on black, a uniform glow halo, a hand-modelled hero animal or person, labels drifting out of frame, floating parts, melted geometry, noisy render, uniform gloss, wrong scale dust, infinite blur, untextured grey, flat illustration

### DNA helix 3D `dna-helix-3d`
- Look: a turning 3D double helix of glassy bases and backbones in a soft lab haze, one pair highlighted with a label
- Signature move: the helix turns and one base pair lights up
- What makes it this style: glassy forms, soft haze, one label
- Recipe: `blendershot` (blender). Story: `how`
- Negative: wrong base pairing, cartoon twist, black void behind the subject, uniform outer glow, heavy grain, real logos or names, gore, wrong anatomy, floating debris, toy look unless named, garbled labels, extra parts, a 3d demo on black, a uniform glow halo, a hand-modelled hero animal or person, labels drifting out of frame, floating parts, melted geometry, noisy render, uniform gloss, wrong scale dust, infinite blur, untextured grey, flat illustration

### Domino chain `domino-chain`
- Look: a long 3D chain of dominoes on a lit floor falling in sequence, the camera tracking along the wave of falls
- Signature move: the wave of falling tiles runs past the camera
- What makes it this style: contact shadows, tracking move, baked physics
- Recipe: `blendershot` (blender). Story: `chain`
- Negative: jitter, tiles flying apart, black void behind the subject, uniform outer glow, heavy grain, real logos or names, gore, wrong anatomy, floating debris, toy look unless named, garbled labels, extra parts, a 3d demo on black, a uniform glow halo, a hand-modelled hero animal or person, labels drifting out of frame, floating parts, melted geometry, noisy render, uniform gloss, wrong scale dust, infinite blur, untextured grey, flat illustration

### Money stacks `money-stacks`
- Look: an amount shown as 3D stacks of invented banknotes and coins on a lit surface, counted exactly, growing as the number rises
- Signature move: stacks rise in steps until the exact sum is reached
- What makes it this style: invented notes, exact count, warm key
- Recipe: `blendershot` (blender). Story: `data`
- Negative: real currency designs, rounded totals, black void behind the subject, uniform outer glow, heavy grain, real logos or names, gore, wrong anatomy, floating debris, toy look unless named, garbled labels, extra parts, a 3d demo on black, a uniform glow halo, a hand-modelled hero animal or person, labels drifting out of frame, floating parts, melted geometry, noisy render, uniform gloss, wrong scale dust, infinite blur, untextured grey, flat illustration

### Miniature room cutaway `miniature-room-cutaway`
- Look: a small 3D room with one wall cut away, seen with a long lens and tilt-shift focus, tiny lights and objects that switch on in turn
- Signature move: lights inside the room come on one after another
- What makes it this style: cutaway wall, long lens, tilt-shift, practical lights
- Recipe: `blendershot` (blender). Story: `tour`
- Negative: human-scale lens, empty room, black void behind the subject, uniform outer glow, heavy grain, real logos or names, gore, wrong anatomy, floating debris, toy look unless named, garbled labels, extra parts, a 3d demo on black, a uniform glow halo, a hand-modelled hero animal or person, labels drifting out of frame, floating parts, melted geometry, noisy render, uniform gloss, wrong scale dust, infinite blur, untextured grey, flat illustration

### Retro TV footage `retro-tv-footage`
- Look: the maker's own footage playing on a period television set in a lit 3D room, glass curve, scan lines, warm lamp, dust
- Signature move: the camera pushes in until the screen fills the frame
- What makes it this style: curved glass, scan lines, warm room
- Recipe: `blendershot` (blender). Story: `loop`
- Negative: stretched footage, frozen video, black void behind the subject, uniform outer glow, heavy grain, real logos or names, gore, wrong anatomy, floating debris, toy look unless named, garbled labels, extra parts, a 3d demo on black, a uniform glow halo, a hand-modelled hero animal or person, labels drifting out of frame, floating parts, melted geometry, noisy render, uniform gloss, wrong scale dust, infinite blur, untextured grey, flat illustration
