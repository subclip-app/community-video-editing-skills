# Animation

181 styles. Each style lists its look, its signature move, what makes it this style, its video recipe and story shape, and its own negative prompt. Add the shared negative from `references/image-prompt.md` to every negative.

## Section rules

- Shape language: silhouettes read in solid black; heads, hands and hair follow one repeated construction
- Line and edges: line behaves as this tradition draws it: weight, taper, gaps and colour of line stay the same on every figure
- Viewpoint: layout drawing with a clear eye level; figures overlap the set and cast contact shadows if the style has them
- Material: paint, cel, clay, cloth or render exactly as named, the same in figure and set, with their small natural flaws
- Colour: a colour script: one key hue for place, one for feeling, skin and costume kept apart from the background
- Keep out: off-model face, uneven eyes, melted hair, mismatched line weight, figure and background from different productions, default anime face, plastic 3D look, sticker outline

## Japanese anime and feature animation

Group rules. Palette: painted sky and ground colours, two-step shadow on figures, light direction shared by figure and background. Staging: layout drawing first: natural figure in a deep painted place, eye level chosen for mood, hands and gaze act. Details that prove it: clean tapered ink line, hair in designed clumps, painted everyday objects, colour-tinted outlines where the look has them. Keep out: generic big-eyed AI face, plastic skin, glossy hair streaks, mismatched 3D background, extra fingers.

### Retro 1990s Cel Anime (90s TV and OVA) `retro-1990s-cel-anime-90s-tv-and-ova`
- Look: hand-inked contours, sharp angular faces, flat cel color with hard shadow cells, painted backgrounds, slight analog softness
- Palette: muted analog color, lavender-gray shadows, sunset oranges, VHS-era warmth
- Best for: retro aesthetics, nostalgic edits, 90s mood
- Avoid: digital gradients, modern glossy eyes
- Signature move: a hair flip in six drawings, a hard glint on the eye, then a painted sky pan
- What makes it this style: sharp chin, large angular hair, one hard shadow shape, airbrush glow, light film grain
- Recipe: `anime` (model). Story: `story`
- Negative: digital line, soft gradients, modern compositing, digital gradients, modern glossy eyes, generic big-eyed ai face, glossy hair streaks, mismatched 3d background, extra fingers, off-model face, muddy line, 3d plastic skin, existing characters, text, floating camera, redesigning the face, uneven eyes, melted hair, mismatched line weight, figure and background from different productions, default anime face, plastic 3d look, sticker outline

### Anime Sakuga (Animated on Ones) (Key-animation showcase) `anime-sakuga-animated-on-ones-key-animation-showcase`
- Look: dense frame-by-frame drawing, fluid cloth and hair, strong volume continuity, smear and impact frames, dynamic foreshortening
- Palette: dramatic effect colors, sharp highlights, high contrast
- Best for: fight scenes, dance, motion showcases
- Avoid: stiff static posing, rigged-puppet feel
- Signature move: a turn and slash drawn on every frame with smears, cloth overlap and a two-frame impact flash
- What makes it this style: new drawing each frame, foreshortened hand, stretched smear shapes, debris with volume, simplified background
- Recipe: `pencil` (code). Story: `story`
- Negative: tweening, rigid cutout motion, held static figure, stiff static posing, rigged-puppet feel, generic big-eyed ai face, glossy hair streaks, mismatched 3d background, extra fingers, perfect vector outline, digital airbrush, photo tracing, heavy colour, perfect vector line, shade before line, off-model face, uneven eyes, melted hair, mismatched line weight, figure and background from different productions, default anime face, plastic 3d look, sticker outline

## Korean and Chinese animation and comics

Group rules. Palette: controlled cool or jewel colours with one luminous accent, rim light on dark masses. Staging: long elegant proportions, strong vertical or diagonal staging, drapery or streetwear shapes lead the eye. Details that prove it: precise face planes, designed fabric folds, ink or gradient edges, correct regional dress. Keep out: Japanese school cliches, mixed hanbok and kimono, airbrushed skin, random glowing runes.

### Korean Manhwa / Webtoon (Contemporary webtoon) `korean-manhwa-webtoon-contemporary-webtoon`
- Look: elegant adult proportions, long clean silhouettes, refined angular faces, narrow expressive eyes, simplified hair, fashionable streetwear, crisp controlled linework, soft digital gradients
- Palette: clean bright digital color, soft pinks and blues, luminous city light
- Best for: romance, campus drama, modern fantasy
- Avoid: speech bubbles, panels, giant eyes
- Signature move: panels drop down one by one as the camera scrolls and a face lifts into light
- What makes it this style: long body, narrow eyes, soft gradient hair, clean street fashion, wide empty gutter between beats
- Recipe: `webtoon` (code). Story: `story`
- Negative: chibi, cross hatching, dense page grid, speech bubbles, panels, giant eyes, japanese school cliches, mixed hanbok and kimono, airbrushed skin, random glowing runes, gibberish balloons, muddy panels, same face on all people, 3d render, over-rendered skin, constant scrolling, off-model face, uneven eyes, melted hair, mismatched line weight, figure and background from different productions, default anime face, plastic 3d look, sticker outline

### Korean Painterly Music-Video Animation (K-pop MVs) `korean-painterly-music-video-animation-k-pop-mvs`
- Look: fashion-forward silhouettes, graphic compositing, dreamy color transitions, lyrical urban solitude
- Palette: soft neon pinks and blues, pastel gradients, glowing night city
- Best for: music videos, aesthetic edits, mood pieces
- Avoid: dull color, crude drawing
- Signature move: the singer walks through doors that open on new colours in time with the beat
- What makes it this style: tall fashion shape, dissolving colour fields, lonely rooftop or train, petals or paper crossing frame
- Recipe: `storybook` (model). Story: `story`
- Negative: crowd comedy, hard action, plain daylight, dull color, crude drawing, japanese school cliches, mixed hanbok and kimono, airbrushed skin, random glowing runes, neon glow, hyper-detail on faces, photo texture, existing characters, hard digital edge, sharp vector edges, fast action, off-model face, uneven eyes, melted hair, mismatched line weight, figure and background from different productions, default anime face, plastic 3d look, sticker outline

### Premium Donghua (2D) (Chinese 2D) `premium-donghua-2d-chinese-2d`
- Look: refined elongated anatomy, sophisticated facial planes, narrow eyes, flowing designed hair, graceful layered clothing folds, precise 2D drawing with subtle painterly dimension
- Palette: jade, ivory, crimson and gold, misty mountain light
- Best for: xianxia, wuxia, romance, historical fantasy
- Avoid: cheap flat shading, Western cartoon proportions
- Signature move: sleeves and hair float on a slow turn and the robe settles in layers
- What makes it this style: long eyes, high bridge, silk folds, jade and pale gold, fine line with soft paint on the planes
- Recipe: `donghua` (model). Story: `story`
- Negative: japanese school uniform, round moe face, thick line, cheap flat shading, western cartoon proportions, japanese school cliches, mixed hanbok and kimono, airbrushed skin, random glowing runes, off-model face, extra fingers, muddy line, 3d plastic skin, existing characters, text, rubber limbs, flat backgrounds, uneven eyes, melted hair, mismatched line weight, figure and background from different productions, default anime face, plastic 3d look, sticker outline

### Chinese Paper-Cut Animation (Jianzhi) `chinese-paper-cut-animation-jianzhi`
- Look: layered cut-paper silhouettes, folk ornament, flat saturated shapes, theatrical depth planes, handmade edges
- Palette: festive red, gold, black and paper cream, flat stage light
- Best for: folk tales, festivals, fables
- Avoid: realistic rendering, gradients
- Signature move: paper layers slide apart and a hinged figure nods its way across
- What makes it this style: red or bright cut paper, tooth-edge cuts, window flower patterns, overlapping shadows, flat stage depth
- Recipe: `papercut` (code). Story: `story`
- Negative: soft shading, round 3d bodies, photographic texture, realistic rendering, gradients, japanese school cliches, mixed hanbok and kimono, airbrushed skin, random glowing runes, smooth vector look, shadows in different directions, crowded scraps, digital glow, glossy 3d, floating shadows, off-model face, uneven eyes, melted hair, mismatched line weight, figure and background from different productions, default anime face, plastic 3d look, sticker outline

### Hong Kong Manhua Style (Hong Kong comics) `hong-kong-manhua-style-hong-kong-comics`
- Look: bold brush-ink contours, muscular graphic anatomy, painted cinematic city color, speed lines, mature illustrated faces
- Palette: smoky neon, rain-wet streets, deep shadows, warm-cool split light
- Best for: kung fu, triads, urban action
- Avoid: cute chibi proportions, pastel softness
- Signature move: a fist drives through three inked panels as the paint smears behind it
- What makes it this style: heavy brush ink, veined muscles, painted neon street, airbrushed sparks, fierce brows
- Recipe: `comic` (code). Story: `story`
- Negative: thin line, cute face, pastel, cute chibi proportions, pastel softness, japanese school cliches, mixed hanbok and kimono, airbrushed skin, random glowing runes, gibberish balloons, muddy panels, same face on all people, 3d render, over-rendered skin, mouth flapping over still art, off-model face, uneven eyes, melted hair, mismatched line weight, figure and background from different productions, default anime face, plastic 3d look, sticker outline

### Glove-Puppetry-Inspired Animation (Taiwanese budaixi) `glove-puppetry-inspired-animation-taiwanese-budaixi`
- Look: ornate textile miniatures, carved puppet faces, stylized theatrical gesture, shallow crafted sets
- Palette: rich silks in gold, crimson and teal, theatrical spotlight
- Best for: wuxia drama, theatrical fantasy
- Avoid: realistic humans, modern clothing
- Signature move: a carved head snaps, sleeves whirl, and the hand inside flips the puppet in the air
- What makes it this style: small wooden face with painted brows, huge embroidered sleeves, long fine hair, smoke on a shallow stage
- Recipe: `puppet` (model). Story: `story`
- Negative: human proportions, visible mouth movement, plain cloth, realistic humans, modern clothing, japanese school cliches, mixed hanbok and kimono, airbrushed skin, random glowing runes, clean digital cut-outs, 3d shading, method hidden, extra text, walking legs on hand puppets, human blinking, off-model face, uneven eyes, melted hair, mismatched line weight, figure and background from different productions, default anime face, plastic 3d look, sticker outline

## Western hand-drawn animation

Group rules. Palette: painted or flat background one value away from the figure, clear warm and cool split. Staging: line of action through the body, silhouette readable when filled black, staging like a small theatre. Details that prove it: even or thick-thin ink line as the look requires, squash shapes, painted props. Keep out: anime eyes, 3D shading, known studio characters, stiff symmetry.

### Western Feature Hand-Drawn (Generic) (American feature tradition) `western-feature-hand-drawn-generic-american-feature-tradition`
- Look: strong readable silhouettes, appealing proportions, flowing clean linework, expressive but restrained eyes, rich hand-painted storybook environments
- Palette: warm balanced palette, golden light, painted skies
- Best for: family features, adventure, fables
- Avoid: anime eyes, flat vector shapes
- Signature move: a character leans, anticipates, then leaps into the next painted plane
- What makes it this style: strong silhouette, flowing clean contour, warm painted trees, appealing hands
- Recipe: `toon` (model). Story: `story`
- Negative: anime eyes, crude line, flat backgrounds, flat vector shapes, 3d shading, known studio characters, stiff symmetry, realistic pores, random detail, existing character, gradient skin, realistic lighting, over-detailed skin, off-model face, uneven eyes, melted hair, mismatched line weight, figure and background from different productions, default anime face, plastic 3d look, sticker outline

### Western Indie Watercolor Feature (Independent American) `western-indie-watercolor-feature-independent-american`
- Look: loose pencil construction, translucent color pools, imperfect registration, intimate acting, handmade atmospheric backgrounds
- Palette: soft washes, muted naturals, diffuse light
- Best for: personal stories, memoir, festival shorts
- Avoid: glossy CGI, hard vector lines
- Signature move: pencil construction stays visible as watercolour floods in behind a quiet look
- What makes it this style: loose graphite, uneven pools, paint outside the line, tender hands, small town light
- Recipe: `watercolor` (model). Story: `story`
- Negative: vector fill, hard shadow, polished eyes, glossy cgi, hard vector lines, anime eyes, 3d shading, known studio characters, stiff symmetry, neon glow, hyper-detail on faces, photo texture, existing characters, hard digital edge, hard wipes, opaque fills, off-model face, uneven eyes, melted hair, mismatched line weight, figure and background from different productions, default anime face, plastic 3d look, sticker outline

## CG features and stylized 3D

Group rules. Palette: soft key, coloured bounce, gentle rim, colour script with one mood. Staging: appealing exaggerated shapes, big readable eyes or simple graphic faces, lived-in set with depth. Details that prove it: fabric weave, hair clumps, subsurface skin used lightly, contact shadows. Keep out: uncanny realism, plastic doll skin, known film characters, empty background.

### Painterly Storybook 3D (Storybook CG) `painterly-storybook-3d-storybook-cg`
- Look: soft sculpted 3D characters that look hand-painted, matte skin, graphic hair masses, miniature-like environments with gouache textures
- Palette: creamy soft palette, warm atmospheric light
- Best for: picture-book adaptations, cozy stories
- Avoid: glossy materials, photorealism
- Signature move: the camera eases through a toy-like village as a matte figure looks up
- What makes it this style: gouache texture, carved hair masses, soft diffuse light, tiny handmade house
- Recipe: `cgfilm` (model). Story: `story`
- Negative: gloss, hyper detail, hard specular, glossy materials, photorealism, uncanny realism, plastic doll skin, known film characters, empty background, uncanny skin, dead eyes, existing characters, noisy background, harsh shadow, doll stare, mouth too wide, constant camera, off-model face, uneven eyes, melted hair, mismatched line weight, figure and background from different productions, default anime face, plastic 3d look, sticker outline

### Performance-Capture Stylized CG (Motion capture) `performance-capture-stylized-cg-motion-capture`
- Look: nuanced human body and facial performance mapped onto stylized characters, micro-gesture, cinematic environments
- Palette: cinematic naturalistic light, filmic grading
- Best for: dramatic acting, game cinematics
- Avoid: uncanny-valley faces, stiff rigs
- Signature move: a tiny swallow and eye flick carry the line before the body moves
- What makes it this style: human micro-gesture on stylised face, skin detail, filmic lens, quiet dramatic light
- Recipe: `cgfilm` (model). Story: `story`
- Negative: squash and stretch, frozen mask face, bright toy colour, uncanny-valley faces, stiff rigs, uncanny realism, plastic doll skin, known film characters, empty background, uncanny skin, dead eyes, existing characters, noisy background, harsh shadow, doll stare, mouth too wide, constant camera, off-model face, uneven eyes, melted hair, mismatched line weight, figure and background from different productions, default anime face, plastic 3d look, sticker outline

## Graphic hybrids and game-cinematic

Group rules. Palette: bold split colours, hard graphic shadow, one hot accent. Staging: dimensional figure in a dynamic pose, ink accents and painted planes over form. Details that prove it: halftone or brush marks that follow form, offset edges, broken lines. Keep out: smooth toon shader only, known heroes, random graffiti, over-busy splatter.

### 2D Characters in 3D Environments (Hybrid technique) `2d-characters-in-3d-environments-hybrid-technique`
- Look: illustrated 2D characters with cel shading placed inside dimensional painterly-textured 3D environments, shared atmospheric light
- Palette: palette set by environment, unified atmospheric light
- Best for: deep camera moves with hand-drawn characters
- Avoid: obvious 3D assets, mismatched lighting
- Signature move: a cel character runs as a full 3D street rotates around them
- What makes it this style: flat drawn figure with clean line, textured 3D set, matched light colour, contact shadow
- Recipe: `hybrid` (model). Story: `story`
- Negative: mismatched light, 3d character, flat backdrop, obvious 3d assets, mismatched lighting, smooth toon shader only, known heroes, random graffiti, over-busy splatter, off-model face, extra fingers, muddy line, 3d plastic skin, existing characters, text, smooth plastic, uneven eyes, melted hair, mismatched line weight, figure and background from different productions, default anime face, plastic 3d look, sticker outline

### Editorial Concept-Art Animation (Development art) `editorial-concept-art-animation-development-art`
- Look: broad angular painted planes, strong graphic silhouettes, small eyes, sculptural hair masses, unfinished sketch marks, oversized layered fashion
- Palette: muted designer palettes, stone, olive, cream with one accent color
- Best for: character design, fashion, pitch art
- Avoid: polished final render, anime gloss
- Signature move: unfinished strokes fill in around a figure as the camera pushes toward the face
- What makes it this style: broad angular planes, tiny eyes, huge coat, leftover sketch marks, raw canvas edge
- Recipe: `hybrid` (model). Story: `story`
- Negative: finished polish, even detail, cute style, polished final render, anime gloss, smooth toon shader only, known heroes, random graffiti, over-busy splatter, off-model face, extra fingers, muddy line, 3d plastic skin, existing characters, text, smooth plastic, uneven eyes, melted hair, mismatched line weight, figure and background from different productions, default anime face, plastic 3d look, sticker outline

## European auteur and graphic-novel animation

Group rules. Palette: muted album colours with one warm or cold lead, flat or watercolour light. Staging: restrained figures in carefully drawn architecture or nature, wide quiet framing. Details that prove it: even contour or loose pencil, paper tooth, period objects, visible brush edges. Keep out: anime features, Hollywood gloss, crowded action.

### European Graphic-Novel Animation (Bande dessinée) `european-graphic-novel-animation-bande-dessinee`
- Look: elegant restrained drawing, mature proportions, simplified angular faces, selective ink lines, flat-to-painterly color blocking, richly detailed architecture
- Palette: dusty Mediterranean palettes, terracotta, olive, faded blue, natural light
- Best for: literary drama, travel, history
- Avoid: anime eyes, superhero anatomy
- Signature move: a walk through a rain-lit street, panel by panel, as windows light up
- What makes it this style: selective ink, restrained faces, exact facades, flat to painted colour, mature clothing
- Recipe: `gnovel` (model). Story: `story`
- Negative: anime eyes, rubber motion, vague buildings, superhero anatomy, anime features, hollywood gloss, crowded action, gibberish balloons, muddy panels, same face on all people, 3d render, over-rendered skin, superhero posing, glow, off-model face, uneven eyes, melted hair, mismatched line weight, figure and background from different productions, default anime face, plastic 3d look, sticker outline

