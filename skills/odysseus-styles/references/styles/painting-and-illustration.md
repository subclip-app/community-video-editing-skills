# Painting and illustration

194 styles. Each style lists its look, its signature move, what makes it this style, its video recipe and story shape, and its own negative prompt. Add the shared negative from `references/image-prompt.md` to every negative.

## Section rules

- Shape language: big masses first, three to five shapes hold the picture when squinted at
- Line and edges: edges vary: lost in shadow, firm at the focus, following the tool's pressure
- Viewpoint: viewpoint chosen for the pattern it makes, horizon clearly high or low
- Material: real ground, pigment thickness and tool marks; under-layer visible where this medium leaves it
- Colour: limited palette mixed from a few pigments, temperature shifts between light and shade, one clean chroma note
- Keep out: smooth digital airbrush, uniform detail, filter brush strokes, photographic depth of field, random splatter, canvas texture pasted on top

## Painterly and traditional media

Group rules. Palette: pigments that the medium can make, paper or canvas showing in lights, one light direction. Staging: focal area with sharpest edge and strongest contrast, rest simplified. Details that prove it: brush or tool direction follows form, pooled, scraped or layered paint. Keep out: photo filter, uniform texture overlay, smeary AI detail, signature.

### Watercolor `watercolor`
- Look: translucent washes, pigment blooms, soft edge variation, delicate pencil lines, luminous paper reserved for highlights
- Palette: soft transparent color, white paper glow, diffuse light
- Best for: gentle stories, travel, nature
- Avoid: muddy overworked color, heavy outlines
- Signature move: a wash runs downhill, blooms against a wet patch, and dries into a hard-edged cloud
- What makes it this style: backruns, granulation, pencil under wash, saved white paper
- Recipe: `watercolor` (model). Story: `paintlive`
- Negative: opaque white, black outline, muddy overworked color, heavy outlines, photo filter, uniform texture overlay, smeary ai detail, neon glow, hyper-detail on faces, photo texture, existing characters, hard digital edge, hard wipes, opaque fills, smooth digital airbrush, uniform detail, filter brush strokes, photographic depth of field, random splatter, canvas texture pasted on top

### Ink & Watercolor `ink-watercolor`
- Look: expressive ink drawing with incomplete contours, transparent watercolor washes bleeding together, readable silhouettes
- Palette: pale washes, ink black accents, paper white
- Best for: sketchbook, journals, poetry
- Avoid: heavy paper grain, black ink masses
- Signature move: a dry ink line wanders ahead and colour floods after it, missing the edge
- What makes it this style: broken contour, spill past the line, spatter
- Recipe: `watercolor` (model). Story: `paintlive`
- Negative: closed perfect outlines, heavy paper grain, black ink masses, photo filter, uniform texture overlay, smeary ai detail, neon glow, hyper-detail on faces, photo texture, existing characters, hard digital edge, hard wipes, opaque fills, smooth digital airbrush, uniform detail, filter brush strokes, photographic depth of field, random splatter, canvas texture pasted on top

### Gouache `gouache`
- Look: opaque matte color, broad confident brush shapes, dry-brush accents, softly layered atmospheric backgrounds
- Palette: chalky matte pigments, soft daylight
- Best for: storybooks, backgrounds, mid-century illustration
- Avoid: glossy rendering, photo detail
- Signature move: a flat shape is laid over wet, dry bristles drag, and the light side appears last
- What makes it this style: chalky matte, opaque light over dark, dry edge
- Recipe: `storybook` (model). Story: `paintlive`
- Negative: glossy shine, transparent wash, glossy rendering, photo detail, photo filter, uniform texture overlay, smeary ai detail, neon glow, hyper-detail on faces, photo texture, existing characters, hard digital edge, sharp vector edges, fast action, smooth digital airbrush, uniform detail, filter brush strokes, photographic depth of field, random splatter, canvas texture pasted on top

### Oil Painting `oil-painting`
- Look: thick painterly modeling, visible evolving brushstrokes, rich color depth, impasto highlights
- Palette: deep rich pigments, chiaroscuro or plein-air light
- Best for: fine-art mood, portraits, epic scenes
- Avoid: flat digital fill, vector edges
- Signature move: a loaded stroke lands, curls at the end, and the next one breaks it
- What makes it this style: ridges that cast shadow, lost edges, warm ground
- Recipe: `oil` (model). Story: `paintlive`
- Negative: airbrushed skin, smooth gradient, flat digital fill, vector edges, photo filter, uniform texture overlay, smeary ai detail, photo under a paint filter, uniform strokes, frame, museum wall, photo movement under a filter, swimming texture, smooth digital airbrush, uniform detail, filter brush strokes, photographic depth of field, random splatter, canvas texture pasted on top

### Paint-on-Glass `paint-on-glass`
- Look: wet oil or gouache reshaped frame by frame, dissolving edges, luminous pigment, dreamlike transformation
- Palette: glowing backlit color, deep blues and golds
- Best for: dreams, transformation, literary shorts
- Avoid: clean outlines, static shapes
- Signature move: a wiped thumb turns a wave into a horse while its trail stays
- What makes it this style: smear trails, backlit glow, shifting edge
- Recipe: `sand` (model). Story: `paintlive`
- Negative: clean cels, static paint, clean outlines, static shapes, photo filter, uniform texture overlay, smeary ai detail, clean digital cut-outs, 3d shading, method hidden, extra text, cuts, clean edges, smooth digital airbrush, uniform detail, filter brush strokes, photographic depth of field, random splatter, canvas texture pasted on top

### East Asian Ink-Wash (Sumi-e) `east-asian-ink-wash-sumi-e`
- Look: fluid black and gray washes, calligraphic contours, dry-brush edges, paper-white negative space
- Palette: ink black and grays, a single muted red or green accent
- Best for: zen, nature, martial poetry
- Avoid: full color, hard digital lines
- Signature move: one loaded brush makes a bamboo joint by joint and skips dry at the end
- What makes it this style: five greys, flying white, huge empty paper
- Recipe: `inkwash` (model). Story: `paintlive`
- Negative: colour fill, even outline, full color, hard digital lines, photo filter, uniform texture overlay, smeary ai detail, western shading, filled sky, fake characters, calligraphy gibberish, glossy colour, mixed cultures, filled backgrounds, outline boil, smooth digital airbrush, uniform detail, filter brush strokes, photographic depth of field, random splatter, canvas texture pasted on top

### Ukiyo-e Woodblock `ukiyo-e-woodblock`
- Look: flat bold outlines, flat color areas, stylized waves and clouds, patterned textiles, asymmetrical composition
- Palette: Prussian blue, vermilion, ochre, pale pink, flat light
- Best for: Japanese folklore, waves, landscapes
- Avoid: shading gradients, realism
- Signature move: line block prints first, then each colour slides in slightly off
- What makes it this style: bokashi sky, wood grain, flat pattern, curling foam
- Recipe: `woodblock` (code). Story: `paintlive`
- Negative: shading, vanishing perspective, shading gradients, realism, photo filter, uniform texture overlay, smeary ai detail, western shading, filled sky, fake characters, calligraphy gibberish, glossy colour, mixed cultures, gradients everywhere, 3d waves, smooth digital airbrush, uniform detail, filter brush strokes, photographic depth of field, random splatter, canvas texture pasted on top

### Colored Pencil `colored-pencil`
- Look: layered pencil strokes, soft waxy color, visible hand pressure, gentle line wobble, clean paper ground
- Palette: soft layered color, warm paper
- Best for: children's books, cozy, personal
- Avoid: smooth digital gradients
- Signature move: layers cross-hatch slowly until the paper tooth fills in one place
- What makes it this style: waxy grain, directional strokes, reserved highlights
- Recipe: `pencil` (code). Story: `paintlive`
- Negative: painted smoothness, smooth digital gradients, photo filter, uniform texture overlay, smeary ai detail, perfect vector outline, digital airbrush, photo tracing, heavy colour, perfect vector line, shade before line, smooth digital airbrush, uniform detail, filter brush strokes, photographic depth of field, random splatter, canvas texture pasted on top

### Colored Pencil + Gouache `colored-pencil-gouache`
- Look: pencil construction lines over broad matte gouache shapes, delicate pencil detail in grasses and architecture
- Palette: matte gouache with pencil accents
- Best for: handmade storybooks
- Avoid: messy grain, smudge
- Signature move: a matte hill drops in, then pencil grass flicks over it blade by blade
- What makes it this style: visible construction line, matte block, wiry detail
- Recipe: `pencil` (code). Story: `paintlive`
- Negative: glossy blending, messy grain, smudge, photo filter, uniform texture overlay, smeary ai detail, perfect vector outline, digital airbrush, photo tracing, heavy colour, perfect vector line, shade before line, smooth digital airbrush, uniform detail, filter brush strokes, photographic depth of field, random splatter, canvas texture pasted on top

### Crayon / Pastel `crayon-pastel`
- Look: chunky waxy marks, broken color fill, childlike shape confidence, soft blended pastel areas
- Palette: bright waxy color, warm paper
- Best for: children's art, playful, naive
- Avoid: clean vector edges
- Signature move: a fat wax line colours outside the edge and a finger softens the sky
- What makes it this style: broken wax, smudge, wobbly sun
- Recipe: `pastel` (model). Story: `paintlive`
- Negative: thin neat line, clean vector edges, photo filter, uniform texture overlay, smeary ai detail, perfect vector outline, digital airbrush, photo tracing, heavy colour, glossy highlights, smooth digital airbrush, uniform detail, filter brush strokes, photographic depth of field, random splatter, canvas texture pasted on top

### Charcoal `charcoal`
- Look: smudged charcoal masses, erased highlights, visible revision ghosts, expressive tonal atmosphere
- Palette: black, gray and paper white, dramatic light
- Best for: memory, history, emotional drama
- Avoid: color, clean edges
- Signature move: a rubbed black mass is erased to let a face of light out
- What makes it this style: dust, thumb smear, ghost corrections
- Recipe: `pastel` (model). Story: `paintlive`
- Negative: hard ink, colour, color, clean edges, photo filter, uniform texture overlay, smeary ai detail, perfect vector outline, digital airbrush, photo tracing, heavy colour, glossy highlights, smooth digital airbrush, uniform detail, filter brush strokes, photographic depth of field, random splatter, canvas texture pasted on top

### Pencil Test / Rough Animation `pencil-test-rough-animation`
- Look: construction lines, blue-pencil underdrawing, graphite cleanup, sparse shading, animator-sheet energy
- Palette: graphite on white, blue pencil accents
- Best for: behind-the-scenes, sketch aesthetics
- Avoid: color fill, polish
- Signature move: construction circles spin, settle, and the clean line arrives late
- What makes it this style: blue under-drawing, peg holes, frame notes blank
- Recipe: `pencil` (code). Story: `paintlive`
- Negative: finished colour, color fill, polish, photo filter, uniform texture overlay, smeary ai detail, perfect vector outline, digital airbrush, photo tracing, heavy colour, perfect vector line, shade before line, smooth digital airbrush, uniform detail, filter brush strokes, photographic depth of field, random splatter, canvas texture pasted on top

### Impressionist Painting `impressionist-painting`
- Look: broken visible brushstrokes, dappled light, soft edges, everyday leisure scenes
- Palette: light-filled pastels, sunlit greens, violet shadows
- Best for: gardens, water, light studies
- Avoid: hard lines, black shadows
- Signature move: leaf light flickers over a table as touches change hue, never place
- What makes it this style: comma strokes, violet shadow, no black
- Recipe: `oil` (model). Story: `paintlive`
- Negative: outlines, dark glaze, hard lines, black shadows, photo filter, uniform texture overlay, smeary ai detail, photo under a paint filter, uniform strokes, airbrushed skin, frame, museum wall, photo movement under a filter, swimming texture, smooth digital airbrush, uniform detail, filter brush strokes, photographic depth of field, random splatter, canvas texture pasted on top

### Post-Impressionist Swirl `post-impressionist-swirl`
- Look: thick directional impasto strokes, swirling skies, bold outlines, vibrating color
- Palette: cobalt and ultramarine against chrome yellow, complementary contrasts
- Best for: night skies, landscapes, emotional intensity
- Avoid: smooth blending, muted palette
- Signature move: the sky keeps turning in ropes while the house stays firm
- What makes it this style: ridged directional paint, dark contour, yellow against blue
- Recipe: `oil` (model). Story: `paintlive`
- Negative: blended calm sky, smooth blending, photo filter, uniform texture overlay, smeary ai detail, photo under a paint filter, uniform strokes, airbrushed skin, frame, museum wall, photo movement under a filter, swimming texture, smooth digital airbrush, uniform detail, filter brush strokes, photographic depth of field, random splatter, canvas texture pasted on top

### Expressive Indian Miniature `expressive-indian-miniature`
- Look: flat jewel-toned planes, ornate botanical detail, profile figures, decorative architecture, ornamental borders
- Palette: lapis, vermilion, emerald, gold leaf, flat light
- Best for: royal courts, epics, mythology
- Avoid: perspective realism, 3D shading
- Signature move: a deer steps between flat terraces as each border flower opens
- What makes it this style: profile eye, gem colour, tiled floor, gold edge
- Recipe: `manuscript` (code). Story: `paintlive`
- Negative: perspective, cast shadow, perspective realism, 3d shading, photo filter, uniform texture overlay, smeary ai detail, modern perspective, mixed cultures, fake sacred text, random symbols, plastic shine, modern dress, fake latin, spinning letters, smooth digital airbrush, uniform detail, filter brush strokes, photographic depth of field, random splatter, canvas texture pasted on top

### Icon-Painting Inspired `icon-painting-inspired`
- Look: frontal simplified faces, large eyes, mineral colors, flat sacred geometry, gold grounds
- Palette: ochre, deep red, lapis, gold
- Best for: sacred, mythic, historical
- Avoid: realistic perspective, soft shading
- Signature move: the gold ground warms behind a still frontal face
- What makes it this style: ochre, long nose, dark olive skin, engraved halo
- Recipe: `folkart` (code). Story: `paintlive`
- Negative: smile, realistic depth, realistic perspective, soft shading, photo filter, uniform texture overlay, smeary ai detail, modern perspective, mixed cultures, fake sacred text, random symbols, plastic shine, modern dress, invented sacred symbols, perspective, mixed traditions, smooth digital airbrush, uniform detail, filter brush strokes, photographic depth of field, random splatter, canvas texture pasted on top

## Illustration and art movements

Group rules. Palette: movement's own limited palette, flat or patterned light. Staging: movement's shape rules and ornament around one subject. Details that prove it: edge treatment, pattern logic, print or paint surface. Keep out: mixing movements, copying a known work, modern gloss.

### Pulp / Vintage Paperback `pulp-vintage-paperback`
- Look: painted dramatic figures, bold diagonal composition, lurid adventure scenes
- Palette: saturated reds, yellows, deep shadow, dramatic light
- Best for: noir, adventure, retro sci-fi
- Avoid: minimalism, flat vector
- Signature move: a torch swings and the figure recoils toward us on the diagonal
- What makes it this style: hot key, torn cloth, dramatic hand, varnish
- Recipe: `poster` (code). Story: `paintlive`
- Negative: calm symmetry, nudity, minimalism, flat vector, mixing movements, copying a known work, modern gloss, smooth rgb gradient, many small ideas, false text, photo realism, clean edge where process is rough, more than one message, tiny copy, smooth digital airbrush, uniform detail, filter brush strokes, photographic depth of field, random splatter, canvas texture pasted on top