### French Painterly Feature (French auteur) `french-painterly-feature-french-auteur`
- Look: loose elegant expressive shapes, imperfect hand-painted contours, simplified mature faces, gouache and watercolor matte painting
- Palette: pigment-mixed dusty blues, chalky ivory, faded rose
- Best for: poetic drama, festival features
- Avoid: digital gloss, hard outlines
- Signature move: a brush contour trembles as a woman crosses a room and the wall colour breathes
- What makes it this style: loose painted outline, matte gouache, simplified face, warm interior, visible paper
- Recipe: `gnovel` (model). Story: `story`
- Negative: crisp vector, cute exaggeration, glossy light, digital gloss, hard outlines, anime features, hollywood gloss, crowded action, gibberish balloons, muddy panels, same face on all people, 3d render, over-rendered skin, superhero posing, glow, off-model face, uneven eyes, melted hair, mismatched line weight, figure and background from different productions, default anime face, plastic 3d look, sticker outline

### Scandinavian Minimal Storybook (Nordic) `scandinavian-minimal-storybook-nordic`
- Look: simple ink shapes, flat muted primaries, folk-paper shapes, sparse interiors, spacious northern light
- Palette: muted Nordic tones, mustard, dusty red, pine green
- Best for: children's stories, folk tales, calm
- Avoid: clutter, saturated neon
- Signature move: a figure sits by a window, snow falls, and only the kettle moves
- What makes it this style: few ink shapes, muted red blue and ochre, spare wooden room, low winter light
- Recipe: `storybook` (model). Story: `story`
- Negative: clutter, saturated neon, complex shading, anime features, hollywood gloss, crowded action, neon glow, hyper-detail on faces, photo texture, existing characters, hard digital edge, sharp vector edges, fast action, off-model face, uneven eyes, melted hair, mismatched line weight, figure and background from different productions, default anime face, plastic 3d look, sticker outline

### Modernist Zagreb School (Zagreb) `modernist-zagreb-school-zagreb`
- Look: reduced line and shape, witty visual metaphor, flat modernist palettes, limited motion, elegant negative space
- Palette: flat modernist color, black line on off-white
- Best for: satire, philosophical shorts
- Avoid: detail, realism
- Signature move: a line becomes a man, the man becomes a door, and the door closes on him
- What makes it this style: reduced shapes, one joke per frame, off-white space, two or three colours, dry line
- Recipe: `limited` (code). Story: `story`
- Negative: lush detail, depth, cute animals, detail, realism, anime features, hollywood gloss, crowded action, realistic pores, existing character, gradient skin, full animation, gradients, off-model face, uneven eyes, melted hair, mismatched line weight, figure and background from different productions, default anime face, plastic 3d look, sticker outline

### Polish Poster-School Animation (Polish posters) `polish-poster-school-animation-polish-posters`
- Look: metaphoric shapes, rough print texture, limited color, surreal scale, intellectual symbolism
- Palette: limited ink colors, red-black-cream
- Best for: surreal shorts, political allegory
- Avoid: literal storytelling, polish
- Signature move: a giant object hatches from a head and the rough print texture shakes
- What makes it this style: one metaphor, torn edges, gritty ink, dark limited colour, hand-drawn shapes
- Recipe: `poster` (code). Story: `story`
- Negative: literal scene, clean vector, happy mood, literal storytelling, polish, anime features, hollywood gloss, crowded action, smooth rgb gradient, many small ideas, false text, photo realism, clean edge where process is rough, more than one message, tiny copy, off-model face, uneven eyes, melted hair, mismatched line weight, figure and background from different productions, default anime face, plastic 3d look, sticker outline

### Estonian Cutout Surrealism (Estonian school) `estonian-cutout-surrealism-estonian-school`
- Look: flat paper figures, absurd symbolic objects, tactile edges, deadpan dream logic
- Palette: muted Baltic color, gray-greens, flat light
- Best for: absurd surreal shorts
- Avoid: glossy polish
- Signature move: a paper person calmly removes a hat with a bird's nest inside, then loops
- What makes it this style: flat joints, visible cut edge, dry muted colour, deadpan face, absurd household object
- Recipe: `papercut` (code). Story: `story`
- Negative: emotional acting, smooth deformation, glossy light, glossy polish, anime features, hollywood gloss, crowded action, smooth vector look, shadows in different directions, crowded scraps, digital glow, glossy 3d, floating shadows, off-model face, uneven eyes, melted hair, mismatched line weight, figure and background from different productions, default anime face, plastic 3d look, sticker outline

## Stop-motion and physical media

Group rules. Palette: small practical lamps, real falloff, warm skin of clay, wood or cloth. Staging: puppet on a miniature set, slight low angle, foreground prop out of focus. Details that prove it: fingerprints, seams, wire-stiff cloth, dust, tiny uneven paint. Keep out: smooth CGI, perfect symmetry, human pores, floating feet.

### Folk Stop-Motion (Mexican / Czech) `folk-stop-motion-mexican-czech`
- Look: carved wood and clay puppets, papel-picado or folk detail, miniature adobe or village sets, slightly stiff poetic gesture
- Palette: marigold, magenta, turquoise or folk browns, candle-soft light
- Best for: folklore, Day of the Dead, fables
- Avoid: slick CGI, modern streetwear
- Signature move: a carved dancer turns stiffly as papel-picado flags flicker overhead
- What makes it this style: chisel marks, painted cheeks, adobe walls, marigold or folk embroidery, warm candle
- Recipe: `puppetstop` (model). Story: `story`
- Negative: smooth cg, generic costume, gloss, slick cgi, modern streetwear, smooth cgi, perfect symmetry, human pores, floating feet, cg smoothness, human scale depth of field, melted edges, floating pieces, smooth hair physics, camera swoops, off-model face, uneven eyes, melted hair, mismatched line weight, figure and background from different productions, default anime face, plastic 3d look, sticker outline

### Fabric & Felt Stop-Motion (Textile animation) `fabric-felt-stop-motion-textile-animation`
- Look: stitched faces, woven clothing, felt landscapes, visible thread details, shallow miniature depth
- Palette: cozy wool tones, soft diffuse light
- Best for: cozy children's stories, crafts
- Avoid: hard surfaces, gloss
- Signature move: felt hills ripple and a stitched creature waddles as fibres stand up in the light
- What makes it this style: running stitch, fuzzy edges, button eyes, woven sea, tiny depth of field
- Recipe: `fiber` (model). Story: `story`
- Negative: hard plastic, painted line, smooth surface, hard surfaces, gloss, smooth cgi, perfect symmetry, human pores, floating feet, cg smoothness, human scale depth of field, melted edges, floating pieces, plastic smoothness, realistic water, off-model face, uneven eyes, melted hair, mismatched line weight, figure and background from different productions, default anime face, plastic 3d look, sticker outline

### Wooden-Toy Stop-Motion (Toy animation) `wooden-toy-stop-motion-toy-animation`
- Look: carved simplified anatomy, visible wood grain, peg joints, painted miniature scenery
- Palette: warm natural wood with primary paint accents, warm daylight
- Best for: nursery tales, toy worlds
- Avoid: realistic anatomy, plastic
- Signature move: a peg-jointed figure rolls across the table and its arms swing on pins
- What makes it this style: visible grain, turned limbs, chipped paint, dowel trees, simple carved face
- Recipe: `puppetstop` (model). Story: `story`
- Negative: soft flesh, cloth skin, glossy render, realistic anatomy, plastic, smooth cgi, perfect symmetry, human pores, floating feet, cg smoothness, human scale depth of field, melted edges, floating pieces, smooth hair physics, camera swoops, off-model face, uneven eyes, melted hair, mismatched line weight, figure and background from different productions, default anime face, plastic 3d look, sticker outline

### Ceramic & Porcelain Stop-Motion (Ceramic animation) `ceramic-porcelain-stop-motion-ceramic-animation`
- Look: glazed sculpted figures, hand-painted motifs, miniature ceramic sets, soft reflections
- Palette: cobalt and white, celadon, soft glaze highlights
- Best for: delicate fables, decorative art
- Avoid: matte dull surfaces, grit
- Signature move: a glazed figurine turns its head with a faint ring and light slides on the glaze
- What makes it this style: blue or enamel painting, crackle, tiny chips, soft reflections, porcelain plants
- Recipe: `puppetstop` (model). Story: `story`
- Negative: matte clay, fabric, rough fur, matte dull surfaces, grit, smooth cgi, perfect symmetry, human pores, floating feet, cg smoothness, human scale depth of field, melted edges, floating pieces, smooth hair physics, camera swoops, off-model face, uneven eyes, melted hair, mismatched line weight, figure and background from different productions, default anime face, plastic 3d look, sticker outline

### Handcrafted Miniature World (Tilt-shift diorama) `handcrafted-miniature-world-tilt-shift-diorama`
- Look: felt, wood and painted miniature landscapes, tactile clothing, tilt-shift focus, tiny handmade props
- Palette: soft cloudy or golden light, gentle pastels
- Best for: cozy worlds, product diorama, travel
- Avoid: realistic scale, harsh contrast
- Signature move: a tiny train crosses a felt valley while focus bands blur top and bottom
- What makes it this style: felt trees, painted wood, model grass, narrow focus strip, high viewpoint
- Recipe: `miniature` (model). Story: `story`
- Negative: full-size realism, deep focus, eye level camera, realistic scale, harsh contrast, smooth cgi, perfect symmetry, human pores, floating feet, cg smoothness, human scale depth of field, melted edges, floating pieces, human-scale physics, off-model face, uneven eyes, melted hair, mismatched line weight, figure and background from different productions, default anime face, plastic 3d look, sticker outline

### Puppet Theater Animation (Chinese / Czech) `puppet-theater-animation-chinese-czech`
- Look: carved puppet faces, textile costumes, miniature architectural sets, formal theatrical gesture
- Palette: rich theatrical color, spotlight
- Best for: classical tales, opera
- Avoid: naturalistic acting
- Signature move: the carved head bows, the sleeve lifts by rod, and the curtain opens
- What makes it this style: carved brow, textile robe, small building front, formal side staging, candle light
- Recipe: `puppet` (model). Story: `story`
- Negative: facial animation, natural walk, cinema close-up, naturalistic acting, smooth cgi, perfect symmetry, human pores, floating feet, clean digital cut-outs, 3d shading, method hidden, extra text, walking legs on hand puppets, human blinking, off-model face, uneven eyes, melted hair, mismatched line weight, figure and background from different productions, default anime face, plastic 3d look, sticker outline

### Sand Animation (Sand on lightbox) `sand-animation-sand-on-lightbox`
- Look: granular shapes drawn in illuminated sand, flowing transitions, fragile figures
- Palette: sepia-gold monochrome, backlit glow
- Best for: poetic transitions, memory, live performance
- Avoid: hard edges, color
- Signature move: a hand sweeps sand and a running horse is wiped into a city
- What makes it this style: grain edges, amber backlight, finger tracks, shapes that blur into each other
- Recipe: `sand` (model). Story: `story`
- Negative: outline ink, full colour, sharp detail, hard edges, color, smooth cgi, perfect symmetry, human pores, floating feet, clean digital cut-outs, 3d shading, method hidden, extra text, cuts, clean edges, off-model face, uneven eyes, melted hair, mismatched line weight, figure and background from different productions, default anime face, plastic 3d look, sticker outline

### Projection-Mapped Miniature (Projection mapping) `projection-mapped-miniature-projection-mapping`
- Look: physical model surfaces animated with mapped light, tactile depth, luminous graphics
- Palette: dark rooms with saturated projected color
- Best for: installations, music visuals
- Avoid: flat daylight
- Signature move: light travels over a white model city and the windows bloom floor by floor
- What makes it this style: blank physical model, projected lines matching edges, dark room, spill light
- Recipe: `miniature` (model). Story: `story`
- Negative: screen glow rectangle, painted model, daylight, flat daylight, smooth cgi, perfect symmetry, human pores, floating feet, cg smoothness, human scale depth of field, melted edges, floating pieces, human-scale physics, off-model face, uneven eyes, melted hair, mismatched line weight, figure and background from different productions, default anime face, plastic 3d look, sticker outline

## Comics and manga basics

Group rules. Palette: black, white and tone, or flat print colours. Staging: panel-strong pose, clear silhouette, background only where it helps. Details that prove it: ink weight change, hatching or tone, speed or impact lines used once. Keep out: fuzzy greys, fake balloons with text, copied characters.

### Manga (Black & White) (Japanese manga) `manga-black-white-japanese-manga`
- Look: crisp ink linework, screentone shading, speed lines, expressive eyes, panel energy
- Palette: black ink and screentone grays on white
- Best for: manga panels, covers, character art
- Avoid: color, painterly blending
- Signature move: a panel bursts, speed lines converge, and a close-up eye holds in silence
- What makes it this style: black ink, dot tone, white gutters, varied pen weight, sound shapes without words
- Recipe: `comic` (code). Story: `story`
- Negative: colour fill, grey gradients, photo background, color, painterly blending, fuzzy greys, fake balloons with text, copied characters, gibberish balloons, muddy panels, same face on all people, 3d render, over-rendered skin, mouth flapping over still art, off-model face, uneven eyes, melted hair, mismatched line weight, figure and background from different productions, default anime face, plastic 3d look, sticker outline

### American Superhero Comic (Modern US comics) `american-superhero-comic-modern-us-comics`
- Look: dynamic muscular anatomy, heavy inked shadows, foreshortening, bold action poses
- Palette: saturated primaries, dramatic rim light, deep blacks
- Best for: superheroes, action covers
- Avoid: soft pastel, timid poses
- Signature move: a hero drives forward out of the panel with a fist larger than the chest
- What makes it this style: heavy spotted blacks, foreshortening, feathered muscles, primary costume, dust
- Recipe: `comic` (code). Story: `story`
- Negative: known emblem, flat pose, thin outline, soft pastel, timid poses, fuzzy greys, fake balloons with text, copied characters, gibberish balloons, muddy panels, same face on all people, 3d render, over-rendered skin, mouth flapping over still art, off-model face, uneven eyes, melted hair, mismatched line weight, figure and background from different productions, default anime face, plastic 3d look, sticker outline

### Chibi / Super-Deformed `chibi-super-deformed`
- Look: oversized heads, tiny bodies, big eyes, simplified limbs, cute expressions
- Palette: bright candy pastels, soft cel shading
- Best for: stickers, mascots, cute merch
- Avoid: realistic proportions
- Signature move: the tiny body jumps, inflates with anger, then plops flat
- What makes it this style: two heads tall, huge eyes, stub hands, symbol sweat and steam, plain backdrop
- Recipe: `chibi` (model). Story: `story`
- Negative: realistic limbs, detailed shading, adult proportions, realistic proportions, fuzzy greys, fake balloons with text, copied characters, uncanny skin, dead eyes, existing characters, noisy background, harsh shadow, off-model face, uneven eyes, melted hair, mismatched line weight, figure and background from different productions, default anime face, plastic 3d look, sticker outline

## Experimental and abstract

Group rules. Palette: few intense colours or strict black and white, light made by the material. Staging: shapes, marks or morphs carry the subject, figure only hinted. Details that prove it: hand flicker, scratch, overlap, uneven spacing. Keep out: literal illustration, stock fractals, 3D gloss.

### Minimalist Indie Animation (Festival shorts) `minimalist-indie-animation-festival-shorts`
- Look: simple mature silhouettes, minimal facial detail, thin selective linework, large clean color shapes, almost no texture
- Palette: restrained palette of 3–5 colors, soft flat light
- Best for: poetry, quiet moods, meditative pieces
- Avoid: clutter, detail, grain
- Signature move: a small figure crosses a huge colour field and one shape follows
- What makes it this style: thin line, two to four colours, faceless or dot face, clear silhouette, no texture
- Recipe: `gnovel` (model). Story: `loop`
- Negative: clutter, shading, detailed hair, grain, literal illustration, stock fractals, 3d gloss, gibberish balloons, muddy panels, same face on all people, 3d render, over-rendered skin, superhero posing, glow, off-model face, uneven eyes, melted hair, mismatched line weight, figure and background from different productions, default anime face, plastic 3d look, sticker outline

### Limited-Animation Poetry `limited-animation-poetry`
- Look: held poses, selective eye and hand movement, slow pans, looping atmosphere, graphic economy
- Palette: muted limited palette, flat light
- Best for: spoken word, lyric videos
- Avoid: busy motion, detail
- Signature move: the picture holds while rain loops and only the eyes close
- What makes it this style: single held pose, slow pan, soft repeat, quiet interior, minimal colour change
- Recipe: `limited` (code). Story: `loop`
- Negative: constant action, fast cuts, busy crowd, busy motion, detail, literal illustration, stock fractals, 3d gloss, realistic pores, existing character, gradient skin, full animation, gradients, off-model face, uneven eyes, melted hair, mismatched line weight, figure and background from different productions, default anime face, plastic 3d look, sticker outline

### Psychedelic Liquid Animation (1960s–70s) `psychedelic-liquid-animation-1960s-70s`
- Look: flowing morphs, organic contours, layered color fields, dream logic
- Palette: acid saturated rainbows, glowing gradients
- Best for: music, trips, dreams
- Avoid: rigid geometry, muted color
- Signature move: a face melts into a flower, the flower into water, and colour rings spread outward
- What makes it this style: organic contour bands, hot complementary colour, liquid edges, repeated eyes and petals
- Recipe: `abstract` (code). Story: `loop`
- Negative: straight lines, grey palette, realism, rigid geometry, literal illustration, stock fractals, 3d gloss, random noise, many effects, extra text, photorealistic scenery, muddy blur, story characters, off-model face, uneven eyes, melted hair, mismatched line weight, figure and background from different productions, default anime face, plastic 3d look, sticker outline

### Glitch & Datamosh `glitch-datamosh`
- Look: pixel sorting, RGB channel splits, compression artifacts, scanlines
- Palette: RGB primaries, digital noise
- Editing: Creative and handmade
- Best for: tech horror, music visuals
- Avoid: clean polish
- Signature move: the picture smears along its own motion, blocks stick, then the colours split and recover
- What makes it this style: pixel rows sorted, macroblocks, RGB offset, frozen areas beside clean areas
- Recipe: `generative` (code). Story: `loop`
- Negative: even filter over all, fake code rain, clean image, clean polish, literal illustration, stock fractals, 3d gloss, random noise, many effects, extra text, photorealistic scenery, muddy blur, random colour change, more than one rule, off-model face, uneven eyes, melted hair, mismatched line weight, figure and background from different productions, default anime face, plastic 3d look, sticker outline

## World and regional traditions

Group rules. Palette: local pigments, textiles and daylight of the region. Staging: figures and landscape in the tradition's own proportions and rhythm. Details that prove it: correct dress, pattern, architecture and plants for the place. Keep out: mixed cultures, tourist cliche, generic tribal pattern.

### Brazilian Painterly Hand-Drawn (Independent feature) `brazilian-painterly-hand-drawn-independent-feature`
- Look: loose pencil lines, watercolor and crayon color, lyrical landscapes, expressive simplified figures
- Palette: vivid tropical color in loose washes, sunlight
- Best for: social stories, lyrical journeys
- Avoid: slick CGI
- Signature move: crayon trains and people scribble into a city as the music grows
- What makes it this style: loose pencil, crayon rubbing, white paper, stick-like figures, hot tropic colour
- Recipe: `folkart` (code). Story: `legend`
- Negative: vector outline, heavy black, realistic light, slick cgi, mixed cultures, tourist cliche, generic tribal pattern, modern perspective, fake sacred text, random symbols, plastic shine, modern dress, invented sacred symbols, perspective, mixed traditions, off-model face, uneven eyes, melted hair, mismatched line weight, figure and background from different productions, default anime face, plastic 3d look, sticker outline

### Mexican Graphic Mural Style (Muralism) `mexican-graphic-mural-style-muralism`
- Look: mural-like color blocking, expressive contours, folk motifs, monumental figures
- Palette: terracotta, marigold, cobalt, magenta
- Best for: culture, history, celebration
- Avoid: pastel softness
- Signature move: the wall painting wakes and a line of workers steps forward as one
- What makes it this style: monumental hands, earth reds, strong contour, stepped composition, maize and tool motifs
- Recipe: `poster` (code). Story: `legend`
- Negative: small cute figures, pastel, copied mural, pastel softness, mixed cultures, tourist cliche, generic tribal pattern, smooth rgb gradient, many small ideas, false text, photo realism, clean edge where process is rough, more than one message, tiny copy, off-model face, uneven eyes, melted hair, mismatched line weight, figure and background from different productions, default anime face, plastic 3d look, sticker outline

### Caribbean Folk Collage `caribbean-folk-collage`
- Look: painted paper, textile patterns, tropical silhouettes, layered handcrafted depth
- Palette: sea turquoise, hibiscus red, palm green, sunlight
- Best for: island folklore, music
- Avoid: gray palettes
- Signature move: paper palms rotate and a patterned dancer spins through them
- What makes it this style: painted tissue, fabric scraps, bold silhouettes, sea blue and mango, overlapping edges
- Recipe: `papercut` (code). Story: `legend`
- Negative: gradients, generic resort, thin line, gray palettes, mixed cultures, tourist cliche, generic tribal pattern, smooth vector look, shadows in different directions, crowded scraps, digital glow, glossy 3d, floating shadows, off-model face, uneven eyes, melted hair, mismatched line weight, figure and background from different productions, default anime face, plastic 3d look, sticker outline

### Indian Mythological Cel (Classical animation) `indian-mythological-cel-classical-animation`
- Look: clear heroic silhouettes, painted celestial color, hand-drawn ornament, theatrical backgrounds
- Palette: saffron, celestial blue, gold glows
- Best for: mythology, epics
- Avoid: grim realism
- Signature move: a god-like archer draws, jewels flash in turn, and lotus clouds slide apart
- What makes it this style: clean heroic face, crown and ornament, painted heavens, halo disc, theatrical staging
- Recipe: `toon` (model). Story: `legend`
- Negative: european armour, grim texture, cartoon mockery, grim realism, mixed cultures, tourist cliche, generic tribal pattern, realistic pores, random detail, existing character, gradient skin, realistic lighting, over-detailed skin, off-model face, uneven eyes, melted hair, mismatched line weight, figure and background from different productions, default anime face, plastic 3d look, sticker outline

### Indian Contemporary Graphic 2D `indian-contemporary-graphic-2d`
- Look: bold poster shapes, clean vector contours, patterned textiles, modern urban detail
- Palette: vivid magenta, saffron, teal
- Best for: modern Indian stories, advertising
- Avoid: dull palettes
- Signature move: a street poster peels into motion as a scooter passes shop shutters
- What makes it this style: thick shape, block-print textiles, bright saffron teal and pink, signage shapes, rickshaw
- Recipe: `folkart` (code). Story: `legend`
- Negative: cliche palace, fake script, dull palettes, mixed cultures, tourist cliche, generic tribal pattern, modern perspective, fake sacred text, random symbols, plastic shine, modern dress, invented sacred symbols, perspective, mixed traditions, off-model face, uneven eyes, melted hair, mismatched line weight, figure and background from different productions, default anime face, plastic 3d look, sticker outline

### Iranian Poetic Minimalism (Iranian school) `iranian-poetic-minimalism-iranian-school`
- Look: simple drawn figures, sparse landscapes, paper-white negative space, metaphorical everyday objects
- Palette: muted earth tones, turquoise accents
- Best for: poetic shorts, parables
- Avoid: clutter, saturation
- Signature move: a child carries a red apple across an empty hill and the line of the road finishes itself
- What makes it this style: few pencil lines, bare paper, one coloured object, small figure, patient pause
- Recipe: `gnovel` (model). Story: `legend`
- Negative: ornate pattern, dense background, clutter, saturation, mixed cultures, tourist cliche, generic tribal pattern, gibberish balloons, muddy panels, same face on all people, 3d render, over-rendered skin, superhero posing, glow, off-model face, uneven eyes, melted hair, mismatched line weight, figure and background from different productions, default anime face, plastic 3d look, sticker outline

### Persian Miniature (Manuscript painting) `persian-miniature-manuscript-painting`
- Look: flattened perspective, garden paradises, patterned carpets and tiles, elegant figures
- Palette: turquoise, lapis, gold, rose, flat light
- Best for: poetry, palaces, gardens
- Avoid: 3D shading
- Signature move: a horse steps from one tiled court to the next and blossoms open in order
- What makes it this style: stacked space with no shadow, fine outline, jewel mineral colour, gold sky, carpet pattern
- Recipe: `miniature` (model). Story: `legend`
- Negative: single vanishing point, chiaroscuro, fake calligraphy, 3d shading, mixed cultures, tourist cliche, generic tribal pattern, cg smoothness, human scale depth of field, perfect symmetry, melted edges, floating pieces, human-scale physics, off-model face, uneven eyes, melted hair, mismatched line weight, figure and background from different productions, default anime face, plastic 3d look, sticker outline

### Levantine Storybook `levantine-storybook`
- Look: ink and watercolor architecture, olive and limestone palette, intimate neighborhood detail
- Palette: olive, limestone cream, sky blue
- Best for: neighborhood stories, memoir
- Avoid: neon, grit
- Signature move: a courtyard fills with laundry and voices as ink walls rise
- What makes it this style: limestone, olive tree, arched windows, thin ink, warm wash, neighbours on roofs
- Recipe: `gnovel` (model). Story: `legend`
- Negative: desert fantasy, domes everywhere, neon, grit, mixed cultures, tourist cliche, generic tribal pattern, gibberish balloons, muddy panels, same face on all people, 3d render, over-rendered skin, superhero posing, glow, off-model face, uneven eyes, melted hair, mismatched line weight, figure and background from different productions, default anime face, plastic 3d look, sticker outline

### Australian Outback Watercolor `australian-outback-watercolor`
- Look: soft ink contours, loose washes, open sunlit space, native flora and fauna
- Palette: eucalyptus greens, red earth, bright blue sky
- Best for: nature, animals, children's stories
- Avoid: dark moody tones
- Signature move: heat shimmers, a galah lifts, and wash colour runs to the horizon
- What makes it this style: red soil, ghost gums, pale sky, loose ink, light pooled wash, real native animals
- Recipe: `watercolor` (model). Story: `legend`
- Negative: african savanna, dark forest, copied aboriginal dot art, dark moody tones, mixed cultures, tourist cliche, generic tribal pattern, neon glow, hyper-detail on faces, photo texture, existing characters, hard digital edge, hard wipes, opaque fills, off-model face, uneven eyes, melted hair, mismatched line weight, figure and background from different productions, default anime face, plastic 3d look, sticker outline

## Anime genres and aesthetics

Group rules. Palette: genre palette with a clear time of day, two-step cel light. Staging: genre-typical setting and pose, one emotional beat, figure and place share the frame. Details that prove it: genre props, readable hands, painted background depth. Keep out: known series characters, sexualised young people, glossy AI sheen.

### Shoujo Anime (Classic shoujo) `shoujo-anime-classic-shoujo`
- Look: tall slender figures, huge sparkling eyes with layered highlights, flowing hair, floating flowers, bubbles and sparkle overlays, soft romantic framing
- Palette: rose pink, lilac, pearl white, soft glowing backlight
- Best for: romance, school drama, magical girls
- Avoid: gritty texture, harsh shadows
- Signature move: petals cross the frame, hair drifts, and the eyes fill with one more highlight
- What makes it this style: tall slim bodies, starry irises, floral screens, soft pink, overlapping close-ups
- Recipe: `anime` (model). Story: `story`
- Negative: muscles, heavy shadow, plain background, gritty texture, harsh shadows, known series characters, sexualised young people, glossy ai sheen, off-model face, extra fingers, muddy line, 3d plastic skin, existing characters, text, floating camera, redesigning the face, uneven eyes, melted hair, mismatched line weight, figure and background from different productions, default anime face, plastic 3d look, sticker outline

### Magical Girl Anime (Mahou shoujo) `magical-girl-anime-mahou-shoujo`
- Look: cute idealized heroines, ribbon-heavy costumes, transformation sparkles, star and heart motifs, glittering magic trails
- Palette: candy pink, sky blue, gold sparkle, radiant glow
- Best for: transformation scenes, cute fantasy
- Avoid: dark grit, realistic clothing
- Signature move: ribbons wrap into a costume piece by piece and a wand leaves a star trail
- What makes it this style: bows, hearts, moon or star motif, glitter, pastel spin, clear silhouette
- Recipe: `anime` (model). Story: `story`
- Negative: known heroine costume, dark armour, realism, dark grit, realistic clothing, known series characters, sexualised young people, glossy ai sheen, off-model face, extra fingers, muddy line, 3d plastic skin, existing characters, text, floating camera, redesigning the face, uneven eyes, melted hair, mismatched line weight, figure and background from different productions, default anime face, plastic 3d look, sticker outline

### Shonen Battle Anime (Classic shonen) `shonen-battle-anime-classic-shonen`
- Look: muscular dynamic heroes, spiky hair, intense eyes, speed lines, energy auras, impact frames, bold shading
- Palette: saturated primaries, glowing aura colors, dramatic sky
- Best for: battles, tournaments, power-ups
- Avoid: timid poses, pastel calm
- Signature move: a charge, a shout, a white flash, and rock hangs in the air
- What makes it this style: spiky hair, jagged aura, thick black impact frame, torn clothes, speed lines
- Recipe: `anime` (model). Story: `story`
- Negative: calm pose, pastel, delicate line, timid poses, pastel calm, known series characters, sexualised young people, glossy ai sheen, off-model face, extra fingers, muddy line, 3d plastic skin, existing characters, text, floating camera, redesigning the face, uneven eyes, melted hair, mismatched line weight, figure and background from different productions, default anime face, plastic 3d look, sticker outline

### Gekiga (1960s–70s adult manga) `gekiga-1960s-70s-adult-manga`
- Look: rough realistic ink, heavy blacks, gritty urban detail, weathered faces, cinematic panels
- Palette: monochrome or muted ochre, smoky light
- Best for: noir, crime, social realism
- Avoid: cute proportions, clean gloss
- Signature move: smoke leaves a tired face and rain fills the next panel
- What makes it this style: rough pen, deep blacks, grainy alley, sweat and stubble, cinema framing
- Recipe: `comic` (code). Story: `story`
- Negative: clean tone, big eyes, bright comedy, cute proportions, clean gloss, known series characters, sexualised young people, glossy ai sheen, gibberish balloons, muddy panels, same face on all people, 3d render, over-rendered skin, mouth flapping over still art, off-model face, uneven eyes, melted hair, mismatched line weight, figure and background from different productions, default anime face, plastic 3d look, sticker outline

### Iyashikei (Healing) Anime (Calm anime) `iyashikei-healing-anime-calm-anime`
- Look: soft simple characters, slow everyday moments, gentle nature backgrounds, minimal tension
- Palette: soft pastels, warm sun, airy greens
- Best for: relaxing, cozy, lo-fi moods
- Avoid: conflict, harsh contrast
- Signature move: tea steams, a curtain lifts, and a cat turns over
- What makes it this style: soft line, rounded face, green garden, long quiet frame, gentle sun
- Recipe: `animefilm` (model). Story: `story`
- Negative: conflict, speed lines, dark colour, harsh contrast, known series characters, sexualised young people, glossy ai sheen, neon glow, hyper-detail on faces, photo texture, existing characters, hard digital edge, constant action, glossy 3d skin, off-model face, uneven eyes, melted hair, mismatched line weight, figure and background from different productions, default anime face, plastic 3d look, sticker outline

### Lo-Fi Anime Aesthetic (Lo-fi study girl) `lo-fi-anime-aesthetic-lo-fi-study-girl`
- Look: cozy room or window scene, simple anime character, desk lamp, plants, rain on glass, gentle grain
- Palette: warm lamp orange, dusky purple, teal night
- Best for: music loops, study streams
- Avoid: action, busy detail
- Signature move: rain loops on glass, the pen taps, and the lamp hums
- What makes it this style: window seat, desk lamp, plants, headphones, purple dusk and warm light, grain
- Recipe: `animefilm` (model). Story: `story`
- Negative: known study girl, fast action, clean daylight, action, busy detail, known series characters, sexualised young people, glossy ai sheen, neon glow, hyper-detail on faces, photo texture, existing characters, hard digital edge, constant action, glossy 3d skin, off-model face, uneven eyes, melted hair, mismatched line weight, figure and background from different productions, default anime face, plastic 3d look, sticker outline

### City Pop 80s Anime (1980s city pop) `city-pop-80s-anime-1980s-city-pop`
- Look: airbrushed skies, glossy cars, palm-lined streets, pastel sunsets, idealized 80s fashion
- Palette: pastel pink, aqua, sunset orange, chrome highlights
- Best for: music covers, retro nostalgia
- Avoid: modern grit
- Signature move: a convertible glides past palms as the sun sinks behind a grid of towers
- What makes it this style: airbrush sky, chrome glint, pool blue, coral sunset, big jackets, clean shadow
- Recipe: `anime` (model). Story: `story`
- Negative: grime, modern phone, rough line, modern grit, known series characters, sexualised young people, glossy ai sheen, off-model face, extra fingers, muddy line, 3d plastic skin, existing characters, text, floating camera, redesigning the face, uneven eyes, melted hair, mismatched line weight, figure and background from different productions, default anime face, plastic 3d look, sticker outline

### Moe Anime (Moe) `moe-anime-moe`
- Look: small cute characters, large round eyes, soft blush, small mouths, simple pastel color
- Palette: pastel candy colors, soft bloom
- Best for: cute slice-of-life, mascots
- Avoid: realistic anatomy, grit
- Signature move: a small head tilt, a blink, and a bow bounces
- What makes it this style: large round eyes, tiny mouth, blush strokes, soft pastel, simple room
- Recipe: `anime` (model). Story: `story`
- Negative: sexual framing, sharp angles, grit, realistic anatomy, known series characters, sexualised young people, glossy ai sheen, off-model face, extra fingers, muddy line, 3d plastic skin, existing characters, text, floating camera, redesigning the face, uneven eyes, melted hair, mismatched line weight, figure and background from different productions, default anime face, plastic 3d look, sticker outline

### Super Robot Anime (70s–80s) `super-robot-anime-70s-80s`
- Look: giant heroic robots with bold primary armor, dramatic poses, chunky design, glowing eyes
- Palette: red, blue, yellow, metallic white, heroic sky
- Best for: giant robots, toy aesthetics
- Avoid: realistic military grime
- Signature move: parts fly in, lock with sparks, and the robot strikes a straight-arm pose
- What makes it this style: red blue yellow armour, horned helmet, chunky limbs, glowing eyes, painted sunburst
- Recipe: `anime` (model). Story: `story`
- Negative: panel-line realism, known robot, thin limbs, realistic military grime, known series characters, sexualised young people, glossy ai sheen, off-model face, extra fingers, muddy line, 3d plastic skin, existing characters, text, floating camera, redesigning the face, uneven eyes, melted hair, mismatched line weight, figure and background from different productions, default anime face, plastic 3d look, sticker outline