### Art Nouveau `art-nouveau`
- Look: flowing organic lines, decorative halos, ornamental floral borders, elegant elongated figures
- Palette: muted golds, sage, dusty rose, cream
- Best for: posters, portraits, decorative
- Avoid: hard geometry, realism
- Signature move: hair grows into vine and frames the turning face
- What makes it this style: whiplash line, halo disc, flat muted gold
- Recipe: `poster` (code). Story: `paintlive`
- Negative: straight grid, photo, hard geometry, realism, mixing movements, copying a known work, modern gloss, smooth rgb gradient, many small ideas, false text, photo realism, clean edge where process is rough, more than one message, tiny copy, smooth digital airbrush, uniform detail, filter brush strokes, photographic depth of field, random splatter, canvas texture pasted on top

### Art Deco Poster `art-deco-poster`
- Look: streamlined geometric forms, sunburst rays, symmetrical architecture, elegant stylized figures
- Palette: gold, black, cream, emerald, navy
- Best for: travel posters, luxury, cityscapes
- Avoid: organic mess, grit
- Signature move: rays open behind a tower and the ship noses in exactly centre
- What makes it this style: stepped shape, airbrush fade, chrome gold
- Recipe: `poster` (code). Story: `paintlive`
- Negative: curly vine, clutter, organic mess, grit, mixing movements, copying a known work, modern gloss, smooth rgb gradient, many small ideas, false text, photo realism, clean edge where process is rough, more than one message, tiny copy, smooth digital airbrush, uniform detail, filter brush strokes, photographic depth of field, random splatter, canvas texture pasted on top

### Mid-Century Travel Poster `mid-century-travel-poster`
- Look: simplified flat shapes, bold sky gradients, iconic landmarks, stylized figures
- Palette: warm sunset oranges, teal, cream, limited palette
- Best for: travel, places, retro branding
- Avoid: detail clutter, photorealism
- Signature move: three flat hills slide apart and a tiny train crosses the light
- What makes it this style: five inks, big sky fade, one landmark
- Recipe: `poster` (code). Story: `paintlive`
- Negative: fine texture, photo, detail clutter, photorealism, mixing movements, copying a known work, modern gloss, smooth rgb gradient, many small ideas, false text, photo realism, clean edge where process is rough, more than one message, tiny copy, smooth digital airbrush, uniform detail, filter brush strokes, photographic depth of field, random splatter, canvas texture pasted on top

### Pop Art `pop-art`
- Look: thick black outlines, Ben-Day dots, flat bold color, repeated iconic imagery
- Palette: primary red, yellow, blue, black
- Best for: bold graphics, portraits, merch
- Avoid: subtle shading, muted tones
- Signature move: the dots arrive offset and the tear freezes in four prints
- What makes it this style: fat outline, dot screen, red-yellow-blue
- Recipe: `poster` (code). Story: `paintlive`
- Negative: painterly blending, subtle shading, mixing movements, copying a known work, modern gloss, smooth rgb gradient, many small ideas, false text, photo realism, clean edge where process is rough, more than one message, tiny copy, smooth digital airbrush, uniform detail, filter brush strokes, photographic depth of field, random splatter, canvas texture pasted on top

### Bauhaus / Swiss Modernist `bauhaus-swiss-modernist`
- Look: geometric primitives, strict grids, asymmetric balance, bold type-free composition
- Palette: red, black, yellow, blue, off-white
- Best for: abstract posters, design pieces
- Avoid: ornament, organic shapes
- Signature move: a circle stops on the grid line and the bar answers
- What makes it this style: red, black, white space, strict alignment
- Recipe: `geometric` (code). Story: `paintlive`
- Negative: ornament, gradient, organic shapes, mixing movements, copying a known work, modern gloss, random noise, many effects, extra text, photorealistic scenery, muddy blur, extra colours, soft shadows, smooth digital airbrush, uniform detail, filter brush strokes, photographic depth of field, random splatter, canvas texture pasted on top

### Children's Picture Book `children-s-picture-book`
- Look: soft rounded characters, textured digital gouache or pencil, simple expressive faces, cozy detailed scenes
- Palette: warm friendly palettes, soft daylight
- Best for: kids' books, gentle stories
- Avoid: scary, gritty, realistic
- Signature move: the bear checks under the bed and the lamp warms the page
- What makes it this style: grainy gouache, tiny jokes, rounded faces
- Recipe: `storybook` (model). Story: `paintlive`
- Negative: sharp realism, fear, scary, gritty, realistic, mixing movements, copying a known work, modern gloss, neon glow, hyper-detail on faces, photo texture, existing characters, hard digital edge, sharp vector edges, fast action, smooth digital airbrush, uniform detail, filter brush strokes, photographic depth of field, random splatter, canvas texture pasted on top

### Fantasy Concept Art & Matte Painting `fantasy-concept-art-matte-painting`
- Look: painterly digital realism, epic scale, atmospheric perspective, tiny figures in vast landscapes
- Palette: cinematic color grading, god rays, haze
- Best for: worldbuilding, fantasy, sci-fi vistas
- Avoid: flat cartoon, clutter
- Signature move: clouds part and scale is told by one bird crossing
- What makes it this style: pale far planes, brushed detail, tiny party
- Recipe: `surreal` (model). Story: `paintlive`
- Negative: centred close face, flat cartoon, clutter, mixing movements, copying a known work, modern gloss, photo under a paint filter, uniform strokes, airbrushed skin, frame, museum wall, random chaos, horror sting, smooth digital airbrush, uniform detail, filter brush strokes, photographic depth of field, random splatter, canvas texture pasted on top

### Dark Fantasy Illustration `dark-fantasy-illustration`
- Look: heavy painterly forms, ruined architecture, armored figures, ominous scale
- Palette: desaturated earth tones, ember orange, fog gray, low-key light
- Best for: grimdark, horror fantasy
- Avoid: bright cheerful color
- Signature move: a helm lifts and ash falls from the dead king's shoulders
- What makes it this style: huge black mass, thin light, ruin
- Recipe: `surreal` (model). Story: `paintlive`
- Negative: bright heroic palette, gore, bright cheerful color, mixing movements, copying a known work, modern gloss, photo under a paint filter, uniform strokes, airbrushed skin, frame, museum wall, random chaos, horror sting, smooth digital airbrush, uniform detail, filter brush strokes, photographic depth of field, random splatter, canvas texture pasted on top

### Cinematic Photorealism `cinematic-photorealism`
- Look: photographic realism, real lenses and depth of field, natural skin texture, film grading
- Palette: naturalistic cinematic grading, motivated light
- Best for: realistic scenes, film stills, advertising
- Avoid: illustrated line, cartoon proportions
- Signature move: focus moves from rain on glass to a face behind it
- What makes it this style: lens blur, real skin, practical light
- Recipe: `photolive` (model). Story: `paintlive`
- Negative: cg gloss, plastic, illustrated line, cartoon proportions, mixing movements, copying a known work, modern gloss, fake blur, double limbs, hdr halo, oversaturation, composite edges, warped faces, video-game camera, smooth digital airbrush, uniform detail, filter brush strokes, photographic depth of field, random splatter, canvas texture pasted on top

### Line Art / Continuous Line `line-art-continuous-line`
- Look: one continuous black line, spare white space, elegant metaphor, objects transforming into each other
- Palette: black line on white, optional single accent
- Best for: minimal logos, tattoos, explainers
- Avoid: color fill, shading
- Signature move: one line leaves a cup, becomes a road, then a sleeping face
- What makes it this style: unbroken line, white air
- Recipe: `pencil` (code). Story: `paintlive`
- Negative: shading, color fill, mixing movements, copying a known work, modern gloss, perfect vector outline, digital airbrush, photo tracing, heavy colour, perfect vector line, shade before line, smooth digital airbrush, uniform detail, filter brush strokes, photographic depth of field, random splatter, canvas texture pasted on top

## Drawing and painting media

Group rules. Palette: the real range of the medium on its usual ground. Staging: subject arranged for the medium: line for pens, mass for washes, edge for pastels. Details that prove it: grain, bleed, hatching, lifted lights, unpainted margins. Keep out: digital airbrush, filter look, perfect blending.

### Alla prima oil `alla-prima-oil`
- Look: Wet confident strokes completed in one sitting
- Signature move: eight wet strokes and the pear is there
- What makes it this style: soft lost edge, thick light
- Recipe: `oil` (model). Story: `paintlive`
- Negative: glaze, hours of blending, digital airbrush, filter look, perfect blending, photo under a paint filter, uniform strokes, airbrushed skin, frame, museum wall, photo movement under a filter, swimming texture, smooth digital airbrush, uniform detail, filter brush strokes, photographic depth of field, random splatter, canvas texture pasted on top

### Palette knife `palette-knife`
- Look: Thick scraped paint ridges
- Signature move: the knife drags two colours and lifts a ridge
- What makes it this style: flat scraped slab, sharp lip
- Recipe: `oil` (model). Story: `paintlive`
- Negative: brush hair, digital airbrush, filter look, perfect blending, photo under a paint filter, uniform strokes, airbrushed skin, frame, museum wall, photo movement under a filter, swimming texture, smooth digital airbrush, uniform detail, filter brush strokes, photographic depth of field, random splatter, canvas texture pasted on top

### Glazed oil `glazed-oil`
- Look: Layered transparent color and luminous shadow
- Signature move: a thin red film settles and the shadow wakes
- What makes it this style: glowing dark, varnish depth
- Recipe: `oil` (model). Story: `paintlive`
- Negative: chalky matte, digital airbrush, filter look, perfect blending, photo under a paint filter, uniform strokes, airbrushed skin, frame, museum wall, photo movement under a filter, swimming texture, smooth digital airbrush, uniform detail, filter brush strokes, photographic depth of field, random splatter, canvas texture pasted on top

### Egg tempera `egg-tempera`
- Look: Fine matte hatching on gessoed panel
- Signature move: tiny strokes lace together over green earth
- What makes it this style: fine hatch, matte gold, clean edge
- Recipe: `oil` (model). Story: `paintlive`
- Negative: impasto, digital airbrush, filter look, perfect blending, photo under a paint filter, uniform strokes, airbrushed skin, frame, museum wall, photo movement under a filter, swimming texture, smooth digital airbrush, uniform detail, filter brush strokes, photographic depth of field, random splatter, canvas texture pasted on top

### Buon fresco `buon-fresco`
- Look: Color sunk into matte lime plaster
- Signature move: wet plaster drinks blue before the edge dries
- What makes it this style: matte lime, day-seams, worn patch
- Recipe: `mural` (code). Story: `paintlive`
- Negative: shine, digital airbrush, filter look, perfect blending, modern perspective, mixed cultures, fake sacred text, random symbols, plastic shine, modern dress, 3d turns, invented writing, smooth digital airbrush, uniform detail, filter brush strokes, photographic depth of field, random splatter, canvas texture pasted on top

### Encaustic `encaustic`
- Look: Textured translucent wax and embedded color
- Signature move: a hot iron passes and wax swims round a leaf
- What makes it this style: translucent skin, drips, buried scraps
- Recipe: `mural` (code). Story: `paintlive`
- Negative: crisp flat paint, digital airbrush, filter look, perfect blending, modern perspective, mixed cultures, fake sacred text, random symbols, plastic shine, modern dress, 3d turns, invented writing, smooth digital airbrush, uniform detail, filter brush strokes, photographic depth of field, random splatter, canvas texture pasted on top

### Acrylic pour `acrylic-pour`
- Look: Marbled cells and flowing paint
- Signature move: a cup lifts and cells bloom outward
- What makes it this style: marbled cells, glossy edge
- Recipe: `abstract` (code). Story: `paintlive`
- Negative: figure drawing, digital airbrush, filter look, perfect blending, random noise, many effects, extra text, photorealistic scenery, muddy blur, story characters, smooth digital airbrush, uniform detail, filter brush strokes, photographic depth of field, random splatter, canvas texture pasted on top

### Alcohol ink `alcohol-ink`
- Look: Transparent blooms and crisp dried edges
- Signature move: a drop pushes colour into a ringed bloom
- What makes it this style: hard tide line, jewel dye
- Recipe: `pencil` (code). Story: `paintlive`
- Negative: opaque paint, digital airbrush, filter look, perfect blending, perfect vector outline, photo tracing, heavy colour, perfect vector line, shade before line, smooth digital airbrush, uniform detail, filter brush strokes, photographic depth of field, random splatter, canvas texture pasted on top

### Alcohol marker `alcohol-marker`
- Look: alcohol marker illustration on smooth marker paper, streaked overlapping strokes building darker bands, bleed dots at stroke ends, saturated cool greys and bright hues, crisp fineliner outlines, white gel pen highlights
- Signature move: strokes overlap into a darker band, white pen pops
- What makes it this style: streaks, bleed dots
- Recipe: `pencil` (code). Story: `paintlive`
- Negative: smooth paint, digital airbrush, filter look, perfect blending, perfect vector outline, photo tracing, heavy colour, perfect vector line, shade before line, smooth digital airbrush, uniform detail, filter brush strokes, photographic depth of field, random splatter, canvas texture pasted on top

### Ballpoint realism `ballpoint-realism`
- Look: Fine blue-pen realistic texture
- Signature move: thousands of blue hairs build an eye
- What makes it this style: pen sheen, indented paper
- Recipe: `pencil` (code). Story: `paintlive`
- Negative: other colour, digital airbrush, filter look, perfect blending, perfect vector outline, photo tracing, heavy colour, perfect vector line, shade before line, smooth digital airbrush, uniform detail, filter brush strokes, photographic depth of field, random splatter, canvas texture pasted on top

### Fountain pen sketch `fountain-pen-sketch`
- Look: Wet ink line and broken washes
- Signature move: a nib catches, floods, water pulls the line
- What makes it this style: wet black, grey bloom
- Recipe: `pencil` (code). Story: `paintlive`
- Negative: dry pencil, digital airbrush, filter look, perfect blending, perfect vector outline, photo tracing, heavy colour, perfect vector line, shade before line, smooth digital airbrush, uniform detail, filter brush strokes, photographic depth of field, random splatter, canvas texture pasted on top

### Brush pen `brush-pen`
- Look: black brush pen drawing on white paper, thick-to-thin variable strokes, dry split brush texture at stroke ends, rapid gestural figure, ink pooling at turns, one hair-thin flick line
- Signature move: one slap of brush, one hair-thin escape
- What makes it this style: thick-thin, dry split
- Recipe: `inkwash` (model). Story: `paintlive`
- Negative: even line, digital airbrush, filter look, perfect blending, western shading, filled sky, fake characters, calligraphy gibberish, glossy colour, mixed cultures, filled backgrounds, outline boil, smooth digital airbrush, uniform detail, filter brush strokes, photographic depth of field, random splatter, canvas texture pasted on top

### Stipple ink `stipple-ink`
- Look: stipple ink drawing on white paper, form built entirely from thousands of black dots, dense clusters for shadow, sparse dots for light, no lines, a skull rendered round by dot density
- Signature move: dots crowd in until a skull turns round
- What makes it this style: pure dot tone
- Recipe: `pencil` (code). Story: `paintlive`
- Negative: line, smear, digital airbrush, filter look, perfect blending, perfect vector outline, photo tracing, heavy colour, perfect vector line, shade before line, smooth digital airbrush, uniform detail, filter brush strokes, photographic depth of field, random splatter, canvas texture pasted on top

### Crosshatching `crosshatching`
- Look: pen and ink crosshatching on white paper, layered sets of fine parallel lines at different angles, denser crossings in shadow, form modelled like an engraving, black ink only, sphere turning into shade
- Signature move: hatch crosses hatch and the sphere rolls into shade
- What makes it this style: angled layers
- Recipe: `pencil` (code). Story: `paintlive`
- Negative: grey wash, digital airbrush, filter look, perfect blending, perfect vector outline, photo tracing, heavy colour, perfect vector line, shade before line, smooth digital airbrush, uniform detail, filter brush strokes, photographic depth of field, random splatter, canvas texture pasted on top

### Silverpoint `silverpoint`
- Look: Fine warm-grey metal marks on prepared paper
- Signature move: the pale line slowly warms to brown
- What makes it this style: hair metal line, coated ground
- Recipe: `pencil` (code). Story: `paintlive`
- Negative: black, erasing, digital airbrush, filter look, perfect blending, perfect vector outline, photo tracing, heavy colour, perfect vector line, shade before line, smooth digital airbrush, uniform detail, filter brush strokes, photographic depth of field, random splatter, canvas texture pasted on top

### Conté sanguine `conte-sanguine`
- Look: Earth-red chalk contour and tonal hatching
- Signature move: red chalk turns on its side to make a shoulder
- What makes it this style: earth red, paper tone, rub
- Recipe: `pastel` (model). Story: `paintlive`
- Negative: many hues, digital airbrush, filter look, perfect blending, perfect vector outline, photo tracing, heavy colour, glossy highlights, smooth digital airbrush, uniform detail, filter brush strokes, photographic depth of field, random splatter, canvas texture pasted on top

### Oil pastel `oil-pastel`
- Look: oil pastel drawing on toned paper, thick waxy strokes with crusty buildup, scraped-back sgraffito highlights, bold saturated colours, broken stick marks, paper showing through gaps
- Signature move: a thick stick breaks and a coin scrapes the light
- What makes it this style: waxy crust, scratch
- Recipe: `pastel` (model). Story: `paintlive`
- Negative: thin wash, digital airbrush, filter look, perfect blending, perfect vector outline, photo tracing, heavy colour, glossy highlights, smooth digital airbrush, uniform detail, filter brush strokes, photographic depth of field, random splatter, canvas texture pasted on top

### Graphite powder `graphite-powder`
- Look: Smooth smoky tone with erased light
- Signature move: powder is blown, erased, and fog has a tree
- What makes it this style: smoke grey, lifted light
- Recipe: `pencil` (code). Story: `paintlive`
- Negative: hard line, digital airbrush, filter look, perfect blending, perfect vector outline, photo tracing, heavy colour, perfect vector line, shade before line, smooth digital airbrush, uniform detail, filter brush strokes, photographic depth of field, random splatter, canvas texture pasted on top

### Blue pencil layout `blue-pencil-layout`
- Look: Light blue construction lines and loose form
- Signature move: light blue ovals become a running fox in ink-free lines
- What makes it this style: non-photo blue, loose axis
- Recipe: `pencil` (code). Story: `paintlive`
- Negative: black finish, digital airbrush, filter look, perfect blending, perfect vector outline, photo tracing, heavy colour, perfect vector line, shade before line, smooth digital airbrush, uniform detail, filter brush strokes, photographic depth of field, random splatter, canvas texture pasted on top

### Water-soluble pencil `water-soluble-pencil`
- Look: Pencil edge dissolving into wash
- Signature move: a wet brush touches pencil and it melts downstream
- What makes it this style: half line half wash
- Recipe: `pencil` (code). Story: `paintlive`
- Negative: oil, digital airbrush, filter look, perfect blending, perfect vector outline, photo tracing, heavy colour, perfect vector line, shade before line, smooth digital airbrush, uniform detail, filter brush strokes, photographic depth of field, random splatter, canvas texture pasted on top

### Coffee painting `coffee-painting`
- Look: Brown transparent stains and dry edges
- Signature move: a cup ring dries into a moon
- What makes it this style: brown only, tide mark
- Recipe: `oil` (model). Story: `paintlive`
- Negative: other hue, digital airbrush, filter look, perfect blending, photo under a paint filter, uniform strokes, airbrushed skin, frame, museum wall, photo movement under a filter, swimming texture, smooth digital airbrush, uniform detail, filter brush strokes, photographic depth of field, random splatter, canvas texture pasted on top

### Airbrush `airbrush`
- Look: Soft gradients, masks and crisp highlights
- Signature move: a mask lifts and a razor edge remains in soft fade
- What makes it this style: spray gradient, star light
- Recipe: `surreal` (model). Story: `paintlive`
- Negative: brush marks, digital airbrush, filter look, perfect blending, photo under a paint filter, uniform strokes, airbrushed skin, frame, museum wall, random chaos, horror sting, smooth digital airbrush, uniform detail, filter brush strokes, photographic depth of field, random splatter, canvas texture pasted on top

### Spray-paint fade `spray-paint-fade`
- Look: Aerosol overspray and layered fade
- Signature move: the can arcs and violet fades to pink over a wall
- What makes it this style: overspray, drip, cap dots
- Recipe: `spray` (code). Story: `paintlive`
- Negative: brush, real tag, digital airbrush, filter look, perfect blending, smooth rgb gradient, many small ideas, false text, photo realism, clean edge where process is rough, clean vector edges, smooth digital airbrush, uniform detail, filter brush strokes, photographic depth of field, random splatter, canvas texture pasted on top

### Drip painting `drip-painting`
- Look: Overlapping poured line and paint web
- Signature move: a stick swings and black lace falls over silver
- What makes it this style: looping threads, floor view
- Recipe: `action` (code). Story: `paintlive`
- Negative: image, brush, digital airbrush, filter look, perfect blending, photo under a paint filter, uniform strokes, airbrushed skin, frame, museum wall, fades, symmetrical splats, smooth digital airbrush, uniform detail, filter brush strokes, photographic depth of field, random splatter, canvas texture pasted on top

### Finger painting `finger-painting`
- Look: finger painting on paper, ridged fingertip and palm marks, thick poster paint in simple primary colours, colours mixed into brown mud where they overlap, childlike landscape of hills and sun
- Signature move: five fingers drag a hill into being
- What makes it this style: ridges, mixed mud
- Recipe: `poster` (code). Story: `paintlive`
- Negative: tools, digital airbrush, filter look, perfect blending, smooth rgb gradient, many small ideas, false text, photo realism, clean edge where process is rough, more than one message, tiny copy, smooth digital airbrush, uniform detail, filter brush strokes, photographic depth of field, random splatter, canvas texture pasted on top

### Enamel painting `enamel-painting`
- Look: vitreous enamel painting on copper, glassy fired colours in cobalt, turquoise, ruby and white, high gloss surface, thin copper rim showing at the edges, small fine-detailed miniature scene
- Signature move: heat passes and dull powder flashes to glass colour
- What makes it this style: copper rim, gloss
- Recipe: `oil` (model). Story: `paintlive`
- Negative: matte, digital airbrush, filter look, perfect blending, photo under a paint filter, uniform strokes, airbrushed skin, frame, museum wall, photo movement under a filter, swimming texture, smooth digital airbrush, uniform detail, filter brush strokes, photographic depth of field, random splatter, canvas texture pasted on top

### Portrait miniature `portrait-miniature`
- Look: Tiny soft portrait in oval frame
- Signature move: a locket opens on a blinking tiny face
- What makes it this style: stipple skin, ivory, gold oval
- Recipe: `oil` (model). Story: `paintlive`
- Negative: wall scale, digital airbrush, filter look, perfect blending, photo under a paint filter, uniform strokes, airbrushed skin, museum wall, photo movement under a filter, swimming texture, smooth digital airbrush, uniform detail, filter brush strokes, photographic depth of field, random splatter, canvas texture pasted on top

### Expressive calligraphy `expressive-calligraphy`
- Look: Letter-like black strokes and empty space
- Signature move: a stroke falls, lifts, and silence follows
- What makes it this style: letter-like mark, dry tail
- Recipe: `kinetic` (code). Story: `paintlive`
- Negative: readable text, digital airbrush, filter look, perfect blending, misspelled letters, many fonts, decorative clutter, warped text, drop shadow, random bounces, more than 7 words at once, smooth digital airbrush, uniform detail, filter brush strokes, photographic depth of field, random splatter, canvas texture pasted on top

### Ink splash `ink-splash`
- Look: Wet black ink explosion and fine detail
- Signature move: ink bursts; the burst has a crane's neck
- What makes it this style: splat plus fine pen
- Recipe: `inkwash` (model). Story: `paintlive`
- Negative: tidy edge, digital airbrush, filter look, perfect blending, western shading, filled sky, fake characters, calligraphy gibberish, glossy colour, mixed cultures, filled backgrounds, outline boil, smooth digital airbrush, uniform detail, filter brush strokes, photographic depth of field, random splatter, canvas texture pasted on top

### Nihonga `nihonga`
- Look: Mineral pigment, gold leaf and seasonal subject
- Signature move: gold flakes drift onto a mineral blue pine
- What makes it this style: grainy pigment, seasonal pause
- Recipe: `oil` (model). Story: `paintlive`
- Negative: oil gloss, digital airbrush, filter look, perfect blending, photo under a paint filter, uniform strokes, airbrushed skin, frame, museum wall, photo movement under a filter, swimming texture, smooth digital airbrush, uniform detail, filter brush strokes, photographic depth of field, random splatter, canvas texture pasted on top

### Digital speedpaint `digital-speedpaint`
- Look: Loose broad shapes and dramatic value
- Signature move: big value slabs snap into a city in seconds
- What makes it this style: textured brush, focal light
- Recipe: `generative` (code). Story: `paintlive`
- Negative: line clean-up, digital airbrush, filter look, perfect blending, random noise, many effects, extra text, photorealistic scenery, muddy blur, random colour change, more than one rule, smooth digital airbrush, uniform detail, filter brush strokes, photographic depth of field, random splatter, canvas texture pasted on top

### Digital cel illustration `digital-cel-illustration`
- Look: digital cel-shaded illustration, crisp clean lineart, flat base colours with one hard-edged shadow tone, glossy anime-style eyes with sharp highlights, smooth gradient background
- Signature move: a shade shape slides across the cheek and the eye shines
- What makes it this style: two-tone, crisp line
- Recipe: `generative` (code). Story: `paintlive`
- Negative: painterly mix, digital airbrush, filter look, perfect blending, random noise, many effects, extra text, photorealistic scenery, muddy blur, random colour change, more than one rule, smooth digital airbrush, uniform detail, filter brush strokes, photographic depth of field, random splatter, canvas texture pasted on top

### Photobash `photobash`
- Look: Combined photo texture and painted edges
- Signature move: a photo cliff gets painted fog and a temple
- What makes it this style: texture plus paint, matched light
- Recipe: `collage` (code). Story: `paintlive`
- Negative: raw collage seams, digital airbrush, filter look, perfect blending, smooth vector look, shadows in different directions, crowded scraps, digital glow, smooth floating, clean vector edges, every piece moving, smooth digital airbrush, uniform detail, filter brush strokes, photographic depth of field, random splatter, canvas texture pasted on top

### Dithered pixel illustration `dithered-pixel-illustration`
- Look: Limited palette and checker dithering
- Signature move: checker dots shift as dusk comes
- What makes it this style: few colours, ordered dither
- Recipe: `generative` (code). Story: `paintlive`
- Negative: smooth gradient, digital airbrush, filter look, perfect blending, random noise, many effects, extra text, photorealistic scenery, muddy blur, random colour change, more than one rule, smooth digital airbrush, uniform detail, filter brush strokes, photographic depth of field, random splatter, canvas texture pasted on top

### Doodle wall `doodle-wall`
- Look: Dense black-and-white doodles filling a room
- Signature move: doodles spread from a corner until the chair is gone
- What makes it this style: black marker, no gaps
- Recipe: `mural` (code). Story: `paintlive`
- Negative: colour, digital airbrush, filter look, perfect blending, modern perspective, mixed cultures, fake sacred text, random symbols, plastic shine, modern dress, 3d turns, invented writing, smooth digital airbrush, uniform detail, filter brush strokes, photographic depth of field, random splatter, canvas texture pasted on top

### Travel journal `travel-journal`
- Look: Sketch, ticket, notes and watercolor
- Signature move: the ticket is taped, wash dries, the train leaves the page
- What makes it this style: scraps, quick sketch, stamp blank
- Recipe: `watercolor` (model). Story: `paintlive`
- Negative: polished layout, digital airbrush, filter look, perfect blending, neon glow, hyper-detail on faces, photo texture, existing characters, hard digital edge, hard wipes, opaque fills, smooth digital airbrush, uniform detail, filter brush strokes, photographic depth of field, random splatter, canvas texture pasted on top

### Bullet journal `bullet-journal`
- Look: Neat tracker, icons and paper tape
- Signature move: one box is ticked and the week fills with icons
- What makes it this style: dot grid, washi tape
- Recipe: `pencil` (code). Story: `paintlive`
- Negative: messy paint, digital airbrush, filter look, perfect blending, perfect vector outline, photo tracing, heavy colour, perfect vector line, shade before line, smooth digital airbrush, uniform detail, filter brush strokes, photographic depth of field, random splatter, canvas texture pasted on top

### Sidewalk chalk illusion `sidewalk-chalk-illusion`
- Look: Anamorphic street drawing and chalk grain
- Signature move: a walker steps and the chalk hole snaps into depth
- What makes it this style: stretched drawing, chalk dust
- Recipe: `pastel` (model). Story: `paintlive`
- Negative: studio render, digital airbrush, filter look, perfect blending, perfect vector outline, photo tracing, heavy colour, glossy highlights, smooth digital airbrush, uniform detail, filter brush strokes, photographic depth of field, random splatter, canvas texture pasted on top

### Wall mural `wall-mural`
- Look: Large wall figure integrated with architecture
- Signature move: a painted giant's hand meets the real window
- What makes it this style: brick, scaffold, street scale
- Recipe: `spray` (code). Story: `paintlive`
- Negative: canvas frame, digital airbrush, filter look, perfect blending, smooth rgb gradient, many small ideas, false text, photo realism, clean edge where process is rough, clean vector edges, smooth digital airbrush, uniform detail, filter brush strokes, photographic depth of field, random splatter, canvas texture pasted on top

## Modern and contemporary movements