### Isekai / Light-Novel TV Anime (Light novels) `isekai-light-novel-tv-anime-light-novels`
- Look: clean generic-handsome characters, fantasy medieval towns, RPG-like outfits, bright clean backgrounds
- Palette: bright clear fantasy color, sunny skies
- Best for: fantasy RPG worlds, adventure
- Avoid: gritty realism
- Signature move: a status shape opens over a bright town and the hero adjusts a cloak
- What makes it this style: half-timbered street, clean armour, simple handsome face, sunny sky, guild board
- Recipe: `anime` (model). Story: `story`
- Negative: gritty war, real brand ui, sketchy line, gritty realism, known series characters, sexualised young people, glossy ai sheen, off-model face, extra fingers, muddy line, 3d plastic skin, existing characters, text, floating camera, redesigning the face, uneven eyes, melted hair, mismatched line weight, figure and background from different productions, default anime face, plastic 3d look, sticker outline

### Visual Novel Art (Japanese visual novel) `visual-novel-art-japanese-visual-novel`
- Look: polished character portraits with detailed eyes and hair, soft cel shading, painted backgrounds with bokeh
- Palette: soft glowing pastels, sunset or night bokeh
- Best for: dating sims, character art
- Avoid: rough sketchiness
- Signature move: the portrait breathes, blinks, and the background fades to dusk
- What makes it this style: polished eyes and hair, waist-up pose, soft bokeh room, gentle rim light
- Recipe: `comic` (code). Story: `story`
- Negative: extreme angle, rough ink, busy action, rough sketchiness, known series characters, sexualised young people, glossy ai sheen, gibberish balloons, muddy panels, same face on all people, 3d render, over-rendered skin, mouth flapping over still art, off-model face, uneven eyes, melted hair, mismatched line weight, figure and background from different productions, default anime face, plastic 3d look, sticker outline

### Josei / Seinen Mature Drama (Adult drama) `josei-seinen-mature-drama-adult-drama`
- Look: realistic slim proportions, subtle faces, fashionable adult clothing, urban apartments and bars
- Palette: muted sophisticated palettes, evening interiors
- Best for: adult romance, office drama
- Avoid: kiddy proportions, sparkles
- Signature move: an adult stirs a drink, looks away, and the neon moves on the glass
- What makes it this style: slim real proportions, quiet mouth, coat and shirt detail, apartment or bar, muted colour
- Recipe: `anime` (model). Story: `story`
- Negative: school uniform, sparkles, chibi reaction, kiddy proportions, known series characters, sexualised young people, glossy ai sheen, off-model face, extra fingers, muddy line, 3d plastic skin, existing characters, text, floating camera, redesigning the face, uneven eyes, melted hair, mismatched line weight, figure and background from different productions, default anime face, plastic 3d look, sticker outline

### Deadpan Indie Manga Color (Indie manga) `deadpan-indie-manga-color-indie-manga`
- Look: precise manga ink linework with fine hatching in hair and fabric folds, flat cel color with hard-edged shadow shapes, warm tan skin, deadpan half-lidded expressions, slouched natural poses, wavy textured hair drawn in fine lines, busy fabric patterns like stripes and florals, oversized casual retro clothing, select elements such as hands or flowers painted more softly against the inked figures, everyday urban settings like tiled stations, benches and chain-link fences
- Palette: muted retro palette of sage-green tile, mustard yellow, dusty blue, brick red and cream, flat even light or a single harsh overhead lamp at night
- Best for: cool deadpan character art, posters, urban slice-of-life
- Avoid: glossy anime eyes, soft airbrushed gradients, generic moe faces, heavy bloom
- Signature move: a slouched figure blinks once as wind lifts single hair lines and stripes shift on the shirt
- What makes it this style: fine hatching, half-lidded eyes, hard flat shadow, retro patterned shirt, station tile or fence, one softly painted hand
- Recipe: `toon` (model). Story: `story`
- Negative: glossy shading, big smile, heroic pose, glossy anime eyes, soft airbrushed gradients, generic moe faces, heavy bloom, known series characters, sexualised young people, glossy ai sheen, realistic pores, random detail, existing character, gradient skin, realistic lighting, over-detailed skin, off-model face, uneven eyes, melted hair, mismatched line weight, figure and background from different productions, default anime face, plastic 3d look, sticker outline

## More Western animation

Group rules. Palette: flat or cel palette of the show's era, simple light. Staging: strong simple shapes, big attitude pose, shallow stage. Details that prove it: the era's line weight, prop shorthand, background shapes matching characters. Keep out: known cartoon characters, modern gloss, anime eyes.

### YouTube Storytime Animation (Webcomic YouTube) `youtube-storytime-animation-webcomic-youtube`
- Look: very simple round characters, minimal features, flat colors, plain backgrounds
- Palette: flat simple colors
- Best for: storytime, commentary
- Avoid: detail, rendering
- Signature move: the round narrator shrugs and a doodle example pops up beside them
- What makes it this style: dot eyes, simple hair, plain colour back, oversized prop, quick face swap
- Recipe: `storytime` (code). Story: `story`
- Negative: known creator avatar, detailed background, realism, detail, rendering, known cartoon characters, modern gloss, anime eyes, realistic pores, existing character, gradient skin, lip-sync perfection, long static holds, off-model face, uneven eyes, melted hair, mismatched line weight, figure and background from different productions, default anime face, plastic 3d look, sticker outline

## More stop-motion, puppetry and techniques

Group rules. Palette: theatre or tabletop light, natural material colour. Staging: puppet, object or cut-out with its support honestly visible where the technique shows it. Details that prove it: joints, rods, strings, cut edges, texture of the real material. Keep out: digital smoothness, impossible hovering, hidden technique.

### Pixilation (Live actors) `pixilation-live-actors`
- Look: real people posed frame by frame, sliding without walking, jerky impossible motion
- Palette: naturalistic photography
- Editing: Creative and handmade
- Best for: music videos, experimental
- Avoid: drawn line
- Signature move: a person glides across a lawn sitting on nothing and shoes follow alone
- What makes it this style: real people, hopping clouds and shadows, frozen jump poses, outdoor light flicker
- Recipe: `stopobj` (model). Story: `story`
- Negative: smooth walk, cg effects, drawn line, digital smoothness, impossible hovering, hidden technique, cg smoothness, human scale depth of field, perfect symmetry, melted edges, floating pieces, floating, objects changing shape, off-model face, uneven eyes, melted hair, mismatched line weight, figure and background from different productions, default anime face, plastic 3d look, sticker outline

### Cardboard Stop-Motion `cardboard-stop-motion`
- Look: cardboard characters and sets, visible corrugations, tape and marker
- Palette: brown kraft tones with marker color
- Editing: Creative and handmade
- Best for: DIY, indie, kids' crafts
- Avoid: smooth surfaces
- Signature move: flaps fold up into a town and a marker-drawn car rolls on corks
- What makes it this style: corrugated edges, tape, marker lines, brown board, real shadow
- Recipe: `stopobj` (model). Story: `story`
- Negative: painted smooth set, plastic, perfect cuts, smooth surfaces, digital smoothness, impossible hovering, hidden technique, cg smoothness, human scale depth of field, perfect symmetry, melted edges, floating pieces, floating, objects changing shape, off-model face, uneven eyes, melted hair, mismatched line weight, figure and background from different productions, default anime face, plastic 3d look, sticker outline

### Shadow Puppet Theater (Wayang / Chinese) `shadow-puppet-theater-wayang-chinese`
- Look: intricately perforated leather puppets, cast on a glowing screen, rods visible
- Palette: warm amber backlight, colored translucent leather
- Best for: epic tales, theater
- Avoid: 3D shading
- Signature move: a figure grows as it nears the lamp, sharpens on the cloth, and turns flat
- What makes it this style: pierced leather, joint pins, rod lines, warm glow, soft outer edge
- Recipe: `silhouette` (code). Story: `story`
- Negative: filled grey face, front view, no rods, 3d shading, digital smoothness, impossible hovering, hidden technique, clean digital cut-outs, method hidden, extra text, faces with light on them, grey shades, off-model face, uneven eyes, melted hair, mismatched line weight, figure and background from different productions, default anime face, plastic 3d look, sticker outline

### Kamishibai Paper Theater (Japanese street theater) `kamishibai-paper-theater-japanese-street-theater`
- Look: painted story cards, bold simple illustrations, stage-frame feel
- Palette: warm gouache colors
- Best for: storytelling, folk tales
- Avoid: photorealism
- Signature move: one card slides out of the wooden frame, pauses half way, and reveals the next
- What makes it this style: stage box doors, bold gouache card, thick outline, street dusk, single scene per card
- Recipe: `papercut` (code). Story: `story`
- Negative: flowing animation, screen frame, fine detail, photorealism, digital smoothness, impossible hovering, hidden technique, smooth vector look, shadows in different directions, crowded scraps, digital glow, glossy 3d, floating shadows, off-model face, uneven eyes, melted hair, mismatched line weight, figure and background from different productions, default anime face, plastic 3d look, sticker outline

### Flipbook Animation `flipbook-animation`
- Look: pencil drawings on small paper pages, page edge visible, simple motion
- Palette: graphite on white
- Best for: hand-made charm
- Avoid: color, polish
- Signature move: pages flick under a thumb and a pencil runner crosses the corner
- What makes it this style: small paper, thumb, page edges, slight misalignment, rubbed graphite
- Recipe: `flipbook` (code). Story: `story`
- Negative: smooth motion, full screen drawing, colour fill, color, polish, digital smoothness, impossible hovering, hidden technique, clean digital cut-outs, 3d shading, method hidden, extra text, page texture frozen, off-model face, uneven eyes, melted hair, mismatched line weight, figure and background from different productions, default anime face, plastic 3d look, sticker outline

### Sticky-Note / Post-it Animation `sticky-note-post-it-animation`
- Look: images built from colored sticky notes on walls, pixel-mosaic feel
- Palette: bright sticky-note yellows, pinks, blues
- Best for: office fun, pixel mosaics
- Avoid: smoothness
- Signature move: notes flip row by row and a blocky creature walks across the wall
- What makes it this style: square paper pixels, curled edges, limited neon colours, real wall, sticky shadow
- Recipe: `stopobj` (model). Story: `story`
- Negative: round smooth shape, perfect grid glow, screen pixels, smoothness, digital smoothness, impossible hovering, hidden technique, cg smoothness, human scale depth of field, perfect symmetry, melted edges, floating pieces, floating, objects changing shape, off-model face, uneven eyes, melted hair, mismatched line weight, figure and background from different productions, default anime face, plastic 3d look, sticker outline

### Chalkboard Animation `chalkboard-animation`
- Look: chalk drawings on a dark board, smudges, eraser marks
- Palette: white and pastel chalk on dark green or black
- Best for: education, lectures
- Avoid: clean digital
- Signature move: a chalk line draws a wheel, the sleeve wipes it, and a ghost of it remains
- What makes it this style: dusty white line, smeared erasing, slate green or black, a little coloured chalk
- Recipe: `chalk` (code). Story: `story`
- Negative: clean vector, digital font, pure black, clean digital, digital smoothness, impossible hovering, hidden technique, printed fonts, photo inserts, tiny unreadable writing, gradients, clutter, instant text, off-model face, uneven eyes, melted hair, mismatched line weight, figure and background from different productions, default anime face, plastic 3d look, sticker outline

### Lined-Paper Doodle (Notebook) `lined-paper-doodle-notebook`
- Look: ballpoint or pencil doodles on lined notebook paper, margin line visible
- Palette: blue ink, graphite, paper white
- Best for: school, personal, playful
- Avoid: polish
- Signature move: a doodle hero climbs the ruled lines and jumps off the margin
- What makes it this style: blue lines, red margin, ballpoint scribble fill, holes, small side doodles
- Recipe: `pencil` (code). Story: `story`
- Negative: white paper, polished ink, shading gradient, polish, digital smoothness, impossible hovering, hidden technique, perfect vector outline, digital airbrush, photo tracing, heavy colour, perfect vector line, shade before line, off-model face, uneven eyes, melted hair, mismatched line weight, figure and background from different productions, default anime face, plastic 3d look, sticker outline

### Live2D / VTuber Rig (Live2D) `live2d-vtuber-rig-live2d`
- Look: anime portrait split into layered parts for 2D rig, soft shading, subtle parallax
- Palette: bright anime pastels
- Best for: VTubers, character rigs
- Avoid: full-body realism
- Signature move: the bust breathes, hair tips lag, and the eyes follow an unseen cursor
- What makes it this style: separate hair and eye layers, front portrait, soft shade, plain back, subtle depth
- Recipe: `host` (model). Story: `story`
- Negative: full body action, known model, 3d turn, full-body realism, digital smoothness, impossible hovering, hidden technique, celebrity likeness, extra fingers, warped teeth, floating microphone, channel logo, real person likeness, drifting face, off-model face, uneven eyes, melted hair, mismatched line weight, figure and background from different productions, default anime face, plastic 3d look, sticker outline

### 2.5D Parallax Photo Animation `2-5d-parallax-photo-animation`
- Look: photos cut into layers with camera drift, depth parallax
- Palette: photographic color
- Best for: documentaries, archival stories
- Avoid: drawn line
- Signature move: the camera drifts and a cut figure floats forward from its own photo
- What makes it this style: clean cut edge, painted-in background, dust layer, gentle zoom, real photo grain
- Recipe: `photo` (edit). Story: `story`
- Negative: warped face, moving limbs, heavy blur, drawn line, digital smoothness, impossible hovering, hidden technique, modern clothes and objects, hdr, fake sepia overlay, perfect sharpness, warping faces, fast zooms, fake footage claims, off-model face, uneven eyes, melted hair, mismatched line weight, figure and background from different productions, default anime face, plastic 3d look, sticker outline

### VR Painting Animation (Quill / Tilt Brush) `vr-painting-animation-quill-tilt-brush`
- Look: 3D brush strokes floating in space, painterly volumetric strokes
- Palette: glowing painterly color in dark space
- Best for: immersive art, dream pieces
- Avoid: solid surfaces
- Signature move: the view walks around a glowing stroke that turns out to be a tree
- What makes it this style: ribbon strokes with thickness, open gaps, floating light, dark void
- Recipe: `surreal` (model). Story: `story`
- Negative: solid meshes, flat page, closed outlines, solid surfaces, digital smoothness, impossible hovering, hidden technique, photo under a paint filter, uniform strokes, airbrushed skin, frame, museum wall, random chaos, horror sting, off-model face, uneven eyes, melted hair, mismatched line weight, figure and background from different productions, default anime face, plastic 3d look, sticker outline

### 2D-in-3D Grease Pencil (Blender) `2d-in-3d-grease-pencil-blender`
- Look: hand-drawn strokes placed in 3D space, drawn lines with camera depth
- Palette: flat painterly color in depth
- Best for: experimental 2D/3D
- Avoid: solid CG
- Signature move: the camera tilts and a drawn street proves to have depth
- What makes it this style: hand strokes in space, line thickness changes with distance, flat fills, loose background
- Recipe: `hybrid` (model). Story: `story`
- Negative: shaded cg, photo texture, fixed flat plane, solid cg, digital smoothness, impossible hovering, hidden technique, off-model face, extra fingers, muddy line, 3d plastic skin, existing characters, text, smooth plastic, uneven eyes, melted hair, mismatched line weight, figure and background from different productions, default anime face, plastic 3d look, sticker outline

### ASCII Art Animation `ascii-art-animation`
- Look: images built from text characters in monospace grid
- Palette: green or white on black terminal
- Best for: hacker, retro computing
- Avoid: smooth shading
- Signature move: characters swap density as a face turns, at sign to dot
- What makes it this style: monospace grid, terminal green or white, shape from letter weight only
- Recipe: `ascii` (code). Story: `story`
- Negative: smooth lines, proportional font, readable slogan, smooth shading, digital smoothness, impossible hovering, hidden technique, smooth gradients, anti-aliasing, mixed pixel sizes, modern shaders, image overlay, mixed fonts, off-model face, uneven eyes, melted hair, mismatched line weight, figure and background from different productions, default anime face, plastic 3d look, sticker outline

### CRT / Analog Video Aesthetic `crt-analog-video-aesthetic`
- Look: scan lines, VHS tracking, chromatic fringing, soft blur, timecode-free
- Palette: washed-out color, bloom
- Editing: Creative and handmade
- Best for: retro, found footage, nostalgia
- Avoid: crisp digital
- Signature move: the picture rolls once, the tracking band climbs, and reds bleed sideways
- What makes it this style: scanlines, soft luma, chroma bleed, head-switch noise at bottom, curved glass
- Recipe: `retroui` (code). Story: `story`
- Negative: sharp pixels, fake date text, even grain, crisp digital, digital smoothness, impossible hovering, hidden technique, real brands, lorem ipsum, broken windows, random icons, tiny text, modern parts in old screens, modern icons, smooth cards, off-model face, uneven eyes, melted hair, mismatched line weight, figure and background from different productions, default anime face, plastic 3d look, sticker outline

### Double-Exposure Art `double-exposure-art`
- Look: silhouette filled with a second image (landscape or city), soft blend
- Palette: monochrome with one tint
- Best for: posters, emotional concepts
- Avoid: clutter
- Signature move: a forest grows inside a turning profile until the two become one picture
- What makes it this style: strong silhouette, second scene limited to it, pale ground, soft merge at edge
- Recipe: `surreal` (model). Story: `story`
- Negative: busy background, hard collage border, two faces, clutter, digital smoothness, impossible hovering, hidden technique, photo under a paint filter, uniform strokes, airbrushed skin, frame, museum wall, random chaos, horror sting, off-model face, uneven eyes, melted hair, mismatched line weight, figure and background from different productions, default anime face, plastic 3d look, sticker outline

### Needle-Felt & Wool Miniature `needle-felt-wool-miniature`
- Look: fuzzy wool creatures, soft felted textures, tiny miniature props
- Palette: soft wool pastels
- Best for: cute, cozy
- Avoid: hard surfaces
- Signature move: a wool bear leans over a tiny bowl and fibres tremble
- What makes it this style: needle fuzz, uneven dye, bead eyes, felt moss, macro focus
- Recipe: `fiber` (model). Story: `story`
- Negative: smooth plush, plastic, outline, hard surfaces, digital smoothness, impossible hovering, hidden technique, cg smoothness, human scale depth of field, perfect symmetry, melted edges, floating pieces, plastic smoothness, realistic water, off-model face, uneven eyes, melted hair, mismatched line weight, figure and background from different productions, default anime face, plastic 3d look, sticker outline