Group rules. Palette: movement palette, often reduced or raw, gallery-neutral light. Staging: the movement's central idea made visible in form or placement. Details that prove it: material honesty: paint edge, found object, repetition, scale. Keep out: copying a famous work, decorative imitation, lettering.

### Action painting `action-painting`
- Look: Violent drips, flung paint and full-arm gesture across a huge canvas
- Signature move: an arm swings from the shoulder and the paint lands like a whip crack
- What makes it this style: flung line, floor canvas, footprints
- Recipe: `action` (code). Story: `paintlive`
- Negative: careful edge, copying a famous work, decorative imitation, lettering, photo under a paint filter, uniform strokes, airbrushed skin, frame, museum wall, fades, symmetrical splats, smooth digital airbrush, uniform detail, filter brush strokes, photographic depth of field, random splatter, canvas texture pasted on top

### Abstract illusionism `abstract-illusionism`
- Look: Floating abstract brushstrokes with painted shadows that seem to hover above the canvas
- Signature move: a brushstroke lifts, floats, and its shadow stays
- What makes it this style: hovering mark, drop shade
- Recipe: `geometric` (code). Story: `paintlive`
- Negative: flat design, copying a famous work, decorative imitation, lettering, random noise, many effects, extra text, photorealistic scenery, muddy blur, extra colours, soft shadows, smooth digital airbrush, uniform detail, filter brush strokes, photographic depth of field, random splatter, canvas texture pasted on top

### American Scene painting `american-scene-painting`
- Look: Earthy small-town streets, farms and workers in plain narrative realism
- Signature move: a farmer shuts a gate and the whole town is visible
- What makes it this style: earth tones, plain story
- Recipe: `oil` (model). Story: `paintlive`
- Negative: abstraction, copying a famous work, decorative imitation, lettering, photo under a paint filter, uniform strokes, airbrushed skin, frame, museum wall, photo movement under a filter, swimming texture, smooth digital airbrush, uniform detail, filter brush strokes, photographic depth of field, random splatter, canvas texture pasted on top

### Australian Tonalism `australian-tonalism`
- Look: Hushed blurred tones, misty streets and almost no outline
- Signature move: a lamp post is all that survives the mist
- What makes it this style: blurred tone, no line
- Recipe: `oil` (model). Story: `paintlive`
- Negative: sharp detail, copying a famous work, decorative imitation, lettering, photo under a paint filter, uniform strokes, airbrushed skin, frame, museum wall, photo movement under a filter, swimming texture, smooth digital airbrush, uniform detail, filter brush strokes, photographic depth of field, random splatter, canvas texture pasted on top

### Art informel `art-informel`
- Look: Rough gestural mark and thick matter with no planned form
- Signature move: matter is thrown, scraped, left
- What makes it this style: crust, gouge, no plan
- Recipe: `abstract` (code). Story: `paintlive`
- Negative: figure, copying a famous work, decorative imitation, lettering, random noise, many effects, extra text, photorealistic scenery, muddy blur, story characters, smooth digital airbrush, uniform detail, filter brush strokes, photographic depth of field, random splatter, canvas texture pasted on top

### Auto-destructive art `auto-destructive-art`
- Look: Corroded, torn and burning canvas caught as it falls apart
- Signature move: acid eats the sheet and the hole becomes the picture
- What makes it this style: burn edge, falling scraps
- Recipe: `abstract` (code). Story: `paintlive`
- Negative: finished surface, copying a famous work, decorative imitation, lettering, random noise, many effects, extra text, photorealistic scenery, muddy blur, story characters, smooth digital airbrush, uniform detail, filter brush strokes, photographic depth of field, random splatter, canvas texture pasted on top

### Bay Area Figurative `bay-area-figurative`
- Look: Loose broad figures in strong California light and flat color planes
- Signature move: a bather turns as light slabs slide across them, clothed
- What makes it this style: broad planes, coastal colour
- Recipe: `oil` (model). Story: `paintlive`
- Negative: fine detail, copying a famous work, decorative imitation, lettering, photo under a paint filter, uniform strokes, airbrushed skin, frame, museum wall, photo movement under a filter, swimming texture, smooth digital airbrush, uniform detail, filter brush strokes, photographic depth of field, random splatter, canvas texture pasted on top

### Capitalist realism painting `capitalist-realism-painting`
- Look: 1960s German oil painting after a photo, household goods and advertisement imagery, grey and muted colour, soft horizontal blur dragged across the wet paint, cool ironic flat light
- Signature move: a smiling advert is dragged grey sideways
- What makes it this style: blur, household goods
- Recipe: `poster` (code). Story: `paintlive`
- Negative: bright sell, real brand, copying a famous work, decorative imitation, lettering, smooth rgb gradient, many small ideas, false text, photo realism, clean edge where process is rough, more than one message, tiny copy, smooth digital airbrush, uniform detail, filter brush strokes, photographic depth of field, random splatter, canvas texture pasted on top

### Classical Realism revival `classical-realism-revival`
- Look: Atelier-trained figure, smooth modeling and north light
- Signature move: chalk turns to bone, muscle, then skin under north light
- What makes it this style: measured form, calm back
- Recipe: `oil` (model). Story: `paintlive`
- Negative: loose splash, copying a famous work, decorative imitation, lettering, photo under a paint filter, uniform strokes, airbrushed skin, frame, museum wall, photo movement under a filter, swimming texture, smooth digital airbrush, uniform detail, filter brush strokes, photographic depth of field, random splatter, canvas texture pasted on top

### Cobra group `cobra-group`
- Look: Childlike beasts, raw bright color and fast heavy brushwork
- Signature move: a mask-beast is slapped down in four colours and laughs
- What makes it this style: raw line, thick hue
- Recipe: `oil` (model). Story: `paintlive`
- Negative: refinement, copying a famous work, decorative imitation, lettering, photo under a paint filter, uniform strokes, airbrushed skin, frame, museum wall, photo movement under a filter, swimming texture, smooth digital airbrush, uniform detail, filter brush strokes, photographic depth of field, random splatter, canvas texture pasted on top

### Color field painting `color-field-painting`
- Look: colour field painting on large raw canvas, huge soft-edged stained rectangles of deep red, maroon and orange, thin washes soaked into cotton duck, no brushstrokes, quiet glowing edges
- Signature move: a red field slowly deepens and its edge breathes
- What makes it this style: vast soft rectangles
- Recipe: `geometric` (code). Story: `paintlive`
- Negative: objects, copying a famous work, decorative imitation, lettering, random noise, many effects, extra text, photorealistic scenery, muddy blur, extra colours, soft shadows, smooth digital airbrush, uniform detail, filter brush strokes, photographic depth of field, random splatter, canvas texture pasted on top

### Computer art pioneers `computer-art-pioneers`
- Look: 1960s plotter lines, grids and algorithmic squares on paper
- Signature move: the pen plotter draws one square too crooked, then another
- What makes it this style: black line, grid error
- Recipe: `generative` (code). Story: `paintlive`
- Negative: brush, colour, copying a famous work, decorative imitation, lettering, random noise, many effects, extra text, photorealistic scenery, muddy blur, random colour change, more than one rule, smooth digital airbrush, uniform detail, filter brush strokes, photographic depth of field, random splatter, canvas texture pasted on top

### Concrete art `concrete-art`
- Look: concrete art painting, strict geometric shapes in flat unmodulated colour, squares, circles and bars arranged by mathematical rule, primary colours with black and white, smooth hard edges
- Signature move: three shapes rotate by rule and land exactly
- What makes it this style: flat maths colour
- Recipe: `geometric` (code). Story: `paintlive`
- Negative: hand wobble, copying a famous work, decorative imitation, lettering, random noise, many effects, extra text, photorealistic scenery, muddy blur, extra colours, soft shadows, smooth digital airbrush, uniform detail, filter brush strokes, photographic depth of field, random splatter, canvas texture pasted on top

### Crystal Cubism `crystal-cubism`
- Look: crystal cubism oil painting circa 1917, still life of guitar, bottle and fruit bowl broken into tight overlapping flat planes, clear geometry, calm browns, greys and muted blues, smooth paint
- Signature move: a guitar's planes lock like a box
- What makes it this style: tight clear facets
- Recipe: `geometric` (code). Story: `paintlive`
- Negative: smoke blending, copying a famous work, decorative imitation, lettering, random noise, many effects, extra text, photorealistic scenery, muddy blur, extra colours, soft shadows, smooth digital airbrush, uniform detail, filter brush strokes, photographic depth of field, random splatter, canvas texture pasted on top

### Cubo-Futurism `cubo-futurism`
- Look: cubo-futurist painting circa 1913, figures built from metallic shaded cones and cylinders, rhythmic repeated facets suggesting motion, grey, ochre and steel blue, a cyclist fragmented into speed
- Signature move: cones and tubes tip forward and the cyclist is gone by
- What makes it this style: metallic shade, rhythm
- Recipe: `geometric` (code). Story: `paintlive`
- Negative: stillness, copying a famous work, decorative imitation, lettering, random noise, many effects, extra text, photorealistic scenery, muddy blur, extra colours, soft shadows, smooth digital airbrush, uniform detail, filter brush strokes, photographic depth of field, random splatter, canvas texture pasted on top

### Cynical realism `cynical-realism`
- Look: Laughing pink-faced figures, bald heads and empty blue sky
- Signature move: the bald man laughs, laughs, and the sky stays blue
- What makes it this style: pink face, dead cheer
- Recipe: `oil` (model). Story: `paintlive`
- Negative: tragedy staging, copying a famous work, decorative imitation, lettering, photo under a paint filter, uniform strokes, airbrushed skin, frame, museum wall, photo movement under a filter, swimming texture, smooth digital airbrush, uniform detail, filter brush strokes, photographic depth of field, random splatter, canvas texture pasted on top

### Danish Golden Age painting `danish-golden-age-painting`
- Look: Clear cool light, tidy harbour and modest everyday scene
- Signature move: a flag-free boat enters and rope is coiled
- What makes it this style: cool clarity, tidy quay
- Recipe: `oil` (model). Story: `paintlive`
- Negative: storm, copying a famous work, decorative imitation, lettering, photo under a paint filter, uniform strokes, airbrushed skin, frame, museum wall, photo movement under a filter, swimming texture, smooth digital airbrush, uniform detail, filter brush strokes, photographic depth of field, random splatter, canvas texture pasted on top

### Dansaekhwa `dansaekhwa`
- Look: Korean monochrome canvas with repeated rubbed, pulled and soaked marks
- Signature move: a hand pulls the same mark until the cloth answers
- What makes it this style: soaked hemp, one tone
- Recipe: `abstract` (code). Story: `paintlive`
- Negative: image, copying a famous work, decorative imitation, lettering, random noise, many effects, extra text, photorealistic scenery, muddy blur, story characters, smooth digital airbrush, uniform detail, filter brush strokes, photographic depth of field, random splatter, canvas texture pasted on top

### Dau al Set `dau-al-set`
- Look: Dreamlike moonlit signs, devils and dark magical symbols
- Signature move: a moon devil unties a knot of signs
- What makes it this style: night glow, symbol scatter
- Recipe: `collage` (code). Story: `paintlive`
- Negative: daylight, copying a famous work, decorative imitation, lettering, smooth vector look, shadows in different directions, crowded scraps, digital glow, smooth floating, clean vector edges, every piece moving, smooth digital airbrush, uniform detail, filter brush strokes, photographic depth of field, random splatter, canvas texture pasted on top

### De'VIA `de-via`
- Look: Deaf experience art, large expressive hands and eyes in contrasting color
- Signature move: two signing hands grow and the mouth falls quiet
- What makes it this style: giant hands, bright eyes, clash colour
- Recipe: `folkart` (code). Story: `paintlive`
- Negative: pitying tone, copying a famous work, decorative imitation, lettering, modern perspective, mixed cultures, fake sacred text, random symbols, plastic shine, modern dress, invented sacred symbols, perspective, mixed traditions, smooth digital airbrush, uniform detail, filter brush strokes, photographic depth of field, random splatter, canvas texture pasted on top

### Divisionism `divisionism`
- Look: Long threads of pure color that blend into luminous light
- Signature move: long threads of colour hum into noon
- What makes it this style: stripe strokes, alpine light
- Recipe: `oil` (model). Story: `paintlive`
- Negative: flat blend, copying a famous work, decorative imitation, lettering, photo under a paint filter, uniform strokes, airbrushed skin, frame, museum wall, photo movement under a filter, swimming texture, smooth digital airbrush, uniform detail, filter brush strokes, photographic depth of field, random splatter, canvas texture pasted on top

### Excessivism `excessivism`
- Look: excessivist painting, canvas overloaded with thick dripping paint and gold leaf, piled impasto, runs and pours trailing off the bottom edge, garish reds, pinks and metallic gold
- Signature move: paint keeps pouring after the picture is done
- What makes it this style: gold drips, pile-up
- Recipe: `pencil` (code). Story: `paintlive`
- Negative: restraint, copying a famous work, decorative imitation, lettering, perfect vector outline, digital airbrush, photo tracing, heavy colour, perfect vector line, shade before line, smooth digital airbrush, uniform detail, filter brush strokes, photographic depth of field, random splatter, canvas texture pasted on top

### Fantastic realism `fantastic-realism`
- Look: Vienna school fantastic realism painting, old-master oil glazing, smooth jewel-like surface, visionary creatures and ornate temples, deep blues and gold, minute precise rendering, glowing eye
- Signature move: a temple opens in a glazed pupil
- What makes it this style: old-master gloss, visions
- Recipe: `surreal` (model). Story: `paintlive`
- Negative: rough sketch, copying a famous work, decorative imitation, lettering, photo under a paint filter, uniform strokes, airbrushed skin, frame, museum wall, random chaos, horror sting, smooth digital airbrush, uniform detail, filter brush strokes, photographic depth of field, random splatter, canvas texture pasted on top

### Figuration Libre `figuration-libre`
- Look: Comic-book graffiti figures, thick black line and loud flat color
- Signature move: a loud face shouts in black line over red
- What makes it this style: comic graffiti, flat paint
- Recipe: `oil` (model). Story: `paintlive`
- Negative: shading, copying a famous work, decorative imitation, lettering, photo under a paint filter, uniform strokes, airbrushed skin, frame, museum wall, photo movement under a filter, swimming texture, smooth digital airbrush, uniform detail, filter brush strokes, photographic depth of field, random splatter, canvas texture pasted on top

### Funk art `funk-art`
- Look: Rude lumpy ceramic objects, humor and bright glaze
- Signature move: the teapot sticks out its tongue and wobbles
- What makes it this style: lumpy glaze, rude humour
- Recipe: `oil` (model). Story: `paintlive`
- Negative: elegance, copying a famous work, decorative imitation, lettering, photo under a paint filter, uniform strokes, airbrushed skin, frame, museum wall, photo movement under a filter, swimming texture, smooth digital airbrush, uniform detail, filter brush strokes, photographic depth of field, random splatter, canvas texture pasted on top