### Food Stop-Motion `food-stop-motion`
- Look: animation built from real food: fruit, pasta, candy shaped into scenes
- Palette: bright appetizing color, studio light
- Best for: ads, playful shorts
- Avoid: drawn line
- Signature move: sliced fruit rolls into a train and pasta smoke puffs up
- What makes it this style: real food texture, chopping board, recognisable ingredients, stepped motion, top light
- Recipe: `stopobj` (model). Story: `story`
- Negative: cg food, plates of finished meal, packaging, drawn line, digital smoothness, impossible hovering, hidden technique, cg smoothness, human scale depth of field, perfect symmetry, melted edges, floating pieces, floating, objects changing shape, off-model face, uneven eyes, melted hair, mismatched line weight, figure and background from different productions, default anime face, plastic 3d look, sticker outline

## Signature looks

Group rules. Palette: the look's own few colours and light. Staging: composition the look is known for, subject simple. Details that prove it: its one unmistakable mark used clearly. Keep out: copying characters or a known frame.

### Volumetric Hand-Drawn 2D `volumetric-hand-drawn-2d`
- Look: Delicately painted key, rim, bounce and subsurface lighting on caricatured hand-drawn figures, nearly lineless edges and subtle paint grain.
- Palette: warm candlelight against cold blue snow, volumetric light
- Light: Air and surface
- Avoid: flat cel shading, CGI
- Signature move: a lamp moves across a drawn face and shadow, rim and bounce follow the form
- What makes it this style: painted light layers on line art, nearly lineless edge, warm subsurface ears, light grain
- Recipe: `hybrid` (model). Story: `story`
- Negative: flat fill, plastic cg, hard black outline, flat cel shading, cgi, copying characters or a known frame, off-model face, extra fingers, muddy line, 3d plastic skin, existing characters, text, smooth plastic, uneven eyes, melted hair, mismatched line weight, figure and background from different productions, default anime face, plastic 3d look, sticker outline

### Clean Painterly Game-Cinematic `clean-painterly-game-cinematic`
- Look: Angular readable character silhouettes with clean sculptural planes, controlled matte painterly surfaces and selective graphic effects.
- Palette: clean saturated accents (red, teal, violet) on neutral grays, crisp key light
- Avoid: muddy textures, realistic skin pores
- Signature move: a clean pivot, an effect arc, and a locked silhouette against one colour
- What makes it this style: matte sculpted planes, few highlights, readable gear, simple backdrop, accent glow
- Recipe: `hybrid` (model). Story: `story`
- Negative: noise texture, game logos, photoreal skin, muddy textures, realistic skin pores, copying characters or a known frame, off-model face, extra fingers, muddy line, 3d plastic skin, existing characters, text, smooth plastic, uneven eyes, melted hair, mismatched line weight, figure and background from different productions, default anime face, plastic 3d look, sticker outline

### Comic-Book Multiverse `comic-book-multiverse`
- Look: dimensional characters translated through graphic illustration: angular anatomy, ink contour accents, halftone dots, offset color registration, stepped frame rate, painterly color blocks, comic graphics
- Palette: saturated magenta, cyan and yellow, neon city glow, high-contrast graphic light
- Avoid: smooth conventional CGI, muted realism
- Signature move: a frame splits into three printed versions of one leap, each with its own ink
- What makes it this style: halftone, colour misprint, stepped poses, ink accents, changing art per panel
- Recipe: `hybrid` (model). Story: `story`
- Negative: known hero, smooth render, one uniform finish, smooth conventional cgi, copying characters or a known frame, off-model face, extra fingers, muddy line, 3d plastic skin, existing characters, text, smooth plastic, uneven eyes, melted hair, mismatched line weight, figure and background from different productions, default anime face, plastic 3d look, sticker outline

### Graphic Sports-Comedy 3D `graphic-sports-comedy-3d`
- Look: Expressive caricatured sports-animation anatomy, painterly 3D form, bold silhouette, graphic streaks and layered arena lighting.
- Palette: bright confident color, coral, teal and cream, clean daylight
- Avoid: photorealism, glossy plastic
- Signature move: a dunk twists through light beams as streaks scribble the path
- What makes it this style: long caricature limbs, painted 3D, arena haze, bold kit shapes, sweat flecks drawn
- Recipe: `cgfilm` (model). Story: `story`
- Negative: known team marks, realistic anatomy, flat pose, photorealism, glossy plastic, copying characters or a known frame, uncanny skin, dead eyes, existing characters, noisy background, harsh shadow, doll stare, mouth too wide, constant camera, off-model face, uneven eyes, melted hair, mismatched line weight, figure and background from different productions, default anime face, plastic 3d look, sticker outline

## Hybrid recipes

Group rules. Palette: two techniques sharing one light and one palette. Staging: one technique for figures, one for place, clear edge where they meet. Details that prove it: shared shadow and grain so both sit together. Keep out: collage of five styles, mismatched light.

### Manhwa × Gouache `manhwa-gouache`
- Look: Korean Manhwa characters (elegant angular faces, narrow eyes, crisp selective linework, modern streetwear) inside lush hand-painted gouache environments. Let the crisp character drawing soften slightly into the painted world.
- Signature move: a sharp-faced figure walks and the gouache leaves brush past the line
- What makes it this style: crisp narrow eyes and coat, opaque painted foliage, line softening at edges
- Recipe: `webtoon` (code). Story: `story`
- Negative: flat web background, hard cel world, chibi, collage of five styles, mismatched light, gibberish balloons, muddy panels, same face on all people, 3d render, over-rendered skin, constant scrolling, off-model face, uneven eyes, melted hair, mismatched line weight, figure and background from different productions, default anime face, plastic 3d look, sticker outline

### Western Graphic Characters × Japanese Backgrounds `western-graphic-characters-japanese-backgrounds`
- Look: Bold angular Western graphic characters (planar faces, broken contours, chunky geometric folds) against delicate Japanese hand-painted watercolor-and-gouache backgrounds full of everyday detail.
- Signature move: a blocky hero stops on a gentle lane where every weed is painted
- What makes it this style: chunky broken contour figure, delicate watercolour town, shared warm light
- Recipe: `hybrid` (model). Story: `story`
- Negative: matching detail levels, anime face, vector scenery, collage of five styles, mismatched light, off-model face, extra fingers, muddy line, 3d plastic skin, existing characters, text, smooth plastic, uneven eyes, melted hair, mismatched line weight, figure and background from different productions, plastic 3d look, sticker outline

### Manhwa Faces × Painterly Concept Art `manhwa-faces-painterly-concept-art`
- Look: Refined manhwa facial construction with hair, clothing and shadows built from broad irregular painterly brush shapes and selective sketch lines.
- Signature move: the face stays sharp while hair and coat dissolve into moving strokes
- What makes it this style: refined features, broad brush hair, leftover sketch, limited palette
- Recipe: `webtoon` (code). Story: `story`
- Negative: fully smooth render, hatching, round face, collage of five styles, mismatched light, gibberish balloons, muddy panels, same face on all people, 3d render, over-rendered skin, constant scrolling, off-model face, uneven eyes, melted hair, mismatched line weight, figure and background from different productions, default anime face, plastic 3d look, sticker outline

### Storybook 2D × Painterly 3D `storybook-2d-painterly-3d`
- Look: Gentle hand-drawn 2D characters with minimal cel shading in a dimensional but hand-painted environment; light wraps around the 2D figures.
- Signature move: a drawn child enters a painted 3D wood and lantern light wraps them
- What makes it this style: thin line, minimal shade, gouache-textured trees, soft contact shadow
- Recipe: `cgfilm` (model). Story: `story`
- Negative: 3d character, hard light, flat backdrop, collage of five styles, mismatched light, uncanny skin, dead eyes, existing characters, noisy background, harsh shadow, doll stare, mouth too wide, constant camera, off-model face, uneven eyes, melted hair, mismatched line weight, figure and background from different productions, default anime face, plastic 3d look, sticker outline

### Concept-Art Characters × Romance-Anime Faces × Japanese Backgrounds `concept-art-characters-romance-anime-faces-japanese-backgrounds`
- Look: Angular painted concept-art bodies and clothing; soft romance-anime facial sensitivity (relaxed brows, gentle eyes); meticulous Japanese background art.
- Signature move: a painted coat swings, then a tender glance holds against an exact street
- What makes it this style: planar clothing, soft eyes, precise leaves and tiles, quiet dusk
- Recipe: `anime` (model). Story: `story`
- Negative: comedy face, vague background, heavy outline, collage of five styles, mismatched light, off-model face, extra fingers, muddy line, 3d plastic skin, existing characters, text, floating camera, redesigning the face, uneven eyes, melted hair, mismatched line weight, figure and background from different productions, default anime face, plastic 3d look, sticker outline

### Game-Cinematic × Painterly Drama `game-cinematic-painterly-drama`
- Look: Clean angular game-cinematic silhouettes and proportions, finished with rough painterly surfaces, broken brush edges and matte shading.
- Signature move: the pose locks, then dry brush edges break from the silhouette
- What makes it this style: angular game design, rough matte paint, few sharp highlights, clear gear
- Recipe: `hybrid` (model). Story: `story`
- Negative: glossy polish, round cute, noisy scene, collage of five styles, mismatched light, off-model face, extra fingers, muddy line, 3d plastic skin, existing characters, text, smooth plastic, uneven eyes, melted hair, mismatched line weight, figure and background from different productions, default anime face, plastic 3d look, sticker outline

### Low-Poly × Concept Art × Comic Shapes `low-poly-concept-art-comic-shapes`
- Look: Soft low-poly dimensional construction, painterly concept-art surfaces, comic-inspired shape design, selective hand-drawn line accents.
- Signature move: facets shift as the camera arcs and a few drawn lines jump in
- What makes it this style: soft low-poly planes, painted texture, comic shape, sparse contour
- Recipe: `hybrid` (model). Story: `story`
- Negative: dense mesh, photoreal material, outline everywhere, collage of five styles, mismatched light, off-model face, extra fingers, muddy line, 3d plastic skin, existing characters, text, smooth plastic, uneven eyes, melted hair, mismatched line weight, figure and background from different productions, default anime face, plastic 3d look, sticker outline

### Retro Cel × Modern Light `retro-cel-modern-light`
- Look: 1990s cel anime character language with modern compositing: bloom, volumetric light and gradient skies.
- Signature move: an old-style cel hero turns and modern light shafts bloom past
- What makes it this style: hard cel shade, 90s hair, volumetric beams, gradient dusk, slight grain
- Recipe: `anime` (model). Story: `story`
- Negative: modern moe design, flat light, 3d face, collage of five styles, mismatched light, off-model face, extra fingers, muddy line, 3d plastic skin, existing characters, text, floating camera, redesigning the face, uneven eyes, melted hair, mismatched line weight, figure and background from different productions, default anime face, plastic 3d look, sticker outline

### Minimal Shapes × Signature Characters `minimal-shapes-signature-characters`
- Look: Keep a distinctive character style but strip the environment to large clean color shapes and sparse detail.
- Signature move: a detailed figure crosses two giant shapes of colour
- What makes it this style: signature character intact, background reduced to three shapes, strong scale
- Recipe: `anime` (model). Story: `story`
- Negative: painted scenery, texture, collage of five styles, mismatched light, off-model face, extra fingers, muddy line, 3d plastic skin, existing characters, text, floating camera, redesigning the face, uneven eyes, melted hair, mismatched line weight, figure and background from different productions, default anime face, plastic 3d look, sticker outline

## Comics and manga history

Group rules. Palette: the period's print limits: newsprint cream, few flat inks or pure ink. Staging: period panel staging, figure acting broad and clear. Details that prove it: dot pattern, plate slip, brush or nib line, aged paper. Keep out: modern gloss, digital tone, copied characters.

### Editorial cartoon `editorial-cartoon`
- Look: editorial cartoon
- Signature move: a swollen figure leans on a tiny desk and the desk buckles
- What makes it this style: pen hatching, one clear metaphor, labels only if asked, big head, white ground
- Recipe: `comic` (code). Story: `story`
- Negative: real politician, colour gradients, several jokes, modern gloss, digital tone, copied characters, gibberish balloons, muddy panels, same face on all people, 3d render, over-rendered skin, mouth flapping over still art, off-model face, uneven eyes, melted hair, mismatched line weight, figure and background from different productions, default anime face, plastic 3d look, sticker outline

### Newspaper strip `newspaper-strip`
- Look: newspaper strip
- Signature move: three equal panels, a pause in the third, and a small drop of the shoulders
- What makes it this style: thin ink, simple recurring room, flat dailies colour, gutters, tiny gesture
- Recipe: `comic` (code). Story: `story`
- Negative: splash page, realism, known strip cast, modern gloss, digital tone, copied characters, gibberish balloons, muddy panels, same face on all people, 3d render, over-rendered skin, mouth flapping over still art, off-model face, uneven eyes, melted hair, mismatched line weight, figure and background from different productions, default anime face, plastic 3d look, sticker outline

### Golden-age superhero `golden-age-superhero`
- Look: golden-age superhero, invented hero
- Signature move: a caped invented hero lifts a car as dots and rays fan out
- What makes it this style: coarse dots, primary ink, thick simple anatomy, yellowing pulp, bold pose
- Recipe: `comic` (code). Story: `story`
- Negative: known emblem, modern rendering, dark grit, modern gloss, digital tone, copied characters, gibberish balloons, muddy panels, same face on all people, 3d render, over-rendered skin, mouth flapping over still art, off-model face, uneven eyes, melted hair, mismatched line weight, figure and background from different productions, default anime face, plastic 3d look, sticker outline

### Romance `romance`
- Look: romance, romance comic
- Signature move: a tear rolls, the train leaves, and the lips tremble in dots
- What makes it this style: glamour face, glossy hair blacks, dot skin, tight crop, pink and blue
- Recipe: `comic` (code). Story: `story`
- Negative: copied gallery painting, comedy, rough line, modern gloss, digital tone, copied characters, gibberish balloons, muddy panels, same face on all people, 3d render, over-rendered skin, mouth flapping over still art, off-model face, uneven eyes, melted hair, mismatched line weight, figure and background from different productions, default anime face, plastic 3d look, sticker outline

### Underground `underground`
- Look: underground, underground comic
- Signature move: a sweaty figure walks past dripping buildings as hatching crawls
- What makes it this style: wobbly crosshatch, big shoes, ugly honest bodies, cheap newsprint
- Recipe: `comic` (code). Story: `story`
- Negative: slick hero, explicit content, smooth line, modern gloss, digital tone, copied characters, gibberish balloons, muddy panels, same face on all people, 3d render, over-rendered skin, mouth flapping over still art, off-model face, uneven eyes, melted hair, mismatched line weight, figure and background from different productions, default anime face, plastic 3d look, sticker outline

### Alternative `alternative`
- Look: alternative, 1990s alternative comic
- Signature move: a bored figure sits through four silent panels and leaves in the fifth
- What makes it this style: spare black ink, awkward pause, flat dull colour, small apartment, uneasy framing
- Recipe: `comic` (code). Story: `story`
- Negative: action, bright hero costume, gag face, modern gloss, digital tone, copied characters, gibberish balloons, muddy panels, same face on all people, 3d render, over-rendered skin, mouth flapping over still art, off-model face, uneven eyes, melted hair, mismatched line weight, figure and background from different productions, default anime face, plastic 3d look, sticker outline

### Wordless novel `wordless-novel`
- Look: wordless novel
- Signature move: one picture per page: a door, a street, a crowd, a lone face, each turning into the next
- What makes it this style: square images, no words, strong light and dark, clear gesture, print margin
- Recipe: `comic` (code). Story: `story`
- Negative: balloons, captions, grid of panels, modern gloss, digital tone, copied characters, gibberish balloons, muddy panels, same face on all people, 3d render, over-rendered skin, mouth flapping over still art, off-model face, uneven eyes, melted hair, mismatched line weight, figure and background from different productions, default anime face, plastic 3d look, sticker outline

### Woodcut novel `woodcut-novel`
- Look: woodcut novel
- Signature move: carved light cuts through black as a worker climbs a city stair
- What makes it this style: white gouges, wood grain, angular crowd, pure black and white, big sun rays
- Recipe: `comic` (code). Story: `story`
- Negative: grey wash, thin pen, smooth curves, modern gloss, digital tone, copied characters, gibberish balloons, muddy panels, same face on all people, 3d render, over-rendered skin, mouth flapping over still art, off-model face, uneven eyes, melted hair, mismatched line weight, figure and background from different productions, default anime face, plastic 3d look, sticker outline

### Fumetti `fumetti`
- Look: fumetti
- Signature move: a detective's hat fills two panels and the gunless threat stays in shadow
- What makes it this style: black and white, two or three wide tiers, noir light, Italian street, tight faces
- Recipe: `comic` (code). Story: `story`
- Negative: colour, splash layout, anime, modern gloss, digital tone, copied characters, gibberish balloons, muddy panels, same face on all people, 3d render, over-rendered skin, mouth flapping over still art, off-model face, uneven eyes, melted hair, mismatched line weight, figure and background from different productions, default anime face, plastic 3d look, sticker outline

### Bande dessinée `bande-dessinee`
- Look: bande dessinée
- Signature move: a page of neat tiers lets a car cross town corner by corner
- What makes it this style: four tiers, detailed decor, clean inks, flat album colour, comic noses
- Recipe: `comic` (code). Story: `story`
- Negative: known gaul or reporter, loose page, giant eyes, modern gloss, digital tone, copied characters, gibberish balloons, muddy panels, same face on all people, 3d render, over-rendered skin, mouth flapping over still art, off-model face, uneven eyes, melted hair, mismatched line weight, figure and background from different productions, default anime face, plastic 3d look, sticker outline

### 4-koma (yonkoma) `4-koma-yonkoma`
- Signature move: four stacked boxes: setup, build, turn, quiet punch
- What makes it this style: vertical strip, equal panels, simple faces, few props, dry final beat
- Recipe: `comic` (code). Story: `story`
- Negative: splash, long story, dense hatch, modern gloss, digital tone, copied characters, gibberish balloons, muddy panels, same face on all people, 3d render, over-rendered skin, mouth flapping over still art, off-model face, uneven eyes, melted hair, mismatched line weight, figure and background from different productions, default anime face, plastic 3d look, sticker outline

### Webtoon `webtoon`
- Look: webtoon
- Signature move: the scroll falls through empty space until a figure appears far below
- What makes it this style: tall canvas, wide gutters, soft colour, clean line, one beat per screen
- Recipe: `webtoon` (code). Story: `story`
- Negative: page grid, black newsprint, landscape frame, modern gloss, digital tone, copied characters, gibberish balloons, muddy panels, same face on all people, 3d render, over-rendered skin, constant scrolling, off-model face, uneven eyes, melted hair, mismatched line weight, figure and background from different productions, default anime face, plastic 3d look, sticker outline

### Photo-comic `photo-comic`
- Look: photo-comic
- Signature move: photographed actors freeze, colour cuts harden, and a blank balloon slides in
- What makes it this style: posed photos, panel gutters, printed dots, direct flash, flat balloon shape
- Recipe: `comic` (code). Story: `story`
- Negative: drawn faces, real celebrity, smooth film motion, modern gloss, digital tone, copied characters, gibberish balloons, muddy panels, same face on all people, 3d render, over-rendered skin, mouth flapping over still art, off-model face, uneven eyes, melted hair, mismatched line weight, figure and background from different productions, default anime face, plastic 3d look, sticker outline

## Anime genres and production art

Group rules. Palette: production colours: cel paint, layout blue and red pencil, or genre mood light. Staging: sheet, layout, key frame or genre scene as named. Details that prove it: registration holes, timing marks or genre props that belong. Keep out: readable fake notes, known characters, mixed genres.

### Shounen manga page `shounen-manga-page`
- Look: Explosive black ink, speed lines and full-page attack
- Signature move: the attack breaks the panel border and lands across two pages
- What makes it this style: radial speed lines, solid black, torn borders, ink spatter
- Recipe: `comic` (code). Story: `story`
- Negative: colour, known hero, static grid, readable fake notes, known characters, mixed genres, gibberish balloons, muddy panels, same face on all people, 3d render, over-rendered skin, mouth flapping over still art, off-model face, uneven eyes, melted hair, mismatched line weight, figure and background from different productions, default anime face, plastic 3d look, sticker outline

### Shoujo manga page `shoujo-manga-page`
- Look: Floral screentone, floating panels and glittering eyes
- Signature move: flowers fill the gutters and two close-ups overlap
- What makes it this style: floral tone, starry eyes, broken borders, thin line
- Recipe: `comic` (code). Story: `story`
- Negative: hard grid, muscle, black dominance, readable fake notes, known characters, mixed genres, gibberish balloons, muddy panels, same face on all people, 3d render, over-rendered skin, mouth flapping over still art, off-model face, uneven eyes, melted hair, mismatched line weight, figure and background from different productions, default anime face, plastic 3d look, sticker outline

### Seinen manga page `seinen-manga-page`
- Look: Dense realistic ink and cinematic panels
- Signature move: a silent row of panels walks us to a door
- What makes it this style: realistic ink, street detail, heavy shadow, cinema pacing
- Recipe: `comic` (code). Story: `story`
- Negative: sparkles, chibi, glow, readable fake notes, known characters, mixed genres, gibberish balloons, muddy panels, same face on all people, 3d render, over-rendered skin, mouth flapping over still art, off-model face, uneven eyes, melted hair, mismatched line weight, figure and background from different productions, default anime face, plastic 3d look, sticker outline

### Josei manga page `josei-manga-page`
- Look: Elegant loose line, adult rooms and quiet pauses
- Signature move: a cup is set down, and the next three panels say nothing
- What makes it this style: loose elegant line, adult flat, tired beauty, white pause
- Recipe: `comic` (code). Story: `story`
- Negative: school, speed lines, gore, readable fake notes, known characters, mixed genres, gibberish balloons, muddy panels, same face on all people, 3d render, over-rendered skin, mouth flapping over still art, off-model face, uneven eyes, melted hair, mismatched line weight, figure and background from different productions, default anime face, plastic 3d look, sticker outline

### Kodomo manga `kodomo-manga`
- Look: Simple rounded children's comic and clear gags
- Signature move: a round animal slips on a peel and four friends giggle
- What makes it this style: big simple shapes, thick line, clear gag order, few words
- Recipe: `comic` (code). Story: `story`
- Negative: detail, violence, romance, readable fake notes, known characters, mixed genres, gibberish balloons, muddy panels, same face on all people, 3d render, over-rendered skin, mouth flapping over still art, off-model face, uneven eyes, melted hair, mismatched line weight, figure and background from different productions, default anime face, plastic 3d look, sticker outline

### Cyberpunk anime OVA `cyberpunk-anime-ova`
- Look: 1980s hand-painted neon city, cables and hard mechanical shadow
- Signature move: cables uncoil, a visor lights, and rain hits hot neon
- What makes it this style: hand-painted towers, hard metal shade, airbrush glow, 80s hair
- Recipe: `anime` (model). Story: `story`
- Negative: clean future, digital line, pastel, readable fake notes, known characters, mixed genres, off-model face, extra fingers, muddy line, 3d plastic skin, existing characters, text, floating camera, redesigning the face, uneven eyes, melted hair, mismatched line weight, figure and background from different productions, default anime face, plastic 3d look, sticker outline

### Space opera anime `space-opera-anime`
- Look: Starships, uniforms and vast painted nebulae
- Signature move: a fleet turns in line and the bridge crew rises
- What makes it this style: capital ships, dress uniform, painted nebula, star glints, hull lights
- Recipe: `anime` (model). Story: `story`
- Negative: known fleet, small scale, comedy, readable fake notes, known characters, mixed genres, off-model face, extra fingers, muddy line, 3d plastic skin, existing characters, text, floating camera, redesigning the face, uneven eyes, melted hair, mismatched line weight, figure and background from different productions, default anime face, plastic 3d look, sticker outline

### Sports anime `sports-anime`
- Look: Extreme perspective, sweat, court lines and freeze-frame impact
- Signature move: the jump freezes, sweat beads hang, and the court tilts
- What makes it this style: wide lens, court lines, stretched limbs, flare, muscle focus
- Recipe: `anime` (model). Story: `story`
- Negative: known team, calm portrait, straight camera, readable fake notes, known characters, mixed genres, off-model face, extra fingers, muddy line, 3d plastic skin, existing characters, text, floating camera, redesigning the face, uneven eyes, melted hair, mismatched line weight, figure and background from different productions, default anime face, plastic 3d look, sticker outline

### Cooking anime `cooking-anime`
- Look: Glowing food, steam and exaggerated ecstatic reaction
- Signature move: the first bite, a pause, then the world explodes into joy
- What makes it this style: glossy sauce, steam curls, rainbow rush background, shining eyes
- Recipe: `anime` (model). Story: `story`
- Negative: sexual reaction, dull food, grey, readable fake notes, known characters, mixed genres, off-model face, extra fingers, muddy line, 3d plastic skin, existing characters, text, floating camera, redesigning the face, uneven eyes, melted hair, mismatched line weight, figure and background from different productions, default anime face, plastic 3d look, sticker outline

### Idol anime `idol-anime`
- Look: Bright stage lights, matching costumes and crowd glow sticks
- Signature move: steps hit together, glow sticks wave, and ribbons fall
- What makes it this style: matching stage dress, spotlight, big crowd dots, sparkle
- Recipe: `anime` (model). Story: `story`
- Negative: known idols, revealing framing, empty hall, readable fake notes, known characters, mixed genres, off-model face, extra fingers, muddy line, 3d plastic skin, existing characters, text, floating camera, redesigning the face, uneven eyes, melted hair, mismatched line weight, figure and background from different productions, default anime face, plastic 3d look, sticker outline

### Band anime `band-anime`
- Look: Club stage, instruments and real gear detail
- Signature move: a chord rings, hair flips, and the amp light shakes
- What makes it this style: correct guitars and drums, cables, small club, sweat, coloured gel
- Recipe: `anime` (model). Story: `story`
- Negative: wrong strings, known band, stadium cliche, readable fake notes, known characters, mixed genres, off-model face, extra fingers, muddy line, 3d plastic skin, existing characters, text, floating camera, redesigning the face, uneven eyes, melted hair, mismatched line weight, figure and background from different productions, default anime face, plastic 3d look, sticker outline

### Camping anime `camping-anime`
- Look: Cozy campsite, steam mug and mountain dusk
- Signature move: the kettle boils, breath shows, and the mountain turns violet
- What makes it this style: tent, gas stove, mug steam, layered jacket, first stars
- Recipe: `anime` (model). Story: `story`
- Negative: known campers, crowd, summer noon, readable fake notes, known characters, mixed genres, off-model face, extra fingers, muddy line, 3d plastic skin, existing characters, text, floating camera, redesigning the face, uneven eyes, melted hair, mismatched line weight, figure and background from different productions, default anime face, plastic 3d look, sticker outline

### Samurai anime `samurai-anime`
- Look: Muted period clothing, snow and sword glint
- Signature move: snow lands on a blade, a step, and both stand still
- What makes it this style: muted hakama, low sun, paper lantern, one glint
- Recipe: `anime` (model). Story: `story`
- Negative: known swordsman, gore, neon, readable fake notes, known characters, mixed genres, off-model face, extra fingers, muddy line, 3d plastic skin, existing characters, text, floating camera, redesigning the face, uneven eyes, melted hair, mismatched line weight, figure and background from different productions, default anime face, plastic 3d look, sticker outline

### Detective anime `detective-anime`
- Look: Night city, silhouette culprit and clue freeze
- Signature move: a lamp sweeps, the silhouette smiles, and the clue freezes in light
- What makes it this style: black figure outline, night street, magnifier shape, dramatic beam
- Recipe: `anime` (model). Story: `story`
- Negative: known child detective, gore, bright day, readable fake notes, known characters, mixed genres, off-model face, extra fingers, muddy line, 3d plastic skin, existing characters, text, floating camera, redesigning the face, uneven eyes, melted hair, mismatched line weight, figure and background from different productions, default anime face, plastic 3d look, sticker outline

### Psychological thriller anime `psychological-thriller-anime`
- Look: Red and blue split light, distorted faces and shadow
- Signature move: half the face goes red, half blue, and the reflection lags
- What makes it this style: split light, warped lens, tiny pupils, long corridor
- Recipe: `anime` (model). Story: `story`
- Negative: gore, warm comedy, flat light, readable fake notes, known characters, mixed genres, off-model face, extra fingers, muddy line, 3d plastic skin, existing characters, text, floating camera, redesigning the face, uneven eyes, melted hair, mismatched line weight, figure and background from different productions, default anime face, plastic 3d look, sticker outline

### Vampire gothic anime `vampire-gothic-anime`
- Look: Moonlit cathedral, long cape and deep crimson
- Signature move: a cape folds into bats under a rose window
- What makes it this style: moon, crimson lining, pale face, iron gate, candle
- Recipe: `anime` (model). Story: `story`
- Negative: known vampire, modern casual, sunny, readable fake notes, known characters, mixed genres, off-model face, extra fingers, muddy line, 3d plastic skin, existing characters, text, floating camera, redesigning the face, uneven eyes, melted hair, mismatched line weight, figure and background from different productions, default anime face, plastic 3d look, sticker outline

### Post-apocalyptic anime `post-apocalyptic-anime`
- Look: Ruined city reclaimed by plants and dusty machines
- Signature move: vines stir on a tilted train as a lone scooter passes
- What makes it this style: rust, moss, broken towers, dust light, patched gear
- Recipe: `anime` (model). Story: `story`
- Negative: zombies, clean city, night neon, readable fake notes, known characters, mixed genres, off-model face, extra fingers, muddy line, 3d plastic skin, existing characters, text, floating camera, redesigning the face, uneven eyes, melted hair, mismatched line weight, figure and background from different productions, default anime face, plastic 3d look, sticker outline

### Steampunk anime `steampunk-anime`
- Look: Brass airships, goggles and sepia clouds
- Signature move: valves hiss, the airship turns, and goggles drop
- What makes it this style: brass gauges, leather, canvas hull, sepia cloud, gears that mesh
- Recipe: `anime` (model). Story: `story`
- Negative: random glued gears, neon, plastic, readable fake notes, known characters, mixed genres, off-model face, extra fingers, muddy line, 3d plastic skin, existing characters, text, floating camera, redesigning the face, uneven eyes, melted hair, mismatched line weight, figure and background from different productions, default anime face, plastic 3d look, sticker outline

### Monster-tamer anime `monster-tamer-anime`
- Look: Friendly original creatures and colorful badges
- Signature move: a small creature puffs up, sparks, and hops back to its friend
- What makes it this style: invented animal, badge case, grass field, clear element shape
- Recipe: `anime` (model). Story: `story`
- Negative: known monster, realistic fight, gore, readable fake notes, known characters, mixed genres, off-model face, extra fingers, muddy line, 3d plastic skin, existing characters, text, floating camera, redesigning the face, uneven eyes, melted hair, mismatched line weight, figure and background from different productions, default anime face, plastic 3d look, sticker outline

### Card-battle anime `card-battle-anime`
- Look: Giant glowing cards and dramatic table wind
- Signature move: a card slams, wind erupts, and a giant shape rises from it
- What makes it this style: glowing card edge, spiky hair, table field, smoke, no real card text
- Recipe: `anime` (model). Story: `story`
- Negative: known game, tiny reaction, flat light, readable fake notes, known characters, mixed genres, off-model face, extra fingers, muddy line, 3d plastic skin, existing characters, text, floating camera, redesigning the face, uneven eyes, melted hair, mismatched line weight, figure and background from different productions, default anime face, plastic 3d look, sticker outline

### Villainess fantasy anime `villainess-fantasy-anime`
- Look: Ornate ballroom, curled hair and storybook palace
- Signature move: the fan snaps shut, curls bounce, and the ballroom gasps
- What makes it this style: drill curls, gown layers, chandeliers, roses, haughty pose
- Recipe: `anime` (model). Story: `story`
- Negative: modern room, grit, known heroine, readable fake notes, known characters, mixed genres, off-model face, extra fingers, muddy line, 3d plastic skin, existing characters, text, floating camera, redesigning the face, uneven eyes, melted hair, mismatched line weight, figure and background from different productions, default anime face, plastic 3d look, sticker outline

### Chibi gag anime `chibi-gag-anime`
- Look: Tiny bodies, sweat drops and flat comic background
- Signature move: a tiny body spins, steam pops, and falls through the frame
- What makes it this style: two heads tall, sweat drop, plain colour, symbol eyes
- Recipe: `chibi` (model). Story: `story`
- Negative: shading, realism, background detail, readable fake notes, known characters, mixed genres, uncanny skin, dead eyes, existing characters, noisy background, harsh shadow, realistic proportions, off-model face, uneven eyes, melted hair, mismatched line weight, figure and background from different productions, default anime face, plastic 3d look, sticker outline

### Monochrome anime flashback `monochrome-anime-flashback`
- Look: Grey images with one red or yellow accent
- Signature move: grey memory plays and one scarf stays red
- What makes it this style: monochrome, soft grain, single accent, slow pan, faded edge
- Recipe: `anime` (model). Story: `story`
- Negative: full colour, two accents, sharp light, readable fake notes, known characters, mixed genres, off-model face, extra fingers, muddy line, 3d plastic skin, existing characters, text, floating camera, redesigning the face, uneven eyes, melted hair, mismatched line weight, figure and background from different productions, default anime face, plastic 3d look, sticker outline

### VHS anime screenshot `vhs-anime-screenshot`
- Look: Soft cel image, analog noise and subtitle band
- Signature move: a held cel trembles with tape noise
- What makes it this style: soft line, chroma bleed, 90s shade, blank lower band, scan noise
- Recipe: `anime` (model). Story: `story`
- Negative: sharp digital, modern design, readable fake notes, known characters, mixed genres, off-model face, extra fingers, muddy line, 3d plastic skin, existing characters, text, floating camera, redesigning the face, uneven eyes, melted hair, mismatched line weight, figure and background from different productions, default anime face, plastic 3d look, sticker outline

### Anime eye-catch card `anime-eye-catch-card`
- Look: Graphic still with bold pose between program halves
- Signature move: a bold pose stamps in, the shape behind rotates, then cut
- What makes it this style: flat graphic back, single figure, logo-free space, strong colour
- Recipe: `comic` (code). Story: `story`
- Negative: show logo, crowd, story scene, readable fake notes, known characters, mixed genres, gibberish balloons, muddy panels, same face on all people, 3d render, over-rendered skin, mouth flapping over still art, off-model face, uneven eyes, melted hair, mismatched line weight, figure and background from different productions, default anime face, plastic 3d look, sticker outline

### Anime end-card illustration `anime-end-card-illustration`
- Look: Soft painterly character moment closing an episode
- Signature move: pencil and soft paint settle into a quiet goodbye
- What makes it this style: one small moment, loose paint, pale border, signature-free
- Recipe: `comic` (code). Story: `story`
- Negative: action, logo, dense scene, readable fake notes, known characters, mixed genres, gibberish balloons, muddy panels, same face on all people, 3d render, over-rendered skin, mouth flapping over still art, off-model face, uneven eyes, melted hair, mismatched line weight, figure and background from different productions, default anime face, plastic 3d look, sticker outline

### Light novel cover `light-novel-cover`
- Look: Clean character cutouts, type blocks and white space
- Signature move: the character steps forward from white and type blocks slide in as shapes
- What makes it this style: clean cutout, white space, dynamic diagonal, accent colour blocks
- Recipe: `comic` (code). Story: `story`
- Negative: real title, full background, dark grit, readable fake notes, known characters, mixed genres, gibberish balloons, muddy panels, same face on all people, 3d render, over-rendered skin, mouth flapping over still art, off-model face, uneven eyes, melted hair, mismatched line weight, figure and background from different productions, default anime face, plastic 3d look, sticker outline