### Geometric abstraction `geometric-abstraction`
- Look: Hard-edged shapes in balanced flat color
- Signature move: a bar slides; balance is lost, then found
- What makes it this style: hard shape, flat hue
- Recipe: `geometric` (code). Story: `paintlive`
- Negative: texture, copying a famous work, decorative imitation, lettering, random noise, many effects, extra text, photorealistic scenery, muddy blur, extra colours, soft shadows, smooth digital airbrush, uniform detail, filter brush strokes, photographic depth of field, random splatter, canvas texture pasted on top

### Hard-edge painting `hard-edge-painting`
- Look: Razor-sharp bands of unmodulated color
- Signature move: tape is peeled and the edge is perfect
- What makes it this style: razor band, no mark
- Recipe: `geometric` (code). Story: `paintlive`
- Negative: copying a famous work, decorative imitation, lettering, random noise, many effects, extra text, photorealistic scenery, muddy blur, extra colours, soft shadows, smooth digital airbrush, uniform detail, filter brush strokes, photographic depth of field, random splatter, canvas texture pasted on top

### Heidelberg School `heidelberg-school`
- Look: Golden Australian bush light, gum trees and loose outdoor brush
- Signature move: heat shimmers behind gum trunks and a billy boils
- What makes it this style: gold grass, loose dab
- Recipe: `oil` (model). Story: `paintlive`
- Negative: northern green, copying a famous work, decorative imitation, lettering, photo under a paint filter, uniform strokes, airbrushed skin, frame, museum wall, photo movement under a filter, swimming texture, smooth digital airbrush, uniform detail, filter brush strokes, photographic depth of field, random splatter, canvas texture pasted on top

### Hudson River School `hudson-river-school`
- Look: Vast wilderness valley, tiny figures and glowing sky
- Signature move: mist lifts off a gorge and two riders are specks
- What makes it this style: glowing sky, fine leaf
- Recipe: `oil` (model). Story: `paintlive`
- Negative: city, copying a famous work, decorative imitation, lettering, photo under a paint filter, uniform strokes, airbrushed skin, frame, museum wall, photo movement under a filter, swimming texture, smooth digital airbrush, uniform detail, filter brush strokes, photographic depth of field, random splatter, canvas texture pasted on top

### Hurufiyya `hurufiyya`
- Look: hurufiyya painting, Arabic calligraphic letterforms stretched and abstracted across canvas, textured earth and sand tones with indigo, layered washes, letter strokes sweeping like dunes
- Signature move: a letter sweeps its tail into a dune of colour
- What makes it this style: Arabic-like form, texture
- Recipe: `kinetic` (code). Story: `paintlive`
- Negative: readable scripture, copying a famous work, decorative imitation, lettering, misspelled letters, many fonts, decorative clutter, warped text, drop shadow, random bounces, more than 7 words at once, smooth digital airbrush, uniform detail, filter brush strokes, photographic depth of field, random splatter, canvas texture pasted on top

### Informalism `informalism`
- Look: Scarred earthy surface of sand, plaster and scratches
- Signature move: the sand wall cracks and one scratch is kept
- What makes it this style: earth crust, graffiti cut
- Recipe: `abstract` (code). Story: `paintlive`
- Negative: gloss, copying a famous work, decorative imitation, lettering, random noise, many effects, extra text, photorealistic scenery, muddy blur, story characters, smooth digital airbrush, uniform detail, filter brush strokes, photographic depth of field, random splatter, canvas texture pasted on top

### Institutional critique `institutional-critique`
- Look: Bare gallery wall, label and ledger turned into the artwork
- Signature move: the wall label slides off and takes the spotlight
- What makes it this style: bare room, ledger, plinth
- Recipe: `performance` (model). Story: `paintlive`
- Negative: decorated picture, copying a famous work, decorative imitation, lettering, generic costume, mixed culture, modern prop, distorted hands, caricature of a people, modern dance moves, random costumes, smooth digital airbrush, uniform detail, filter brush strokes, photographic depth of field, random splatter, canvas texture pasted on top

### Japonisme painting `japonisme-painting`
- Look: Parisian interior with flat pattern, cropped view and woodblock influence
- Signature move: a screen folds and Paris gets a flat wave behind it
- What makes it this style: cropped view, pattern plane
- Recipe: `oil` (model). Story: `paintlive`
- Negative: deep perspective, copying a famous work, decorative imitation, lettering, photo under a paint filter, uniform strokes, airbrushed skin, frame, museum wall, photo movement under a filter, swimming texture, smooth digital airbrush, uniform detail, filter brush strokes, photographic depth of field, random splatter, canvas texture pasted on top

### Kinetic pointillism `kinetic-pointillism`
- Look: kinetic pointillist painting, rows of small coloured dots in vibrating complementary pairs, orange beside blue, yellow beside violet, circular disc pattern that appears to spin, flat ground
- Signature move: dots swap phase and the disc seems to spin
- What makes it this style: vibrating pairs
- Recipe: `optical` (code). Story: `paintlive`
- Negative: outline, copying a famous work, decorative imitation, lettering, random noise, many effects, extra text, photorealistic scenery, muddy blur, smooth digital airbrush, uniform detail, filter brush strokes, photographic depth of field, random splatter, canvas texture pasted on top

### Les Nabis `les-nabis`
- Look: Flat decorative interior, muted pattern on pattern and simple silhouettes
- Signature move: a cat crosses three patterns and nearly vanishes
- What makes it this style: muted flat, simple edge
- Recipe: `oil` (model). Story: `paintlive`
- Negative: volume, copying a famous work, decorative imitation, lettering, photo under a paint filter, uniform strokes, airbrushed skin, frame, museum wall, photo movement under a filter, swimming texture, smooth digital airbrush, uniform detail, filter brush strokes, photographic depth of field, random splatter, canvas texture pasted on top

### Les Automatistes `les-automatistes`
- Look: 1940s Quebec automatiste painting, spontaneous abstraction in thick palette-knife strokes, dense packed colour of black, rust and blue, a white knife cut opening the dark mass
- Signature move: the knife skips and a white cut opens the dark
- What makes it this style: packed strokes
- Recipe: `surreal` (model). Story: `paintlive`
- Negative: brush softness, copying a famous work, decorative imitation, lettering, photo under a paint filter, uniform strokes, airbrushed skin, frame, museum wall, random chaos, horror sting, smooth digital airbrush, uniform detail, filter brush strokes, photographic depth of field, random splatter, canvas texture pasted on top

### Letterism `letterism`
- Look: lettrist painting, invented letters, glyphs and signs covering the whole surface, black ink and colour on white or ochre ground, dense calligraphic rows, no readable words
- Signature move: new letters breed until the page is a city
- What makes it this style: invented glyphs
- Recipe: `kinetic` (code). Story: `paintlive`
- Negative: real words, copying a famous work, decorative imitation, lettering, misspelled letters, many fonts, decorative clutter, warped text, drop shadow, random bounces, more than 7 words at once, smooth digital airbrush, uniform detail, filter brush strokes, photographic depth of field, random splatter, canvas texture pasted on top

### Light and Space `light-and-space`
- Look: Room-filling glow, resin edge and perceptual haze
- Light: Stage and screen genres
- Signature move: the wall edge dissolves as the room turns rose
- What makes it this style: even glow, no corner
- Recipe: `optical` (code). Story: `paintlive`
- Negative: object clutter, copying a famous work, decorative imitation, lettering, random noise, many effects, extra text, photorealistic scenery, muddy blur, smooth digital airbrush, uniform detail, filter brush strokes, photographic depth of field, random splatter, canvas texture pasted on top

### Lyrical abstraction `lyrical-abstraction`
- Look: lyrical abstraction painting, soft flowing veils of thinned oil colour, free poetic gestures, airy pale blues, rose and gold, washes overlapping with soft edges and open space
- Signature move: a veil of colour lifts and trails like song
- What makes it this style: fluid gesture, air
- Recipe: `action` (code). Story: `paintlive`
- Negative: hard geometry, copying a famous work, decorative imitation, lettering, photo under a paint filter, uniform strokes, airbrushed skin, frame, museum wall, fades, symmetrical splats, smooth digital airbrush, uniform detail, filter brush strokes, photographic depth of field, random splatter, canvas texture pasted on top

### Magic realism painting `magic-realism-painting`
- Look: Cold sharp everyday scene with an uncanny stillness
- Signature move: nothing happens in the bright street, a little too exactly
- What makes it this style: cold focus, odd calm
- Recipe: `oil` (model). Story: `paintlive`
- Negative: fantasy beasts, copying a famous work, decorative imitation, lettering, photo under a paint filter, uniform strokes, airbrushed skin, frame, museum wall, photo movement under a filter, swimming texture, smooth digital airbrush, uniform detail, filter brush strokes, photographic depth of field, random splatter, canvas texture pasted on top

### Massurrealism `massurrealism`
- Look: Surreal collage of mass-media imagery and digital montage
- Signature move: a billboard eye swims through a supermarket sea
- What makes it this style: ad fragments, digital seam
- Recipe: `surreal` (model). Story: `paintlive`
- Negative: pure paint, real brand, copying a famous work, decorative imitation, lettering, photo under a paint filter, uniform strokes, airbrushed skin, frame, museum wall, random chaos, horror sting, smooth digital airbrush, uniform detail, filter brush strokes, photographic depth of field, random splatter, canvas texture pasted on top

### Matter painting `matter-painting`
- Look: matter painting, thick crust of sand, tar and plaster on board, embedded rope and a shoe, cracked earthy surface in black, ochre and grey, heavy relief catching side light
- Signature move: a shoe is half sunk as tar sets
- What makes it this style: sand, rope, crust
- Recipe: `abstract` (code). Story: `paintlive`
- Negative: flat paint, copying a famous work, decorative imitation, lettering, random noise, many effects, extra text, photorealistic scenery, muddy blur, story characters, smooth digital airbrush, uniform detail, filter brush strokes, photographic depth of field, random splatter, canvas texture pasted on top

### Merz collage `merz-collage`
- Look: Tram tickets, scraps and wood fragments balanced into abstract order
- Signature move: a ticket lands, tilts, and the wooden strip balances it
- What makes it this style: scraps, nail, dull glue
- Recipe: `collage` (code). Story: `paintlive`
- Negative: picture scene, readable text, copying a famous work, decorative imitation, lettering, smooth vector look, shadows in different directions, crowded scraps, digital glow, smooth floating, clean vector edges, every piece moving, smooth digital airbrush, uniform detail, filter brush strokes, photographic depth of field, random splatter, canvas texture pasted on top

### Mexican muralism `mexican-muralism`
- Look: Monumental workers, machines and history in heroic fresco
- Signature move: gears and arms move across a wall of history
- What makes it this style: monumental bodies, earth fresco
- Recipe: `spray` (code). Story: `paintlive`
- Negative: easel scale, real leader, copying a famous work, decorative imitation, lettering, smooth rgb gradient, many small ideas, false text, photo realism, clean edge where process is rough, clean vector edges, smooth digital airbrush, uniform detail, filter brush strokes, photographic depth of field, random splatter, canvas texture pasted on top

### Mission School `mission-school`
- Look: Folk lettering, found wood and worn hand-painted signs
- Signature move: a drop of sign paint dries on found wood
- What makes it this style: worn board, hand letters blank
- Recipe: `spray` (code). Story: `paintlive`
- Negative: slick print, copying a famous work, decorative imitation, smooth rgb gradient, many small ideas, false text, photo realism, clean edge where process is rough, clean vector edges, smooth digital airbrush, uniform detail, filter brush strokes, photographic depth of field, random splatter, canvas texture pasted on top

### Naive art `naive-art`
- Look: Flat village scene, careful leaves and innocent perspective
- Signature move: every leaf of the orange tree is counted
- What makes it this style: flat village, stiff cow
- Recipe: `folkart` (code). Story: `paintlive`
- Negative: correct perspective, copying a famous work, decorative imitation, lettering, modern perspective, mixed cultures, fake sacred text, random symbols, plastic shine, modern dress, invented sacred symbols, mixed traditions, smooth digital airbrush, uniform detail, filter brush strokes, photographic depth of field, random splatter, canvas texture pasted on top

### Neo-Dada `neo-dada`
- Look: neo-dada combine, everyday objects attached to a battered painted canvas, a tyre hung on the surface, loose smears and drips around it, newsprint scraps, red, white and grime
- Signature move: a tyre is hung on the painting and paint runs round it
- What makes it this style: object plus smear
- Recipe: `surreal` (model). Story: `paintlive`
- Negative: clean frame, copying a famous work, decorative imitation, lettering, photo under a paint filter, uniform strokes, airbrushed skin, frame, museum wall, random chaos, horror sting, smooth digital airbrush, uniform detail, filter brush strokes, photographic depth of field, random splatter, canvas texture pasted on top

### Neo-Fauvism `neo-fauvism`
- Look: Simplified shapes in singing unnatural color
- Signature move: a blue face turns in a red room and sings
- What makes it this style: simple shape, wild hue
- Recipe: `oil` (model). Story: `paintlive`
- Negative: natural skin, copying a famous work, decorative imitation, lettering, photo under a paint filter, uniform strokes, airbrushed skin, frame, museum wall, photo movement under a filter, swimming texture, smooth digital airbrush, uniform detail, filter brush strokes, photographic depth of field, random splatter, canvas texture pasted on top

### Neo-Geo `neo-geo`
- Look: neo-geo painting, glossy geometric cells linked by conduit lines, fluorescent day-glo orange, green and yellow, roller-applied stucco texture, flat hard edges
- Signature move: a fluorescent cell sends a pulse down its pipe
- What makes it this style: day-glo, roller texture
- Recipe: `geometric` (code). Story: `paintlive`
- Negative: organic line, copying a famous work, decorative imitation, lettering, random noise, many effects, extra text, photorealistic scenery, muddy blur, extra colours, soft shadows, smooth digital airbrush, uniform detail, filter brush strokes, photographic depth of field, random splatter, canvas texture pasted on top

### Neo-minimalism `neo-minimalism`
- Look: Clean industrial repetition with a cool contemporary twist
- Signature move: one steel box opens to a coloured breath
- What makes it this style: repeat unit, clean light
- Recipe: `geometric` (code). Story: `paintlive`
- Negative: gesture, copying a famous work, decorative imitation, lettering, random noise, many effects, extra text, photorealistic scenery, muddy blur, extra colours, soft shadows, smooth digital airbrush, uniform detail, filter brush strokes, photographic depth of field, random splatter, canvas texture pasted on top

### Neo-primitivism `neo-primitivism`
- Look: Russian neo-primitivist painting circa 1910, bold folk-print style, coarse black outlines, flat red, black and ochre shapes, a stamping horse and peasant figures, rough canvas
- Signature move: a bold horse from a folk print stamps flat
- What makes it this style: coarse line, red-black
- Recipe: `pencil` (code). Story: `paintlive`
- Negative: academic finish, copying a famous work, decorative imitation, lettering, perfect vector outline, digital airbrush, photo tracing, heavy colour, perfect vector line, shade before line, smooth digital airbrush, uniform detail, filter brush strokes, photographic depth of field, random splatter, canvas texture pasted on top

### Neo-romanticism `neo-romanticism`
- Look: British neo-romantic painting, haunted English landscape, twisted tree roots and moonlit ruined arch, ink wash and gouache, dark greens, umber and pale moon yellow, scratched highlights
- Signature move: roots twist into an arch under a thin moon
- What makes it this style: ink wash, ruin
- Recipe: `watercolor` (model). Story: `paintlive`
- Negative: sunshine, copying a famous work, decorative imitation, lettering, neon glow, hyper-detail on faces, photo texture, existing characters, hard digital edge, hard wipes, opaque fills, smooth digital airbrush, uniform detail, filter brush strokes, photographic depth of field, random splatter, canvas texture pasted on top

### Northwest School `northwest-school`
- Look: Misty white writing, muted earth and mystical marks
- Signature move: white script snows over dark earth
- What makes it this style: mist line, birds, quiet
- Recipe: `oil` (model). Story: `paintlive`
- Negative: bright, copying a famous work, decorative imitation, lettering, photo under a paint filter, uniform strokes, airbrushed skin, frame, museum wall, photo movement under a filter, swimming texture, smooth digital airbrush, uniform detail, filter brush strokes, photographic depth of field, random splatter, canvas texture pasted on top

### Nuagisme `nuagisme`
- Look: nuagisme abstract painting, cloud-like drifting colour masses, soft feathered edges, pale greys, blues and warm whites, thin layered oil veils, no forms or lines
- Signature move: colour clouds pass and never form anything
- What makes it this style: soft drift
- Recipe: `abstract` (code). Story: `paintlive`
- Negative: edge, copying a famous work, decorative imitation, lettering, random noise, many effects, extra text, photorealistic scenery, muddy blur, story characters, smooth digital airbrush, uniform detail, filter brush strokes, photographic depth of field, random splatter, canvas texture pasted on top

### Nueva Figuración `nueva-figuracion`
- Look: Distorted aggressive figures emerging from chaotic paint
- Signature move: a figure fights out of thrown paint
- What makes it this style: distorted limbs, raw hue, no gore
- Recipe: `oil` (model). Story: `paintlive`
- Negative: calm order, copying a famous work, decorative imitation, lettering, photo under a paint filter, uniform strokes, airbrushed skin, frame, museum wall, photo movement under a filter, swimming texture, smooth digital airbrush, uniform detail, filter brush strokes, photographic depth of field, random splatter, canvas texture pasted on top

### Old Holland tonal landscape `old-holland-tonal-landscape`
- Look: Monochrome dunes, low horizon and huge grey sky
- Signature move: the sky moves; the dune is one brown stroke
- What makes it this style: low horizon, grey monochrome
- Recipe: `oil` (model). Story: `paintlive`
- Negative: bright flower, copying a famous work, decorative imitation, lettering, photo under a paint filter, uniform strokes, airbrushed skin, frame, museum wall, photo movement under a filter, swimming texture, smooth digital airbrush, uniform detail, filter brush strokes, photographic depth of field, random splatter, canvas texture pasted on top

### Orientalist painting critique `orientalist-painting-critique`
- Look: Ornate tiled courtyard shown as a staged theatrical set
- Signature move: the courtyard flat is wheeled off and stagehands sit
- What makes it this style: tile, spotlight, visible set
- Recipe: `oil` (model). Story: `paintlive`
- Negative: exotic fantasy as truth, copying a famous work, decorative imitation, lettering, photo under a paint filter, uniform strokes, airbrushed skin, frame, museum wall, photo movement under a filter, swimming texture, smooth digital airbrush, uniform detail, filter brush strokes, photographic depth of field, random splatter, canvas texture pasted on top

### Peredvizhniki realism `peredvizhniki-realism`
- Look: Serious Russian peasants, muddy road and social conscience
- Signature move: a tired line of people pulls into the mud
- What makes it this style: humane faces, grey road
- Recipe: `oil` (model). Story: `paintlive`
- Negative: glamour, copying a famous work, decorative imitation, lettering, photo under a paint filter, uniform strokes, airbrushed skin, frame, museum wall, photo movement under a filter, swimming texture, smooth digital airbrush, uniform detail, filter brush strokes, photographic depth of field, random splatter, canvas texture pasted on top

### Plasticiens `plasticiens`
- Look: Montreal flat geometric planes and vibrating stripes
- Signature move: stripe next to stripe begins to buzz
- What makes it this style: flat plane, acute angle
- Recipe: `geometric` (code). Story: `paintlive`
- Negative: brush, copying a famous work, decorative imitation, lettering, random noise, many effects, extra text, photorealistic scenery, muddy blur, extra colours, soft shadows, smooth digital airbrush, uniform detail, filter brush strokes, photographic depth of field, random splatter, canvas texture pasted on top

### Plein air painting `plein-air-painting`
- Look: Fresh outdoor oil sketch with visible sunlight and quick touches
- Signature move: cloud shadow comes; the painter chases it in ten dabs
- What makes it this style: wet note, pochade edge
- Recipe: `oil` (model). Story: `paintlive`
- Negative: studio finish, copying a famous work, decorative imitation, lettering, photo under a paint filter, uniform strokes, airbrushed skin, frame, museum wall, photo movement under a filter, swimming texture, smooth digital airbrush, uniform detail, filter brush strokes, photographic depth of field, random splatter, canvas texture pasted on top

### Post-painterly abstraction `post-painterly-abstraction`
- Look: post-painterly abstraction, thin open stained colour on raw canvas, clean shapes and bands, no thick brushwork, bright clear hues, crisp or soaked edges, flat even surface
- Signature move: stain spreads, stops, breathes
- What makes it this style: thin open colour
- Recipe: `geometric` (code). Story: `paintlive`
- Negative: impasto, copying a famous work, decorative imitation, lettering, random noise, many effects, extra text, photorealistic scenery, muddy blur, extra colours, soft shadows, smooth digital airbrush, uniform detail, filter brush strokes, photographic depth of field, random splatter, canvas texture pasted on top

### Postminimalism `postminimalism`
- Look: postminimalist installation view, sagging grey felt strips and latex sheets hanging from a white wall, coiled rope in repetition, soft gallery light, subdued industrial colours
- Signature move: the felt slides a little more off the wall
- What makes it this style: sag, rope, repeat
- Recipe: `geometric` (code). Story: `paintlive`
- Negative: rigid grid, copying a famous work, decorative imitation, lettering, random noise, many effects, extra text, photorealistic scenery, muddy blur, extra colours, soft shadows, smooth digital airbrush, uniform detail, filter brush strokes, photographic depth of field, random splatter, canvas texture pasted on top

### Process art `process-art`
- Look: process art installation view, poured and splashed molten lead along the wall-floor joint, melted and leaned materials, rubber and felt, grey concrete floor, harsh gallery light
- Signature move: lead is thrown, cools, and is lifted as the trace
- What makes it this style: poured edge, evidence
- Recipe: `abstract` (code). Story: `paintlive`
- Negative: polish, copying a famous work, decorative imitation, lettering, random noise, many effects, extra text, photorealistic scenery, muddy blur, story characters, smooth digital airbrush, uniform detail, filter brush strokes, photographic depth of field, random splatter, canvas texture pasted on top

### Pseudorealism `pseudorealism`
- Look: pseudorealist painting, loose abstract scribbles and dabs of colour that resolve into a detailed harbour scene from a distance, oil on canvas, blues, ochres and whites
- Signature move: step back and scribbles become a harbour
- What makes it this style: mark illusion
- Recipe: `oil` (model). Story: `paintlive`
- Negative: close detail, copying a famous work, decorative imitation, lettering, photo under a paint filter, uniform strokes, airbrushed skin, frame, museum wall, photo movement under a filter, swimming texture, smooth digital airbrush, uniform detail, filter brush strokes, photographic depth of field, random splatter, canvas texture pasted on top

### Regionalism painting `regionalism-painting`
- Look: Rolling curved farmland and sturdy rural figures
- Signature move: furrows roll like cloth and a tractor follows the curve
- What makes it this style: rounded hill, sturdy people
- Recipe: `oil` (model). Story: `paintlive`
- Negative: city noir, copying a famous work, decorative imitation, lettering, photo under a paint filter, uniform strokes, airbrushed skin, frame, museum wall, photo movement under a filter, swimming texture, smooth digital airbrush, uniform detail, filter brush strokes, photographic depth of field, random splatter, canvas texture pasted on top

### Romanticism storm `romanticism-storm`
- Look: Shipwreck, crag and sublime light over tiny people
- Signature move: a mast snaps under one beam of cloud light
- What makes it this style: crag, tiny boat, storm
- Recipe: `oil` (model). Story: `paintlive`
- Negative: calm, copying a famous work, decorative imitation, lettering, photo under a paint filter, uniform strokes, airbrushed skin, frame, museum wall, photo movement under a filter, swimming texture, smooth digital airbrush, uniform detail, filter brush strokes, photographic depth of field, random splatter, canvas texture pasted on top

### Samikshavad `samikshavad`
- Look: Bold Indian social satire with expressive everyday figures
- Signature move: a scale tips and all the small people slide
- What makes it this style: bold social cartoon paint
- Recipe: `oil` (model). Story: `paintlive`
- Negative: decoration, real politician, copying a famous work, decorative imitation, lettering, photo under a paint filter, uniform strokes, airbrushed skin, frame, museum wall, photo movement under a filter, swimming texture, smooth digital airbrush, uniform detail, filter brush strokes, photographic depth of field, random splatter, canvas texture pasted on top

### Scottish Colourists `scottish-colourists`
- Look: Scottish Colourist oil painting circa 1920s, vivid still life with lemons, a fan and black hat, broad confident single strokes, bright white tablecloth, cobalt, cadmium yellow and black
- Signature move: lemon, fan, black hat: each in one stroke
- What makes it this style: dazzling still life
- Recipe: `oil` (model). Story: `paintlive`
- Negative: dull tone, copying a famous work, decorative imitation, lettering, photo under a paint filter, uniform strokes, airbrushed skin, frame, museum wall, photo movement under a filter, swimming texture, smooth digital airbrush, uniform detail, filter brush strokes, photographic depth of field, random splatter, canvas texture pasted on top

### Shock art `shock-art`
- Look: Deliberately confronting installation with clinical lighting, non-graphic
- Signature move: a covered object stands in clinic light; the crowd steps back
- What makes it this style: cold lamp, vitrine, nothing graphic
- Recipe: `performance` (model). Story: `paintlive`
- Negative: gore, copying a famous work, decorative imitation, lettering, generic costume, mixed culture, modern prop, distorted hands, caricature of a people, modern dance moves, random costumes, smooth digital airbrush, uniform detail, filter brush strokes, photographic depth of field, random splatter, canvas texture pasted on top

### Sots art `sots-art`
- Look: Soviet propaganda imagery crossed with pop advertising
- Signature move: a heroic arm lifts a soda-like can
- What makes it this style: red poster pose, pop gloss
- Recipe: `oil` (model). Story: `paintlive`
- Negative: real brand, real leader, copying a famous work, decorative imitation, lettering, photo under a paint filter, uniform strokes, airbrushed skin, frame, museum wall, photo movement under a filter, swimming texture, smooth digital airbrush, uniform detail, filter brush strokes, photographic depth of field, random splatter, canvas texture pasted on top

### Spiritualist automatic drawing `spiritualist-automatic-drawing`
- Look: spiritualist automatic drawing, dense spiral trance lines in coloured pencil and ink, symbolic flowers and mandalas, obsessive looping marks, pastel pink, green and violet on paper
- Signature move: the pencil loops for hours and a flower answers
- What makes it this style: dense spiral, trance
- Recipe: `abstract` (code). Story: `paintlive`
- Negative: empty space, copying a famous work, decorative imitation, lettering, random noise, many effects, extra text, photorealistic scenery, muddy blur, story characters, smooth digital airbrush, uniform detail, filter brush strokes, photographic depth of field, random splatter, canvas texture pasted on top

### St Ives School `st-ives-school`
- Look: Coastal abstraction in sea-grey, rust and white curves
- Signature move: a tide curve scrapes to white and a rust dot stays
- What makes it this style: sea grey, worn board
- Recipe: `oil` (model). Story: `paintlive`
- Negative: figure story, copying a famous work, decorative imitation, lettering, photo under a paint filter, uniform strokes, airbrushed skin, frame, museum wall, photo movement under a filter, swimming texture, smooth digital airbrush, uniform detail, filter brush strokes, photographic depth of field, random splatter, canvas texture pasted on top

### Symbolist painting `symbolist-painting`
- Look: Veiled dream figures, gold dusk and mythic stillness
- Signature move: a veil lifts; the lake holds another face
- What makes it this style: gold dusk, slow myth
- Recipe: `oil` (model). Story: `paintlive`
- Negative: daily life, copying a famous work, decorative imitation, lettering, photo under a paint filter, uniform strokes, airbrushed skin, frame, museum wall, photo movement under a filter, swimming texture, smooth digital airbrush, uniform detail, filter brush strokes, photographic depth of field, random splatter, canvas texture pasted on top

### Synchromism `synchromism`
- Look: synchromist painting circa 1914, abstract volumes built from spiralling prismatic colour planes, rainbow hues arranged like a musical scale, oil on canvas, curved overlapping facets
- Signature move: spirals of hue turn as if scored
- What makes it this style: prism planes
- Recipe: `geometric` (code). Story: `paintlive`
- Negative: grey, copying a famous work, decorative imitation, lettering, random noise, many effects, extra text, photorealistic scenery, muddy blur, extra colours, soft shadows, smooth digital airbrush, uniform detail, filter brush strokes, photographic depth of field, random splatter, canvas texture pasted on top

### Synthetism `synthetism`
- Look: synthetist painting circa 1889, flat areas of bold memory colour outlined in dark blue-black contour, Breton fields and figures, cloisonne-like divisions, ochre, red and green
- Signature move: the remembered field flattens and is ringed in blue-black
- What makes it this style: memory colour, contour
- Recipe: `oil` (model). Story: `paintlive`
- Negative: direct sunlight study, copying a famous work, decorative imitation, lettering, photo under a paint filter, uniform strokes, airbrushed skin, frame, museum wall, photo movement under a filter, swimming texture, smooth digital airbrush, uniform detail, filter brush strokes, photographic depth of field, random splatter, canvas texture pasted on top

### Vedutism `vedutism`
- Look: Precise sunny city canal view with tiny figures
- Signature move: a gondola crosses exact stone shade
- What makes it this style: ruler architecture, tiny cloak
- Recipe: `oil` (model). Story: `paintlive`
- Negative: copying a famous work, decorative imitation, lettering, photo under a paint filter, uniform strokes, airbrushed skin, frame, museum wall, photo movement under a filter, swimming texture, smooth digital airbrush, uniform detail, filter brush strokes, photographic depth of field, random splatter, canvas texture pasted on top

### Verism New Objectivity `verism-new-objectivity`
- Look: 1920s German New Objectivity oil portrait, hard-edged unflattering city figure, smooth precise paint, cold harsh lamp light, sickly greens and greys, sharp wrinkles
- Signature move: a banker's cold eye finds us under hard lamp
- What makes it this style: unflattering edge, city
- Recipe: `pencil` (code). Story: `paintlive`
- Negative: flattery, copying a famous work, decorative imitation, lettering, perfect vector outline, digital airbrush, photo tracing, heavy colour, perfect vector line, shade before line, smooth digital airbrush, uniform detail, filter brush strokes, photographic depth of field, random splatter, canvas texture pasted on top