### Doujinshi zine `doujinshi-zine`
- Look: Black-and-white fan-style booklet, informal panels and toned cover
- Signature move: folded pages flip and toner grain jumps
- What makes it this style: photocopy black, uneven tone, hand layout, staple, informal panels
- Recipe: `comic` (code). Story: `story`
- Negative: glossy colour, known characters, perfect grid, readable fake notes, mixed genres, gibberish balloons, muddy panels, same face on all people, 3d render, over-rendered skin, mouth flapping over still art, off-model face, uneven eyes, melted hair, mismatched line weight, figure and background from different productions, default anime face, plastic 3d look, sticker outline

### Anime key visual `anime-key-visual`
- Look: Layered cast poster in triangular composition
- Signature move: the cast assembles in a triangle as light sweeps the sky
- What makes it this style: layered group, hero at centre, symbolic object, deep sky, clear scale order
- Recipe: `comic` (code). Story: `story`
- Negative: real logo, flat row, cluttered faces, readable fake notes, known characters, mixed genres, gibberish balloons, muddy panels, same face on all people, 3d render, over-rendered skin, mouth flapping over still art, off-model face, uneven eyes, melted hair, mismatched line weight, figure and background from different productions, default anime face, plastic 3d look, sticker outline

### Anime model sheet `anime-model-sheet`
- Look: Front, side and expression drawings with neat callouts
- Signature move: the figure turns front, side, back, then tries four faces
- What makes it this style: equal height guide lines, neutral pose, expression heads, colour chips
- Recipe: `comic` (code). Story: `story`
- Negative: dramatic light, scene, inconsistent design, readable fake notes, known characters, mixed genres, gibberish balloons, muddy panels, same face on all people, 3d render, over-rendered skin, mouth flapping over still art, off-model face, uneven eyes, melted hair, mismatched line weight, figure and background from different productions, default anime face, plastic 3d look, sticker outline

### Genga key drawing `genga-key-drawing`
- Look: Blue and red pencil key animation with timing chart
- Signature move: pencil drawings flip and the timing ticks count
- What makes it this style: blue and red pencil, shade lines, peg holes, timing chart, rough corrections
- Recipe: `comic` (code). Story: `story`
- Negative: clean ink, colour fill, background, readable fake notes, known characters, mixed genres, gibberish balloons, muddy panels, same face on all people, 3d render, over-rendered skin, mouth flapping over still art, off-model face, uneven eyes, melted hair, mismatched line weight, figure and background from different productions, default anime face, plastic 3d look, sticker outline

### Anime background plate `anime-background-plate`
- Look: Detailed poster-color room with no people
- Signature move: the camera pans a room where dust is the only actor
- What makes it this style: poster-colour brush, exact objects, window light, empty chair
- Recipe: `animefilm` (model). Story: `story`
- Negative: people, flat vector, readable fake notes, known characters, mixed genres, neon glow, hyper-detail on faces, photo texture, existing characters, hard digital edge, constant action, glossy 3d skin, off-model face, uneven eyes, melted hair, mismatched line weight, figure and background from different productions, default anime face, plastic 3d look, sticker outline

## Manhwa, manhua and donghua

Group rules. Palette: vertical-screen mood gradients or brush and mineral colour, rim light. Staging: tall figures, sweeping cloth or weapons, deep space above and below. Details that prove it: crisp face planes, soft gradient fields, regional dress and weapons done correctly. Keep out: Japanese uniforms, mixed eras, waxy skin, random runes.

### Romance fantasy manhwa `romance-fantasy-manhwa`
- Look: Glittering gowns, rose garden and polished digital rendering
- Signature move: gown layers swirl and gold dust crosses a rose arch
- What makes it this style: glittering jewels, polished hair, garden, blush light, long eyes
- Recipe: `webtoon` (code). Story: `story`
- Negative: known duke, modern dress, ink grit, japanese uniforms, mixed eras, waxy skin, random runes, gibberish balloons, muddy panels, same face on all people, 3d render, over-rendered skin, constant scrolling, off-model face, uneven eyes, melted hair, mismatched line weight, figure and background from different productions, default anime face, plastic 3d look, sticker outline

### Tower-climb manhwa `tower-climb-manhwa`
- Look: Cool game windows, dungeon light and sharp action lines
- Signature move: a blue window shape opens and steps rise into darkness
- What makes it this style: sharp coat, dungeon stone, action streak, cool glow, floor scale
- Recipe: `webtoon` (code). Story: `story`
- Negative: real ui text, pastel, daylight, japanese uniforms, mixed eras, waxy skin, random runes, gibberish balloons, muddy panels, same face on all people, 3d render, over-rendered skin, constant scrolling, off-model face, uneven eyes, melted hair, mismatched line weight, figure and background from different productions, default anime face, plastic 3d look, sticker outline

### Martial arts manhwa `martial-arts-manhwa`
- Look: Robed fighters, blue energy and broken mountain stage
- Signature move: a palm strike splits the stage and robes snap back
- What makes it this style: blue energy, cracked stone, topknot, mountain, brushy wind
- Recipe: `webtoon` (code). Story: `story`
- Negative: known sect hero, modern clothes, cute, japanese uniforms, mixed eras, waxy skin, random runes, gibberish balloons, muddy panels, same face on all people, 3d render, over-rendered skin, constant scrolling, off-model face, uneven eyes, melted hair, mismatched line weight, figure and background from different productions, default anime face, plastic 3d look, sticker outline

### Office romance manhwa `office-romance-manhwa`
- Look: Clean city fashion, coffee shop and soft blush
- Signature move: two hands reach one coffee and a blush spreads
- What makes it this style: office glass, tailored clothes, soft gradient, city dusk
- Recipe: `webtoon` (code). Story: `story`
- Negative: fantasy, gore, chibi only, japanese uniforms, mixed eras, waxy skin, random runes, gibberish balloons, muddy panels, same face on all people, 3d render, over-rendered skin, constant scrolling, off-model face, uneven eyes, melted hair, mismatched line weight, figure and background from different productions, default anime face, plastic 3d look, sticker outline

### School action manhwa `school-action-manhwa`
- Look: Sharp uniforms and dramatic perspective
- Signature move: a blazer swings, a desk flies, and the kick comes at us
- What makes it this style: sharp uniform, low angle, hard light, corridor depth
- Recipe: `webtoon` (code). Story: `story`
- Negative: sexual framing, gore, cute, japanese uniforms, mixed eras, waxy skin, random runes, gibberish balloons, muddy panels, same face on all people, 3d render, over-rendered skin, constant scrolling, off-model face, uneven eyes, melted hair, mismatched line weight, figure and background from different productions, default anime face, plastic 3d look, sticker outline

### Horror webtoon `horror-webtoon`
- Look: Tall dark vertical scroll reveal with a sickly pale face
- Signature move: we scroll down a dark stairwell until a face fills the width
- What makes it this style: tall black gap, sickly skin, thin line, single lamp
- Recipe: `webtoon` (code). Story: `story`
- Negative: gore, colour candy, landscape layout, japanese uniforms, mixed eras, waxy skin, random runes, gibberish balloons, muddy panels, same face on all people, 3d render, over-rendered skin, constant scrolling, off-model face, uneven eyes, melted hair, mismatched line weight, figure and background from different productions, default anime face, plastic 3d look, sticker outline

### Slice-of-life webtoon `slice-of-life-webtoon`
- Look: Simple rounded figures, pastel rooms and speech balloons
- Signature move: a cat sits on a laptop and a balloon shape sighs
- What makes it this style: round simple figures, pastel flat, sofa, few lines
- Recipe: `webtoon` (code). Story: `story`
- Negative: detail hair, drama light, action, japanese uniforms, mixed eras, waxy skin, random runes, gibberish balloons, muddy panels, same face on all people, 3d render, over-rendered skin, constant scrolling, off-model face, uneven eyes, melted hair, mismatched line weight, figure and background from different productions, default anime face, plastic 3d look, sticker outline

### Xianxia donghua `xianxia-donghua`
- Look: Floating peaks, glowing swords and silk robes
- Signature move: a sword carries its rider between floating peaks
- What makes it this style: white silk, glowing blade, waterfalls, mist, jade
- Recipe: `donghua` (model). Story: `story`
- Negative: european castle, heavy armour, grime, japanese uniforms, mixed eras, waxy skin, random runes, off-model face, extra fingers, muddy line, 3d plastic skin, existing characters, text, rubber limbs, flat backgrounds, uneven eyes, melted hair, mismatched line weight, figure and background from different productions, default anime face, plastic 3d look, sticker outline

### Wuxia manhua `wuxia-manhua`
- Look: Kung-fu brush ink and wind-blown robes
- Signature move: one leap clears the bamboo and the brush trails behind
- What makes it this style: ink robe, wind line, bamboo, split panels, dry brush
- Recipe: `webtoon` (code). Story: `story`
- Negative: guns, neon, cute, japanese uniforms, mixed eras, waxy skin, random runes, gibberish balloons, muddy panels, same face on all people, 3d render, over-rendered skin, constant scrolling, off-model face, uneven eyes, melted hair, mismatched line weight, figure and background from different productions, default anime face, plastic 3d look, sticker outline

### Chinese CG fantasy series `chinese-cg-fantasy-series`
- Look: Detailed armor, glowing dragons and cinematic clouds
- Signature move: a dragon's light slides over engraved plate as clouds open
- What makes it this style: fine armour, embroidered cape, volumetric cloud, gold and teal
- Recipe: `cgfilm` (model). Story: `story`
- Negative: toy look, flat light, western dragon, japanese uniforms, mixed eras, waxy skin, random runes, uncanny skin, dead eyes, existing characters, noisy background, harsh shadow, doll stare, mouth too wide, constant camera, off-model face, uneven eyes, melted hair, mismatched line weight, figure and background from different productions, default anime face, plastic 3d look, sticker outline

### Shanghai classic cartoon `shanghai-classic-cartoon`
- Look: Opera-patterned monkey hero, flat ornament and pastel heaven
- Signature move: a masked-face hero somersaults as clouds open like stage curtains
- What makes it this style: opera pattern face, flat curl clouds, pink and turquoise, staff pose
- Recipe: `toon` (model). Story: `story`
- Negative: known monkey king film, 3d, shading, japanese uniforms, mixed eras, waxy skin, random runes, realistic pores, random detail, existing character, gradient skin, realistic lighting, over-detailed skin, off-model face, uneven eyes, melted hair, mismatched line weight, figure and background from different productions, default anime face, plastic 3d look, sticker outline

### Chinese indie watercolor animation `chinese-indie-watercolor-animation`
- Look: Quiet village, loose line and transparent washes
- Signature move: rain wets a lane and the wash spreads past the line
- What makes it this style: tiled roofs, soft line, grey-green wash, dog, bicycle
- Recipe: `watercolor` (model). Story: `story`
- Negative: neon, action, bold outline, japanese uniforms, mixed eras, waxy skin, random runes, neon glow, hyper-detail on faces, photo texture, existing characters, hard digital edge, hard wipes, opaque fills, off-model face, uneven eyes, melted hair, mismatched line weight, figure and background from different productions, default anime face, plastic 3d look, sticker outline

### Taiwanese comic realism `taiwanese-comic-realism`
- Look: Night market light, textured line and contemporary faces
- Signature move: a stall lamp flickers, steam lifts, and a rider waits
- What makes it this style: scooter street, textured pen, warm bulbs, ordinary faces
- Recipe: `comic` (code). Story: `story`
- Negative: fake signs, fantasy, shiny skin, japanese uniforms, mixed eras, waxy skin, random runes, gibberish balloons, muddy panels, same face on all people, 3d render, over-rendered skin, mouth flapping over still art, off-model face, uneven eyes, melted hair, mismatched line weight, figure and background from different productions, default anime face, plastic 3d look, sticker outline

### Thai webcomic `thai-webcomic`
- Look: Bright rounded faces, tropical street and expressive comedy
- Signature move: a round-faced vendor yells and a tuk-tuk swerves
- What makes it this style: sunny street, wires, bright flat, big reaction, fruit
- Recipe: `comic` (code). Story: `story`
- Negative: temple cliche only, dark, realism, japanese uniforms, mixed eras, waxy skin, random runes, gibberish balloons, muddy panels, same face on all people, 3d render, over-rendered skin, mouth flapping over still art, off-model face, uneven eyes, melted hair, mismatched line weight, figure and background from different productions, default anime face, plastic 3d look, sticker outline

### Filipino komiks `filipino-komiks`
- Look: Dense classic ink, folklore creature and dramatic heroes
- Signature move: wings unfold over a nipa roof and the hero lifts a torch
- What makes it this style: classic heavy ink, folklore creature, feathering, moon
- Recipe: `comic` (code). Story: `story`
- Negative: known superhero, pastel, thin line, japanese uniforms, mixed eras, waxy skin, random runes, gibberish balloons, muddy panels, same face on all people, 3d render, over-rendered skin, mouth flapping over still art, off-model face, uneven eyes, melted hair, mismatched line weight, figure and background from different productions, default anime face, plastic 3d look, sticker outline

### Indonesian webcomic `indonesian-webcomic`
- Look: Warm urban comedy and simple lively characters
- Signature move: three friends share one motorbike and every bump is a gag
- What makes it this style: urban lane, warm flat, lively mouths, food cart
- Recipe: `comic` (code). Story: `story`
- Negative: tourist cliche, gloom, detail shading, japanese uniforms, mixed eras, waxy skin, random runes, gibberish balloons, muddy panels, same face on all people, 3d render, over-rendered skin, mouth flapping over still art, off-model face, uneven eyes, melted hair, mismatched line weight, figure and background from different productions, default anime face, plastic 3d look, sticker outline

### Singapore painted comic `singapore-painted-comic`
- Look: Muted political-history pages mixing several drawing styles
- Signature move: an album page turns from brush to newsprint to ink as decades pass
- What makes it this style: mixed old styles, shophouse, muted colour, worn paper
- Recipe: `comic` (code). Story: `story`
- Negative: real politician, neon skyline, uniform style, japanese uniforms, mixed eras, waxy skin, random runes, gibberish balloons, muddy panels, same face on all people, 3d render, over-rendered skin, mouth flapping over still art, off-model face, uneven eyes, melted hair, mismatched line weight, figure and background from different productions, default anime face, plastic 3d look, sticker outline

### Painted-ink graphic novel portrait `painted-ink-graphic-novel-portrait`
- Look: Semi-realistic hand-inked graphic novel illustration with subtle mature anime influences: confident organic variable-weight linework, fine interior lines only where they define face, hair, fabric folds and costume, painterly cel shading with clear shadow shapes and controlled soft transitions, delicate hatching, visible brushwork and matte pigment texture, hair drawn as distinct wavy inked locks with a few single strands, natural facial asymmetry and freckles, layered slate-blue desert suit with ribbed fabric, seams and tubing, sharp inked contours alternating with soft painted edges, detail concentrated on eyes, hair and costume, soft late-afternoon desert light with restrained golden rim light against cool shadow, loosely painted distant mountains under a pale blue-to-peach sky, chest-up three-quarter view from slightly below, calm introspective expression, authentic hand-drawn imperfections, independent comic book cover quality
- Palette: #29292C, #424B60, #68717C, #BB8980, #E3AC88, #BB8A50, #DCE3E5
- Avoid: generic AI art, overly polished rendering, 3D render, CGI, plastic or waxy skin, airbrushed face, photorealism, glossy or metallic armor, excessive rim lighting, bloom, HDR, oversaturation, perfect facial symmetry, exaggerated anime eyes, generic anime face, uniform vector outlines, excessive microdetail, incoherent mechanical parts, excessive sharpening, lens flare, bokeh, fantasy particles, muddy shading, lifeless expression, near-photorealistic concept-art rendering, simulated hair or beard fibres, visible skin pores, vague or missing ink contours, heavy orange wash
- Signature move: a slow blink as wind moves a few loose locks and rim light shifts
- What makes it this style: wavy inked locks, freckles, hatching on cheek, ribbed suit, soft painted ridge, gold edge
- Recipe: `comic` (code). Story: `story`
- Negative: real actor, smooth digital skin, heavy anime eyes, generic ai art, overly polished rendering, 3d render, cgi, plastic or waxy skin, airbrushed face, photorealism, glossy or metallic armor, excessive rim lighting, bloom, hdr, oversaturation, perfect facial symmetry, exaggerated anime eyes, generic anime face, uniform vector outlines, excessive microdetail, incoherent mechanical parts, excessive sharpening, lens flare, bokeh, fantasy particles, muddy shading, lifeless expression, near-photorealistic concept-art rendering, simulated hair or beard fibres, visible skin pores, vague or missing ink contours, heavy orange wash, japanese uniforms, mixed eras, waxy skin, random runes, gibberish balloons, muddy panels, same face on all people, over-rendered skin, mouth flapping over still art, off-model face, uneven eyes, melted hair, mismatched line weight, figure and background from different productions, plastic 3d look, sticker outline

## Animation techniques

Group rules. Palette: colours natural to the technique. Staging: subject staged so the technique is obvious. Details that prove it: the physical trace of the process left in. Keep out: fake texture overlay, other techniques mixed in.

### Animatic storyboard `animatic-storyboard`
- Look: Rough grey storyboard panels with arrows and timing notes
- Signature move: grey panels cut on time and an arrow slides to show the move
- What makes it this style: pencil boxes, camera arrows, tick marks, loose heads, reused drawing
- Recipe: `pencil` (code). Story: `loop`
- Negative: colour, clean line, finished art, fake texture overlay, other techniques mixed in, perfect vector outline, digital airbrush, photo tracing, heavy colour, perfect vector line, shade before line, off-model face, uneven eyes, melted hair, mismatched line weight, figure and background from different productions, default anime face, plastic 3d look, sticker outline