### Vienna Secession painting `vienna-secession-painting`
- Look: Gold mosaic pattern, square ornament and elongated figure
- Signature move: gold squares climb a thin robe like a clock
- What makes it this style: square ornament, tall figure
- Recipe: `oil` (model). Story: `paintlive`
- Negative: loose brush, copying a famous work, decorative imitation, lettering, photo under a paint filter, uniform strokes, airbrushed skin, frame, museum wall, photo movement under a filter, swimming texture, smooth digital airbrush, uniform detail, filter brush strokes, photographic depth of field, random splatter, canvas texture pasted on top

### Washington Color School `washington-color-school`
- Look: Washington Color School painting, vertical stripes of thinned acrylic soaked into raw unprimed canvas, bright hues side by side, soft stained edges, bare canvas between
- Signature move: wet stripes sink side by side into raw cloth
- What makes it this style: vertical soak
- Recipe: `geometric` (code). Story: `paintlive`
- Negative: brush ridge, copying a famous work, decorative imitation, lettering, random noise, many effects, extra text, photorealistic scenery, muddy blur, extra colours, soft shadows, smooth digital airbrush, uniform detail, filter brush strokes, photographic depth of field, random splatter, canvas texture pasted on top

### Young Poland `young-poland`
- Look: Young Poland painting circa 1900, melancholy symbolist landscape, folk-dressed figures, swirling wind and straw, black pond, muted greens, ochre and grey, art nouveau curves
- Signature move: wind lifts a folk skirt beside a black pond
- What makes it this style: melancholy curve, straw
- Recipe: `oil` (model). Story: `paintlive`
- Negative: cheer, copying a famous work, decorative imitation, lettering, photo under a paint filter, uniform strokes, airbrushed skin, frame, museum wall, photo movement under a filter, swimming texture, smooth digital airbrush, uniform detail, filter brush strokes, photographic depth of field, random splatter, canvas texture pasted on top

### Zero group `zero-group`
- Look: ZERO group relief, white monochrome surface studded with nails or raised bumps, light grazing across casting moving shadows, all white and grey, square panel on a wall
- Signature move: lamps pass and nails throw moving shade
- What makes it this style: white relief, vibration
- Recipe: `geometric` (code). Story: `paintlive`
- Negative: colour, copying a famous work, decorative imitation, lettering, random noise, many effects, extra text, photorealistic scenery, muddy blur, extra colours, soft shadows, smooth digital airbrush, uniform detail, filter brush strokes, photographic depth of field, random splatter, canvas texture pasted on top

### Outsider art visionary `outsider-art-visionary`
- Look: visionary outsider art drawing, obsessive edge-to-edge coloured pencil and ink on paper, private signs, invented maps and figures, dense patterns filling every space, bright crayon colours
- Signature move: a border grows inward until no paper is left
- What makes it this style: obsessive, private signs
- Recipe: `surreal` (model). Story: `paintlive`
- Negative: empty field, copying a famous work, decorative imitation, lettering, photo under a paint filter, uniform strokes, airbrushed skin, frame, museum wall, random chaos, horror sting, smooth digital airbrush, uniform detail, filter brush strokes, photographic depth of field, random splatter, canvas texture pasted on top

### Mail art `mail-art`
- Look: mail art envelope, decorated paper envelope covered with rubber stamps, artist-made stamps, postmark circles, collage scraps and handwriting, kraft brown with red and blue ink
- Signature move: a stamp thumps, the flap opens to another stamp
- What makes it this style: postmark shapes, collage
- Recipe: `collage` (code). Story: `paintlive`
- Negative: real address, copying a famous work, decorative imitation, lettering, smooth vector look, shadows in different directions, crowded scraps, digital glow, smooth floating, clean vector edges, every piece moving, smooth digital airbrush, uniform detail, filter brush strokes, photographic depth of field, random splatter, canvas texture pasted on top

### Bombay Progressive `bombay-progressive`
- Look: Indian modernism with thick black line and burning color
- Signature move: a thick black line burns against orange roofs
- What makes it this style: heavy contour, hot earth
- Recipe: `oil` (model). Story: `paintlive`
- Negative: pastel, copying a famous work, decorative imitation, lettering, photo under a paint filter, uniform strokes, airbrushed skin, frame, museum wall, photo movement under a filter, swimming texture, smooth digital airbrush, uniform detail, filter brush strokes, photographic depth of field, random splatter, canvas texture pasted on top

### Santiniketan `santiniketan`
- Look: Earthy Bengal mural figures, calm rhythm and wash
- Signature move: a Santhal-like dance line moves along a mud wall
- What makes it this style: earth wash, calm rhythm
- Recipe: `folkart` (code). Story: `paintlive`
- Negative: gloss, copying a famous work, decorative imitation, lettering, modern perspective, mixed cultures, fake sacred text, random symbols, plastic shine, modern dress, invented sacred symbols, perspective, mixed traditions, smooth digital airbrush, uniform detail, filter brush strokes, photographic depth of field, random splatter, canvas texture pasted on top

### Dakar School `dakar-school`
- Look: Bold flat African forms and patterned color for tapestry
- Signature move: woven-like figures lock and colours step sideways
- What makes it this style: bold flat, tapestry edge
- Recipe: `oil` (model). Story: `paintlive`
- Negative: shade, copying a famous work, decorative imitation, lettering, photo under a paint filter, uniform strokes, airbrushed skin, frame, museum wall, photo movement under a filter, swimming texture, smooth digital airbrush, uniform detail, filter brush strokes, photographic depth of field, random splatter, canvas texture pasted on top

### Woodlands style `woodlands-style`
- Look: Anishinaabe-inspired black line, x-ray interior shapes and bright color
- Signature move: inside lines light up from fish to bear to person
- What makes it this style: black contour, split circles, respectful original
- Recipe: `folkart` (code). Story: `paintlive`
- Negative: sacred copy, copying a famous work, decorative imitation, lettering, modern perspective, mixed cultures, fake sacred text, random symbols, plastic shine, modern dress, invented sacred symbols, perspective, mixed traditions, smooth digital airbrush, uniform detail, filter brush strokes, photographic depth of field, random splatter, canvas texture pasted on top

### Sumatraism `sumatraism`
- Look: Dreamy blue island lines with distant longing
- Signature move: a blue island line drifts off the page
- What makes it this style: thin longing, pale sea
- Recipe: `folkart` (code). Story: `paintlive`
- Negative: crowd, copying a famous work, decorative imitation, lettering, modern perspective, mixed cultures, fake sacred text, random symbols, plastic shine, modern dress, invented sacred symbols, perspective, mixed traditions, smooth digital airbrush, uniform detail, filter brush strokes, photographic depth of field, random splatter, canvas texture pasted on top

### Africanfuturism `africanfuturism`
- Look: Original African city of the future, heritage pattern and clean technology
- Signature move: a tower shaped like a granary folds out solar leaves
- What makes it this style: heritage pattern, clean tech
- Recipe: `surreal` (model). Story: `paintlive`
- Negative: ruin cliche, copying a famous work, decorative imitation, lettering, photo under a paint filter, uniform strokes, airbrushed skin, frame, museum wall, random chaos, horror sting, smooth digital airbrush, uniform detail, filter brush strokes, photographic depth of field, random splatter, canvas texture pasted on top

## Painting and drawing techniques

Group rules. Palette: few pigments that show the technique. Staging: simple subject with one area where the technique is strongest. Details that prove it: layer order, drybrush, glaze, impasto or masking visible. Keep out: several techniques at once, filter effect.

### Camaïeu `camaieu`
- Look: camaieu painting, monochrome relief scene in several tints of one colour, blue or grey, painted to imitate carved stone, cherubs and garlands, soft modelling, flat ground
- Signature move: one blue deepens to carve a cherub
- What makes it this style: single hue relief
- Recipe: `oil` (model). Story: `paintlive`
- Negative: several techniques at once, filter effect, photo under a paint filter, uniform strokes, airbrushed skin, frame, museum wall, photo movement under a filter, swimming texture, smooth digital airbrush, uniform detail, filter brush strokes, photographic depth of field, random splatter, canvas texture pasted on top

### Cangiante `cangiante`
- Look: Renaissance cangiante fresco or panel, draped cloth shifting hue from yellow light to violet shadow in its folds, smooth tempera or oil, clear figures, saturated changing colours
- Signature move: a sleeve turns from yellow into violet shadow
- What makes it this style: hue-shift fold
- Recipe: `oil` (model). Story: `paintlive`
- Negative: black shading, several techniques at once, filter effect, photo under a paint filter, uniform strokes, airbrushed skin, frame, museum wall, photo movement under a filter, swimming texture, smooth digital airbrush, uniform detail, filter brush strokes, photographic depth of field, random splatter, canvas texture pasted on top

### Decalcomania `decalcomania`
- Look: decalcomania painting, wet gouache pressed and peeled apart, branching coral and sponge-like textures, dark blues, rusts and blacks, fantastic landscape emerging from the blots
- Signature move: two sheets peel and coral grows between
- What makes it this style: branching suction
- Recipe: `abstract` (code). Story: `paintlive`
- Negative: brush line, several techniques at once, filter effect, random noise, many effects, extra text, photorealistic scenery, muddy blur, story characters, smooth digital airbrush, uniform detail, filter brush strokes, photographic depth of field, random splatter, canvas texture pasted on top

### Décollage poster `decollage-poster`
- Look: decollage artwork, layers of torn street posters ripped back to reveal fragments beneath, ragged paper edges, faded letters and half faces, red, yellow and black, glue stains
- Signature move: a strip is pulled and half a face winks
- What makes it this style: torn layers
- Recipe: `poster` (code). Story: `paintlive`
- Negative: neat poster, real ad, several techniques at once, filter effect, smooth rgb gradient, many small ideas, false text, photo realism, clean edge where process is rough, more than one message, tiny copy, smooth digital airbrush, uniform detail, filter brush strokes, photographic depth of field, random splatter, canvas texture pasted on top

### Droste effect `droste-effect`
- Look: Droste effect image, a picture containing a smaller copy of itself repeated inward many times, exact nesting, clean illustration, framing receding toward the centre
- Signature move: we fall into the picture, then into its picture
- What makes it this style: exact nesting
- Recipe: `optical` (code). Story: `paintlive`
- Negative: endless blur, several techniques at once, filter effect, random noise, many effects, extra text, photorealistic scenery, muddy blur, smooth digital airbrush, uniform detail, filter brush strokes, photographic depth of field, random splatter, canvas texture pasted on top

### Drybrush `drybrush`
- Look: drybrush painting on rough watercolour paper, scratchy nearly dry strokes catching the paper grain, broken textured marks, earth browns and greens, grass and weathered wood
- Signature move: a nearly empty brush grazes and grass appears
- What makes it this style: scratch grain
- Recipe: `watercolor` (model). Story: `paintlive`
- Negative: wet edge, several techniques at once, filter effect, neon glow, hyper-detail on faces, photo texture, existing characters, hard digital edge, hard wipes, opaque fills, smooth digital airbrush, uniform detail, filter brush strokes, photographic depth of field, random splatter, canvas texture pasted on top

### Enconchado `enconchado`
- Look: Mother-of-pearl shards glowing under painted devotional scene
- Signature move: candle moves and shell shards fire in turn
- What makes it this style: pearl inlay, gold line
- Recipe: `oil` (model). Story: `paintlive`
- Negative: flat paint, several techniques at once, filter effect, photo under a paint filter, uniform strokes, airbrushed skin, frame, museum wall, photo movement under a filter, swimming texture, smooth digital airbrush, uniform detail, filter brush strokes, photographic depth of field, random splatter, canvas texture pasted on top

### Fingerpaint `fingerpaint`
- Look: fingerpaint artwork, broad swirls of thick bright paint made by fingers, raised ridges, yellow, orange and blue, a sun and swirls on glossy paper
- Signature move: ten fingers swirl one sun
- What makes it this style: thick ridges
- Recipe: `oil` (model). Story: `paintlive`
- Negative: fine line, several techniques at once, filter effect, photo under a paint filter, uniform strokes, airbrushed skin, frame, museum wall, photo movement under a filter, swimming texture, smooth digital airbrush, uniform detail, filter brush strokes, photographic depth of field, random splatter, canvas texture pasted on top

### Fore-edge painting `fore-edge-painting`
- Look: Tiny landscape painted across the fanned edge of a closed book
- Signature move: the closed pages fan and a river appears
- What makes it this style: gilded edge, tiny scene
- Recipe: `oil` (model). Story: `paintlive`
- Negative: open page picture, several techniques at once, filter effect, photo under a paint filter, uniform strokes, airbrushed skin, frame, museum wall, photo movement under a filter, swimming texture, smooth digital airbrush, uniform detail, filter brush strokes, photographic depth of field, random splatter, canvas texture pasted on top

### Froissage `froissage`
- Look: froissage artwork, crumpled wet paper flattened with colour pooled in its creases, veined web of lines, blues and violets, irregular texture across the sheet
- Signature move: crushed paper opens and colour runs its veins
- What makes it this style: crease web
- Recipe: `abstract` (code). Story: `paintlive`
- Negative: smooth sheet, several techniques at once, filter effect, random noise, many effects, extra text, photorealistic scenery, muddy blur, story characters, smooth digital airbrush, uniform detail, filter brush strokes, photographic depth of field, random splatter, canvas texture pasted on top

### Frottage `frottage`
- Look: frottage drawing, soft graphite rubbing over wood grain on paper, grain patterns forming a forest landscape, grey tones, uneven pressure, surrealist mood
- Signature move: rubbing lifts a forest out of a floorboard
- What makes it this style: grain, soft pencil
- Recipe: `abstract` (code). Story: `paintlive`
- Negative: drawn tree, several techniques at once, filter effect, random noise, many effects, extra text, photorealistic scenery, muddy blur, story characters, smooth digital airbrush, uniform detail, filter brush strokes, photographic depth of field, random splatter, canvas texture pasted on top

### Fumage `fumage`
- Look: fumage artwork, candle smoke soot marks on paper or canvas, soft brown-black edges, smoky drifting shapes forming heads and figures, pale cream ground
- Signature move: smoke curls, sticks, and is a head
- What makes it this style: soot soft edge
- Recipe: `abstract` (code). Story: `paintlive`
- Negative: colour, several techniques at once, filter effect, random noise, many effects, extra text, photorealistic scenery, muddy blur, story characters, smooth digital airbrush, uniform detail, filter brush strokes, photographic depth of field, random splatter, canvas texture pasted on top

### Grattage `grattage`
- Look: grattage painting, layered paint scraped across textured objects underneath, dragged ridges revealing net and grain patterns, browns, blues and ochres, birds emerging
- Signature move: scraping uncovers a net and it becomes birds
- What makes it this style: dragged paint
- Recipe: `abstract` (code). Story: `paintlive`
- Negative: clean line, several techniques at once, filter effect, random noise, many effects, extra text, photorealistic scenery, muddy blur, story characters, smooth digital airbrush, uniform detail, filter brush strokes, photographic depth of field, random splatter, canvas texture pasted on top