### Smear-frame study `smear-frame-study`
- Look: Single character stretched into multiple limbs for motion
- Signature move: the head is here, then five arms at once, then there
- What makes it this style: stretched limbs, double eyes, colour drag, clear before and after pose
- Recipe: `goldenage` (model). Story: `loop`
- Negative: motion blur filter, gore, still pose, fake texture overlay, other techniques mixed in, neon glow, hyper-detail on faces, photo texture, existing characters, hard digital edge, limited mouth flaps, digital glow, off-model face, uneven eyes, melted hair, mismatched line weight, figure and background from different productions, default anime face, plastic 3d look, sticker outline

### Squash-and-stretch study `squash-and-stretch-study`
- Look: Bouncing original character with clear distorted poses
- Signature move: it falls long, lands flat, and springs tall
- What makes it this style: same volume in each pose, ground line, ghosted spacing, simple body
- Recipe: `goldenage` (model). Story: `loop`
- Negative: rigid ball, scene clutter, realism, fake texture overlay, other techniques mixed in, neon glow, hyper-detail on faces, photo texture, existing characters, hard digital edge, limited mouth flaps, digital glow, off-model face, uneven eyes, melted hair, mismatched line weight, figure and background from different productions, default anime face, plastic 3d look, sticker outline

### Multiplane fairy forest `multiplane-fairy-forest`
- Look: Layered painted forest with deep parallax light
- Signature move: trunks slide past at five speeds and moonlight opens ahead
- What makes it this style: separate painted planes, soft front blur, glow in the middle
- Recipe: `goldenage` (model). Story: `loop`
- Negative: single flat layer, vector, people crowd, fake texture overlay, other techniques mixed in, neon glow, hyper-detail on faces, photo texture, existing characters, hard digital edge, limited mouth flaps, digital glow, off-model face, uneven eyes, melted hair, mismatched line weight, figure and background from different productions, default anime face, plastic 3d look, sticker outline

### Digital ink-and-paint `digital-ink-and-paint`
- Look: Clean 2000s vector line, smooth gradients and CG props
- Signature move: a smooth vector hero turns while a CG train passes
- What makes it this style: even line, airbrush gradients, clean edge, slightly mismatched 3D prop
- Recipe: `goldenage` (model). Story: `loop`
- Negative: grain, cel dirt, sketch, fake texture overlay, other techniques mixed in, neon glow, hyper-detail on faces, photo texture, existing characters, hard digital edge, limited mouth flaps, digital glow, off-model face, uneven eyes, melted hair, mismatched line weight, figure and background from different productions, default anime face, plastic 3d look, sticker outline

### Stepped-frame cel 3D `stepped-frame-cel-3d`
- Look: Posed low-frame cel 3D with drawn effect accents
- Signature move: a pose, a pose, a drawn spark, a pose
- What makes it this style: 12 frame holds, cel shade, 2D smoke, crisp silhouette
- Recipe: `hybrid` (model). Story: `loop`
- Negative: smooth blur, realistic skin, static, fake texture overlay, other techniques mixed in, off-model face, extra fingers, muddy line, 3d plastic skin, existing characters, text, smooth plastic, uneven eyes, melted hair, mismatched line weight, figure and background from different productions, default anime face, plastic 3d look, sticker outline

### Lineless vector animation `lineless-vector-animation`
- Look: Colored shapes without outlines and soft overlaps
- Signature move: overlapping shapes turn and the figure appears by colour alone
- What makes it this style: no outline, soft overlaps, limited palette, clear silhouette
- Recipe: `corporate` (code). Story: `loop`
- Negative: black line, texture, 3d shade, fake texture overlay, other techniques mixed in, photographic texture, mixed icon sets, extra fingers, stock clip art look, random gradients, text, extra slogans, real brands, off-model face, uneven eyes, melted hair, mismatched line weight, figure and background from different productions, default anime face, plastic 3d look, sticker outline

### Ambient loop animation `ambient-loop-animation`
- Look: One room in an endless quiet loop
- Signature move: rain, a clock hand, and steam share one perfect loop
- What makes it this style: fixed camera, three moving things only, warm lamp, quiet room
- Recipe: `aesthetic` (model). Story: `loop`
- Negative: cut, character action, fake texture overlay, other techniques mixed in, generic collage, random neon, too many symbols, text, mixed aesthetics, glossy stock photo, plot twists, busy captions, off-model face, uneven eyes, melted hair, mismatched line weight, figure and background from different productions, default anime face, plastic 3d look, sticker outline

### Painted frame-by-frame `painted-frame-by-frame`
- Look: Every frame visibly repainted with loose gouache
- Signature move: the whole frame boils as the dancer turns
- What makes it this style: fresh gouache each frame, visible stroke, shifting edge
- Recipe: `goldenage` (model). Story: `loop`
- Negative: tween, stable texture, outline, fake texture overlay, other techniques mixed in, neon glow, hyper-detail on faces, photo texture, existing characters, hard digital edge, limited mouth flaps, digital glow, off-model face, uneven eyes, melted hair, mismatched line weight, figure and background from different productions, default anime face, plastic 3d look, sticker outline

### Squigglevision `squigglevision`
- Look: Every outline wobbles on simple character and photo-like room
- Signature move: everyone talks and no outline ever rests
- What makes it this style: three redraws cycling, simple heads, flat photo-like office
- Recipe: `toon` (model). Story: `loop`
- Negative: still line, smooth motion, shading, fake texture overlay, other techniques mixed in, realistic pores, random detail, existing character, gradient skin, realistic lighting, over-detailed skin, off-model face, uneven eyes, melted hair, mismatched line weight, figure and background from different productions, default anime face, plastic 3d look, sticker outline

### Syncro-Vox `syncro-vox`
- Look: Still cartoon with a realistic moving mouth, invented face
- Signature move: a frozen face speaks with one live mouth
- What makes it this style: held drawing, real lips inset, visible patch edge, no body move
- Recipe: `tv` (model). Story: `loop`
- Negative: full animation, real celebrity, matched skin, fake texture overlay, other techniques mixed in, celebrity likeness, extra fingers, warped teeth, floating microphone, channel logo, film grain on video eras, off-model face, uneven eyes, melted hair, mismatched line weight, figure and background from different productions, default anime face, plastic 3d look, sticker outline

### Thaumatrope `thaumatrope`
- Look: Two spinning-disc images merging into one
- Signature move: the disc spins and the bird enters the cage
- What makes it this style: round card, two strings, one picture each side, flicker blend
- Recipe: `toyoptic` (code). Story: `loop`
- Negative: screen frame, scene, smooth dissolve, fake texture overlay, other techniques mixed in, clean digital cut-outs, 3d shading, method hidden, extra text, off-model face, uneven eyes, melted hair, mismatched line weight, figure and background from different productions, default anime face, plastic 3d look, sticker outline

### Barrier-grid animation `barrier-grid-animation`
- Look: Striped overlay reveals motion phases
- Signature move: a striped sheet slides and the horse gallops
- What makes it this style: vertical black bars, interlaced image, sliding edge, print
- Recipe: `optical` (code). Story: `loop`
- Negative: plain animation, colour noise, fake texture overlay, other techniques mixed in, random noise, many effects, extra text, photorealistic scenery, muddy blur, off-model face, uneven eyes, melted hair, mismatched line weight, figure and background from different productions, default anime face, plastic 3d look, sticker outline

### Wiggle stereoscopy `wiggle-stereoscopy`
- Look: Two shifted frames suggesting depth
- Signature move: two views swap and the foreground pops out
- What makes it this style: left-right jump, near object sharp, fixed pivot, photo depth
- Recipe: `photo` (edit). Story: `loop`
- Negative: zoom, one image, smooth pan, fake texture overlay, other techniques mixed in, modern clothes and objects, hdr, fake sepia overlay, perfect sharpness, warping faces, fast zooms, fake footage claims, off-model face, uneven eyes, melted hair, mismatched line weight, figure and background from different productions, default anime face, plastic 3d look, sticker outline

### PowerPoint animation `powerpoint-animation`
- Look: Basic shapes flying on obvious slide background
- Signature move: a star flies in, spins, and a bar wipes across
- What makes it this style: default shapes, blue gradient slide, bouncing entry, clip-art arrow
- Recipe: `retroui` (code). Story: `loop`
- Negative: elegant motion, real logo, long text, fake texture overlay, other techniques mixed in, real brands, lorem ipsum, broken windows, random icons, tiny text, modern parts in old screens, modern icons, smooth cards, off-model face, uneven eyes, melted hair, mismatched line weight, figure and background from different productions, default anime face, plastic 3d look, sticker outline

### Walk-cycle sheet `walk-cycle-sheet`
- Look: Eight clear poses along one ground line
- Signature move: contact, down, passing, up, and the line repeats
- What makes it this style: eight even poses, shared ground, arcs dotted, plain body
- Recipe: `goldenage` (model). Story: `loop`
- Negative: scene, colour drama, missing pose, fake texture overlay, other techniques mixed in, neon glow, hyper-detail on faces, photo texture, existing characters, hard digital edge, limited mouth flaps, digital glow, off-model face, uneven eyes, melted hair, mismatched line weight, figure and background from different productions, default anime face, plastic 3d look, sticker outline

### Onion-skin frame `onion-skin-frame`
- Look: Transparent blue previous and red next drawings
- Signature move: blue ghosts lead into black and red follows
- What makes it this style: three layers, light table glow, peg holes, same scale
- Recipe: `morph` (code). Story: `loop`
- Negative: one drawing, ink finish, scene, fake texture overlay, other techniques mixed in, random noise, many effects, extra text, photorealistic scenery, muddy blur, cross-fade instead of redraw, off-model face, uneven eyes, melted hair, mismatched line weight, figure and background from different productions, default anime face, plastic 3d look, sticker outline

### Leica reel `leica-reel`
- Look: Rough storyboard panels with timing marks
- Signature move: pinned panels play to a ticking count
- What makes it this style: rough marker frames, number-free ticks, taped strip, simple staging
- Recipe: `comic` (code). Story: `loop`
- Negative: finished animation, colour, gloss, fake texture overlay, other techniques mixed in, gibberish balloons, muddy panels, same face on all people, 3d render, over-rendered skin, mouth flapping over still art, off-model face, uneven eyes, melted hair, mismatched line weight, figure and background from different productions, default anime face, plastic 3d look, sticker outline

### Animatic `animatic`
- Look: Grey rough characters with arrows and timecode
- Signature move: a block figure slides along an arrow and the counter runs
- What makes it this style: grey shapes, camera box, blank timecode strip, minimal set
- Recipe: `pencil` (code). Story: `loop`
- Negative: final art, line polish, photo, fake texture overlay, other techniques mixed in, perfect vector outline, digital airbrush, photo tracing, heavy colour, perfect vector line, shade before line, off-model face, uneven eyes, melted hair, mismatched line weight, figure and background from different productions, default anime face, plastic 3d look, sticker outline

### SVG web animation `svg-web-animation`
- Look: Clean vector paths with looping geometric motion
- Signature move: a stroke draws itself, closes, and turns into the next icon
- What makes it this style: clean paths, round caps, two or three colours, exact loop
- Recipe: `retroui` (code). Story: `loop`
- Negative: texture, raster blur, character scene, fake texture overlay, other techniques mixed in, real brands, lorem ipsum, broken windows, random icons, tiny text, modern parts in old screens, modern icons, smooth cards, off-model face, uneven eyes, melted hair, mismatched line weight, figure and background from different productions, default anime face, plastic 3d look, sticker outline

### Motion-capture previs `motion-capture-previs`
- Look: Grey mannequin and simple environment blocks
- Signature move: grey bodies cross a block city and the camera tests a move
- What makes it this style: untextured mannequin, grid floor, proxy boxes, camera cone
- Recipe: `pencil` (code). Story: `loop`
- Negative: skin, detail, beauty light, fake texture overlay, other techniques mixed in, perfect vector outline, digital airbrush, photo tracing, heavy colour, perfect vector line, shade before line, off-model face, uneven eyes, melted hair, mismatched line weight, figure and background from different productions, default anime face, plastic 3d look, sticker outline

### Scanimate `scanimate`
- Look: 1970s glowing analog letters and rainbow trails
- Signature move: letters stretch, glow and leave rainbow ghosts across black
- What makes it this style: analog bloom, smeared scan, neon gradient, thick shapes, video noise
- Recipe: `abstract` (code). Story: `loop`
- Negative: crisp vector, real logo, flat fill, fake texture overlay, other techniques mixed in, random noise, many effects, extra text, photorealistic scenery, muddy blur, story characters, off-model face, uneven eyes, melted hair, mismatched line weight, figure and background from different productions, default anime face, plastic 3d look, sticker outline

## Character design

Group rules. Palette: flat colour on a plain sheet, even light. Staging: invented characters on a sheet with guide lines and labels. Details that prove it: the same proportions and construction in every drawing. Keep out: real characters, changing proportions, clutter.

### Prop design sheet `prop-design-sheet`
- Look: prop design sheet: one invented prop for an animated film drawn from several angles, with a cutaway, a scale figure, colour callouts and notes
- Signature move: the prop rotates through its views and opens in the cutaway
- What makes it this style: front, side and top views, one cutaway, a small human for scale, colour chips
- Recipe: `pencil` (code). Story: `loop`
- Negative: a real branded object, unreadable notes, inconsistent views, real characters, changing proportions, clutter, perfect vector outline, digital airbrush, photo tracing, heavy colour, perfect vector line, shade before line, off-model face, uneven eyes, melted hair, mismatched line weight, figure and background from different productions, default anime face, plastic 3d look, sticker outline

### Expression sheet `expression-sheet`
- Look: expression sheet: one invented character's head drawn in a grid of expressions: happy, angry, scared, surprised, sad, sly
- Signature move: the head snaps through each expression in turn
- What makes it this style: a grid of heads, same face construction in each, clear different emotions
- Recipe: `pencil` (code). Story: `loop`
- Negative: a different face in each cell, a real character, real characters, changing proportions, clutter, perfect vector outline, digital airbrush, photo tracing, heavy colour, perfect vector line, shade before line, off-model face, uneven eyes, melted hair, mismatched line weight, figure and background from different productions, default anime face, plastic 3d look, sticker outline

### Character line-up `character-lineup`
- Look: character line-up: a cast of invented characters standing side by side on a height chart, each with a clear silhouette and colour
- Signature move: the cast steps into line one by one
- What makes it this style: height lines behind, each character a different shape and colour, all in one style
- Recipe: `pencil` (code). Story: `loop`
- Negative: similar silhouettes, real characters, changing proportions, clutter, perfect vector outline, digital airbrush, photo tracing, heavy colour, perfect vector line, shade before line, off-model face, uneven eyes, melted hair, mismatched line weight, figure and background from different productions, default anime face, plastic 3d look, sticker outline

### Shape language cast `shape-language-cast`
- Look: shape language cast: three invented characters built on a circle, a square and a triangle, friendly, steady and dangerous, with the shapes shown beside them
- Signature move: each basic shape grows into its character
- What makes it this style: circle, square and triangle beside the three figures, the shape clear in each body
- Recipe: `pencil` (code). Story: `loop`
- Negative: shapes that do not match the figures, realistic anatomy, real characters, changing proportions, clutter, perfect vector outline, digital airbrush, photo tracing, heavy colour, perfect vector line, shade before line, off-model face, uneven eyes, melted hair, mismatched line weight, figure and background from different productions, default anime face, plastic 3d look, sticker outline

### Silhouette test sheet `silhouette-test-sheet`
- Look: silhouette test sheet: an invented cast filled solid black side by side to check each one reads by outline alone
- Signature move: the colour drains and the black shapes stay readable
- What makes it this style: solid black figures on white, distinct outlines, clear poses
- Recipe: `silhouette` (code). Story: `loop`
- Negative: figures that look alike in black, colour detail, real characters, changing proportions, clutter, clean digital cut-outs, 3d shading, method hidden, extra text, faces with light on them, grey shades, off-model face, uneven eyes, melted hair, mismatched line weight, figure and background from different productions, default anime face, plastic 3d look, sticker outline

### Costume callout sheet `costume-callout-sheet`
- Look: costume callout sheet: an invented character in full costume with close-up callouts of the buttons, fabric, badges and shoes, with small labels
- Signature move: the callouts pop out from each detail of the costume
- What makes it this style: one full figure, detail circles with lines to the costume, swatches of fabric colour
- Recipe: `pencil` (code). Story: `loop`
- Negative: real uniforms or brands, unreadable notes, real characters, changing proportions, clutter, perfect vector outline, digital airbrush, photo tracing, heavy colour, perfect vector line, shade before line, off-model face, uneven eyes, melted hair, mismatched line weight, figure and background from different productions, default anime face, plastic 3d look, sticker outline

### Creature design sheet `creature-design-sheet`
- Look: creature design sheet: an invented creature drawn side view with a skeleton overlay, a head study, a scale figure and texture swatches
- Signature move: the skeleton fades into the finished creature
- What makes it this style: a side view, a human figure for scale, a skull or head study, skin swatches
- Recipe: `pencil` (code). Story: `loop`
- Negative: a known monster, gore, a cluttered sheet, real characters, changing proportions, clutter, perfect vector outline, digital airbrush, photo tracing, heavy colour, perfect vector line, shade before line, off-model face, uneven eyes, melted hair, mismatched line weight, figure and background from different productions, default anime face, plastic 3d look, sticker outline

### Pose sheet `pose-sheet`
- Look: pose sheet: one invented character drawn in six action poses with strong lines of action: run, jump, fall, push, reach, rest
- Signature move: the character flips through its poses
- What makes it this style: clear line of action in each pose, same proportions, plain ground
- Recipe: `pencil` (code). Story: `loop`
- Negative: stiff poses, changing proportions, a real character, real characters, clutter, perfect vector outline, digital airbrush, photo tracing, heavy colour, perfect vector line, shade before line, off-model face, uneven eyes, melted hair, mismatched line weight, figure and background from different productions, default anime face, plastic 3d look, sticker outline