### Haboku splashed ink `haboku-splashed-ink`
- Look: haboku splashed-ink painting, a few wet black ink splashes on white paper, misty grey washes, abstract strokes suggesting mountains, a tiny boat, empty space
- Signature move: three splashes; then a boat, and they are mountains
- What makes it this style: wet ink, mist
- Recipe: `inkwash` (model). Story: `paintlive`
- Negative: outline, several techniques at once, filter effect, western shading, filled sky, fake characters, calligraphy gibberish, glossy colour, mixed cultures, filled backgrounds, outline boil, smooth digital airbrush, uniform detail, filter brush strokes, photographic depth of field, random splatter, canvas texture pasted on top

### Illusionistic ceiling painting `illusionistic-ceiling-painting`
- Look: Baroque illusionistic ceiling fresco seen from below, painted architecture opening into bright blue sky with clouds, steep foreshortened figures, gold and cream stone, a foot over the edge
- Signature move: stone stops, cloud starts, a foot hangs over the edge
- What makes it this style: steep foreshorten, sky
- Recipe: `oil` (model). Story: `paintlive`
- Negative: wall view, several techniques at once, filter effect, photo under a paint filter, uniform strokes, airbrushed skin, frame, museum wall, photo movement under a filter, swimming texture, smooth digital airbrush, uniform detail, filter brush strokes, photographic depth of field, random splatter, canvas texture pasted on top

### Imprimatura underpainting `imprimatura-underpainting`
- Look: Warm brown toned ground with partly finished figure
- Signature move: an amber ground stays bare where the hand will be
- What makes it this style: brown tone, half done
- Recipe: `oil` (model). Story: `paintlive`
- Negative: full finish, several techniques at once, filter effect, photo under a paint filter, uniform strokes, airbrushed skin, frame, museum wall, photo movement under a filter, swimming texture, smooth digital airbrush, uniform detail, filter brush strokes, photographic depth of field, random splatter, canvas texture pasted on top

### Marouflage mural `marouflage-mural`
- Look: marouflage mural, painted canvas glued to a curved wall, visible seams between sheets, muted pastel figures following the wall curve, soft architectural light
- Signature move: the sheet is rolled on and the wall curve takes the figure
- What makes it this style: seam, roller
- Recipe: `spray` (code). Story: `paintlive`
- Negative: frame, several techniques at once, filter effect, smooth rgb gradient, many small ideas, false text, photo realism, clean edge where process is rough, clean vector edges, smooth digital airbrush, uniform detail, filter brush strokes, photographic depth of field, random splatter, canvas texture pasted on top

### Mischtechnik `mischtechnik`
- Look: mischtechnik painting, white egg tempera highlights under luminous oil glazes, jewel-like reds and greens, smooth glassy surface, fine detail, old-master panel
- Signature move: white tempera nets, then glaze drops like wine
- What makes it this style: jewel layers
- Recipe: `oil` (model). Story: `paintlive`
- Negative: rough, several techniques at once, filter effect, photo under a paint filter, uniform strokes, airbrushed skin, frame, museum wall, photo movement under a filter, swimming texture, smooth digital airbrush, uniform detail, filter brush strokes, photographic depth of field, random splatter, canvas texture pasted on top

### Notan `notan`
- Look: notan study, pure black and white shapes in balance, no grey, positive and negative space in two values, a simple cat or tree, flat brush ink
- Signature move: black and white trade places and the cat is still there
- What makes it this style: two values
- Recipe: `pencil` (code). Story: `paintlive`
- Negative: grey, several techniques at once, filter effect, perfect vector outline, digital airbrush, photo tracing, heavy colour, perfect vector line, shade before line, smooth digital airbrush, uniform detail, filter brush strokes, photographic depth of field, random splatter, canvas texture pasted on top

### Oil on copper `oil-on-copper`
- Look: Tiny jewel-smooth scene on glowing metal
- Signature move: a lamp tilts and the copper shows through a wing
- What makes it this style: tiny jewel, warm metal
- Recipe: `oil` (model). Story: `paintlive`
- Negative: large loose, several techniques at once, filter effect, photo under a paint filter, uniform strokes, airbrushed skin, frame, museum wall, photo movement under a filter, swimming texture, smooth digital airbrush, uniform detail, filter brush strokes, photographic depth of field, random splatter, canvas texture pasted on top

### Papier collé `papier-colle`
- Look: Pasted newsprint and wood-grain paper with charcoal lines
- Signature move: a newsprint bottle leans on a charcoal edge
- What makes it this style: pasted paper, wood grain, text blank
- Recipe: `collage` (code). Story: `paintlive`
- Negative: colour paint, several techniques at once, filter effect, smooth vector look, shadows in different directions, crowded scraps, digital glow, smooth floating, clean vector edges, every piece moving, smooth digital airbrush, uniform detail, filter brush strokes, photographic depth of field, random splatter, canvas texture pasted on top

### Pen painting `pen-painting`
- Look: Seascape drawn entirely in ink lines on a white panel
- Signature move: fine ink waves move round a white-panel hull
- What makes it this style: pen sea, no wash
- Recipe: `pencil` (code). Story: `paintlive`
- Negative: brush, several techniques at once, filter effect, perfect vector outline, digital airbrush, photo tracing, heavy colour, perfect vector line, shade before line, smooth digital airbrush, uniform detail, filter brush strokes, photographic depth of field, random splatter, canvas texture pasted on top

### Pinstriping `pinstriping`
- Look: Long symmetrical sign-painter lines on glossy black
- Signature move: two hands pull one line into mirrored flame
- What makes it this style: long hair line, gloss
- Recipe: `poster` (code). Story: `paintlive`
- Negative: spray, several techniques at once, filter effect, smooth rgb gradient, many small ideas, false text, photo realism, clean edge where process is rough, more than one message, tiny copy, smooth digital airbrush, uniform detail, filter brush strokes, photographic depth of field, random splatter, canvas texture pasted on top

### Quadratura `quadratura`
- Look: quadratura ceiling painting, painted columns, arches and balustrades in exact deep perspective, marble greys and creams, open sky in the centre, one true viewpoint
- Signature move: columns slide to their one true viewpoint
- What makes it this style: exact false vault
- Recipe: `pencil` (code). Story: `paintlive`
- Negative: flat, several techniques at once, filter effect, perfect vector outline, digital airbrush, photo tracing, heavy colour, perfect vector line, shade before line, smooth digital airbrush, uniform detail, filter brush strokes, photographic depth of field, random splatter, canvas texture pasted on top

### Reverse glass painting `reverse-glass-painting`
- Look: Bright folk picture painted behind shiny glass
- Signature move: the plate flips and bright folk birds appear clean
- What makes it this style: glass shine, reversed layers
- Recipe: `glass` (code). Story: `paintlive`
- Negative: matte, several techniques at once, filter effect, modern perspective, mixed cultures, fake sacred text, random symbols, plastic shine, modern dress, opaque fills, lead lines drifting, smooth digital airbrush, uniform detail, filter brush strokes, photographic depth of field, random splatter, canvas texture pasted on top

### Sandpainting `sandpainting`
- Look: coloured sand painting, fine grains poured into a precise symmetrical geometric design, earth reds, ochre, white and black on a flat board, non-sacred compass layout
- Signature move: sand threads between fingers along a compass line
- What makes it this style: grain, symmetry, non-sacred
- Recipe: `sand` (model). Story: `paintlive`
- Negative: real ceremony copy, several techniques at once, filter effect, clean digital cut-outs, 3d shading, method hidden, extra text, cuts, clean edges, smooth digital airbrush, uniform detail, filter brush strokes, photographic depth of field, random splatter, canvas texture pasted on top

### Scratchboard `scratchboard`
- Look: White scratched lines emerging from black ink
- Signature move: a scratch, a scratch, and a wolf shines out
- What makes it this style: white cut on black
- Recipe: `pencil` (code). Story: `paintlive`
- Negative: grey wash, several techniques at once, filter effect, perfect vector outline, digital airbrush, photo tracing, heavy colour, perfect vector line, shade before line, smooth digital airbrush, uniform detail, filter brush strokes, photographic depth of field, random splatter, canvas texture pasted on top

### Shaped canvas `shaped-canvas`
- Look: shaped canvas painting, canvas outline cut into a bold geometric object, chevrons and arcs, flat bright stripes following the edge, hard clean lines, white wall
- Signature move: the canvas itself bends and the stripe follows
- What makes it this style: shaped edge
- Recipe: `geometric` (code). Story: `paintlive`
- Negative: rectangle, several techniques at once, filter effect, random noise, many effects, extra text, photorealistic scenery, muddy blur, extra colours, soft shadows, smooth digital airbrush, uniform detail, filter brush strokes, photographic depth of field, random splatter, canvas texture pasted on top

### Skiagraphia `skiagraphia`
- Look: Early shaded form made with simple light and dark hatching
- Signature move: hatch thickens under a vase as the sun moves
- What makes it this style: early shade, terracotta tone
- Recipe: `oil` (model). Story: `paintlive`
- Negative: modern render, several techniques at once, filter effect, photo under a paint filter, uniform strokes, airbrushed skin, frame, museum wall, photo movement under a filter, swimming texture, smooth digital airbrush, uniform detail, filter brush strokes, photographic depth of field, random splatter, canvas texture pasted on top

### Spray painting `spray-painting`
- Look: spray paint artwork, soft overspray gradients and hard masked edges, a crisp moon in a soft fading night sky, deep blues, purples and white, fine paint speckle
- Signature move: mask off: a crisp moon in soft fade
- What makes it this style: overspray, sharp cut
- Recipe: `spray` (code). Story: `paintlive`
- Negative: brush, several techniques at once, filter effect, smooth rgb gradient, many small ideas, false text, photo realism, clean edge where process is rough, clean vector edges, smooth digital airbrush, uniform detail, filter brush strokes, photographic depth of field, random splatter, canvas texture pasted on top

### Stippling `stippling`
- Look: stippling ink drawing, form built only from tiny black ink dots on white paper, density building tone, no lines, a portrait cheek emerging from dots
- Signature move: dots gather into a cheek
- What makes it this style: ink dots only
- Recipe: `pencil` (code). Story: `paintlive`
- Negative: line, several techniques at once, filter effect, perfect vector outline, digital airbrush, photo tracing, heavy colour, perfect vector line, shade before line, smooth digital airbrush, uniform detail, filter brush strokes, photographic depth of field, random splatter, canvas texture pasted on top

### Tarashikomi `tarashikomi`
- Look: Pigment pooled into wet pigment for soft plant forms
- Signature move: green falls in wet ink and feathers into a leaf
- What makes it this style: pooled bloom, gold ground
- Recipe: `inkwash` (model). Story: `paintlive`
- Negative: dry edge, several techniques at once, filter effect, western shading, filled sky, fake characters, calligraphy gibberish, glossy colour, mixed cultures, filled backgrounds, outline boil, smooth digital airbrush, uniform detail, filter brush strokes, photographic depth of field, random splatter, canvas texture pasted on top

### Theorem stencil painting `theorem-stencil-painting`
- Look: Neat stenciled fruit basket on velvet
- Signature move: stencil by stencil the fruit basket rounds
- What makes it this style: soft powder edge, velvet
- Recipe: `spray` (code). Story: `paintlive`
- Negative: freehand, several techniques at once, filter effect, smooth rgb gradient, many small ideas, false text, photo realism, clean edge where process is rough, clean vector edges, smooth digital airbrush, uniform detail, filter brush strokes, photographic depth of field, random splatter, canvas texture pasted on top

### Velvet painting `velvet-painting`
- Look: Glowing color on deep black velvet
- Signature move: light rises from black pile like a lamp
- What makes it this style: plush dark, neon paint
- Recipe: `oil` (model). Story: `paintlive`
- Negative: white paper, several techniques at once, filter effect, photo under a paint filter, uniform strokes, airbrushed skin, frame, museum wall, photo movement under a filter, swimming texture, smooth digital airbrush, uniform detail, filter brush strokes, photographic depth of field, random splatter, canvas texture pasted on top

### Verdaccio `verdaccio`
- Look: Green-grey underpainted face before flesh color
- Signature move: a pink veil slides over a green-grey face
- What makes it this style: earth green under skin
- Recipe: `oil` (model). Story: `paintlive`
- Negative: flat pink, several techniques at once, filter effect, photo under a paint filter, uniform strokes, airbrushed skin, frame, museum wall, photo movement under a filter, swimming texture, smooth digital airbrush, uniform detail, filter brush strokes, photographic depth of field, random splatter, canvas texture pasted on top

### Wet-on-wet watercolor `wet-on-wet-watercolor`
- Look: wet-on-wet watercolour on soaked cold-press paper, colours blooming into each other with soft feathered edges, no hard lines, blues bleeding into yellows, cauliflower blooms
- Signature move: two wet colours meet and neither wins
- What makes it this style: bloom, no edge
- Recipe: `watercolor` (model). Story: `paintlive`
- Negative: hard line, several techniques at once, filter effect, neon glow, hyper-detail on faces, photo texture, existing characters, hard digital edge, hard wipes, opaque fills, smooth digital airbrush, uniform detail, filter brush strokes, photographic depth of field, random splatter, canvas texture pasted on top

### Psychedelic blotter sheet `psychedelic-blotter-sheet`
- Look: perforated blotter sheet, grid of tiny repeated colourful drawings, rainbow cartoon motif in each square, visible perforation lines, soft absorbent paper texture
- Signature move: the sheet tears along its holes and each square winks
- What makes it this style: perforations, tiny repeat
- Recipe: `geometric` (code). Story: `paintlive`
- Negative: large scene, real drug cue, several techniques at once, filter effect, random noise, many effects, extra text, photorealistic scenery, muddy blur, extra colours, soft shadows, smooth digital airbrush, uniform detail, filter brush strokes, photographic depth of field, random splatter, canvas texture pasted on top

### Contour line drawing `contour-line-drawing`
- Look: contour line drawing, one continuous descriptive black outline on white paper, even line weight, no shading, a hand or face drawn with careful slow outline
- Signature move: the line goes round, under, through, and closes as a hand
- What makes it this style: even contour
- Recipe: `pencil` (code). Story: `paintlive`
- Negative: shade, several techniques at once, filter effect, perfect vector outline, digital airbrush, photo tracing, heavy colour, perfect vector line, shade before line, smooth digital airbrush, uniform detail, filter brush strokes, photographic depth of field, random splatter, canvas texture pasted on top

### Blind contour drawing `blind-contour-drawing`
- Look: blind contour drawing, wandering single black line drawn without looking, distorted proportions and misjoined features, humorous wobbly face, white paper
- Signature move: eyes off the paper, the line wanders and is somehow the face
- What makes it this style: misjoin, humour
- Recipe: `pencil` (code). Story: `paintlive`
- Negative: accuracy, several techniques at once, filter effect, perfect vector outline, digital airbrush, photo tracing, heavy colour, perfect vector line, shade before line, smooth digital airbrush, uniform detail, filter brush strokes, photographic depth of field, random splatter, canvas texture pasted on top
