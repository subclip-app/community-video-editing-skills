# Explainer

265 styles. Each style lists its look, its signature move, what makes it this style, its video recipe and story shape, and its own negative prompt. Add the shared negative from `references/image-prompt.md` to every negative.

## Section rules

- Shape language: simple shapes first, one idea per shape, the key object larger than life and everything else a supporting size
- Line and edges: edges are crisp where the fact is and loose elsewhere; one line weight for outlines, a lighter one for inner detail
- Viewpoint: straight-on or gentle three-quarter view that shows cause beside effect, no dramatic lens unless the style asks
- Material: only the materials of the named format; diagrams, props and hosts share one finish
- Colour: a neutral base, one working colour and one accent that marks the answer only
- Keep out: decorative icons with no meaning, wrong mechanism, fake data, unreadable labels, crowded infographic, stock-photo look, arrows pointing nowhere

## Formats: Evidence and argument

Group rules. Palette: neutral ground, two opposing colours for two sides, steady light. Staging: claim and evidence side by side, same scale, reading order left to right. Details that prove it: matching frames, linking lines, a clear strongest piece of evidence. Keep out: scales-of-justice cliche, unbalanced scale, unreadable text.

### Editorial documentary `editorial-documentary`
- Look: A narrator builds a case from reporting, documents, footage and graphics
- Layout idea: narrator's desk with documents, archive photos and one chart building a case
- Best for: Policy, economics, news
- Signature move: Evidence object returns in three scenes with new meaning
- What makes it this style: document close, interview dusk, chart insert, calm score
- Recipe: `cinema` (model). Story: `doc`
- Negative: opinion rant, cartoon, scales-of-justice cliche, unbalanced scale, unreadable text, poster collage, random lens flare, modern props in period scenes, plastic faces, cluttered frame, drone or orbit in every shot, constant slow motion, decorative icons with no meaning, wrong mechanism, fake data, unreadable labels, crowded infographic, stock-photo look, arrows pointing nowhere

### Central question `central-question`
- Look: One "Why does X exist?" unpacked step by step
- Layout idea: one giant question over a simple object with answers branching outward
- Best for: Almost anything
- Signature move: Question splits into parts, parts solve, joins as answer
- What makes it this style: one question card, layers peel, return at end
- Recipe: `kinetic` (code). Story: `why`
- Negative: side tracks, hype, scales-of-justice cliche, unbalanced scale, unreadable text, misspelled letters, many fonts, decorative clutter, warped text, drop shadow, random bounces, more than 7 words at once, decorative icons with no meaning, wrong mechanism, fake data, unreadable labels, crowded infographic, stock-photo look, arrows pointing nowhere

### Investigative reveal `investigative-reveal`
- Look: Follow evidence; each finding changes the picture
- Layout idea: evidence trail of documents ending in an uncovered name plate
- Best for: Hidden practices, accountability
- Signature move: Each proof changes the center card
- What makes it this style: torch on file, new fact redraws board, pause
- Recipe: `evidence` (code). Story: `reveal`
- Negative: gore, certainty early, scales-of-justice cliche, unbalanced scale, unreadable text, fake seals, gibberish paragraphs, floating paper, perfect clean edges, real private data, real accused people, string with no relation, decorative icons with no meaning, wrong mechanism, fake data, unreadable labels, crowded infographic, stock-photo look, arrows pointing nowhere

### Mystery or puzzle `mystery-or-puzzle`
- Look: Open with a contradiction, then resolve it
- Layout idea: an impossible scene with one missing puzzle piece glowing
- Best for: Science, history, internet culture
- Signature move: Missing puzzle space stays visible until last piece
- What makes it this style: odd object first, clues in order, quiet click
- Recipe: `evidence` (code). Story: `mystery`
- Negative: answer early, gloss, scales-of-justice cliche, unbalanced scale, unreadable text, fake seals, gibberish paragraphs, floating paper, perfect clean edges, real private data, real accused people, string with no relation, decorative icons with no meaning, wrong mechanism, fake data, unreadable labels, crowded infographic, stock-photo look, arrows pointing nowhere

### Myth-busting `myth-busting`
- Look: Test a common belief and explain why it persists
- Layout idea: a common belief on the left, a physical test on the right, a clear verdict mark
- Best for: Misconceptions, health, consumer claims
- Signature move: Myth scene plays, freezes, cracks, truth replays
- What makes it this style: belief stated, test shown, why it stuck
- Recipe: `sketch` (model). Story: `myth`
- Negative: mockery, real brands, scales-of-justice cliche, unbalanced scale, unreadable text, generic costume, mixed culture, modern prop, distorted hands, caricature of a people, wide laugh acting, decorative icons with no meaning, wrong mechanism, fake data, unreadable labels, crowded infographic, stock-photo look, arrows pointing nowhere

### Claim-by-claim fact-check `claim-by-claim-fact-check`
- Look: Break an argument into testable claims
- Layout idea: a speech cut into sentences, each with its own verdict tag
- Best for: Viral posts, public statements
- Signature move: Quote breaks into clauses, each gets source and mark
- What makes it this style: claim tiles, source beside, verdict mark blank
- Recipe: `document` (code). Story: `claims`
- Negative: insults, scales-of-justice cliche, unbalanced scale, unreadable text, fake seals, gibberish paragraphs, floating paper, perfect clean edges, real private data, invented quotes, unreadable scroll, fake stamps, decorative icons with no meaning, wrong mechanism, fake data, unreadable labels, crowded infographic, stock-photo look, arrows pointing nowhere

### Document close reading `document-close-reading`
- Look: Annotate a contract, law, paper or letter
- Layout idea: a contract page with highlighted clauses and margin notes
- Best for: Law, regulation, archives
- Signature move: Reading line moves, words lift, consequence shown
- What makes it this style: page macro, underline, margin note, slow pan
- Recipe: `document` (code). Story: `close`
- Negative: real private data, flash, scales-of-justice cliche, unbalanced scale, unreadable text, fake seals, gibberish paragraphs, floating paper, perfect clean edges, invented quotes, unreadable scroll, fake stamps, decorative icons with no meaning, wrong mechanism, fake data, unreadable labels, crowded infographic, stock-photo look, arrows pointing nowhere

### Scene or artifact analysis `scene-or-artifact-analysis`
- Look: Pause, replay, crop and annotate a work
- Layout idea: a paused film frame with circles, crops and arrows
- Best for: Film, art, music, sport
- Signature move: Same moment three times, each with one new layer
- What makes it this style: pause, crop, circle, replay, gallery hush
- Recipe: `credits` (edit). Story: `scene`
- Negative: real film, speed, scales-of-justice cliche, unbalanced scale, unreadable text, all effects at once, real logo, unreadable caption, rights-unclear clips, unmarked recreation, decorative icons with no meaning, wrong mechanism, fake data, unreadable labels, crowded infographic, stock-photo look, arrows pointing nowhere

### Data-led `data-led`
- Look: Start with a pattern, then test explanations
- Layout idea: one surprising chart pattern with annotated outlier
- Best for: Demographics, health, sport
- Signature move: Dots form surprise before axes arrive
- What makes it this style: shape of data first, guess line, reveal
- Recipe: `chart` (code). Story: `data`
- Negative: story before data, 3d, scales-of-justice cliche, unbalanced scale, unreadable text, 3d bars, brand logos, random numbers, legend far away, unreadable labels, decoration, legends far from lines, decorative icons with no meaning, wrong mechanism, fake data, crowded infographic, stock-photo look, arrows pointing nowhere

### Video essay `video-essay`
- Look: Argue an interpretation in a personal voice
- Layout idea: a thoughtful desk setup with overlapping film stills and handwritten thesis
- Editing: Documentary and video essay
- Best for: Culture, media, design
- Signature move: One recurring image changes meaning
- What makes it this style: personal voice, layered stills, recurring image
- Recipe: `photo` (edit). Story: `essay`
- Negative: neutral list, hype, scales-of-justice cliche, unbalanced scale, unreadable text, modern clothes and objects, hdr, fake sepia overlay, perfect sharpness, warping faces, fast zooms, fake footage claims, decorative icons with no meaning, wrong mechanism, fake data, unreadable labels, crowded infographic, stock-photo look, arrows pointing nowhere

### Debate or steelman `debate-or-steelman`
- Look: Give each explanation its strongest case
- Layout idea: two equal podiums with balanced argument cards
- Best for: Contested policy, ethics
- Signature move: Equal halves, equal time, center fact moves
- What makes it this style: two sides equal light, best case each, mirrored frame
- Recipe: `credits` (edit). Story: `debate`
- Negative: strawman, winner fireworks, scales-of-justice cliche, unbalanced scale, unreadable text, all effects at once, real logo, unreadable caption, rights-unclear clips, unmarked recreation, decorative icons with no meaning, wrong mechanism, fake data, unreadable labels, crowded infographic, stock-photo look, arrows pointing nowhere

### Interview-led `interview-led`
- Look: Build from expert or witness testimony
- Layout idea: an expert in an interview chair with key quote on screen
- Best for: Specialist topics, oral history
- Signature move: Voice carries picture, speaker reacts
- What makes it this style: face medium, hands cutaway, room tone
- Recipe: `host` (model). Story: `interview`
- Negative: host chatter, graphics, scales-of-justice cliche, unbalanced scale, unreadable text, celebrity likeness, extra fingers, warped teeth, floating microphone, channel logo, real person likeness, drifting face, decorative icons with no meaning, wrong mechanism, fake data, unreadable labels, crowded infographic, stock-photo look, arrows pointing nowhere

## Formats: Time and story

Group rules. Palette: colour changes that mark time, warm past to cool present or the reverse. Staging: a path, strip or row of moments in order, the same person or object repeated. Details that prove it: consistent character across moments, dated objects, a visible turning point. Keep out: shuffled order, changing character, floating clocks.

### Historical timeline `historical-timeline`
- Look: Turning points in sequence
- Layout idea: milestones along one long illustrated line
- Best for: Wars, technology, institutions
- Signature move: Axis passes under scenes, gaps show time
- What makes it this style: dates as posts, camera travels, scenes rise
- Recipe: `photo` (edit). Story: `timeline`
- Negative: random order, gloss, shuffled order, changing character, floating clocks, modern clothes and objects, hdr, fake sepia overlay, perfect sharpness, warping faces, fast zooms, fake footage claims, decorative icons with no meaning, wrong mechanism, fake data, unreadable labels, crowded infographic, stock-photo look, arrows pointing nowhere

### Minute-by-minute `minute-by-minute`
- Look: Reconstruct an event in real time
- Layout idea: a ticking clock strip beside reconstructed moments
- Best for: Disasters, crimes, accidents
- Signature move: Clock governs every object and cut
- What makes it this style: clock corner, same places return, tension climbs
- Recipe: `schematic` (code). Story: `minute`
- Negative: gore, flashback, shuffled order, changing character, floating clocks, perspective drift, floating wrong parts, melted geometry, nonsense text, painterly shading, unlabeled parts, decorative icons with no meaning, wrong mechanism, fake data, unreadable labels, crowded infographic, stock-photo look, arrows pointing nowhere

### Cause-and-effect chain `cause-and-effect-chain`
- Look: One event triggers the next
- Layout idea: dominoes, each showing the next event
- Best for: Disasters, economics, ecology
- Signature move: Each result physically triggers next picture
- What makes it this style: domino links, each cut on impact
- Recipe: `flat` (code). Story: `chain`
- Negative: skipped link, montage, shuffled order, changing character, floating clocks, photographic texture, mixed icon sets, extra fingers, stock clip art look, random gradients, text, stock office people, everything moving at once, decorative icons with no meaning, wrong mechanism, fake data, unreadable labels, crowded infographic, stock-photo look, arrows pointing nowhere

### Origin story or deep history `origin-story-or-deep-history`
- Look: Trace a familiar thing's ancestry
- Layout idea: an everyday object with its ancestors trailing back in time
- Best for: Objects, customs, words
- Signature move: Object de-ages then grows forward
- What makes it this style: today object dissolves back era by era
- Recipe: `photo` (edit). Story: `origin`
- Negative: modern only, jokes, shuffled order, changing character, floating clocks, modern clothes and objects, hdr, fake sepia overlay, perfect sharpness, warping faces, fast zooms, fake footage claims, decorative icons with no meaning, wrong mechanism, fake data, unreadable labels, crowded infographic, stock-photo look, arrows pointing nowhere

### Rise and fall `rise-and-fall`
- Look: Follow success into collapse
- Layout idea: a company tower growing then crumbling along one curve
- Best for: Companies, empires, fame
- Signature move: Vertical height is success in every frame
- What makes it this style: bright rise, crest frame, cold fall, empty room
- Recipe: `photo` (edit). Story: `risefall`
- Negative: real firm, gore, shuffled order, changing character, floating clocks, modern clothes and objects, hdr, fake sepia overlay, perfect sharpness, warping faces, fast zooms, fake footage claims, decorative icons with no meaning, wrong mechanism, fake data, unreadable labels, crowded infographic, stock-photo look, arrows pointing nowhere

### Hidden in plain sight `hidden-in-plain-sight`
- Look: Explain something seen every day
- Layout idea: an ordinary street object highlighted with a surprising callout
- Best for: Objects, design, cities
- Signature move: Crop ordinary scene until secret fills frame
- What makes it this style: ordinary thing huge, hidden clue circled
- Recipe: `document` (code). Story: `hidden`
- Negative: exotic opening, hype, shuffled order, changing character, floating clocks, fake seals, gibberish paragraphs, floating paper, perfect clean edges, real private data, invented quotes, unreadable scroll, fake stamps, decorative icons with no meaning, wrong mechanism, fake data, unreadable labels, crowded infographic, stock-photo look, arrows pointing nowhere

### Biography or character portrait `biography-or-character-portrait`
- Look: One life explains a wider subject
- Layout idea: one portrait surrounded by scenes of a life
- Best for: Discovery, social change
- Signature move: One possession appears at each age
- What makes it this style: one face across ages, rooms change, one habit stays
- Recipe: `photo` (edit). Story: `bio`
- Negative: list of dates, shuffled order, changing character, floating clocks, modern clothes and objects, hdr, fake sepia overlay, perfect sharpness, warping faces, fast zooms, fake footage claims, decorative icons with no meaning, wrong mechanism, fake data, unreadable labels, crowded infographic, stock-photo look, arrows pointing nowhere

### First-person journey `first-person-journey`
- Look: The host learns by doing
- Camera: Point of view and device
- Layout idea: host's hands and view while learning a craft
- Best for: Places, subcultures
- Signature move: Host's skill visibly changes
- What makes it this style: host learns, fails, hands dirty, shift shown
- Recipe: `walkhost` (model). Story: `journey`
- Negative: expert voice only, polish, shuffled order, changing character, floating clocks, celebrity likeness, extra fingers, warped teeth, floating microphone, channel logo, sliding feet, changing clothes, decorative icons with no meaning, wrong mechanism, fake data, unreadable labels, crowded infographic, stock-photo look, arrows pointing nowhere

### Second-person POV `second-person-pov`
- Look: "You wake up in 1348"
- Camera: Point of view and device
- Layout idea: seen through your own eyes waking in a medieval room
- Best for: History, survival
- Signature move: Hands only, orders to you, mirror avoided
- What makes it this style: your hands, your breath, period light
- Recipe: `cinema` (model). Story: `pov`
- Negative: narrator face, modern prop, shuffled order, changing character, floating clocks, poster collage, random lens flare, modern props in period scenes, plastic faces, cluttered frame, drone or orbit in every shot, constant slow motion, decorative icons with no meaning, wrong mechanism, fake data, unreadable labels, crowded infographic, stock-photo look, arrows pointing nowhere

### Observational documentary `observational-documentary`
- Look: Follow people; scenes do the explaining
- Layout idea: quiet unposed workers in natural light
- Editing: Documentary and video essay
- Best for: Work, craft, communities
- Signature move: Let one task finish without narration
- What makes it this style: no voice-over, patient frame, work continues
- Recipe: `field` (model). Story: `observe`
- Negative: interview, graphics, shuffled order, changing character, floating clocks, posing, beauty retouching, cinematic orange and teal, duplicate people, perfect set, deformed hands, commercial smiles, drone shot every scene, decorative icons with no meaning, wrong mechanism, fake data, unreadable labels, crowded infographic, stock-photo look, arrows pointing nowhere

### Ethnographic explainer `ethnographic-explainer`
- Look: Learn a practice through its participants
- Layout idea: community members showing a practice step by step
- Best for: Rituals, informal economies
- Signature move: Practitioner leads camera and corrects guess
- What makes it this style: hands teach hands, natural sound, respect
- Recipe: `field` (model). Story: `ethno`
- Negative: exotic gaze, host centre, shuffled order, changing character, floating clocks, posing, beauty retouching, cinematic orange and teal, duplicate people, perfect set, deformed hands, commercial smiles, drone shot every scene, decorative icons with no meaning, wrong mechanism, fake data, unreadable labels, crowded infographic, stock-photo look, arrows pointing nowhere

### Case study `case-study`
- Look: One concrete example shows a mechanism
- Layout idea: one shop opened like a file with causes and results
- Best for: Business, policy, engineering
- Signature move: One person's path splits into mechanism
- What makes it this style: one place, one problem, one change, scale out
- Recipe: `chart` (code). Story: `case`
- Negative: abstract only, hype, shuffled order, changing character, floating clocks, 3d bars, brand logos, random numbers, legend far away, unreadable labels, decoration, legends far from lines, decorative icons with no meaning, wrong mechanism, fake data, crowded infographic, stock-photo look, arrows pointing nowhere

### Reenactment `reenactment`
- Look: Stage a documented event
- Layout idea: costumed actors staging a documented event
- Best for: History, eyewitness accounts
- Signature move: Choices replay
- What makes it this style: period set, marked as staged, restrained acting
- Recipe: `cinema` (model). Story: `reenact`
- Negative: gore, unmarked fact, shuffled order, changing character, floating clocks, poster collage, random lens flare, modern props in period scenes, plastic faces, cluttered frame, drone or orbit in every shot, constant slow motion, decorative icons with no meaning, wrong mechanism, fake data, unreadable labels, crowded infographic, stock-photo look, arrows pointing nowhere

### Fiction or parable `fiction-or-parable`
- Look: Invented characters reveal the idea
- Layout idea: invented animal characters acting out a moral
- Best for: Ethics, money, training
- Signature move: Wish object grows heavier
- What makes it this style: invented folk, simple set, moral in action
- Recipe: `storybook` (model). Story: `parable`
- Negative: lecture, shuffled order, changing character, floating clocks, neon glow, hyper-detail on faces, photo texture, existing characters, hard digital edge, sharp vector edges, fast action, decorative icons with no meaning, wrong mechanism, fake data, unreadable labels, crowded infographic, stock-photo look, arrows pointing nowhere

### Comedy sketch or parody `comedy-sketch-or-parody`
- Look: Act the concept out absurdly
- Layout idea: two people acting a rule out absurdly
- Best for: Rules, incentives, social life
- Signature move: Rule repeats with bigger prop
- What makes it this style: concept acted straight-faced, absurd escalation
- Recipe: `sketch` (model). Story: `comedy`
- Negative: cruelty, gloss, shuffled order, changing character, floating clocks, generic costume, mixed culture, modern prop, distorted hands, caricature of a people, wide laugh acting, decorative icons with no meaning, wrong mechanism, fake data, unreadable labels, crowded infographic, stock-photo look, arrows pointing nowhere

## Formats: Systems and mechanisms

Group rules. Palette: quiet ground, one colour per flow, flat even light. Staging: parts connected in a loop or chain, the input and output obvious. Details that prove it: arrows of one weight, gears or pipes that truly join, one highlighted bottleneck. Keep out: decorative gears, dead-end arrows, tangled lines.

### How it works `how-it-works`
- Look: Show what happens inside
- Layout idea: a machine with a see-through side and numbered steps
- Best for: Machines, bodies, software
- Signature move: One token travels whole machine
- What makes it this style: case turns clear, parts move in order, one colour leads
- Recipe: `exploded` (code). Story: `how`
- Negative: story, clutter, decorative gears, dead-end arrows, tangled lines, perspective drift, floating wrong parts, melted geometry, nonsense text, painterly shading, parts passing through each other, non-stop orbit, decorative icons with no meaning, wrong mechanism, fake data, unreadable labels, crowded infographic, stock-photo look, arrows pointing nowhere

### Systems explainer `systems-explainer`
- Look: Map actors, incentives and feedback loops
- Layout idea: people, money and goods joined in a feedback loop
- Best for: Housing, energy, platforms
- Signature move: Loop visibly feeds itself
- What makes it this style: nodes pulse, loops close, one push travels
- Recipe: `network` (code). Story: `system`
- Negative: single cause, faces, decorative gears, dead-end arrows, tangled lines, 3d bars, brand logos, random numbers, legend far away, unreadable labels, decoration, hairball graphs, all links at once, decorative icons with no meaning, wrong mechanism, fake data, crowded infographic, stock-photo look, arrows pointing nowhere

### Follow the money `follow-the-money`
- Look: Who pays, earns and takes the risk
- Layout idea: one coin traced through hands with fee cut at each step
- Best for: Business, public spending
- Signature move: Same coin loses slices
- What makes it this style: coin path, hands pass, share splits, risk stays
- Recipe: `icons` (code). Story: `money`
- Negative: real firm, advice, decorative gears, dead-end arrows, tangled lines, photographic texture, mixed icon sets, extra fingers, stock clip art look, random gradients, text, decorative motion, decorative icons with no meaning, wrong mechanism, fake data, unreadable labels, crowded infographic, stock-photo look, arrows pointing nowhere

### Follow the object `follow-the-object`
- Look: Trace one item through its lifecycle
- Layout idea: one T-shirt traced from field to shop to waste
- Best for: Food, logistics, waste
- Signature move: Object never leaves frame
- What makes it this style: one object centre, places slide behind
- Recipe: `cinema` (model). Story: `object`
- Negative: people first, jump, decorative gears, dead-end arrows, tangled lines, poster collage, random lens flare, modern props in period scenes, plastic faces, cluttered frame, drone or orbit in every shot, constant slow motion, decorative icons with no meaning, wrong mechanism, fake data, unreadable labels, crowded infographic, stock-photo look, arrows pointing nowhere

### Reverse engineering or teardown `reverse-engineering-or-teardown`
- Look: Work backward through the parts
- Layout idea: a product taken apart in order on a mat
- Best for: Products, infrastructure
- Signature move: Last part removed explains first oddity
- What makes it this style: screws out in order, parts laid, why found
- Recipe: `exploded` (code). Story: `teardown`
- Negative: magic explode, dirt, decorative gears, dead-end arrows, tangled lines, perspective drift, floating wrong parts, melted geometry, nonsense text, painterly shading, parts passing through each other, non-stop orbit, decorative icons with no meaning, wrong mechanism, fake data, unreadable labels, crowded infographic, stock-photo look, arrows pointing nowhere

### Process walkthrough `process-walkthrough`
- Look: Input to output, stage by stage
- Layout idea: input to output along five clear stations
- Best for: Factories, elections, recycling
- Signature move: Input and output share framing
- What makes it this style: input left, output right, stage light moves
- Recipe: `field` (model). Story: `process`
- Negative: shuffle, drama, decorative gears, dead-end arrows, tangled lines, posing, beauty retouching, cinematic orange and teal, duplicate people, perfect set, deformed hands, commercial smiles, drone shot every scene, decorative icons with no meaning, wrong mechanism, fake data, unreadable labels, crowded infographic, stock-photo look, arrows pointing nowhere

### Demonstration `demonstration`
- Look: A physical setup makes a principle visible
- Layout idea: hands using a simple physical setup to show a force
- Best for: Forces, optics, cooking
- Signature move: One control changes beside identical setup
- What makes it this style: table rig, one variable, hush, clear result
- Recipe: `bench` (model). Story: `demo`
- Negative: cg fake, hype, decorative gears, dead-end arrows, tangled lines, impossible liquid, melted tools, fused fingers, fake labels, floating parts, plastic look, morphing tools, extra fingers, decorative icons with no meaning, wrong mechanism, fake data, unreadable labels, crowded infographic, stock-photo look, arrows pointing nowhere

### Experiment or field test `experiment-or-field-test`
- Look: Predict, test, discuss the limits
- Layout idea: two controlled setups with measuring tools
- Best for: Products, engineering, behavior
- Signature move: Prediction line stays on result
- What makes it this style: guess card, trial, result, limit said
- Recipe: `bench` (model). Story: `experiment`
- Negative: fake data, decorative gears, dead-end arrows, tangled lines, impossible liquid, melted tools, fused fingers, fake labels, floating parts, plastic look, morphing tools, extra fingers, decorative icons with no meaning, wrong mechanism, unreadable labels, crowded infographic, stock-photo look, arrows pointing nowhere

### Challenge or build `challenge-or-build`
- Look: Attempt something and learn from the failure
- Layout idea: a half-finished ambitious contraption and its failed versions
- Best for: Engineering, making
- Signature move: Version counter climbs
- What makes it this style: failed versions line up, last one works
- Recipe: `bench` (model). Story: `challenge`
- Negative: first-try win, gloss, decorative gears, dead-end arrows, tangled lines, impossible liquid, melted tools, fused fingers, fake labels, floating parts, plastic look, morphing tools, extra fingers, decorative icons with no meaning, wrong mechanism, fake data, unreadable labels, crowded infographic, stock-photo look, arrows pointing nowhere

### Simulation `simulation`
- Look: Change variables in a simple model
- Layout idea: many dots following simple rules with a control slider
- Best for: Traffic, markets, climate
- Signature move: Same seed reruns with one rule
- What makes it this style: slider drags, dots respond, curve grows
- Recipe: `algo` (code). Story: `sim`
- Negative: faces, film, decorative gears, dead-end arrows, tangled lines, wrong equations, random symbols, decorative grid, lens flare, faked results, random jitter, decorative icons with no meaning, wrong mechanism, fake data, unreadable labels, crowded infographic, stock-photo look, arrows pointing nowhere

### Map-led `map-led`
- Look: Terrain, borders or routes drive the story
- Layout idea: terrain map with a glowing route and stops
- Best for: Trade, war, migration
- Signature move: Terrain forces line before narrator says so
- What makes it this style: terrain leads, route inks, border breathes
- Recipe: `map` (code). Story: `mapled`
- Negative: talking head, clutter, decorative gears, dead-end arrows, tangled lines, wrong coastlines, invented countries, garbled names, crowded labels, tilted text, globe spins for decoration, labels over the route, decorative icons with no meaning, wrong mechanism, fake data, unreadable labels, crowded infographic, stock-photo look, arrows pointing nowhere

### Scale journey `scale-journey`
- Look: Zoom through size, time or distance
- Layout idea: nested frames zooming from city to atom
- Best for: Space, cells, big numbers
- Signature move: Match circle across powers of ten
- What makes it this style: constant zoom, size ticks blank, nested worlds
- Recipe: `sizes` (code). Story: `scale`
- Negative: cut, story, decorative gears, dead-end arrows, tangled lines, cheated scale, different horizons, crowded text, scale cheats, decorative icons with no meaning, wrong mechanism, fake data, unreadable labels, crowded infographic, stock-photo look, arrows pointing nowhere

### Analogy-led `analogy-led`
- Look: A familiar mechanism explains a new one
- Layout idea: a computer shown as a busy kitchen
- Best for: Computing, finance, biology
- Signature move: Two systems move in sync until mismatch
- What makes it this style: known machine left, new idea right, parts pair
- Recipe: `flat` (code). Story: `analogy`
- Negative: mixed metaphors, clutter, decorative gears, dead-end arrows, tangled lines, photographic texture, mixed icon sets, extra fingers, stock clip art look, random gradients, text, stock office people, everything moving at once, decorative icons with no meaning, wrong mechanism, fake data, unreadable labels, crowded infographic, stock-photo look, arrows pointing nowhere

## Formats: Possibilities, choices and teaching

Group rules. Palette: calm base with two or three option colours, friendly even light. Staging: branching paths or a demonstration with the learner's object at the centre. Details that prove it: clear fork, matching option shapes, one worked example. Keep out: maze clutter, question-mark clouds, unreadable steps.

### What if `what-if`
- Look: Push one impossible change to its consequences
- Layout idea: Earth with one impossible change spreading outward
- Best for: Earth, space, the body
- Signature move: Rule lever pulls, clock expands
- What makes it this style: one change, hour then year, scale ladder
- Recipe: `spacecg` (model). Story: `whatif`
- Negative: gore, many changes, maze clutter, question-mark clouds, unreadable steps, poster collage, random lens flare, modern props in period scenes, plastic faces, cluttered frame, fast asteroid dodging, wrong light direction, decorative icons with no meaning, wrong mechanism, fake data, unreadable labels, crowded infographic, stock-photo look, arrows pointing nowhere

### Thought experiment `thought-experiment`
- Look: Isolate a difficult idea
- Layout idea: a bare symbolic room with one choice
- Best for: Ethics, probability, physics
- Signature move: One room, one rule, one changed object
- What makes it this style: plain room, two doors, one lever, hush
- Recipe: `line` (code). Story: `thought`
- Negative: real case, gore, maze clutter, question-mark clouds, unreadable steps, shading, gradients, realistic anatomy, muscles, fingers, 3d, background clutter, thick outlines on thin figures, extra colours, busy scenes, decorative icons with no meaning, wrong mechanism, fake data, unreadable labels, crowded infographic, stock-photo look, arrows pointing nowhere

### Counterfactual `counterfactual`
- Look: Change one past condition; state assumptions
- Layout idea: one road splitting into what happened and what could have
- Best for: History, policy
- Signature move: Solid line fact, dotted line imagined
- What makes it this style: fork in line, ghost path dashed, assumptions shown
- Recipe: `borders` (code). Story: `counter`
- Negative: certainty, real blame, maze clutter, question-mark clouds, unreadable steps, wrong coastlines, invented countries, garbled names, crowded labels, tilted text, sudden flashes, anachronistic names, decorative icons with no meaning, wrong mechanism, fake data, unreadable labels, crowded infographic, stock-photo look, arrows pointing nowhere

### Future forecast `future-forecast`
- Look: Project a trend forward
- Layout idea: a trend line extending into a shaded range over a future city
- Best for: Technology, climate, cities
- Signature move: Fan spreads, scenes sit at edges
- What makes it this style: trend extends, bands widen, choices fork
- Recipe: `chart` (code). Story: `forecast`
- Negative: single future, advice, maze clutter, question-mark clouds, unreadable steps, 3d bars, brand logos, random numbers, legend far away, unreadable labels, decoration, legends far from lines, decorative icons with no meaning, wrong mechanism, fake data, crowded infographic, stock-photo look, arrows pointing nowhere

### Two-case comparison `two-case-comparison`
- Look: X and Y side by side
- Layout idea: matched scenes side by side with one difference
- Best for: Trade-offs, outcomes
- Signature move: Same camera, one difference
- What makes it this style: matched frames, same angle, one differs
- Recipe: `credits` (edit). Story: `compare`
- Negative: unequal shots, winner early, maze clutter, question-mark clouds, unreadable steps, all effects at once, real logo, unreadable caption, rights-unclear clips, unmarked recreation, decorative icons with no meaning, wrong mechanism, fake data, unreadable labels, crowded infographic, stock-photo look, arrows pointing nowhere

### Ranking or tier list `ranking-or-tier-list`
- Look: Order items by a clear test
- Layout idea: objects sorted into rows by a clear test
- Best for: Products, history, pop culture
- Signature move: Cards move only after proof
- What makes it this style: rule shown, items land, argue, move
- Recipe: `page` (code). Story: `rank`
- Negative: no rule, real brands, maze clutter, question-mark clouds, unreadable steps, fake seals, gibberish paragraphs, floating paper, perfect clean edges, real private data, text smaller than 3 percent of the frame, decorative icons with no meaning, wrong mechanism, fake data, unreadable labels, crowded infographic, stock-photo look, arrows pointing nowhere

### Iceberg `iceberg`
- Look: Common knowledge down to obscure
- Layout idea: layered iceberg from common to obscure facts
- Editing: Documentary and video essay
- Best for: Internet lore, mysteries
- Signature move: Camera never rises until last shot
- What makes it this style: water line, deeper darker, odd items
- Recipe: `page` (code). Story: `iceberg`
- Negative: gore, flat list, maze clutter, question-mark clouds, unreadable steps, fake seals, gibberish paragraphs, floating paper, perfect clean edges, real private data, text smaller than 3 percent of the frame, decorative icons with no meaning, wrong mechanism, fake data, unreadable labels, crowded infographic, stock-photo look, arrows pointing nowhere

### Every X explained `every-x-explained`
- Look: Rapid catalogue of a whole category
- Layout idea: a dense grid of small labelled icons of one category
- Best for: Phobias, paradoxes, types
- Signature move: Equal slots, one odd pause
- What makes it this style: rapid cards, one picture each, steady beat
- Recipe: `icons` (code). Story: `every`
- Negative: long story, gloss, maze clutter, question-mark clouds, unreadable steps, photographic texture, mixed icon sets, extra fingers, stock clip art look, random gradients, text, decorative motion, decorative icons with no meaning, wrong mechanism, fake data, unreadable labels, crowded infographic, stock-photo look, arrows pointing nowhere

### Five levels `five-levels`
- Look: Same idea, child to expert
- Layout idea: the same idea drawn five times from child to expert
- Best for: Science, technology
- Signature move: Same object gets five explanations
- What makes it this style: five chairs, five ages, same question
- Recipe: `host` (model). Story: `levels`
- Negative: one level, set clutter, maze clutter, question-mark clouds, unreadable steps, celebrity likeness, extra fingers, warped teeth, floating microphone, channel logo, real person likeness, drifting face, decorative icons with no meaning, wrong mechanism, fake data, unreadable labels, crowded infographic, stock-photo look, arrows pointing nowhere

### Dialogue or Socratic `dialogue-or-socratic`
- Look: A learner asks, errs and revises
- Layout idea: learner and teacher with question and answer bubbles
- Best for: Math, economics, philosophy
- Signature move: Wrong answer redraws picture
- What makes it this style: two voices, wrong turn kept, idea redraws
- Recipe: `stick` (code). Story: `socratic`
- Negative: lecture, winner, maze clutter, question-mark clouds, unreadable steps, shading, gradients, realistic anatomy, muscles, fingers, 3d, background clutter, thick outlines on thin figures, floating limbs, gradient shading, smooth puppet tweening, gesture on every word, decorative icons with no meaning, wrong mechanism, fake data, unreadable labels, crowded infographic, stock-photo look, arrows pointing nowhere

### FAQ or misconception ladder `faq-or-misconception-ladder`
- Look: Answer newcomer questions in order
- Layout idea: questions on ascending ladder rungs
- Best for: Breaking news, onboarding
- Signature move: Each question opens the next step
- What makes it this style: question cards climb, each answers next
- Recipe: `page` (code). Story: `faq`
- Negative: random, jargon, maze clutter, question-mark clouds, unreadable steps, fake seals, gibberish paragraphs, floating paper, perfect clean edges, real private data, text smaller than 3 percent of the frame, decorative icons with no meaning, wrong mechanism, fake data, unreadable labels, crowded infographic, stock-photo look, arrows pointing nowhere

### Tutorial or worked example `tutorial-or-worked-example`
- Look: Solve a task, explaining each decision
- Layout idea: a task solved step by step with hands and notes
- Best for: Software, math, trades
- Signature move: Mistake shown before fix
- What makes it this style: worked line by line, choice circled
- Recipe: `screen` (code). Story: `tutorial`
- Negative: skip step, hype, maze clutter, question-mark clouds, unreadable steps, real brands, lorem ipsum, broken windows, random icons, tiny text, modern parts in old screens, real logos, robot cursor, decorative icons with no meaning, wrong mechanism, fake data, unreadable labels, crowded infographic, stock-photo look, arrows pointing nowhere

### Decision guide `decision-guide`
- Look: Options, constraints, consequences
- Layout idea: a branching path with options and consequences
- Best for: Purchases, benefits, careers
- Signature move: Path lights from viewer condition
- What makes it this style: options in columns, cost weight, pick marked
- Recipe: `network` (code). Story: `decide`
- Negative: pushy, real brand, maze clutter, question-mark clouds, unreadable steps, 3d bars, brand logos, random numbers, legend far away, unreadable labels, decoration, hairball graphs, all links at once, decorative icons with no meaning, wrong mechanism, fake data, crowded infographic, stock-photo look, arrows pointing nowhere

### Problem and solution `problem-and-solution`
- Look: Show pain, then the fix
- Layout idea: a tangled problem on the left, a clean fix on the right
- Best for: Products, campaigns
- Signature move: Same scene before and after
- What makes it this style: pain shown, pause, fix slides in
- Recipe: `flat` (code). Story: `solve`
- Negative: hype, real brand, maze clutter, question-mark clouds, unreadable steps, photographic texture, mixed icon sets, extra fingers, stock clip art look, random gradients, text, stock office people, everything moving at once, decorative icons with no meaning, wrong mechanism, fake data, unreadable labels, crowded infographic, stock-photo look, arrows pointing nowhere

## Formats: Named variants

Group rules. Palette: limited palette that fits the named format, even light. Staging: the format's own frame arrangement, subject in its expected place. Details that prove it: the one device the format is named for, shown plainly. Keep out: mixing several formats, vague layout.

### Oral history `oral-history`
- Look: Several witness portraits with quotes around one event
- Layout idea: several witness portraits with quotes around one event
- Signature move: Voices overlap on one place
- What makes it this style: portraits in turn, quotes blank, one shared photo
- Recipe: `photo` (edit). Story: `oral`
- Negative: host, gore, mixing several formats, vague layout, modern clothes and objects, hdr, fake sepia overlay, perfect sharpness, warping faces, fast zooms, fake footage claims, decorative icons with no meaning, wrong mechanism, fake data, unreadable labels, crowded infographic, stock-photo look, arrows pointing nowhere

### Expert interview `expert-interview`
- Look: One specialist at their workplace with a model
- Layout idea: one specialist at their workplace with a model
- Signature move: Hands use real model while speaking
- What makes it this style: workplace, model in hand, steady eye
- Recipe: `host` (model). Story: `expert`
- Negative: studio void, hype, mixing several formats, vague layout, celebrity likeness, extra fingers, warped teeth, floating microphone, channel logo, real person likeness, drifting face, decorative icons with no meaning, wrong mechanism, fake data, unreadable labels, crowded infographic, stock-photo look, arrows pointing nowhere

### Witness interview `witness-interview`
- Look: One person facing camera with a quiet memory shown behind
- Layout idea: one person facing camera with a quiet memory shown behind
- Signature move: Memory layer stays faint behind face
- What makes it this style: one face, soft memory behind, silence kept
- Recipe: `host` (model). Story: `witness`
- Negative: gore, mixing several formats, vague layout, celebrity likeness, extra fingers, warped teeth, floating microphone, channel logo, real person likeness, drifting face, decorative icons with no meaning, wrong mechanism, fake data, unreadable labels, crowded infographic, stock-photo look, arrows pointing nowhere

### Guided practice `guided-practice`
- Look: Host and learner doing the same step side by side
- Layout idea: host and learner doing the same step side by side
- Signature move: Same step in two hands
- What makes it this style: two tables, same step, gentle correction
- Recipe: `host` (model). Story: `practice`
- Negative: montage, gloss, mixing several formats, vague layout, celebrity likeness, extra fingers, warped teeth, floating microphone, channel logo, real person likeness, drifting face, decorative icons with no meaning, wrong mechanism, fake data, unreadable labels, crowded infographic, stock-photo look, arrows pointing nowhere

## Looks: Flat 2D motion

Group rules. Palette: 5 to 7 flat colours, one lighter plane for light, no gradients unless the look has them. Staging: simple geometric people and objects built from the same curves, layered front to back. Details that prove it: matching corner radius, overlapping layers, small secondary shapes. Keep out: mesh gradients, realistic skin, thin random outlines, plastic 3D.

### Kinetic Motion Graphics `kinetic-motion-graphics`
- Look: flat vector shapes with subtle gradients and glows, cute simple creatures, cosmic scale, clean depth layers
- Palette: deep navy with vivid neon accents, soft glows
- Editing: Motion graphics
- Best for: science explainers, space
- Avoid: texture, realism
- Signature move: Glow shape becomes every noun
- What makes it this style: flat shapes, inner glow, cute beings, easing
- Recipe: `flat` (code). Story: `why`
- Negative: outline, grit, texture, realism, mesh gradients, realistic skin, thin random outlines, plastic 3d, photographic texture, mixed icon sets, extra fingers, stock clip art look, random gradients, text, stock office people, everything moving at once, decorative icons with no meaning, wrong mechanism, fake data, unreadable labels, crowded infographic, stock-photo look, arrows pointing nowhere

### Infographic Explainer `infographic-explainer`
- Look: simple illustrated scenes with flat color, textured brush details, clear diagrams-as-illustration
- Palette: harmonious limited palettes
- Editing: Motion graphics
- Best for: education, explainers
- Avoid: clutter
- Signature move: Picture scene turns into diagram
- What makes it this style: textured flat scenes, icon pops, calm palette
- Recipe: `flat` (code). Story: `system`
- Negative: photo, 3d, clutter, mesh gradients, realistic skin, thin random outlines, plastic 3d, photographic texture, mixed icon sets, extra fingers, stock clip art look, random gradients, text, stock office people, everything moving at once, decorative icons with no meaning, wrong mechanism, fake data, unreadable labels, crowded infographic, stock-photo look, arrows pointing nowhere

### Vector icons `vector-icons`
- Signature move: Icons share one stroke and join
- What makes it this style: line icons, morph in place, two hues
- Recipe: `icons` (code). Story: `every`
- Negative: people, texture, mesh gradients, realistic skin, thin random outlines, plastic 3d, photographic texture, mixed icon sets, extra fingers, stock clip art look, random gradients, text, decorative motion, decorative icons with no meaning, wrong mechanism, fake data, unreadable labels, crowded infographic, stock-photo look, arrows pointing nowhere

### Pictograms `pictograms`
- Look: pictograms
- Signature move: Figure count shows amount
- What makes it this style: solid figures, counted rows, sign clarity
- Recipe: `icons` (code). Story: `process`
- Negative: detail, shade, mesh gradients, realistic skin, thin random outlines, plastic 3d, photographic texture, mixed icon sets, extra fingers, stock clip art look, random gradients, text, decorative motion, decorative icons with no meaning, wrong mechanism, fake data, unreadable labels, crowded infographic, stock-photo look, arrows pointing nowhere

### Geometric shapes `geometric-shapes`
- Look: geometric shapes, motion graphics
- Signature move: Circle, square and line act roles
- What makes it this style: circles and bars in rhythm, strict grid
- Recipe: `geometric` (code). Story: `analogy`
- Negative: faces, grain, mesh gradients, realistic skin, thin random outlines, plastic 3d, random noise, many effects, extra text, photorealistic scenery, muddy blur, extra colours, soft shadows, decorative icons with no meaning, wrong mechanism, fake data, unreadable labels, crowded infographic, stock-photo look, arrows pointing nowhere

### Abstract motion `abstract-motion`
- Look: motion-graphics frame of pure abstract shapes, flat circles, bars and arcs on a plain charcoal or cream field, two or three colours like coral, teal and off-white, no objects or people, one shape mid-stretch as if reacting to a beat
- Signature move: One motion rule equals one feeling
- What makes it this style: shapes answer sound, no object
- Recipe: `generative` (code). Story: `essay`
- Negative: literal scene, text, mesh gradients, realistic skin, thin random outlines, plastic 3d, random noise, many effects, extra text, photorealistic scenery, muddy blur, random colour change, more than one rule, decorative icons with no meaning, wrong mechanism, fake data, unreadable labels, crowded infographic, stock-photo look, arrows pointing nowhere

### Corporate flat `corporate-flat`
- Look: corporate flat
- Editing: Motion graphics
- Signature move: Long figures connect shared shape
- What makes it this style: long limbs, small heads, bright flats
- Recipe: `corporate` (code). Story: `solve`
- Negative: outline, grit, mesh gradients, realistic skin, thin random outlines, plastic 3d, photographic texture, mixed icon sets, extra fingers, stock clip art look, random gradients, text, extra slogans, real brands, decorative icons with no meaning, wrong mechanism, fake data, unreadable labels, crowded infographic, stock-photo look, arrows pointing nowhere

### Animated infographics `animated-infographics`
- Look: animated infographics
- Editing: Motion graphics
- Signature move: Object fills become values
- What makes it this style: bars rise in scenes, label blank, quick
- Recipe: `chart` (code). Story: `data`
- Negative: 3d, clutter, mesh gradients, realistic skin, thin random outlines, plastic 3d, 3d bars, brand logos, random numbers, legend far away, unreadable labels, decoration, legends far from lines, decorative icons with no meaning, wrong mechanism, fake data, crowded infographic, stock-photo look, arrows pointing nowhere

### Isometric `isometric`
- Look: isometric
- Editing: Motion graphics
- Signature move: Follow parcel across block city
- What makes it this style: thirty degrees, tiny town, soft shadow
- Recipe: `iso` (code). Story: `system`
- Negative: vanishing point, grit, mesh gradients, realistic skin, thin random outlines, plastic 3d, perspective convergence, random angles, depth blur, perspective, off-axis parts, decorative icons with no meaning, wrong mechanism, fake data, unreadable labels, crowded infographic, stock-photo look, arrows pointing nowhere

### Liquid morphing `liquid-morphing`
- Look: liquid morphing
- Editing: Motion graphics
- Signature move: Blob never cuts between objects
- What makes it this style: blob to blob, gooey neck, smooth
- Recipe: `morph` (code). Story: `chain`
- Negative: cuts, edges, mesh gradients, realistic skin, thin random outlines, plastic 3d, random noise, many effects, extra text, photorealistic scenery, muddy blur, cross-fade instead of redraw, decorative icons with no meaning, wrong mechanism, fake data, unreadable labels, crowded infographic, stock-photo look, arrows pointing nowhere

### Gradients `gradients`
- Look: full-frame soft colour field, slow diffuse gradient from deep indigo through magenta to warm peach, blurred rounded blobs drifting at the edges, fine film grain, no hard lines, a single small text line floating centred
- Signature move: Color field shifts at argument turn
- What makes it this style: colour drift, soft shapes, slow
- Recipe: `generative` (code). Story: `essay`
- Negative: line, texture, mesh gradients, realistic skin, thin random outlines, plastic 3d, random noise, many effects, extra text, photorealistic scenery, muddy blur, random colour change, more than one rule, decorative icons with no meaning, wrong mechanism, fake data, unreadable labels, crowded infographic, stock-photo look, arrows pointing nowhere

### Glass `glass`
- Look: glass, frosted
- Signature move: Panels refract the active object
- What makes it this style: blur panels, thin edge, colour behind
- Recipe: `interface` (code). Story: `solve`
- Negative: opaque, grit, mesh gradients, realistic skin, thin random outlines, plastic 3d, real brands, lorem ipsum, broken windows, random icons, tiny text, modern parts in old screens, motion without a trigger, decorative icons with no meaning, wrong mechanism, fake data, unreadable labels, crowded infographic, stock-photo look, arrows pointing nowhere

## Looks: Live presenter

Group rules. Palette: natural skin colour, soft key with darker background or plain studio, catchlight in the eyes. Staging: invented presenter at chest height, eyes near the upper third, one prop or screen beside them. Details that prove it: real fabric folds, stray hair, slightly imperfect room. Keep out: celebrity likeness, waxy skin, extra fingers, stock smile.

### Talking head `talking-head`
- Look: Talking head, presenter close-up
- Editing: Talking head and podcast
- Signature move: Punch in at doubt and answer
- What makes it this style: eye-level face, soft key, clean cut
- Recipe: `host` (model). Story: `why`
- Negative: crowd, shake, celebrity likeness, waxy skin, extra fingers, stock smile, warped teeth, floating microphone, channel logo, real person likeness, drifting face, decorative icons with no meaning, wrong mechanism, fake data, unreadable labels, crowded infographic, stock-photo look, arrows pointing nowhere

### Cinematic podcast edit `cinematic-podcast-edit`
- Look: Dark-graded podcast footage with stacked headlines, red-keyword captions and navy 3D scenes that act out the speaker's words
- Palette: near-black footage, deep navy, white type, sky blue and amber payoffs, red for the keyword
- Editing: Talking head and podcast
- Best for: podcast clips, talking-head opinions, business ideas
- Avoid: yellow captions, flat icons, stock B-roll, constant zooms, music over the pauses
- Signature move: Headline rises on the spoken word, footage pushes up with blur into a navy 3D object that acts out the line, footage shrinks to a card, punch-in on the key claim
- What makes it this style: dark-graded speaker, stacked headline, red keyword, navy void, one real 3D prop with floor shadow
- Recipe: `captions` (edit). Story: `essay`
- Negative: yellow captions, flat icons, stock b-roll, constant zooms, celebrity likeness, waxy skin, extra fingers, stock smile, misspelled letters, many fonts, decorative clutter, warped text, drop shadow, captions over faces, drifting timing, decorative icons with no meaning, wrong mechanism, fake data, unreadable labels, crowded infographic, stock-photo look, arrows pointing nowhere

### Studio host `studio-host`
- Look: television studio frame, presenter standing beside a glossy desk, large wall screen panel showing a chart or photo, even three-point light, slate grey and navy set with warm key light, host gesturing toward the screen
- Signature move: Prop and screen answer gestures
- What makes it this style: desk, screen panel, balanced light
- Recipe: `host` (model). Story: `how`
- Negative: street, grain, celebrity likeness, waxy skin, extra fingers, stock smile, warped teeth, floating microphone, channel logo, real person likeness, drifting face, decorative icons with no meaning, wrong mechanism, fake data, unreadable labels, crowded infographic, stock-photo look, arrows pointing nowhere

### Lecture with graphics `lecture-with-graphics`
- Look: lecture hall frame, speaker at a wooden podium beside a large projected slide with a diagram, rows of out-of-focus audience heads and shoulders in the foreground, laser pointer dot on the figure, warm stage light, dim room
- Signature move: Pointer and figure stay synced
- What makes it this style: podium, slide zoom, audience backs
- Recipe: `host` (model). Story: `tutorial`
- Negative: gloss, montage, celebrity likeness, waxy skin, extra fingers, stock smile, warped teeth, floating microphone, channel logo, real person likeness, drifting face, decorative icons with no meaning, wrong mechanism, fake data, unreadable labels, crowded infographic, stock-photo look, arrows pointing nowhere

### Walk-and-talk `walk-and-talk`
- Look: handheld-steady street frame, two people walking side by side toward camera in a medium two-shot, shop fronts and passers-by blurred behind, overcast daylight, natural muted greens and greys, eye-level framing
- Camera: Moves: dolly, track and arc
- Signature move: Arrival equals answer
- What makes it this style: walking two-shot, street passes, steady
- Recipe: `walkhost` (model). Story: `hidden`
- Negative: desk, graphics, celebrity likeness, waxy skin, extra fingers, stock smile, warped teeth, floating microphone, channel logo, sliding feet, changing clothes, decorative icons with no meaning, wrong mechanism, fake data, unreadable labels, crowded infographic, stock-photo look, arrows pointing nowhere

### On-location stand-up `on-location-stand-up`
- Look: on-location stand-up
- Signature move: Place proves last line
- What makes it this style: place behind, wind mic, pointed hand
- Recipe: `walkhost` (model). Story: `case`
- Negative: studio, cg, celebrity likeness, waxy skin, extra fingers, stock smile, warped teeth, floating microphone, channel logo, sliding feet, changing clothes, decorative icons with no meaning, wrong mechanism, fake data, unreadable labels, crowded infographic, stock-photo look, arrows pointing nowhere

### Lightboard `lightboard`
- Look: lightboard, writing on glowing glass
- Signature move: Strokes build around speaker
- What makes it this style: glass ink glow, dark host, mirrored script
- Recipe: `lightboard` (code). Story: `system`
- Negative: daylight, typed, celebrity likeness, waxy skin, extra fingers, stock smile, printed fonts, photo inserts, tiny unreadable writing, gradients, clutter, mirrored words, strokes behind the host, decorative icons with no meaning, wrong mechanism, fake data, unreadable labels, crowded infographic, stock-photo look, arrows pointing nowhere

### Green screen `green-screen`
- Look: green screen
- Signature move: Background changes only on claim
- What makes it this style: cut-out host, changing plate, slight edge
- Recipe: `host` (model). Story: `mapled`
- Negative: matched real set, celebrity likeness, waxy skin, extra fingers, stock smile, warped teeth, floating microphone, channel logo, real person likeness, drifting face, decorative icons with no meaning, wrong mechanism, fake data, unreadable labels, crowded infographic, stock-photo look, arrows pointing nowhere

## Looks: Field documentary

Group rules. Palette: available light, true local colours, slight haze or dust. Staging: person at work in a real place, wide frame with the process visible. Details that prove it: tools with wear, weather, dirt on hands, background activity. Keep out: posed tourism look, orange and teal grade, empty clean set.

### Interviews `interviews`
- Look: Interviews, documentary
- Signature move: Hands and place cover edits
- What makes it this style: medium face, window key, hands cutaway
- Recipe: `field` (model). Story: `interview`
- Negative: graphics, host, posed tourism look, orange and teal grade, empty clean set, posing, beauty retouching, cinematic orange and teal, duplicate people, perfect set, deformed hands, commercial smiles, drone shot every scene, decorative icons with no meaning, wrong mechanism, fake data, unreadable labels, crowded infographic, stock-photo look, arrows pointing nowhere

### Vérité `verite`
- Look: vérité, handheld
- Signature move: Camera misses first beat
- What makes it this style: shoulder camera, focus hunts, real sound
- Recipe: `handheld` (model). Story: `observe`
- Negative: tripod, score, posed tourism look, orange and teal grade, empty clean set, posing, beauty retouching, cinematic orange and teal, duplicate people, perfect set, deformed hands, smooth gimbal, beauty light, decorative icons with no meaning, wrong mechanism, fake data, unreadable labels, crowded infographic, stock-photo look, arrows pointing nowhere

### Observational scenes `observational-scenes`
- Look: observational scenes
- Signature move: Wide action held to finish
- What makes it this style: wide wait, life crosses, no voice
- Recipe: `field` (model). Story: `observe`
- Negative: interview, text, posed tourism look, orange and teal grade, empty clean set, posing, beauty retouching, cinematic orange and teal, duplicate people, perfect set, deformed hands, commercial smiles, drone shot every scene, decorative icons with no meaning, wrong mechanism, fake data, unreadable labels, crowded infographic, stock-photo look, arrows pointing nowhere

### Photojournalistic montage `photojournalistic-montage`
- Look: full-frame black and white or muted-colour documentary photograph, decisive moment of a person mid-action, natural available light, film grain, strong diagonal composition, thin black border, small caption strip with date and place
- Signature move: Decisive stills in motive order
- What makes it this style: strong stills, beat cuts, silence
- Recipe: `photo` (edit). Story: `doc`
- Negative: video, fades, posed tourism look, orange and teal grade, empty clean set, modern clothes and objects, hdr, fake sepia overlay, perfect sharpness, warping faces, fast zooms, fake footage claims, decorative icons with no meaning, wrong mechanism, fake data, unreadable labels, crowded infographic, stock-photo look, arrows pointing nowhere

### Field dispatches `field-dispatches`
- Look: on-location news frame, reporter with rolled sleeves in a dusty sunlit street, handheld framing, washed beige and khaki tones, lower-third location stamp in white sans serif, slight satellite-link softness, witness figures behind
- Signature move: Location stamp, quick witness
- What makes it this style: dust, satellite delay, rolled sleeves
- Recipe: `walkhost` (model). Story: `minute`
- Negative: studio, gloss, posed tourism look, orange and teal grade, empty clean set, celebrity likeness, extra fingers, warped teeth, floating microphone, channel logo, sliding feet, changing clothes, decorative icons with no meaning, wrong mechanism, fake data, unreadable labels, crowded infographic, stock-photo look, arrows pointing nowhere

## Looks: Archival and editorial

Group rules. Palette: faded paper, black and white photo, one printed accent. Staging: photograph, document and caption space layered with depth. Details that prove it: halftone, creases, tape, stamped marks, mismatched paper edges. Keep out: fake readable headlines, clean digital shadows, random ephemera.

### Paper cut-outs `paper-cut-outs`
- Look: layered paper cut-out frame, flat coloured card shapes stacked at depth, soft drop shadows under every edge, hinged figures with split-pin joints, matte construction-paper texture in mustard, brick red, teal and cream
- Signature move: Hinged figures pulled through layers
- What makes it this style: layered paper, shadow edge, slide
- Recipe: `papercut` (code). Story: `parable`
- Negative: paint, fake readable headlines, clean digital shadows, random ephemera, smooth vector look, shadows in different directions, crowded scraps, digital glow, glossy 3d, floating shadows, decorative icons with no meaning, wrong mechanism, fake data, unreadable labels, crowded infographic, stock-photo look, arrows pointing nowhere

### Photocopy `photocopy`
- Look: photocopied frame, crushed solid blacks and blown-out whites, scattered toner specks and streaks, slightly skewed page edge, grey grain, high-contrast photo and typewritten text degraded as if copied many generations
- Signature move: Copy darkens each generation
- What makes it this style: crushed black, toner specks, skew
- Recipe: `collage` (code). Story: `reveal`
- Negative: colour, smooth, fake readable headlines, clean digital shadows, random ephemera, smooth vector look, shadows in different directions, crowded scraps, digital glow, smooth floating, clean vector edges, every piece moving, decorative icons with no meaning, wrong mechanism, fake data, unreadable labels, crowded infographic, stock-photo look, arrows pointing nowhere

### Newspaper clippings `newspaper-clippings`
- Look: collage of yellowed newspaper clippings on a dark desk, torn ragged edges, stacked overlapping columns of serif text and halftone photos, bold headline strips, warm desk lamp light, paper curling at corners
- Editing: Documentary and video essay
- Signature move: Headline columns move forward
- What makes it this style: yellow clippings, tear, stack
- Recipe: `document` (code). Story: `timeline`
- Negative: real headline, gloss, fake readable headlines, clean digital shadows, random ephemera, fake seals, gibberish paragraphs, floating paper, perfect clean edges, real private data, invented quotes, unreadable scroll, fake stamps, decorative icons with no meaning, wrong mechanism, fake data, unreadable labels, crowded infographic, stock-photo look, arrows pointing nowhere

### Scrapbook `scrapbook`
- Look: open scrapbook page frame, taped instant photos with white borders, ticket stubs, handwritten captions in ink, washi tape strips, kraft paper background, warm soft light, slight page curl and shadow at the spine
- Editing: Creative and handmade
- Signature move: Album page builds memory
- What makes it this style: taped photo, page turn, ticket
- Recipe: `collage` (code). Story: `bio`
- Negative: screen ui, clean, fake readable headlines, clean digital shadows, random ephemera, smooth vector look, shadows in different directions, crowded scraps, digital glow, smooth floating, clean vector edges, every piece moving, decorative icons with no meaning, wrong mechanism, fake data, unreadable labels, crowded infographic, stock-photo look, arrows pointing nowhere

### Zine `zine`
- Look: photocopied zine spread, black and white xerox images, hand-lettered marker headlines, staples in the fold, pages slightly tilted on a table, cut-and-paste text blocks, one accent colour like hot pink or fluorescent yellow
- Signature move: Folded sheet flips to next thought
- What makes it this style: xerox, staple, marker, tilt
- Recipe: `page` (code). Story: `essay`
- Negative: polish, gradient, fake readable headlines, clean digital shadows, random ephemera, fake seals, gibberish paragraphs, floating paper, perfect clean edges, real private data, text smaller than 3 percent of the frame, decorative icons with no meaning, wrong mechanism, fake data, unreadable labels, crowded infographic, stock-photo look, arrows pointing nowhere

### Halftone `halftone`
- Look: two-ink halftone print frame, large visible dots in cyan and magenta or red and black, slight misregistration offset between plates, off-white newsprint paper, dots growing larger in the shadows of a photo
- Editing: Creative and handmade
- Signature move: Dots enlarge into next photo
- What makes it this style: dots grow, two inks, offset
- Recipe: `print` (code). Story: `doc`
- Negative: smooth tone, fake readable headlines, clean digital shadows, random ephemera, smooth rgb gradient, many small ideas, false text, photo realism, clean edge where process is rough, clean rgb gradients, smooth tween, decorative icons with no meaning, wrong mechanism, fake data, unreadable labels, crowded infographic, stock-photo look, arrows pointing nowhere

### Photo parallax `photo-parallax`
- Look: photo parallax, 2.5D layers
- Camera: Composition
- Editing: Documentary and video essay
- Signature move: Subject parts slightly from place
- What makes it this style: split layers, slow drift, depth
- Recipe: `photo` (edit). Story: `origin`
- Negative: video, flat pan, fake readable headlines, clean digital shadows, random ephemera, modern clothes and objects, hdr, fake sepia overlay, perfect sharpness, warping faces, fast zooms, fake footage claims, decorative icons with no meaning, wrong mechanism, fake data, unreadable labels, crowded infographic, stock-photo look, arrows pointing nowhere

### Evidence board `evidence-board`
- Look: evidence board, red string
- Editing: Documentary and video essay
- Signature move: String follows proof
- What makes it this style: red string, pins, lamp sway
- Recipe: `evidence` (code). Story: `mystery`
- Negative: tidy ui, fake readable headlines, clean digital shadows, random ephemera, fake seals, gibberish paragraphs, floating paper, perfect clean edges, real private data, real accused people, string with no relation, decorative icons with no meaning, wrong mechanism, fake data, unreadable labels, crowded infographic, stock-photo look, arrows pointing nowhere

### Annotated documents `annotated-documents`
- Look: close-up of a printed document page, red pen underlines, hand-drawn circles and margin notes, tight zoom crop on one key line, off-white paper texture, typewriter or serif text, soft overhead light
- Editing: Documentary and video essay
- Signature move: Pen answers narrator
- What makes it this style: underline, circle, zoom crop
- Recipe: `document` (code). Story: `close`
- Negative: private data, animation storm, fake readable headlines, clean digital shadows, random ephemera, fake seals, gibberish paragraphs, floating paper, perfect clean edges, invented quotes, unreadable scroll, fake stamps, decorative icons with no meaning, wrong mechanism, fake data, unreadable labels, crowded infographic, stock-photo look, arrows pointing nowhere

### Dark business documentary `dark-business-documentary`
- Look: dark corporate documentary frame, black and gold palette, silhouetted executive or night city skyline, stock ticker scrolling along the bottom, sharp serif titles in gold, one thin red line chart cutting across
- Editing: Documentary and video essay
- Signature move: Portrait, skyline, red line
- What makes it this style: black-gold, ticker, silhouette
- Recipe: `photo` (edit). Story: `risefall`
- Negative: real brand, pastel, fake readable headlines, clean digital shadows, random ephemera, modern clothes and objects, hdr, fake sepia overlay, perfect sharpness, warping faces, fast zooms, fake footage claims, decorative icons with no meaning, wrong mechanism, fake data, unreadable labels, crowded infographic, stock-photo look, arrows pointing nowhere

## Looks: Hand-drawn

Group rules. Palette: paper or board ground with 2 to 4 pens. Staging: drawing in progress, the last stroke still visible, simple figures. Details that prove it: wobble, overlaps, pressure change, small corrections. Keep out: vector-smooth lines, printed fonts, shading.

### Whiteboard `whiteboard`
- Look: whiteboard animation frame, black marker line drawings on a clean white board, a real hand holding a marker entering the frame, simple icons and arrows, occasional red or blue accent, drawings joining into one picture
- Editing: Motion graphics
- Signature move: Page fills into one picture
- What makes it this style: marker, white, hand in frame
- Recipe: `marker` (code). Story: `how`
- Negative: typed, 3d, vector-smooth lines, printed fonts, shading, photo inserts, tiny unreadable writing, gradients, clutter, pictures fading in, the hand far from the pen tip, erased work reappearing, decorative icons with no meaning, wrong mechanism, fake data, unreadable labels, crowded infographic, stock-photo look, arrows pointing nowhere

### Sketchbook `sketchbook`
- Look: open sketchbook frame, graphite pencil drawings on cream paper with visible tooth, wire spiral binding on one side, thumb smudges and erased ghosts, handwritten notes, soft daylight across the page
- Signature move: Pages turn through days
- What makes it this style: pencil page, spiral, smudge
- Recipe: `pencil` (code). Story: `journey`
- Negative: vector, gloss, vector-smooth lines, printed fonts, shading, perfect vector outline, digital airbrush, photo tracing, heavy colour, perfect vector line, shade before line, decorative icons with no meaning, wrong mechanism, fake data, unreadable labels, crowded infographic, stock-photo look, arrows pointing nowhere

### Doodles `doodles`
- Look: hand-doodled frame, wobbly black ballpoint lines on white or lined paper, small creatures and jokes in the margins, arrows and stars, slightly uneven lettering, one doodle character pointing at the main idea
- Editing: Motion graphics
- Signature move: Margin creature explains
- What makes it this style: wobbly line, margin jokes
- Recipe: `crude` (code). Story: `every`
- Negative: realism, gloss, vector-smooth lines, printed fonts, shading, polish, smooth vectors, realistic light, beautiful detail, soft shadow, clean curves, shadows, decorative icons with no meaning, wrong mechanism, fake data, unreadable labels, crowded infographic, stock-photo look, arrows pointing nowhere

### Notebook paper `notebook-paper`
- Look: ruled notebook paper frame, pale blue horizontal lines and a red margin line, blue ballpoint handwriting and simple sums, torn perforated edge on one side, soft shadow, a worked example circled
- Signature move: Ruled page solves example
- What makes it this style: ruled lines, pen, torn edge
- Recipe: `pencil` (code). Story: `tutorial`
- Negative: dark ui, 3d, vector-smooth lines, printed fonts, shading, perfect vector outline, digital airbrush, photo tracing, heavy colour, perfect vector line, shade before line, decorative icons with no meaning, wrong mechanism, fake data, unreadable labels, crowded infographic, stock-photo look, arrows pointing nowhere

### Visual note-taking `visual-note-taking`
- Look: visual note-taking
- Signature move: Sections grow around center
- What makes it this style: icons and arrows as spoken, two hues
- Recipe: `marker` (code). Story: `essay`
- Negative: paragraphs, photo, vector-smooth lines, printed fonts, shading, photo inserts, tiny unreadable writing, gradients, clutter, pictures fading in, the hand far from the pen tip, erased work reappearing, decorative icons with no meaning, wrong mechanism, fake data, unreadable labels, crowded infographic, stock-photo look, arrows pointing nowhere

### One-line `one-line`
- Look: single continuous black line drawing on plain white, one unbroken stroke with no lifts forming faces and objects, even line weight, generous empty space, the line still visibly connecting two figures
- Signature move: Single stroke becomes cast
- What makes it this style: unbroken line, no lift, white
- Recipe: `line` (code). Story: `parable`
- Negative: fill, shade, vector-smooth lines, printed fonts, shading, gradients, realistic anatomy, muscles, fingers, 3d, background clutter, thick outlines on thin figures, extra colours, busy scenes, decorative icons with no meaning, wrong mechanism, fake data, unreadable labels, crowded infographic, stock-photo look, arrows pointing nowhere

### Pencil `pencil`
- Look: graphite pencil drawing frame, soft grey strokes on toothy off-white paper, light construction lines and erased ghost marks left visible, hatched shading, a half-finished figure growing out of its guide lines
- Signature move: Construction line becomes person
- What makes it this style: graphite, tooth, erase ghost
- Recipe: `pencil` (code). Story: `story`
- Negative: colour, vector, vector-smooth lines, printed fonts, perfect vector outline, digital airbrush, photo tracing, heavy colour, perfect vector line, shade before line, decorative icons with no meaning, wrong mechanism, fake data, unreadable labels, crowded infographic, stock-photo look, arrows pointing nowhere

### Crayon `crayon`
- Look: wax crayon drawing frame, bold childlike shapes in primary red, blue, yellow and green, visible wax grain on rough paper, colour fills wobbling over the outlines, simple sun and stick figures
- Signature move: Wax fill wobbles outside line
- What makes it this style: wax grain, bold kid shape
- Recipe: `crude` (code). Story: `story`
- Negative: fine line, gloss, vector-smooth lines, printed fonts, shading, polish, smooth vectors, realistic light, beautiful detail, soft shadow, clean curves, shadows, decorative icons with no meaning, wrong mechanism, fake data, unreadable labels, crowded infographic, stock-photo look, arrows pointing nowhere

### Da Vinci notebook `da-vinci-notebook`
- Look: da Vinci notebook, mirror-writing machine sketch
- Signature move: Ink machine turns, mirror notes
- What makes it this style: brown ink, machine view, mirror script fake
- Recipe: `schematic` (code). Story: `teardown`
- Negative: modern, colour, vector-smooth lines, printed fonts, shading, perspective drift, floating wrong parts, melted geometry, nonsense text, painterly shading, unlabeled parts, decorative icons with no meaning, wrong mechanism, fake data, unreadable labels, crowded infographic, stock-photo look, arrows pointing nowhere

## Looks: Characters

Group rules. Palette: flat or cel colour with one clear light side. Staging: one memorable invented character in a story pose, face large enough to read. Details that prove it: consistent proportions, clear silhouette, one prop that tells who they are. Keep out: known mascots, over-rendered faces, stiff front pose.

### Cartoon `cartoon`
- Look: flat 2D cartoon frame, bold black outlines, bright flat colours, rounded squash-and-stretch characters with large clear expressive faces, simple backgrounds, a character mid-take with wide eyes at a mistake
- Signature move: Strong take at mistake
- What makes it this style: bold shape, squash, clear face
- Recipe: `toon` (model). Story: `parable`
- Negative: realism, stiff, known mascots, over-rendered faces, stiff front pose, realistic pores, random detail, existing character, gradient skin, realistic lighting, over-detailed skin, decorative icons with no meaning, wrong mechanism, fake data, unreadable labels, crowded infographic, stock-photo look, arrows pointing nowhere

### Comic strip `comic-strip`
- Look: comic strip
- Editing: Creative and handmade
- Signature move: Last panel changes meaning
- What makes it this style: gutter beat, balloon blank, panel step
- Recipe: `comic` (code). Story: `comedy`
- Negative: full film, known mascots, over-rendered faces, stiff front pose, gibberish balloons, muddy panels, same face on all people, 3d render, over-rendered skin, mouth flapping over still art, decorative icons with no meaning, wrong mechanism, fake data, unreadable labels, crowded infographic, stock-photo look, arrows pointing nowhere

### Mascots `mascots`
- Look: 2D animated mascot frame, one friendly rounded character with a simple face and signature colour, repeated pose sheet style, winking at camera, clean flat background, bold outline, pointing at a simple icon
- Signature move: Mascot fails then guides
- What makes it this style: one mascot, repeat pose, wink
- Recipe: `flat` (code). Story: `solve`
- Negative: known mascot, detail, over-rendered faces, stiff front pose, photographic texture, mixed icon sets, extra fingers, stock clip art look, random gradients, text, stock office people, everything moving at once, decorative icons with no meaning, wrong mechanism, fake data, unreadable labels, crowded infographic, stock-photo look, arrows pointing nowhere

### Anime `anime`
- Look: anime
- Signature move: Held eyes before burst
- What makes it this style: cel shade, held pose, speed line
- Recipe: `anime` (model). Story: `story`
- Negative: western flat, known show, known mascots, over-rendered faces, stiff front pose, off-model face, extra fingers, muddy line, 3d plastic skin, existing characters, text, floating camera, redesigning the face, decorative icons with no meaning, wrong mechanism, fake data, unreadable labels, crowded infographic, stock-photo look, arrows pointing nowhere

### Rubber hose `rubber-hose`
- Look: 1930s rubber hose cartoon frame, black and white or faded sepia, characters with bendy hose limbs, pie-cut eyes and white gloves, bouncing objects, slight film grain and vignette, round simple shapes
- Signature move: Every object bounces
- What makes it this style: hose limbs, pie eyes, bounce
- Recipe: `rubber` (model). Story: `process`
- Negative: joints, modern, known mascots, over-rendered faces, stiff front pose, realistic pores, random detail, existing character, gradient skin, elbows, colour if black and white, modern shading, decorative icons with no meaning, wrong mechanism, fake data, unreadable labels, crowded infographic, stock-photo look, arrows pointing nowhere

### Storytime `storytime`
- Look: storytime, animated vlogger cartoon
- Signature move: Avatar swaps pose each phrase
- What makes it this style: simple avatar, blink talk, cut-in gag
- Recipe: `storytime` (code). Story: `witness`
- Negative: realism, gloss, known mascots, over-rendered faces, stiff front pose, realistic pores, random detail, existing character, gradient skin, lip-sync perfection, long static holds, decorative icons with no meaning, wrong mechanism, fake data, unreadable labels, crowded infographic, stock-photo look, arrows pointing nowhere

### Stick figure `stick-figure`
- Look: stick figure frame, black stick people with round heads on plain white, quick expressive poses, one simple prop between two figures, thin even lines, minimal arrows or labels, lots of empty space
- Signature move: Two figures solve with one prop
- What makes it this style: black stick, quick pose, white
- Recipe: `stick` (code). Story: `socratic`
- Negative: colour, detail, known mascots, over-rendered faces, stiff front pose, shading, gradients, realistic anatomy, muscles, fingers, 3d, background clutter, thick outlines on thin figures, floating limbs, gradient shading, smooth puppet tweening, gesture on every word, decorative icons with no meaning, wrong mechanism, fake data, unreadable labels, crowded infographic, stock-photo look, arrows pointing nowhere

### Country characters `country-characters`
- Look: country characters, round flag balls
- Signature move: Flag bodies bump borders
- What makes it this style: flag balls, dot eyes, wobble
- Recipe: `ball` (code). Story: `timeline`
- Negative: hate, real leaders, known mascots, over-rendered faces, stiff front pose, arms, legs, perfect circles, glossy shading, wrong flag, limbs, smooth shading, decorative icons with no meaning, wrong mechanism, fake data, unreadable labels, crowded infographic, stock-photo look, arrows pointing nowhere

### Paint-style `paint-style`
- Look: Paint-style, crude paint program
- Signature move: Bucket fill changes scene
- What makes it this style: bucket fill, jag line, crude
- Recipe: `crude` (code). Story: `every`
- Negative: anti-alias, polish, known mascots, over-rendered faces, stiff front pose, smooth vectors, realistic light, beautiful detail, soft shadow, clean curves, shadows, decorative icons with no meaning, wrong mechanism, fake data, unreadable labels, crowded infographic, stock-photo look, arrows pointing nowhere

## Looks: Typography

Group rules. Palette: two or three colours with strong contrast, flat. Staging: one word or number as the image, scale and spacing carry meaning. Details that prove it: correct letterforms, shared baseline, deliberate cropping. Keep out: misspelling, many fonts, illegible effects.

### Kinetic type `kinetic-type`
- Editing: Motion graphics
- Signature move: Letters perform verbs
- What makes it this style: one word per beat, scale hit
- Recipe: `kinetic` (code). Story: `essay`
- Negative: paragraphs, picture, misspelling, many fonts, illegible effects, misspelled letters, decorative clutter, warped text, drop shadow, random bounces, more than 7 words at once, decorative icons with no meaning, wrong mechanism, fake data, unreadable labels, crowded infographic, stock-photo look, arrows pointing nowhere

### Animated captions `animated-captions`
- Look: animated captions
- Editing: Motion graphics
- Signature move: Spoken word lights
- What makes it this style: word lights as said, clean strap
- Recipe: `captions` (edit). Story: `interview`
- Negative: static, crowd, misspelling, many fonts, illegible effects, misspelled letters, decorative clutter, warped text, drop shadow, captions over faces, drifting timing, decorative icons with no meaning, wrong mechanism, fake data, unreadable labels, crowded infographic, stock-photo look, arrows pointing nowhere

### Lyric video `lyric-video`
- Look: lyric video
- Editing: Fan and music edits
- Signature move: Lyrics build image of chorus
- What makes it this style: lines move with vowels, original words blank
- Recipe: `kinetic` (code). Story: `music`
- Negative: real lyrics, plain caption, misspelling, many fonts, illegible effects, misspelled letters, decorative clutter, warped text, drop shadow, random bounces, more than 7 words at once, decorative icons with no meaning, wrong mechanism, fake data, unreadable labels, crowded infographic, stock-photo look, arrows pointing nowhere

### Editorial headlines `editorial-headlines`
- Look: editorial typography frame, large serif headline set on off-white newsprint texture, bold underline stroke beneath key words, column rules, small black and white photo inset, restrained black, red and cream palette
- Signature move: Headlines push facts forward
- What makes it this style: headline slides, underline, serif
- Recipe: `document` (code). Story: `chain`
- Negative: real paper, neon, misspelling, many fonts, illegible effects, fake seals, gibberish paragraphs, floating paper, perfect clean edges, real private data, invented quotes, unreadable scroll, fake stamps, decorative icons with no meaning, wrong mechanism, fake data, unreadable labels, crowded infographic, stock-photo look, arrows pointing nowhere

### Flash cuts `flash-cuts`
- Look: single striking frame flashed between black, high-contrast documentary photograph or object, hard white flash at the edges, bold sans serif word in the corner, stark black and white with one red accent
- Signature move: Rapid proofs, one long hold
- What makes it this style: single frames, black between, beat
- Recipe: `edit` (edit). Story: `myth`
- Negative: fades, long hold, misspelling, many fonts, illegible effects, all effects at once, real logo, unreadable caption, random effects, decorative icons with no meaning, wrong mechanism, fake data, unreadable labels, crowded infographic, stock-photo look, arrows pointing nowhere

### Text-message story `text-message-story`
- Look: phone messaging screen frame, stacked grey and blue chat bubbles, typing indicator dots in a grey bubble, contact name at the top, clean white or dark-mode interface, short lines of text, timestamps
- Editing: Retention and short-form
- Signature move: Typing pause creates turn
- What makes it this style: bubbles stack, typing dots, pause
- Recipe: `screen` (code). Story: `mystery`
- Negative: real names, wide, misspelling, many fonts, illegible effects, real brands, lorem ipsum, broken windows, random icons, tiny text, modern parts in old screens, real logos, robot cursor, decorative icons with no meaning, wrong mechanism, fake data, unreadable labels, crowded infographic, stock-photo look, arrows pointing nowhere

## Looks: Charts

Group rules. Palette: plain ground, grey context and one data colour. Staging: one chart fills the frame, direct labels, zero baseline where bars are used. Details that prove it: even ticks, true proportions, annotation at the key point. Keep out: 3D bars, pie clutter, invented units, rainbow colours.

### Animated lines and bars `animated-lines-and-bars`
- Look: Animated lines and bars, chart
- Signature move: Line pauses at break
- What makes it this style: line grows, label rides tip
- Recipe: `chart` (code). Story: `data`
- Negative: 3d, all at once, 3d bars, pie clutter, invented units, rainbow colours, brand logos, random numbers, legend far away, unreadable labels, decoration, legends far from lines, decorative icons with no meaning, wrong mechanism, fake data, crowded infographic, stock-photo look, arrows pointing nowhere

### Bar-chart races `bar-chart-races`
- Look: animated horizontal bar chart race frame, colourful labelled bars ranked top to bottom, values at bar ends, large faded year counter in the lower right corner, clean white background, thin vertical gridlines
- Signature move: Leader change slows time
- What makes it this style: bars swap, year rolls blank
- Recipe: `race` (code). Story: `rank`
- Negative: real brands, pie, 3d bars, pie clutter, invented units, rainbow colours, brand logos, random numbers, legend far away, unreadable labels, decoration, jumping ranks, unreadable names, decorative icons with no meaning, wrong mechanism, fake data, crowded infographic, stock-photo look, arrows pointing nowhere

### Dot plots `dot-plots`
- Look: dot plot chart frame, coloured circles falling into neat horizontal rows by category, labelled y-axis categories, light gridlines, off-white background, a few dots mid-slide between rows, minimal sans serif labels
- Signature move: Points slide to true category
- What makes it this style: dots fall into rows
- Recipe: `chart` (code). Story: `compare`
- Negative: bars, glow, 3d bars, pie clutter, invented units, rainbow colours, brand logos, random numbers, legend far away, unreadable labels, decoration, legends far from lines, decorative icons with no meaning, wrong mechanism, fake data, crowded infographic, stock-photo look, arrows pointing nowhere

### Scrollytelling `scrollytelling`
- Look: scrollytelling
- Signature move: Card triggers state
- What makes it this style: scroll moves scene, text card blank
- Recipe: `scrolly` (code). Story: `data`
- Negative: autoplay storm, 3d bars, pie clutter, invented units, rainbow colours, brand logos, random numbers, legend far away, unreadable labels, decoration, auto-scroll too fast to read, decorative icons with no meaning, wrong mechanism, fake data, crowded infographic, stock-photo look, arrows pointing nowhere

### Networks `networks`
- Look: networks, node graph
- Signature move: One signal travels
- What makes it this style: nodes pull, cluster lights
- Recipe: `network` (code). Story: `system`
- Negative: hairball static, 3d bars, pie clutter, invented units, rainbow colours, brand logos, random numbers, legend far away, unreadable labels, decoration, hairball graphs, all links at once, decorative icons with no meaning, wrong mechanism, fake data, crowded infographic, stock-photo look, arrows pointing nowhere

### Small multiples `small-multiples`
- Look: small multiples grid frame, the same simple line chart repeated in a 3 by 3 grid with shared axes, all panels grey except one highlighted in orange, clean white background, tiny panel titles
- Signature move: All panels draw, odd one lights
- What makes it this style: same frame repeated, one differs
- Recipe: `chart` (code). Story: `compare`
- Negative: mixed scales, 3d bars, pie clutter, invented units, rainbow colours, brand logos, random numbers, legend far away, unreadable labels, decoration, legends far from lines, decorative icons with no meaning, wrong mechanism, fake data, crowded infographic, stock-photo look, arrows pointing nowhere

## Looks: Maps

Group rules. Palette: land, water and one route or region colour, flat or soft relief light. Staging: correct recognisable geography, focus area largest, locator if needed. Details that prove it: coast detail at one level, border hierarchy, scale and direction. Keep out: wrong coastlines, fantasy borders, pins everywhere.

### Route map `route-map`
- Editing: Documentary and video essay
- Signature move: Marker leads route
- What makes it this style: line inks, dot travels, towns rise
- Recipe: `map` (code). Story: `journey`
- Negative: globe, clutter, wrong coastlines, fantasy borders, pins everywhere, invented countries, garbled names, crowded labels, tilted text, globe spins for decoration, labels over the route, decorative icons with no meaning, wrong mechanism, fake data, unreadable labels, crowded infographic, stock-photo look, arrows pointing nowhere

### Satellite zoom `satellite-zoom`
- Look: satellite zoom frame, Earth from orbit pushing down through thin clouds to sharp aerial imagery of a city, one red location pin on a single building, natural greens and greys, faint coordinate text
- Editing: Documentary and video essay
- Signature move: Orbit to one building
- What makes it this style: clouds part, land sharpens, pin
- Recipe: `mapfly` (code). Story: `hidden`
- Negative: cartoon, cut, wrong coastlines, fantasy borders, pins everywhere, invented countries, garbled names, crowded labels, tilted text, endless spinning globe, decorative icons with no meaning, wrong mechanism, fake data, unreadable labels, crowded infographic, stock-photo look, arrows pointing nowhere

### Layered map `layered-map`
- Look: layered map frame, several transparent map sheets stacked in perspective, each showing one data layer in a different colour, one sheet lifting above the stack, soft drop shadows, pale base map below
- Signature move: Transparent causes stack
- What makes it this style: sheets stack, one lifts
- Recipe: `map` (code). Story: `mapled`
- Negative: single sheet, photo, wrong coastlines, fantasy borders, pins everywhere, invented countries, garbled names, crowded labels, tilted text, globe spins for decoration, labels over the route, decorative icons with no meaning, wrong mechanism, fake data, unreadable labels, crowded infographic, stock-photo look, arrows pointing nowhere

### Transit diagram `transit-diagram`
- Look: transit diagram
- Signature move: Train stops at ideas
- What makes it this style: coloured lines, round stops, right angles
- Recipe: `network` (code). Story: `process`
- Negative: geography, texture, wrong coastlines, fantasy borders, pins everywhere, 3d bars, brand logos, random numbers, legend far away, unreadable labels, decoration, hairball graphs, all links at once, decorative icons with no meaning, wrong mechanism, fake data, crowded infographic, stock-photo look, arrows pointing nowhere

### Terrain `terrain`
- Look: terrain, relief map
- Signature move: Ridge blocks route
- What makes it this style: ridge shade, slow sun, contour
- Recipe: `mapfly` (code). Story: `mapled`
- Negative: flat fill, wrong coastlines, fantasy borders, pins everywhere, invented countries, garbled names, crowded labels, tilted text, endless spinning globe, decorative icons with no meaning, wrong mechanism, fake data, unreadable labels, crowded infographic, stock-photo look, arrows pointing nowhere

### GIS overlay `gis-overlay`
- Look: GIS overlay frame, top-down satellite base map with toggled data layers, glowing cyan outline around a parcel, thin coordinate grid, semi-transparent coloured polygons, legend panel with checkboxes in the corner
- Signature move: Layer toggle exposes match
- What makes it this style: layers toggle, outline glow, grid
- Recipe: `map` (code). Story: `reveal`
- Negative: paint, doodle, wrong coastlines, fantasy borders, pins everywhere, invented countries, garbled names, crowded labels, tilted text, globe spins for decoration, labels over the route, decorative icons with no meaning, wrong mechanism, fake data, unreadable labels, crowded infographic, stock-photo look, arrows pointing nowhere

### 3D map `3d-map`
- Look: tilted 3D map frame, low-angle perspective over a flat grey city map, extruded coloured columns rising from blocks to show data, soft shadows, orbiting camera view, small floating labels
- Editing: Documentary and video essay
- Signature move: Building block data rises
- What makes it this style: tilt, columns rise, orbit
- Recipe: `mapfly` (code). Story: `case`
- Negative: flat, static, wrong coastlines, fantasy borders, pins everywhere, invented countries, garbled names, crowded labels, tilted text, endless spinning globe, decorative icons with no meaning, wrong mechanism, fake data, unreadable labels, crowded infographic, stock-photo look, arrows pointing nowhere

### Battle map `battle-map`
- Look: military battle map frame, aged parchment terrain, red and blue rectangular unit blocks, curved bold attack arrows, river and hill contours, small smoke puffs, a visible gap between enemy lines
- Signature move: Gap decides attack
- What makes it this style: blocks push, arrows curve, smoke
- Recipe: `battlemap` (code). Story: `minute`
- Negative: gore, real insignia, wrong coastlines, fantasy borders, pins everywhere, invented countries, garbled names, crowded labels, tilted text, arrows that never act, units gliding sideways, decorative icons with no meaning, wrong mechanism, fake data, unreadable labels, crowded infographic, stock-photo look, arrows pointing nowhere

### Border timelapse `border-timelapse`
- Look: historical border map frame, political map with countries in flat pastel colours, borders shifting, large year counter in a corner, thin coastlines, muted blue ocean, legend of empires
- Signature move: Year ticks, land breathes
- What makes it this style: borders breathe, year blank
- Recipe: `borders` (code). Story: `timeline`
- Negative: people, score bombast, wrong coastlines, fantasy borders, pins everywhere, invented countries, garbled names, crowded labels, tilted text, sudden flashes, anachronistic names, decorative icons with no meaning, wrong mechanism, fake data, unreadable labels, crowded infographic, stock-photo look, arrows pointing nowhere

## Looks: Technical diagrams

Group rules. Palette: blueprint blue, white or tracing paper with one accent. Staging: object in section, exploded or orthographic view, parts on a common axis. Details that prove it: constant line weights, centre lines, leader lines, correct joins. Keep out: perspective drift, floating parts, fake text blocks.

### Schematic `schematic`
- Look: technical schematic frame, white or cyan line symbols on dark navy, components linked by straight rail lines at right angles, a glowing signal dot travelling along the path, small labels in mono type
- Signature move: Signal follows path
- What makes it this style: symbols on rails, signal glow
- Recipe: `schematic` (code). Story: `how`
- Negative: photo, shadow, perspective drift, floating parts, fake text blocks, floating wrong parts, melted geometry, nonsense text, painterly shading, unlabeled parts, decorative icons with no meaning, wrong mechanism, fake data, unreadable labels, crowded infographic, stock-photo look, arrows pointing nowhere

### Exploded view `exploded-view`
- Look: 3D exploded view frame, a product split into its parts floating apart along one central axis, thin dashed alignment lines, clean neutral grey background, soft studio light, parts evenly spaced
- Editing: Motion graphics
- Signature move: Parts open on axis
- What makes it this style: parts drift on axis, return
- Recipe: `exploded` (code). Story: `teardown`
- Negative: explosion fire, perspective drift, floating parts, fake text blocks, floating wrong parts, melted geometry, nonsense text, painterly shading, parts passing through each other, non-stop orbit, decorative icons with no meaning, wrong mechanism, fake data, unreadable labels, crowded infographic, stock-photo look, arrows pointing nowhere

### Cutaway `cutaway`
- Look: 3D cutaway frame, outer wall of a building or machine cleared away to show moving inner parts, cut edges in solid red or hatch, warm interior light, clean grey exterior, labels on leaders
- Signature move: Skin fades at cause
- What makes it this style: wall clears, inner moves
- Recipe: `exploded` (code). Story: `hidden`
- Negative: opaque, gore, perspective drift, floating parts, fake text blocks, floating wrong parts, melted geometry, nonsense text, painterly shading, parts passing through each other, non-stop orbit, decorative icons with no meaning, wrong mechanism, fake data, unreadable labels, crowded infographic, stock-photo look, arrows pointing nowhere

### Patent drawing `patent-drawing`
- Look: patent drawing frame, fine black ink line art on white, FIG. numbered views, diagonal hatching for cut surfaces, dashed lead lines to reference numbers, no colour, precise mechanical object
- Signature move: Numbered part moves
- What makes it this style: fig view, hatch, dashed lead
- Recipe: `schematic` (code). Story: `origin`
- Negative: colour, modern, perspective drift, floating parts, fake text blocks, floating wrong parts, melted geometry, nonsense text, painterly shading, unlabeled parts, decorative icons with no meaning, wrong mechanism, fake data, unreadable labels, crowded infographic, stock-photo look, arrows pointing nowhere

### Cross-section `cross-section`
- Look: technical cross-section frame, an object sliced by a flat plane, cut faces filled with diagonal hatch or flat colour, layers labelled with leader lines, clean white background, thin black outlines
- Signature move: Slice plane crosses
- What makes it this style: slice plane, fill hatch
- Recipe: `schematic` (code). Story: `how`
- Negative: outside view, perspective drift, floating parts, fake text blocks, floating wrong parts, melted geometry, nonsense text, painterly shading, unlabeled parts, decorative icons with no meaning, wrong mechanism, fake data, unreadable labels, crowded infographic, stock-photo look, arrows pointing nowhere

### Instruction manual `instruction-manual`
- Look: flat assembly-manual frame, wordless line-drawn figure handling parts, large bold step number in a corner, arrows showing motion, black lines on white with light grey fills, no text
- Signature move: Arrow step repeats
- What makes it this style: wordless figure, numbered step
- Recipe: `schematic` (code). Story: `tutorial`
- Negative: brand, shade, perspective drift, floating parts, fake text blocks, floating wrong parts, melted geometry, nonsense text, painterly shading, unlabeled parts, decorative icons with no meaning, wrong mechanism, fake data, unreadable labels, crowded infographic, stock-photo look, arrows pointing nowhere

### Circuit diagram `circuit-diagram`
- Look: circuit diagram frame, standard electronic symbols for resistors, switches and batteries on a white or dark grid, straight black traces, one path glowing yellow as current flows, a switch mid-flip
- Signature move: Current pulse branches
- What makes it this style: trace lights, switch flips
- Recipe: `schematic` (code). Story: `how`
- Negative: photo board, perspective drift, floating parts, fake text blocks, floating wrong parts, melted geometry, nonsense text, painterly shading, unlabeled parts, decorative icons with no meaning, wrong mechanism, fake data, unreadable labels, crowded infographic, stock-photo look, arrows pointing nowhere

## Looks: 3D and CGI

Group rules. Palette: neutral or dark studio, one key and one rim, true material colour. Staging: single object or cutaway turned to its clearest side. Details that prove it: bevels, contact shadow, correct reflections, small surface wear. Keep out: plastic everything, random neon, floating props.

### Photoreal reconstruction `photoreal-reconstruction`
- Look: photographic reconstruction frame, real-scale ancient site or event rebuilt in 3D, natural sunlight with drifting dust, weathered stone and wood textures, ruins and rebuilt layers overlapping, true human scale figure
- Signature move: Layers rebuild from ruins
- What makes it this style: real light, dust, true scale
- Recipe: `cg` (model). Story: `reenact`
- Negative: cartoon, gore, plastic everything, random neon, floating props, wrong anatomy, floating debris, toy look unless named, garbled labels, extra parts, plastic float, constant orbit, decorative icons with no meaning, wrong mechanism, fake data, unreadable labels, crowded infographic, stock-photo look, arrows pointing nowhere

### Stylized model `stylized-model`
- Look: stylized model, 3D
- Signature move: Model pieces pop
- What makes it this style: simple shapes, soft key
- Recipe: `toon3d` (model). Story: `process`
- Negative: realism, outline, plastic everything, random neon, floating props, uncanny skin, dead eyes, existing characters, noisy background, harsh shadow, realistic skin, motion blur on toys, decorative icons with no meaning, wrong mechanism, fake data, unreadable labels, crowded infographic, stock-photo look, arrows pointing nowhere

### Medical `medical`
- Look: medical, 3D animation
- Signature move: Organ context to molecule
- What makes it this style: clear tissue, one pathway lit
- Recipe: `medical` (model). Story: `how`
- Negative: gore, cartoon, plastic everything, random neon, floating props, wrong anatomy, floating debris, toy look unless named, garbled labels, extra parts, sparkling magic, decorative icons with no meaning, wrong mechanism, fake data, unreadable labels, crowded infographic, stock-photo look, arrows pointing nowhere

### Engineering simulation `engineering-simulation`
- Look: finite element simulation frame, grey 3D part with visible mesh triangles, stress colour map from blue through green to red at the peak, colour scale bar on the side, plain dark background
- Signature move: Stress peak grows
- What makes it this style: stress colours, mesh, slow load
- Recipe: `simulation` (code). Story: `experiment`
- Negative: story, faces, plastic everything, random neon, floating props, wrong equations, random symbols, decorative grid, lens flare, colours without a legend, decorative icons with no meaning, wrong mechanism, fake data, unreadable labels, crowded infographic, stock-photo look, arrows pointing nowhere

### Digital twin `digital-twin`
- Look: digital twin frame, 3D city or plant model in translucent white and cyan, live data layers floating as panels, glowing grid floor, sensor dots pulsing, dark navy background, matching real site photo inset
- Signature move: Live model mirrors site
- What makes it this style: city twin, live layers, grid
- Recipe: `simulation` (code). Story: `forecast`
- Negative: paint, people, plastic everything, random neon, floating props, wrong equations, random symbols, decorative grid, lens flare, colours without a legend, decorative icons with no meaning, wrong mechanism, fake data, unreadable labels, crowded infographic, stock-photo look, arrows pointing nowhere

### Size line-up `size-line-up`
- Look: size comparison line-up frame, objects or creatures standing in a row from small to huge, a human figure at the left as a ruler, flat ground line, pale sky gradient, small height labels
- Signature move: Person stays ruler
- What makes it this style: row grows, camera passes feet
- Recipe: `sizes` (code). Story: `scale`
- Negative: story, gore, plastic everything, random neon, floating props, cheated scale, different horizons, crowded text, scale cheats, decorative icons with no meaning, wrong mechanism, fake data, unreadable labels, crowded infographic, stock-photo look, arrows pointing nowhere

### Soft clay 3D `soft-clay-3d`
- Look: soft clay 3D render frame, puffy matte rounded shapes in pastel pink, mint, butter yellow and lilac, smooth fingerprint-free surface, soft studio light with gentle shadows, a rounded object mid-squash
- Signature move: Rounded object squashes
- What makes it this style: puffy matte, pastel, fingerprint-free
- Recipe: `toon3d` (model). Story: `solve`
- Negative: grit, edge, plastic everything, random neon, floating props, uncanny skin, dead eyes, existing characters, noisy background, harsh shadow, realistic skin, motion blur on toys, decorative icons with no meaning, wrong mechanism, fake data, unreadable labels, crowded infographic, stock-photo look, arrows pointing nowhere

### Hologram `hologram`
- Look: holographic frame, translucent blue wireframe object floating above a projector disc, scanlines and flicker, glowing cyan edges, dark room, faint data rings orbiting, light layers opening apart
- Signature move: Light layer opens
- What makes it this style: blue lines, scan flicker, float
- Recipe: `hud` (code). Story: `teardown`
- Negative: solid, daylight, plastic everything, random neon, floating props, real brands, lorem ipsum, broken windows, random icons, tiny text, modern parts in old screens, meaningless numbers, full-screen clutter, decorative icons with no meaning, wrong mechanism, fake data, unreadable labels, crowded infographic, stock-photo look, arrows pointing nowhere

### 2D characters in 3D `2d-characters-in-3d`
- Signature move: Flat card turns in deep town
- What makes it this style: flat cast, painted 3D world, depth blur
- Recipe: `toon3d` (model). Story: `parable`
- Negative: 3d faces, plastic everything, random neon, floating props, uncanny skin, dead eyes, existing characters, noisy background, harsh shadow, realistic skin, motion blur on toys, decorative icons with no meaning, wrong mechanism, fake data, unreadable labels, crowded infographic, stock-photo look, arrows pointing nowhere

## Looks: Physical models

Group rules. Palette: real tabletop light with soft shadow, natural material colours. Staging: handmade model at eye level or slightly above, hand or tool for scale. Details that prove it: glue, cut edges, pencil marks, real gravity. Keep out: CGI shine, perfect edges, no contact shadows.

### Tabletop demo `tabletop-demo`
- Look: top-down tabletop demonstration frame, white or wood table, real hands moving simple objects, clear glass of dyed blue or red water, even overhead softbox light, a few labelled cards
- Signature move: Hands change one part
- What makes it this style: top-down table, hands, dyed water
- Recipe: `bench` (model). Story: `demo`
- Negative: cg, crowd, cgi shine, perfect edges, no contact shadows, impossible liquid, melted tools, fused fingers, fake labels, floating parts, plastic look, morphing tools, extra fingers, decorative icons with no meaning, wrong mechanism, fake data, unreadable labels, crowded infographic, stock-photo look, arrows pointing nowhere

### Miniatures `miniatures`
- Look: miniatures
- Signature move: Tiny flow loops
- What makes it this style: tilt blur, tiny people, glue edge
- Recipe: `miniature` (model). Story: `system`
- Negative: full scale, cgi shine, perfect edges, no contact shadows, cg smoothness, human scale depth of field, perfect symmetry, melted edges, floating pieces, human-scale physics, decorative icons with no meaning, wrong mechanism, fake data, unreadable labels, crowded infographic, stock-photo look, arrows pointing nowhere

### Dioramas `dioramas`
- Look: miniature diorama frame, layered boxed scene with cut-out figures and painted backdrop, small warm light inside the box, shallow depth of field, cardboard and plaster textures, frozen moment
- Signature move: Light reveals frozen acts
- What makes it this style: boxed layers, inside light
- Recipe: `miniature` (model). Story: `reenact`
- Negative: open set, cgi shine, perfect edges, no contact shadows, cg smoothness, human scale depth of field, perfect symmetry, melted edges, floating pieces, human-scale physics, decorative icons with no meaning, wrong mechanism, fake data, unreadable labels, crowded infographic, stock-photo look, arrows pointing nowhere

### Toys `toys`
- Look: toy-based frame, plastic play figures, blocks and toy vehicles standing in for real things, oversized human fingers entering frame, bright primary colours, tabletop, soft daylight, macro lens
- Signature move: Toy substitutes process
- What makes it this style: plastic play, big fingers
- Recipe: `toys` (model). Story: `analogy`
- Negative: realism, brand, cgi shine, perfect edges, no contact shadows, cg smoothness, human scale depth of field, perfect symmetry, melted edges, floating pieces, bending plastic, soft faces, decorative icons with no meaning, wrong mechanism, fake data, unreadable labels, crowded infographic, stock-photo look, arrows pointing nowhere

### Bricks `bricks`
- Look: bricks, toy bricks
- Signature move: Structure rebuilds each step
- What makes it this style: studs, snap, small pose
- Recipe: `toys` (model). Story: `process`
- Negative: real brand, smooth, cgi shine, perfect edges, no contact shadows, cg smoothness, human scale depth of field, perfect symmetry, melted edges, floating pieces, bending plastic, soft faces, decorative icons with no meaning, wrong mechanism, fake data, unreadable labels, crowded infographic, stock-photo look, arrows pointing nowhere

### Puppets `puppets`
- Look: felt puppet frame, two hand puppets with wide hinged mouths and rod arms, fuzzy felt and fleece texture, simple painted backdrop, warm stage light, puppets turned toward each other mid-argument
- Signature move: Two heads argue
- What makes it this style: felt mouth, rod arm, sway
- Recipe: `puppet` (model). Story: `debate`
- Negative: cg, known puppet, cgi shine, perfect edges, no contact shadows, clean digital cut-outs, 3d shading, method hidden, extra text, walking legs on hand puppets, human blinking, decorative icons with no meaning, wrong mechanism, fake data, unreadable labels, crowded infographic, stock-photo look, arrows pointing nowhere

### Practical optics `practical-optics`
- Look: practical optics, prism
- Signature move: Beam bends in smoke
- What makes it this style: beam splits, dark room, haze
- Recipe: `bench` (model). Story: `demo`
- Negative: cg glow, cgi shine, perfect edges, no contact shadows, impossible liquid, melted tools, fused fingers, fake labels, floating parts, plastic look, morphing tools, extra fingers, decorative icons with no meaning, wrong mechanism, fake data, unreadable labels, crowded infographic, stock-photo look, arrows pointing nowhere

### Macro objects `macro-objects`
- Look: extreme macro frame, fibres, dust and surface texture of an everyday object filling the view, very shallow depth of field with soft blurred edges, raking light, the texture reading like a landscape
- Signature move: Texture becomes place
- What makes it this style: fibre and dust, shallow edge
- Recipe: `macro` (model). Story: `hidden`
- Negative: wide, cgi shine, perfect edges, no contact shadows, impossible liquid, melted tools, fused fingers, fake labels, floating parts, plastic look, plastic texture, all in focus, decorative icons with no meaning, wrong mechanism, fake data, unreadable labels, crowded infographic, stock-photo look, arrows pointing nowhere

## Looks: Tactile stop-motion

Group rules. Palette: warm key lamp and cool fill, saturated handmade colours. Staging: small set with foreground, puppet and backdrop, shallow focus. Details that prove it: fingerprints, fibres, seams, tiny scale mismatches. Keep out: smooth CGI, motion blur, human skin.

### Clay `clay`
- Look: Clay, stop-motion
- Signature move: Clay changes state
- What makes it this style: thumbprints, jump on twos
- Recipe: `clay` (model). Story: `analogy`
- Negative: smooth cg, smooth cgi, motion blur, human skin, cg smoothness, human scale depth of field, perfect symmetry, melted edges, floating pieces, glossy cg, decorative icons with no meaning, wrong mechanism, fake data, unreadable labels, crowded infographic, stock-photo look, arrows pointing nowhere

### Paper `paper`
- Look: paper, stop-motion
- Signature move: Fold is step
- What makes it this style: fold, shadow, small jitter
- Recipe: `papercut` (code). Story: `process`
- Negative: paint, 3d, smooth cgi, motion blur, human skin, smooth vector look, shadows in different directions, crowded scraps, digital glow, glossy 3d, floating shadows, decorative icons with no meaning, wrong mechanism, fake data, unreadable labels, crowded infographic, stock-photo look, arrows pointing nowhere

### Felt `felt`
- Look: felt, stop-motion
- Signature move: Fabric pieces make setting
- What makes it this style: fuzz edge, stitch, soft
- Recipe: `fiber` (model). Story: `parable`
- Negative: gloss, smooth cgi, motion blur, human skin, cg smoothness, human scale depth of field, perfect symmetry, melted edges, floating pieces, plastic smoothness, realistic water, decorative icons with no meaning, wrong mechanism, fake data, unreadable labels, crowded infographic, stock-photo look, arrows pointing nowhere

### Wool `wool`
- Look: wool, stop-motion
- Signature move: One yarn links all
- What makes it this style: yarn fibre, loose end
- Recipe: `fiber` (model). Story: `chain`
- Negative: hard, smooth cgi, motion blur, human skin, cg smoothness, human scale depth of field, perfect symmetry, melted edges, floating pieces, plastic smoothness, realistic water, decorative icons with no meaning, wrong mechanism, fake data, unreadable labels, crowded infographic, stock-photo look, arrows pointing nowhere

### Food `food`
- Look: food, stop-motion
- Signature move: Ingredients become chart
- What makes it this style: crumbs, real food moves
- Recipe: `stopobj` (model). Story: `analogy`
- Negative: cg, waste gross, smooth cgi, motion blur, human skin, cg smoothness, human scale depth of field, perfect symmetry, melted edges, floating pieces, floating, objects changing shape, decorative icons with no meaning, wrong mechanism, fake data, unreadable labels, crowded infographic, stock-photo look, arrows pointing nowhere

### Cardboard `cardboard`
- Look: cardboard stop-motion frame, corrugated brown cardboard machines and figures, visible flute edges, masking tape joints and folded flaps, warm desk light, hand-cut imperfections, marker labels
- Signature move: Box machine folds up
- What makes it this style: corrugate, tape, flap
- Recipe: `stopobj` (model). Story: `challenge`
- Negative: gloss, smooth cgi, motion blur, human skin, cg smoothness, human scale depth of field, perfect symmetry, melted edges, floating pieces, floating, objects changing shape, decorative icons with no meaning, wrong mechanism, fake data, unreadable labels, crowded infographic, stock-photo look, arrows pointing nowhere

### Objects `objects`
- Look: objects, stop-motion
- Signature move: Objects take roles
- What makes it this style: pegs and keys walk
- Recipe: `stopobj` (model). Story: `every`
- Negative: hands seen, cg, smooth cgi, motion blur, human skin, cg smoothness, human scale depth of field, perfect symmetry, melted edges, floating pieces, floating, objects changing shape, decorative icons with no meaning, wrong mechanism, fake data, unreadable labels, crowded infographic, stock-photo look, arrows pointing nowhere

### Sticky notes `sticky-notes`
- Look: sticky notes, stop-motion
- Signature move: Notes swarm into loop
- What makes it this style: squares flip, grid picture
- Recipe: `stopobj` (model). Story: `system`
- Negative: fades, smooth cgi, motion blur, human skin, cg smoothness, human scale depth of field, perfect symmetry, melted edges, floating pieces, floating, objects changing shape, decorative icons with no meaning, wrong mechanism, fake data, unreadable labels, crowded infographic, stock-photo look, arrows pointing nowhere

### Sand `sand`
- Look: sand, animation
- Signature move: Image grows from sweep
- What makes it this style: grain slides on lit glass
- Recipe: `sand` (model). Story: `origin`
- Negative: sculpted sand, smooth cgi, motion blur, human skin, clean digital cut-outs, 3d shading, method hidden, extra text, cuts, clean edges, decorative icons with no meaning, wrong mechanism, fake data, unreadable labels, crowded infographic, stock-photo look, arrows pointing nowhere

### Hand-assembled collage `hand-assembled-collage`
- Look: hand-assembled collage frame, real hands placing paper scraps, photos and documents on a table, glue shine catching light, top-down camera, mixed paper textures, warm overhead lamp
- Editing: Creative and handmade
- Signature move: Hands place evidence
- What makes it this style: hands place scraps, glue shine
- Recipe: `collage` (code). Story: `bio`
- Negative: digital cut, smooth cgi, motion blur, human skin, smooth vector look, shadows in different directions, crowded scraps, digital glow, smooth floating, clean vector edges, every piece moving, decorative icons with no meaning, wrong mechanism, fake data, unreadable labels, crowded infographic, stock-photo look, arrows pointing nowhere

## Looks: Screen-based

Group rules. Palette: dark or light interface colours with one active accent, screen glow. Staging: one window or tool in use, cursor or hand showing the action. Details that prove it: simple blocks for text, clear state change, real interface spacing. Keep out: fake readable text, brand interfaces, ten windows.

### Screencast `screencast`
- Look: screen recording frame, desktop software interface at full resolution, large visible cursor, zoomed-in crop on a button about to be clicked, highlight ring around the cursor, clean flat UI colours
- Signature move: Cursor causes result
- What makes it this style: cursor leads, zoom to click
- Recipe: `screen` (code). Story: `tutorial`
- Negative: host wall, film, fake readable text, brand interfaces, ten windows, real brands, lorem ipsum, broken windows, random icons, tiny text, modern parts in old screens, real logos, robot cursor, decorative icons with no meaning, wrong mechanism, fake data, unreadable labels, crowded infographic, stock-photo look, arrows pointing nowhere

### Live coding `live-coding`
- Look: code editor frame, dark theme with syntax-highlighted code in a mono font, blinking cursor mid-line, a red error message panel below, live preview window beside the editor showing the result
- Signature move: Code changes picture
- What makes it this style: typing, error, fix, run
- Recipe: `screen` (code). Story: `challenge`
- Negative: fake code rain, fake readable text, brand interfaces, ten windows, real brands, lorem ipsum, broken windows, random icons, tiny text, modern parts in old screens, real logos, robot cursor, decorative icons with no meaning, wrong mechanism, fake data, unreadable labels, crowded infographic, stock-photo look, arrows pointing nowhere

### Screenlife `screenlife`
- Look: screenlife frame, the whole image is a computer desktop, overlapping browser, chat and video call windows, notifications sliding in, an empty chat input, cursor moving between windows
- Editing: Documentary and video essay
- Signature move: Story only through windows
- What makes it this style: windows tell plot, chat blank
- Recipe: `screen` (code). Story: `mystery`
- Negative: real apps, camera, fake readable text, brand interfaces, ten windows, real brands, lorem ipsum, broken windows, random icons, tiny text, modern parts in old screens, real logos, robot cursor, decorative icons with no meaning, wrong mechanism, fake data, unreadable labels, crowded infographic, stock-photo look, arrows pointing nowhere

### Annotated websites `annotated-websites`
- Look: annotated web page frame, real-looking site scrolled mid-page, bright red rectangle around one element, hand-drawn arrow and short note, rest of page dimmed slightly, browser chrome at top
- Signature move: Page marks isolate trick
- What makes it this style: scroll, box, arrow note
- Recipe: `document` (code). Story: `claims`
- Negative: real site, host, fake readable text, brand interfaces, ten windows, fake seals, gibberish paragraphs, floating paper, perfect clean edges, real private data, invented quotes, unreadable scroll, fake stamps, decorative icons with no meaning, wrong mechanism, fake data, unreadable labels, crowded infographic, stock-photo look, arrows pointing nowhere

### Terminal `terminal`
- Look: command-line terminal frame, black window with green or white mono text, blinking block cursor after a prompt, lines of command output, window title bar at top, no other graphics
- Signature move: Command reveals state
- What makes it this style: green prompt, cursor, output blank
- Recipe: `screen` (code). Story: `process`
- Negative: readable secrets, gui, fake readable text, brand interfaces, ten windows, real brands, lorem ipsum, broken windows, random icons, tiny text, modern parts in old screens, real logos, robot cursor, decorative icons with no meaning, wrong mechanism, fake data, unreadable labels, crowded infographic, stock-photo look, arrows pointing nowhere

### App flythrough `app-flythrough`
- Look: app flythrough
- Signature move: Camera enters screen layers
- What makes it this style: screens fly in depth, tap ripple
- Recipe: `interface` (code). Story: `demo`
- Negative: real app, texture, fake readable text, brand interfaces, ten windows, real brands, lorem ipsum, broken windows, random icons, tiny text, modern parts in old screens, motion without a trigger, decorative icons with no meaning, wrong mechanism, fake data, unreadable labels, crowded infographic, stock-photo look, arrows pointing nowhere

### Spreadsheet `spreadsheet`
- Look: spreadsheet frame, grid of cells with column letters and row numbers, numbers filling cells, one outlier cell glowing yellow, a small bar chart snapping beside the data, plain white UI
- Signature move: Cells calculate, outlier glows
- What makes it this style: cells fill, chart snaps
- Recipe: `screen` (code). Story: `money`
- Negative: drama, film, fake readable text, brand interfaces, ten windows, real brands, lorem ipsum, broken windows, random icons, tiny text, modern parts in old screens, real logos, robot cursor, decorative icons with no meaning, wrong mechanism, fake data, unreadable labels, crowded infographic, stock-photo look, arrows pointing nowhere

### Fake desktop `fake-desktop`
- Look: retro desktop interface frame, late 1990s or 2000s operating system look, teal or blue wallpaper, cascading grey windows, folder icons and file names, pixel cursor, low-resolution system font
- Signature move: Files reveal person
- What makes it this style: old desktop, windows cascade
- Recipe: `retroui` (code). Story: `mystery`
- Negative: real brand, modern, fake readable text, brand interfaces, ten windows, lorem ipsum, broken windows, random icons, tiny text, modern parts in old screens, modern icons, smooth cards, decorative icons with no meaning, wrong mechanism, fake data, unreadable labels, crowded infographic, stock-photo look, arrows pointing nowhere

## Looks: Mathematical

Group rules. Palette: black, white or deep blue ground with meaning-coded colours. Staging: one figure, transformation or proof in exact geometry. Details that prove it: even grid, smooth exact curves, matching colour for matching quantity. Keep out: chalk cliches, nonsense formulas, glow.

### Geometry proofs `geometry-proofs`
- Look: geometry proof frame, precise black or white lines on a plain board, compass arcs, angle marks and tick marks for equal sides, shaded triangles and squares rearranging, clean labels A, B, C
- Signature move: Areas rearrange
- What makes it this style: lines construct, angle marks, exact
- Recipe: `math` (code). Story: `why`
- Negative: wobble, photo, chalk cliches, nonsense formulas, glow, wrong equations, random symbols, decorative grid, lens flare, steps skipped, colours swapped, decorative icons with no meaning, wrong mechanism, fake data, unreadable labels, crowded infographic, stock-photo look, arrows pointing nowhere

### Oscilloscope `oscilloscope`
- Look: oscilloscope screen frame, bright green phosphor trace on a black screen, square graticule grid with fine divisions, slight glow and bloom, metal bezel with knobs at the edges
- Signature move: Beam traces sound shape
- What makes it this style: green trace, hum, graticule
- Recipe: `generative` (code). Story: `how`
- Negative: bars, colour, chalk cliches, nonsense formulas, glow, random noise, many effects, extra text, photorealistic scenery, muddy blur, random colour change, more than one rule, decorative icons with no meaning, wrong mechanism, fake data, unreadable labels, crowded infographic, stock-photo look, arrows pointing nowhere

### Algorithm visualization `algorithm-visualization`
- Look: algorithm visualization frame, row of vertical bars or a node graph on dark background, two elements highlighted in orange being compared, others grey, step counter in the corner
- Signature move: Current compare glows
- What makes it this style: bars swap, node light, step
- Recipe: `algo` (code). Story: `how`
- Negative: faces, photo, chalk cliches, nonsense formulas, glow, wrong equations, random symbols, decorative grid, lens flare, faked results, random jitter, decorative icons with no meaning, wrong mechanism, fake data, unreadable labels, crowded infographic, stock-photo look, arrows pointing nowhere

### Agent simulation `agent-simulation`
- Look: agent simulation frame, hundreds of small coloured dots moving on a dark field, faint trails, clusters forming by a simple rule, small line chart of counts in a corner
- Signature move: Crowd rule emerges
- What makes it this style: dots follow rule, count curve
- Recipe: `algo` (code). Story: `sim`
- Negative: heroes, film, chalk cliches, nonsense formulas, glow, wrong equations, random symbols, decorative grid, lens flare, faked results, random jitter, decorative icons with no meaning, wrong mechanism, fake data, unreadable labels, crowded infographic, stock-photo look, arrows pointing nowhere

### Generative art `generative-art`
- Look: generative art frame, thin seeded lines and curves growing from a point across a plain off-white or black canvas, limited palette of two or three inks, flow-field patterns, precise and organic
- Signature move: Seed grows idea
- What makes it this style: seeded lines, slow growth
- Recipe: `generative` (code). Story: `thought`
- Negative: literal scene, chalk cliches, nonsense formulas, glow, random noise, many effects, extra text, photorealistic scenery, muddy blur, random colour change, more than one rule, decorative icons with no meaning, wrong mechanism, fake data, unreadable labels, crowded infographic, stock-photo look, arrows pointing nowhere

## Looks: Performance

Group rules. Palette: stage or room light, costume colour against a darker ground. Staging: performer or puppet full body, gesture tells the idea, audience side clear. Details that prove it: fabric, makeup, stage marks, hand position. Keep out: celebrity likeness, concert smoke everywhere, blurred hands.

### Sketch `sketch`
- Look: Sketch, comedy sketch scene
- Signature move: Wrong rule escalates
- What makes it this style: two-person timing, plain set
- Recipe: `sketch` (model). Story: `comedy`
- Negative: effects, solemn, celebrity likeness, concert smoke everywhere, blurred hands, generic costume, mixed culture, modern prop, distorted hands, caricature of a people, wide laugh acting, decorative icons with no meaning, wrong mechanism, fake data, unreadable labels, crowded infographic, stock-photo look, arrows pointing nowhere

### Reenactment `reenactment-2`
- Look: historical reenactment frame, actors in accurate period costume and props, restrained natural window or candle light, muted earth tones, shallow depth of field, faces partly in shadow
- Signature move: Choices replay
- What makes it this style: period kit, restrained light
- Recipe: `cinema` (model). Story: `reenact`
- Negative: gore, modern, celebrity likeness, concert smoke everywhere, blurred hands, poster collage, random lens flare, modern props in period scenes, plastic faces, cluttered frame, drone or orbit in every shot, constant slow motion, decorative icons with no meaning, wrong mechanism, fake data, unreadable labels, crowded infographic, stock-photo look, arrows pointing nowhere

### Role-play `role-play`
- Look: role-play frame, two empty chairs facing each other on a plain set, large printed role cards on the seats, a single presenter moving between them, soft even studio light, neutral backdrop
- Signature move: Roles switch
- What makes it this style: cards, two chairs, switch
- Recipe: `sketch` (model). Story: `practice`
- Negative: spectacle, cg, celebrity likeness, concert smoke everywhere, blurred hands, generic costume, mixed culture, modern prop, distorted hands, caricature of a people, wide laugh acting, decorative icons with no meaning, wrong mechanism, fake data, unreadable labels, crowded infographic, stock-photo look, arrows pointing nowhere

### Puppetry `puppetry`
- Look: puppet theatre frame, rod puppets with wide mouths in a painted wooden booth, visible rods and strings, small stage curtain, warm footlights, painted flat backdrop
- Signature move: Strings show control
- What makes it this style: rod hands, booth, wide mouth
- Recipe: `puppet` (model). Story: `parable`
- Negative: cg, known puppet, celebrity likeness, concert smoke everywhere, blurred hands, clean digital cut-outs, 3d shading, method hidden, extra text, walking legs on hand puppets, human blinking, decorative icons with no meaning, wrong mechanism, fake data, unreadable labels, crowded infographic, stock-photo look, arrows pointing nowhere

### Musical explainer `musical-explainer`
- Look: musical explainer
- Signature move: Chorus repeats fact
- What makes it this style: verse beat, set change, chorus gesture
- Recipe: `performance` (model). Story: `music`
- Negative: flat talk, celebrity likeness, concert smoke everywhere, blurred hands, generic costume, mixed culture, modern prop, distorted hands, caricature of a people, modern dance moves, random costumes, decorative icons with no meaning, wrong mechanism, fake data, unreadable labels, crowded infographic, stock-photo look, arrows pointing nowhere

### Spoken word `spoken-word`
- Look: spoken word frame, a single performer in a dark room lit by one hard spotlight, deep shadows, large kinetic words appearing beside them in white serif or sans, black background
- Signature move: Breath controls type
- What makes it this style: one voice, one light, pause
- Recipe: `kinetic` (code). Story: `essay`
- Negative: text, celebrity likeness, concert smoke everywhere, blurred hands, misspelled letters, many fonts, decorative clutter, warped text, drop shadow, random bounces, more than 7 words at once, decorative icons with no meaning, wrong mechanism, fake data, unreadable labels, crowded infographic, stock-photo look, arrows pointing nowhere

## Looks: Found footage and remix

Group rules. Palette: the mixed colour of old sources, tube or projector light. Staging: two or three fragments cut together around one subject. Details that prove it: scratches, sprocket holes, scan lines, mismatched grain. Keep out: famous footage copied, random glitch, clean edges.

### Supercuts `supercuts`
- Look: Supercuts, grid of clips
- Editing: Fan and music edits
- Signature move: Repetition proves pattern
- What makes it this style: tile grid, matched action
- Recipe: `edit` (edit). Story: `data`
- Negative: real celebrity, single clip, famous footage copied, random glitch, clean edges, all effects at once, real logo, unreadable caption, random effects, decorative icons with no meaning, wrong mechanism, fake data, unreadable labels, crowded infographic, stock-photo look, arrows pointing nowhere

### Split screens `split-screens`
- Look: split-screen frame, the image divided down the middle into two synced shots of matching actions, thin white divider line, matched framing and eye lines, small labels at top
- Camera: Shape of frame
- Editing: Film editing methods
- Signature move: Actions stay synced
- What makes it this style: two frames in sync
- Recipe: `credits` (edit). Story: `compare`
- Negative: unequal time, famous footage copied, random glitch, clean edges, all effects at once, real logo, unreadable caption, rights-unclear clips, unmarked recreation, decorative icons with no meaning, wrong mechanism, fake data, unreadable labels, crowded infographic, stock-photo look, arrows pointing nowhere

### Side-by-side replays `side-by-side-replays`
- Look: side-by-side replay frame, the same moment shown twice in two panels, a coloured box highlighting the key difference, timecode in each panel, thin border between panels
- Signature move: Same action aligned
- What makes it this style: same moment twice, box
- Recipe: `credits` (edit). Story: `scene`
- Negative: slow fade, famous footage copied, random glitch, clean edges, all effects at once, real logo, unreadable caption, rights-unclear clips, unmarked recreation, decorative icons with no meaning, wrong mechanism, fake data, unreadable labels, crowded infographic, stock-photo look, arrows pointing nowhere

### Annotations `annotations`
- Look: annotations, marks drawn on footage
- Signature move: Circle stops point
- What makes it this style: drawn circle follows subject
- Recipe: `credits` (edit). Story: `scene`
- Negative: static text, famous footage copied, random glitch, clean edges, all effects at once, real logo, unreadable caption, rights-unclear clips, unmarked recreation, decorative icons with no meaning, wrong mechanism, fake data, unreadable labels, crowded infographic, stock-photo look, arrows pointing nowhere

### Meme montage `meme-montage`
- Look: meme montage frame, low-resolution video still with bold white Impact-style caption area left empty, compressed jpeg look, hard cut energy, cropped reaction shot, black bars
- Editing: Comedy and memes
- Signature move: Formats answer claims
- What makes it this style: clip, caption blank, hard cut
- Recipe: `memeclip` (edit). Story: `myth`
- Negative: real persons, solemn, famous footage copied, random glitch, clean edges, all effects at once, real logo, unreadable caption, decorative icons with no meaning, wrong mechanism, fake data, unreadable labels, crowded infographic, stock-photo look, arrows pointing nowhere

## Looks: Unusual-scale observation

Group rules. Palette: dark or bright field with true micro or cosmic colour, rim light. Staging: one tiny or vast thing filling the frame, scale cue included. Details that prove it: surface structure, depth falloff, focus plane. Keep out: sci-fi glow, wrong texture, no scale.

### Microscope `microscope`
- Look: microscope view frame, circular bright field surrounded by black, stained cells in pink and purple, slight drift and soft focus at the edges, scale bar in a corner
- Camera: Point of view and device
- Signature move: Objective changes
- What makes it this style: round field, drift, stain
- Recipe: `micro` (model). Story: `observe`
- Negative: labels, wide, sci-fi glow, wrong texture, no scale, impossible liquid, melted tools, fused fingers, floating parts, plastic look, cartoon faces, fast swimming, decorative icons with no meaning, wrong mechanism, fake data, unreadable labels, crowded infographic, stock-photo look, arrows pointing nowhere

### Macro `macro`
- Look: macro observation frame, extremely shallow focus on a small surface, fine texture of a leaf, insect or material, soft creamy blurred background, natural side light
- Camera: Lenses
- Signature move: Focus reveals cause
- What makes it this style: shallow focus, texture
- Recipe: `macro` (model). Story: `hidden`
- Negative: wide, cg, sci-fi glow, wrong texture, no scale, impossible liquid, melted tools, fused fingers, fake labels, floating parts, plastic look, plastic texture, all in focus, decorative icons with no meaning, wrong mechanism, fake data, unreadable labels, crowded infographic, stock-photo look, arrows pointing nowhere

### High-speed `high-speed`
- Look: high-speed, splash
- Camera: Focus, shutter and speed
- Signature move: Normal then slow
- What makes it this style: frozen drop, black backdrop
- Recipe: `highspeed` (model). Story: `demo`
- Negative: normal speed, sci-fi glow, wrong texture, no scale, impossible liquid, melted tools, fused fingers, fake labels, floating parts, plastic look, morphing debris, reversed gravity, decorative icons with no meaning, wrong mechanism, fake data, unreadable labels, crowded infographic, stock-photo look, arrows pointing nowhere

### Time-lapse `time-lapse`
- Look: fixed-camera time-lapse frame, landmark locked in the same position, sky streaked with motion-blurred clouds, light shifting from day to dusk, trailing car lights below
- Camera: Focus, shutter and speed
- Editing: Sport, travel and commercial
- Signature move: Same landmark
- What makes it this style: fixed frame, light races
- Recipe: `timelapse` (model). Story: `process`
- Negative: pan, talk, sci-fi glow, wrong texture, no scale, fake blur, double limbs, hdr halo, oversaturation, composite edges, subject teleporting, flicker, decorative icons with no meaning, wrong mechanism, fake data, unreadable labels, crowded infographic, stock-photo look, arrows pointing nowhere

### Thermal `thermal`
- Look: thermal camera frame, false-colour heat palette from black through purple and orange to white-yellow, soft glowing body shapes, no surface detail, small temperature scale bar
- Camera: Point of view and device
- Signature move: Hidden heat appears
- What makes it this style: heat palette, soft body
- Recipe: `sensor` (code). Story: `reveal`
- Negative: normal light, faces id, sci-fi glow, wrong texture, no scale, random rainbow, decorative glow, ordinary photo with a tint, film grain on clean data, decorative icons with no meaning, wrong mechanism, fake data, unreadable labels, crowded infographic, stock-photo look, arrows pointing nowhere

### X-ray `x-ray`
- Look: X-ray frame, black background with clear white and blue-grey translucent bone-like inner parts, dense areas brightest, soft edges, faint film label in a corner
- Signature move: Density reveals inside
- What makes it this style: clear white bone-like parts, dark
- Recipe: `sensor` (code). Story: `teardown`
- Negative: gore, colour, sci-fi glow, wrong texture, no scale, random rainbow, decorative glow, ordinary photo with a tint, film grain on clean data, decorative icons with no meaning, wrong mechanism, fake data, unreadable labels, crowded infographic, stock-photo look, arrows pointing nowhere

### LiDAR `lidar`
- Look: LiDAR frame, dense point cloud of a landscape on black, points coloured by height from blue to red, gaps where data is missing, sweep line, trees stripped to bare ground
- Signature move: Points strip canopy
- What makes it this style: point sweep, gaps, night
- Recipe: `sensor` (code). Story: `reveal`
- Negative: solid, texture, sci-fi glow, wrong texture, no scale, random rainbow, decorative glow, ordinary photo with a tint, film grain on clean data, decorative icons with no meaning, wrong mechanism, fake data, unreadable labels, crowded infographic, stock-photo look, arrows pointing nowhere

### Radar `radar`
- Look: radar screen frame, round dark green display with range rings and bearing marks, bright sweep line with fading afterglow, small echo blips, faint grid
- Signature move: Sweep updates threat
- What makes it this style: sweep line, echoes, dark
- Recipe: `sensor` (code). Story: `minute`
- Negative: photo, people, sci-fi glow, wrong texture, no scale, random rainbow, decorative glow, ordinary photo with a tint, film grain on clean data, decorative icons with no meaning, wrong mechanism, fake data, unreadable labels, crowded infographic, stock-photo look, arrows pointing nowhere

### Satellite `satellite`
- Look: satellite image frame, straight top-down view of land, fields, roads and rivers in natural colour, thin white box around one area, date label, two seasons side by side
- Camera: Moves: crane, drone and aerial
- Signature move: Same place, two years
- What makes it this style: top view, seasons, box
- Recipe: `mapfly` (code). Story: `compare`
- Negative: cartoon, tilt, sci-fi glow, wrong texture, no scale, wrong coastlines, invented countries, garbled names, crowded labels, tilted text, endless spinning globe, decorative icons with no meaning, wrong mechanism, fake data, unreadable labels, crowded infographic, stock-photo look, arrows pointing nowhere

## Looks: Game-like

Group rules. Palette: fixed game palette, flat or pixel light. Staging: level, board or map view with player, goal and obstacle visible. Details that prove it: tiles, counters, health or score shapes, consistent grid. Keep out: known game characters, unreadable HUD, mixed resolutions.

### Game-engine scenes `game-engine-scenes`
- Look: game-engine scenes
- Signature move: Camera replays rule
- What makes it this style: engine light, idle loop, free camera
- Recipe: `gameplay` (model). Story: `sim`
- Negative: known game, film, known game characters, unreadable hud, mixed resolutions, film poster, nonsense hud, unreadable numbers, film camera, real game assets, decorative icons with no meaning, wrong mechanism, fake data, unreadable labels, crowded infographic, stock-photo look, arrows pointing nowhere

### HUD `hud`
- Look: head-up display frame, transparent green or cyan target box over the view, meters and gauges with empty readouts, thin glowing lines, crosshair at centre, dark real scene behind
- Editing: Motion graphics
- Signature move: Target value changes
- What makes it this style: target box, meters blank, glow
- Recipe: `hud` (code). Story: `decide`
- Negative: paper, real weapon, known game characters, unreadable hud, mixed resolutions, real brands, lorem ipsum, broken windows, random icons, tiny text, modern parts in old screens, meaningless numbers, full-screen clutter, decorative icons with no meaning, wrong mechanism, fake data, unreadable labels, crowded infographic, stock-photo look, arrows pointing nowhere

### Inventories `inventories`
- Look: inventories, game
- Signature move: Items equip with effect
- What makes it this style: slots, hover, item turn
- Recipe: `gameplay` (model). Story: `compare`
- Negative: realism, brand, known game characters, unreadable hud, mixed resolutions, film poster, nonsense hud, unreadable numbers, film camera, real game assets, decorative icons with no meaning, wrong mechanism, fake data, unreadable labels, crowded infographic, stock-photo look, arrows pointing nowhere

### Strategy maps `strategy-maps`
- Look: strategy maps
- Signature move: Resources choose move
- What makes it this style: hex grid, fog lifts, unit hop
- Recipe: `battlemap` (code). Story: `system`
- Negative: faces, gore, known game characters, unreadable hud, mixed resolutions, wrong coastlines, invented countries, garbled names, crowded labels, tilted text, arrows that never act, units gliding sideways, decorative icons with no meaning, wrong mechanism, fake data, unreadable labels, crowded infographic, stock-photo look, arrows pointing nowhere

### RPG dialogue `rpg-dialogue`
- Look: retro role-playing game dialogue frame, pixel character portrait on the left, bordered text box along the bottom with empty text, two choice options with an arrow cursor
- Signature move: Choice changes reply
- What makes it this style: portrait, text box blank, choice
- Recipe: `pixel` (code). Story: `socratic`
- Negative: known game, film, known game characters, unreadable hud, mixed resolutions, smooth gradients, anti-aliasing, mixed pixel sizes, modern shaders, half pixels, smooth rotation, decorative icons with no meaning, wrong mechanism, fake data, unreadable labels, crowded infographic, stock-photo look, arrows pointing nowhere

## Looks: Retro media

Group rules. Palette: the limited colours of the device, glow or ink of its time. Staging: the subject shown as that machine would show it. Details that prove it: scan lines, paper stock, plastic casing, period spacing. Keep out: modern fonts, clean HD, wrong decade.

### VHS `vhs`
- Look: VHS tape frame, tracking lines across the bottom, chroma bleed with red smearing beyond edges, soft blurry image, washed colours, timestamp area left blank, paused frame jitter
- Editing: Look and era
- Signature move: Tape pauses at truth
- What makes it this style: tracking, chroma bleed, stamp blank
- Recipe: `archive` (edit). Story: `witness`
- Negative: hd, clean, modern fonts, clean hd, wrong decade, modern clothes and objects, hdr, fake sepia overlay, perfect sharpness, passing generated film off as real, decorative icons with no meaning, wrong mechanism, fake data, unreadable labels, crowded infographic, stock-photo look, arrows pointing nowhere

### CRT `crt`
- Look: CRT screen frame, visible horizontal scan lines, curved glass edge with vignette, glowing phosphor colours, slight bloom on bright areas, dark plastic bezel around the image
- Signature move: Phosphor draws state
- What makes it this style: scan lines, curve, phosphor
- Recipe: `retroui` (code). Story: `origin`
- Negative: flat lcd, modern fonts, clean hd, wrong decade, real brands, lorem ipsum, broken windows, random icons, tiny text, modern parts in old screens, modern icons, smooth cards, decorative icons with no meaning, wrong mechanism, fake data, unreadable labels, crowded infographic, stock-photo look, arrows pointing nowhere

### ASCII `ascii`
- Look: ASCII art frame, images built from monospace characters, darker glyphs for shade, green or white text on black, rows of characters forming a machine or face
- Signature move: Characters form machine
- What makes it this style: glyph shade, mono, refresh
- Recipe: `ascii` (code). Story: `process`
- Negative: smooth art, modern fonts, clean hd, wrong decade, smooth gradients, anti-aliasing, mixed pixel sizes, modern shaders, image overlay, mixed fonts, decorative icons with no meaning, wrong mechanism, fake data, unreadable labels, crowded infographic, stock-photo look, arrows pointing nowhere

### Silent film `silent-film`
- Look: silent film frame, black and white with flicker and grain, circular iris vignette closing in, ornate intertitle card with border left empty, actors in period clothes
- Editing: Look and era
- Signature move: Card after visible act
- What makes it this style: iris, card blank, flicker
- Recipe: `silentfilm` (model). Story: `parable`
- Negative: voice, colour, modern fonts, clean hd, wrong decade, poster collage, random lens flare, modern props in period scenes, plastic faces, cluttered frame, dialogue, modern lenses, decorative icons with no meaning, wrong mechanism, fake data, unreadable labels, crowded infographic, stock-photo look, arrows pointing nowhere

### Scratched film `scratched-film`
- Look: damaged film frame, vertical scratches, dust specks and hair across the image, gate weave jump, burnt orange edges, faded colour or black and white, grain
- Signature move: Scratches hit sound
- What makes it this style: dust, gate jump, burn
- Recipe: `abstract` (code). Story: `music`
- Negative: clean, modern fonts, clean hd, wrong decade, random noise, many effects, extra text, photorealistic scenery, muddy blur, story characters, decorative icons with no meaning, wrong mechanism, fake data, unreadable labels, crowded infographic, stock-photo look, arrows pointing nowhere

### Glitch `glitch`
- Look: digital glitch frame, horizontal slices displaced sideways, RGB channel offset, pixel blocks and frozen smears, bright magenta and cyan artefacts, broken image underneath
- Signature move: Corruption hides then reveals
- What makes it this style: slices, offset, freeze
- Recipe: `edit` (edit). Story: `reveal`
- Negative: constant noise, modern fonts, clean hd, wrong decade, all effects at once, real logo, unreadable caption, random effects, decorative icons with no meaning, wrong mechanism, fake data, unreadable labels, crowded infographic, stock-photo look, arrows pointing nowhere

### Surveillance camera `surveillance-camera`
- Look: surveillance camera
- Camera: Point of view and device
- Signature move: Clock and fixed view
- What makes it this style: high wide, low fps, clock blank
- Recipe: `foundfoot` (model). Story: `minute`
- Negative: cinema move, gore, modern fonts, clean hd, wrong decade, posing, beauty retouching, cinematic orange and teal, duplicate people, perfect set, deformed hands, clean coverage, score, decorative icons with no meaning, wrong mechanism, fake data, unreadable labels, crowded infographic, stock-photo look, arrows pointing nowhere

## Looks: Paper and print

Group rules. Palette: paper stock plus 2 to 4 inks, raking light on edges. Staging: layered cut or printed shapes with clear front, middle, back. Details that prove it: fibre, fold, ink edge, misregistration. Keep out: drop-shadow clip art, glossy plastic.

### Cyanotype `cyanotype`
- Look: cyanotype print frame, deep Prussian blue paper with white silhouettes of leaves, ferns and objects, soft exposure edges, watercolour paper texture, brushed edge of the coating
- Signature move: Sun exposes shadow
- What makes it this style: white leaf shape, prussian blue
- Recipe: `print` (code). Story: `origin`
- Negative: other hue, line, drop-shadow clip art, glossy plastic, smooth rgb gradient, many small ideas, false text, photo realism, clean edge where process is rough, clean rgb gradients, smooth tween, decorative icons with no meaning, wrong mechanism, fake data, unreadable labels, crowded infographic, stock-photo look, arrows pointing nowhere

### Letterpress poster `letterpress-poster`
- Look: letterpress poster
- Signature move: Type presses
- What makes it this style: wood type blank, deep press, two inks
- Recipe: `print` (code). Story: `essay`
- Negative: smooth, photo, drop-shadow clip art, glossy plastic, smooth rgb gradient, many small ideas, false text, photo realism, clean edge where process is rough, clean rgb gradients, smooth tween, decorative icons with no meaning, wrong mechanism, fake data, unreadable labels, crowded infographic, stock-photo look, arrows pointing nowhere

### Stickers and receipts `stickers-and-receipts`
- Look: sticker and receipt collage frame, die-cut vinyl stickers with white borders, thermal paper receipts with faded grey print, washi tape, rubber stamp marks, flat lay on a desk
- Signature move: Receipt feeds total
- What makes it this style: die-cut edge, thermal fade
- Recipe: `collage` (code). Story: `money`
- Negative: real store, drop-shadow clip art, glossy plastic, smooth vector look, shadows in different directions, crowded scraps, digital glow, smooth floating, clean vector edges, every piece moving, decorative icons with no meaning, wrong mechanism, fake data, unreadable labels, crowded infographic, stock-photo look, arrows pointing nowhere

### Ransom-note newspaper collage `ransom-note-newspaper-collage`
- Look: ransom-note collage frame, letters cut from different magazines and newspapers, mismatched fonts and colours, pasted on off-white paper, slightly crooked, glue edges, no readable message
- Editing: Creative and handmade
- Signature move: Letters assemble clue
- What makes it this style: mismatched letters blank, paste
- Recipe: `collage` (code). Story: `mystery`
- Negative: one font, drop-shadow clip art, glossy plastic, smooth vector look, shadows in different directions, crowded scraps, digital glow, smooth floating, clean vector edges, every piece moving, decorative icons with no meaning, wrong mechanism, fake data, unreadable labels, crowded infographic, stock-photo look, arrows pointing nowhere

### Engineering tracing overlay `engineering-tracing-overlay`
- Look: tracing paper overlay frame, translucent sheets with black ink drawings layered over each other on a glowing lightbox, masking tape at corners, registration marks, soft backlight
- Signature move: Transparent sheet aligns
- What makes it this style: tracing layers, tape, lightbox
- Recipe: `schematic` (code). Story: `compare`
- Negative: photo, colour, drop-shadow clip art, glossy plastic, perspective drift, floating wrong parts, melted geometry, nonsense text, painterly shading, unlabeled parts, decorative icons with no meaning, wrong mechanism, fake data, unreadable labels, crowded infographic, stock-photo look, arrows pointing nowhere

### Illustrated lab notebook `illustrated-lab-notebook`
- Look: lab notebook frame, square grid paper page, pencil graphs and sketches, taped photos and samples, red pen circles and corrections, highlighter strips, coil binding edge
- Signature move: Result fills page
- What makes it this style: grid page, tape, red pen
- Recipe: `pencil` (code). Story: `experiment`
- Negative: clean ui, drop-shadow clip art, glossy plastic, perfect vector outline, digital airbrush, photo tracing, heavy colour, perfect vector line, shade before line, decorative icons with no meaning, wrong mechanism, fake data, unreadable labels, crowded infographic, stock-photo look, arrows pointing nowhere

### Ballpoint doodle `ballpoint-doodle`
- Look: ballpoint pen doodle frame, blue biro loops and hatching on lined paper, dense margin drawings, pen pressure dents and ink blobs, occasional red pen line
- Signature move: Blue line hatches thought
- What makes it this style: blue pen loops, margin, dents
- Recipe: `pencil` (code). Story: `journey`
- Negative: marker, vector, drop-shadow clip art, glossy plastic, perfect vector outline, digital airbrush, photo tracing, heavy colour, perfect vector line, shade before line, decorative icons with no meaning, wrong mechanism, fake data, unreadable labels, crowded infographic, stock-photo look, arrows pointing nowhere

### Stencil graffiti `stencil-graffiti`
- Look: stencil graffiti frame, spray-painted image on rough concrete wall, soft overspray edges, paint drips, two or three layers of flat colour, black dominant, peeling mask edge
- Signature move: Mask peels message
- What makes it this style: soft spray edge, concrete, drip
- Recipe: `spray` (code). Story: `essay`
- Negative: brush, gang tags, drop-shadow clip art, glossy plastic, smooth rgb gradient, many small ideas, false text, photo realism, clean edge where process is rough, clean vector edges, decorative icons with no meaning, wrong mechanism, fake data, unreadable labels, crowded infographic, stock-photo look, arrows pointing nowhere

## Looks: Thread and beads

Group rules. Palette: fabric ground with 6 to 10 thread or bead colours, soft side light. Staging: simplified subject on the grid, bold silhouette. Details that prove it: individual stitches or beads, tension, backing cloth visible at an edge. Keep out: printed texture, photo detail, smooth gradient.

### Cross-stitch `cross-stitch`
- Look: cross-stitch
- Signature move: Stitches count state
- What makes it this style: x stitches fill row by row
- Recipe: `textile` (code). Story: `process`
- Negative: curves, printed texture, photo detail, smooth gradient, melted joints, printed texture over wrong form, impossible weave, generic ornament, cgi shine, print moving across fixed weave, decorative icons with no meaning, wrong mechanism, fake data, unreadable labels, crowded infographic, stock-photo look, arrows pointing nowhere

### Embroidered patch `embroidered-patch`
- Look: embroidered patch frame, machine-stitched badge on denim, satin stitch fills with sheen, raised merrow border around the edge, thread texture, bold simple symbol
- Signature move: Thread fills symbol
- What makes it this style: merrow edge, satin fill
- Recipe: `textile` (code). Story: `bio`
- Negative: flat sticker, printed texture, photo detail, smooth gradient, melted joints, printed texture over wrong form, impossible weave, generic ornament, cgi shine, print moving across fixed weave, decorative icons with no meaning, wrong mechanism, fake data, unreadable labels, crowded infographic, stock-photo look, arrows pointing nowhere

### Fused beads `fused-beads`
- Look: fused bead art frame, small plastic tube beads on a pegboard grid, half-melted ironed tops, bright primary colours, pixel-like image, a few loose beads beside
- Signature move: Beads click into picture
- What makes it this style: bead tubes, ironed melt
- Recipe: `textile` (code). Story: `every`
- Negative: smooth, printed texture, photo detail, smooth gradient, melted joints, printed texture over wrong form, impossible weave, generic ornament, cgi shine, print moving across fixed weave, decorative icons with no meaning, wrong mechanism, fake data, unreadable labels, crowded infographic, stock-photo look, arrows pointing nowhere

## Looks: Ancient surfaces

Group rules. Palette: mineral earth colours on stone, clay or plaster, low raking light. Staging: flat figures in bands or a single carved scene. Details that prove it: chips, cracks, tool marks, worn pigment. Keep out: clean vector, modern faces, fake letters.

### Petroglyph `petroglyph`
- Look: petroglyph frame, figures pecked into dark desert varnish on red-brown rock, lighter stone showing through dots, animals and spirals, raking sunlight, crumbling rock edges
- Signature move: Peck marks make story
- What makes it this style: pecked rock, varnish dark
- Recipe: `mural` (code). Story: `origin`
- Negative: paint, sacred copy, clean vector, modern faces, fake letters, modern perspective, mixed cultures, fake sacred text, random symbols, plastic shine, modern dress, 3d turns, invented writing, decorative icons with no meaning, wrong mechanism, fake data, unreadable labels, crowded infographic, stock-photo look, arrows pointing nowhere

### Cave painting `cave-painting`
- Look: cave painting frame, red and yellow ochre and charcoal animals on uneven limestone wall, blown hand stencils, flickering orange torchlight, deep shadows in rock hollows
- Signature move: Torch wakes animals
- What makes it this style: torch sway, ochre, hand stencil
- Recipe: `mural` (code). Story: `story`
- Negative: clean line, clean vector, modern faces, fake letters, modern perspective, mixed cultures, fake sacred text, random symbols, plastic shine, modern dress, 3d turns, invented writing, decorative icons with no meaning, wrong mechanism, fake data, unreadable labels, crowded infographic, stock-photo look, arrows pointing nowhere

### Roman mosaic `roman-mosaic`
- Look: Roman mosaic frame, small stone and glass tesserae laid in rows following outlines, grey grout lines, earth reds, ochre, black and cream, patterned border, figure scene
- Signature move: Tiles turn scene
- What makes it this style: stone rows, grout, border
- Recipe: `mosaic` (code). Story: `story`
- Negative: big tiles, clean vector, modern faces, fake letters, modern perspective, mixed cultures, fake sacred text, random symbols, plastic shine, modern dress, sliding image under a fixed tile mask, decorative icons with no meaning, wrong mechanism, fake data, unreadable labels, crowded infographic, stock-photo look, arrows pointing nowhere

### Delft tile `delft-tile`
- Signature move: Blue brush fills tile
- What makes it this style: cobalt on tin white, corner motif
- Recipe: `ceramic` (model). Story: `every`
- Negative: many hues, clean vector, modern faces, fake letters, melted joints, printed texture over wrong form, impossible weave, generic ornament, cgi shine, melting finished ware, decorative icons with no meaning, wrong mechanism, fake data, unreadable labels, crowded infographic, stock-photo look, arrows pointing nowhere

## Looks: Objects and interfaces

Group rules. Palette: product-neutral ground, one active colour, soft box light. Staging: the object or control used as the explanation. Details that prove it: switches, dials, wear, correct hand contact. Keep out: brand marks, floating UI, unreadable labels.

### Vintage instrument panel `vintage-instrument-panel`
- Look: vintage instrument panel frame, brushed aluminium faceplate, round gauges with swinging black needles, glowing amber indicator lamps, bakelite knobs, teak wood sides
- Signature move: Needle follows signal
- What makes it this style: needle swings, lamp, brushed metal
- Recipe: `hud` (code). Story: `how`
- Negative: flat ui, brand marks, floating ui, unreadable labels, real brands, lorem ipsum, broken windows, random icons, tiny text, modern parts in old screens, meaningless numbers, full-screen clutter, decorative icons with no meaning, wrong mechanism, fake data, crowded infographic, stock-photo look, arrows pointing nowhere

### Diffuse glass UI `diffuse-glass-ui`
- Look: frosted glass interface frame, soft blurred gradient background in blue, violet and peach, translucent cards with blurred edges and white borders, subtle shadows, clean sans serif text
- Signature move: Frosted card focuses
- What makes it this style: frost blur, soft gradient
- Recipe: `interface` (code). Story: `demo`
- Negative: opaque, brand marks, floating ui, unreadable labels, real brands, lorem ipsum, broken windows, random icons, tiny text, modern parts in old screens, motion without a trigger, decorative icons with no meaning, wrong mechanism, fake data, crowded infographic, stock-photo look, arrows pointing nowhere

### Early 1-bit paint software `early-1-bit-paint-software`
- Look: early 1-bit paint software
- Signature move: Fill and lasso act
- What makes it this style: dither fill, menu bar blank, 1-bit
- Recipe: `pixel` (code). Story: `tutorial`
- Negative: grey, real logo, brand marks, floating ui, unreadable labels, smooth gradients, anti-aliasing, mixed pixel sizes, modern shaders, half pixels, smooth rotation, decorative icons with no meaning, wrong mechanism, fake data, crowded infographic, stock-photo look, arrows pointing nowhere

## Looks: Light and motion

Group rules. Palette: black ground, light as the only colour. Staging: light trail, projection or silhouette forms the subject. Details that prove it: falloff, haze, true overlap of beams. Keep out: lens-flare soup, neon city, busy background.

### Soft 3D candy spheres `soft-3d-candy-spheres`
- Look: soft 3D render frame, sea of glossy candy-coloured spheres in pink, mint, lilac and lemon, soft diffused light, depth of field blur, rounded puffy shapes, pastel backdrop
- Signature move: Balls sort by idea
- What makes it this style: candy balls, soft light, roll
- Recipe: `toon3d` (model). Story: `analogy`
- Negative: grit, lens-flare soup, neon city, busy background, uncanny skin, dead eyes, existing characters, noisy background, harsh shadow, realistic skin, motion blur on toys, decorative icons with no meaning, wrong mechanism, fake data, unreadable labels, crowded infographic, stock-photo look, arrows pointing nowhere

### Shape morph with onion skin `shape-morph-with-onion-skin`
- Look: shape morph frame, one bold black outline shape with faded ghost copies of earlier frames behind it, onion skin trail, white background, single accent colour
- Editing: Motion graphics
- Signature move: Ghost frames show path
- What makes it this style: ghost frames, one outline
- Recipe: `morph` (code). Story: `chain`
- Negative: cut, lens-flare soup, neon city, busy background, random noise, many effects, extra text, photorealistic scenery, muddy blur, cross-fade instead of redraw, decorative icons with no meaning, wrong mechanism, fake data, unreadable labels, crowded infographic, stock-photo look, arrows pointing nowhere

### VHS home video `vhs-home-video`
- Look: home VHS video frame, warm orange tungsten colour cast, tape bleed and soft image, handheld framing, living room or birthday party, flash-lit faces, REC and date stamp
- Editing: Look and era
- Signature move: Zoom hunts birthday detail
- What makes it this style: tungsten cast, tape bleed, handheld
- Recipe: `foundfoot` (model). Story: `witness`
- Negative: hd, lens-flare soup, neon city, busy background, posing, beauty retouching, cinematic orange and teal, duplicate people, perfect set, deformed hands, clean coverage, score, decorative icons with no meaning, wrong mechanism, fake data, unreadable labels, crowded infographic, stock-photo look, arrows pointing nowhere

## Looks: More techniques

Group rules. Palette: palette limited to the technique's own materials. Staging: the technique visible in the whole frame, subject simple. Details that prove it: tool marks and process left in. Keep out: mixing techniques, digital smoothing.

### Picture-in-picture simulation `picture-in-picture-simulation`
- Look: Picture-in-picture simulation, model beside real thing
- Signature move: Model and real run together
- What makes it this style: real inset, model big, synced
- Recipe: `credits` (edit). Story: `compare`
- Negative: unsynced, clutter, mixing techniques, digital smoothing, all effects at once, real logo, unreadable caption, rights-unclear clips, unmarked recreation, decorative icons with no meaning, wrong mechanism, fake data, unreadable labels, crowded infographic, stock-photo look, arrows pointing nowhere

### Interactive slider `interactive-slider`
- Look: interactive slider frame, clean interface with one horizontal slider and a round knob, a chart or picture above changing with the value, flat UI colours, clear labels
- Signature move: Handle changes result
- What makes it this style: knob drags, picture responds
- Recipe: `interface` (code). Story: `sim`
- Negative: autoplay, film, mixing techniques, digital smoothing, real brands, lorem ipsum, broken windows, random icons, tiny text, modern parts in old screens, motion without a trigger, decorative icons with no meaning, wrong mechanism, fake data, unreadable labels, crowded infographic, stock-photo look, arrows pointing nowhere

### Annotated screenshots `annotated-screenshots`
- Look: annotated screenshot frame, cropped app or website screenshot, red or yellow boxes around key items, numbered circles, bold arrows pointing to one button, soft shadow
- Signature move: Arrow lands after press
- What makes it this style: crop, box, arrow, number
- Recipe: `document` (code). Story: `tutorial`
- Negative: private data, film, mixing techniques, digital smoothing, fake seals, gibberish paragraphs, floating paper, perfect clean edges, invented quotes, unreadable scroll, fake stamps, decorative icons with no meaning, wrong mechanism, fake data, unreadable labels, crowded infographic, stock-photo look, arrows pointing nowhere

### Illustrated reenactment `illustrated-reenactment`
- Signature move: Frozen panels breathe
- What makes it this style: painted event, slow pan, marked as art
- Recipe: `comic` (code). Story: `reenact`
- Negative: gore, photo claim, mixing techniques, digital smoothing, gibberish balloons, muddy panels, same face on all people, 3d render, over-rendered skin, mouth flapping over still art, decorative icons with no meaning, wrong mechanism, fake data, unreadable labels, crowded infographic, stock-photo look, arrows pointing nowhere

## Looks: More explainer looks

Group rules. Palette: one restrained palette and one accent, readable light. Staging: one idea, one main object, a clear next object to look at. Details that prove it: the named look visible in line, material and layout. Keep out: generic flat vector, unrelated icons, text blocks.

### AI-agent flow explainer `ai-agent-flow-explainer`
- Look: Glowing nodes, task cards and arrows on dark ground
- Signature move: Task token meets agents
- What makes it this style: nodes wake, cards pass, loop closes
- Recipe: `network` (code). Story: `process`
- Negative: robots, faces, generic flat vector, unrelated icons, text blocks, 3d bars, brand logos, random numbers, legend far away, unreadable labels, decoration, hairball graphs, all links at once, decorative icons with no meaning, wrong mechanism, fake data, crowded infographic, stock-photo look, arrows pointing nowhere

### Case-study reel `case-study-reel`
- Look: Problem, change and result cards with one clear number block
- Signature move: Problem number changes
- What makes it this style: problem card, turn, one number blank
- Recipe: `kinetic` (code). Story: `case`
- Negative: fake results, clutter, generic flat vector, unrelated icons, text blocks, misspelled letters, many fonts, decorative clutter, warped text, drop shadow, random bounces, more than 7 words at once, decorative icons with no meaning, wrong mechanism, fake data, unreadable labels, crowded infographic, stock-photo look, arrows pointing nowhere

### Blackboard economist `blackboard-economist`
- Look: Chalk curves and arrows on a dark board
- Signature move: Curve shift moves price
- What makes it this style: chalk curve shifts, dust, dark
- Recipe: `chalk` (code). Story: `system`
- Negative: gloss, advice, generic flat vector, unrelated icons, text blocks, printed fonts, photo inserts, tiny unreadable writing, gradients, clutter, pure black, instant text, decorative icons with no meaning, wrong mechanism, fake data, unreadable labels, crowded infographic, stock-photo look, arrows pointing nowhere

### Glass-wall strategy session `glass-wall-strategy-session`
- Look: Sticky notes and marker diagrams on office glass
- Signature move: Notes cluster on glass
- What makes it this style: notes move, marker arrow, city behind
- Recipe: `marker` (code). Story: `solve`
- Negative: stock grin, text, generic flat vector, unrelated icons, text blocks, printed fonts, photo inserts, tiny unreadable writing, gradients, clutter, pictures fading in, the hand far from the pen tip, erased work reappearing, decorative icons with no meaning, wrong mechanism, fake data, unreadable labels, crowded infographic, stock-photo look, arrows pointing nowhere

### Map and 3D props explainer `map-and-3d-props-explainer`
- Look: Old paper map, small 3D objects and one glowing route
- Signature move: Props rise beside glowing route
- What makes it this style: old map, small models, one glowing line
- Recipe: `mapfly` (code). Story: `journey`
- Negative: globe, clutter, generic flat vector, unrelated icons, text blocks, wrong coastlines, invented countries, garbled names, crowded labels, tilted text, endless spinning globe, decorative icons with no meaning, wrong mechanism, fake data, unreadable labels, crowded infographic, stock-photo look, arrows pointing nowhere

### Cinematic 3D body explainer `cinematic-3d-body-explainer`
- Look: Glossy translucent body, dramatic cut and simple mannequin
- Signature move: Translucent body slow dive
- What makes it this style: glass body, one bright cut, plain figure
- Recipe: `shockcg` (model). Story: `chain`
- Negative: gore, text, generic flat vector, unrelated icons, text blocks, wrong anatomy, floating debris, toy look unless named, garbled labels, extra parts, empty pauses, long labels, decorative icons with no meaning, wrong mechanism, fake data, unreadable labels, crowded infographic, stock-photo look, arrows pointing nowhere

### Faceless stock explainer `faceless-stock-explainer`
- Look: Moody stock scenes and bold one-word captions
- Editing: Retention and short-form
- Signature move: Stock person hides face, one word
- What makes it this style: moody clip, one word blank, slow push
- Recipe: `captions` (edit). Story: `essay`
- Negative: host, real brands, generic flat vector, unrelated icons, text blocks, misspelled letters, many fonts, decorative clutter, warped text, drop shadow, captions over faces, drifting timing, decorative icons with no meaning, wrong mechanism, fake data, unreadable labels, crowded infographic, stock-photo look, arrows pointing nowhere

### Cartoon heads history `cartoon-heads-history`
- Look: Photo-cut invented heads on drawn bodies over old maps
- Signature move: Photo heads nod on drawn bodies
- What makes it this style: photo-cut heads, drawn coats, map
- Recipe: `collage` (code). Story: `timeline`
- Negative: real persons, gore, generic flat vector, unrelated icons, text blocks, smooth vector look, shadows in different directions, crowded scraps, digital glow, smooth floating, clean vector edges, every piece moving, decorative icons with no meaning, wrong mechanism, fake data, unreadable labels, crowded infographic, stock-photo look, arrows pointing nowhere

### Puppet anchor explainer `puppet-anchor-explainer`
- Look: Felt presenter at tiny news desk
- Signature move: Puppet desk card falls
- What makes it this style: tiny desk, felt lips, over-shoulder card
- Recipe: `puppet` (model). Story: `claims`
- Negative: known puppet, solemn, generic flat vector, unrelated icons, text blocks, clean digital cut-outs, 3d shading, method hidden, extra text, walking legs on hand puppets, human blinking, decorative icons with no meaning, wrong mechanism, fake data, unreadable labels, crowded infographic, stock-photo look, arrows pointing nowhere

### Pop-up book explainer `pop-up-book-explainer`
- Look: Paper scenes rising from pages to show each step
- Signature move: Page rises as each place
- What makes it this style: page turns, scene lifts, tab pull
- Recipe: `papercut` (code). Story: `story`
- Negative: flat page, generic flat vector, unrelated icons, text blocks, smooth vector look, shadows in different directions, crowded scraps, digital glow, glossy 3d, floating shadows, decorative icons with no meaning, wrong mechanism, fake data, unreadable labels, crowded infographic, stock-photo look, arrows pointing nowhere

### Toy-brick explainer `toy-brick-explainer`
- Look: Plastic bricks re-enacting a process
- Signature move: Bricks click into next stage
- What makes it this style: studs, snapped step, hand-sized world
- Recipe: `toys` (model). Story: `process`
- Negative: real brand, generic flat vector, unrelated icons, text blocks, cg smoothness, human scale depth of field, perfect symmetry, melted edges, floating pieces, bending plastic, soft faces, decorative icons with no meaning, wrong mechanism, fake data, unreadable labels, crowded infographic, stock-photo look, arrows pointing nowhere

### Comic-panel explainer `comic-panel-explainer`
- Look: Numbered panels with narrator boxes
- Signature move: Narrator box leads panel
- What makes it this style: numbered box, gutter, narrator strip blank
- Recipe: `comic` (code). Story: `process`
- Negative: film, gloss, generic flat vector, unrelated icons, text blocks, gibberish balloons, muddy panels, same face on all people, 3d render, over-rendered skin, mouth flapping over still art, decorative icons with no meaning, wrong mechanism, fake data, unreadable labels, crowded infographic, stock-photo look, arrows pointing nowhere

### Museum-curator explainer `museum-curator-explainer`
- Look: Presenter beside one lit object and label
- Signature move: Light lands on detail
- What makes it this style: one lit object, quiet guide, label blank
- Recipe: `host` (model). Story: `scene`
- Negative: crowd, hype, generic flat vector, unrelated icons, text blocks, celebrity likeness, extra fingers, warped teeth, floating microphone, channel logo, real person likeness, drifting face, decorative icons with no meaning, wrong mechanism, fake data, unreadable labels, crowded infographic, stock-photo look, arrows pointing nowhere

### Kitchen-table explainer `kitchen-table-explainer`
- Look: Hands moving food objects to show an idea
- Signature move: Food acts as model
- What makes it this style: bread and salt as parts, hands
- Recipe: `bench` (model). Story: `analogy`
- Negative: cg, gore, generic flat vector, unrelated icons, text blocks, impossible liquid, melted tools, fused fingers, fake labels, floating parts, plastic look, morphing tools, extra fingers, decorative icons with no meaning, wrong mechanism, fake data, unreadable labels, crowded infographic, stock-photo look, arrows pointing nowhere

### Coin-and-cups explainer `coin-and-cups-explainer`
- Look: Everyday objects as a top-down model
- Signature move: Coins pass under cups
- What makes it this style: cups slide, coin vanishes, top view
- Recipe: `stopobj` (model). Story: `system`
- Negative: people, effects, generic flat vector, unrelated icons, text blocks, cg smoothness, human scale depth of field, perfect symmetry, melted edges, floating pieces, floating, objects changing shape, decorative icons with no meaning, wrong mechanism, fake data, unreadable labels, crowded infographic, stock-photo look, arrows pointing nowhere

### Chess-board explainer `chess-board-explainer`
- Look: Strategy shown with pieces on a board
- Signature move: Piece move equals choice
- What makes it this style: piece moves, idea follows, shadow
- Recipe: `stopobj` (model). Story: `decide`
- Negative: faces, flames, generic flat vector, unrelated icons, text blocks, cg smoothness, human scale depth of field, perfect symmetry, melted edges, floating pieces, floating, objects changing shape, decorative icons with no meaning, wrong mechanism, fake data, unreadable labels, crowded infographic, stock-photo look, arrows pointing nowhere

### Pixel-game explainer `pixel-game-explainer`
- Look: Concept as side-scrolling retro game level
- Signature move: Obstacle teaches rule
- What makes it this style: jump, coin, gate per step
- Recipe: `pixel` (code). Story: `pov`
- Negative: known game, smooth, generic flat vector, unrelated icons, text blocks, smooth gradients, anti-aliasing, mixed pixel sizes, modern shaders, half pixels, smooth rotation, decorative icons with no meaning, wrong mechanism, fake data, unreadable labels, crowded infographic, stock-photo look, arrows pointing nowhere

### Newspaper front-page explainer `newspaper-front-page-explainer`
- Look: Story told through moving headlines and clippings
- Signature move: Front page updates
- What makes it this style: headline blank slides, clip stacks
- Recipe: `document` (code). Story: `chain`
- Negative: real paper, neon, generic flat vector, unrelated icons, text blocks, fake seals, gibberish paragraphs, floating paper, perfect clean edges, real private data, invented quotes, unreadable scroll, fake stamps, decorative icons with no meaning, wrong mechanism, fake data, unreadable labels, crowded infographic, stock-photo look, arrows pointing nowhere

### Courtroom-sketch explainer `courtroom-sketch-explainer`
- Look: Pastel trial scenes with evidence exhibits
- Signature move: Chalk witness turns
- What makes it this style: pastel scrape, exhibit tag, hush
- Recipe: `pastel` (model). Story: `reenact`
- Negative: photo, real case, generic flat vector, unrelated icons, text blocks, perfect vector outline, digital airbrush, photo tracing, heavy colour, glossy highlights, decorative icons with no meaning, wrong mechanism, fake data, unreadable labels, crowded infographic, stock-photo look, arrows pointing nowhere

### Weather-map explainer `weather-map-explainer`
- Look: Ideas shown as fronts and pressure systems
- Signature move: Idea fronts collide
- What makes it this style: fronts advance, pressure rings, hand
- Recipe: `map` (code). Story: `analogy`
- Negative: storms gore, cartoon, generic flat vector, unrelated icons, text blocks, wrong coastlines, invented countries, garbled names, crowded labels, tilted text, globe spins for decoration, labels over the route, decorative icons with no meaning, wrong mechanism, fake data, unreadable labels, crowded infographic, stock-photo look, arrows pointing nowhere

### Transit-map explainer `transit-map-explainer`
- Look: Steps as stations on colored lines
- Signature move: Train reaches term
- What makes it this style: stops light in order, transfer, train dot
- Recipe: `network` (code). Story: `process`
- Negative: streets, photo, generic flat vector, unrelated icons, text blocks, 3d bars, brand logos, random numbers, legend far away, unreadable labels, decoration, hairball graphs, all links at once, decorative icons with no meaning, wrong mechanism, fake data, crowded infographic, stock-photo look, arrows pointing nowhere

### Field-notes explainer `field-notes-explainer`
- Look: Sketches, specimens and handwritten observations
- Signature move: Specimen sketch gains notes
- What makes it this style: specimen, sketch, note blank, field light
- Recipe: `pencil` (code). Story: `ethno`
- Negative: gloss, dark, generic flat vector, unrelated icons, text blocks, perfect vector outline, digital airbrush, photo tracing, heavy colour, perfect vector line, shade before line, decorative icons with no meaning, wrong mechanism, fake data, unreadable labels, crowded infographic, stock-photo look, arrows pointing nowhere

### Lab-bench explainer `lab-bench-explainer`
- Look: Presenter's hands, glassware and simple labels
- Signature move: Labels follow vessel
- What makes it this style: hands, glass, label tape, plain top
- Recipe: `bench` (model). Story: `experiment`
- Negative: explosions, host wall, generic flat vector, unrelated icons, text blocks, impossible liquid, melted tools, fused fingers, fake labels, floating parts, plastic look, morphing tools, extra fingers, decorative icons with no meaning, wrong mechanism, fake data, unreadable labels, crowded infographic, stock-photo look, arrows pointing nowhere

### Car-mechanic explainer `car-mechanic-explainer`
- Look: Workshop parts laid out and pointed at
- Signature move: Part held beside failure
- What makes it this style: part laid out, oil, point
- Recipe: `bench` (model). Story: `teardown`
- Negative: white studio, brand, generic flat vector, unrelated icons, text blocks, impossible liquid, melted tools, fused fingers, fake labels, floating parts, plastic look, morphing tools, extra fingers, decorative icons with no meaning, wrong mechanism, fake data, unreadable labels, crowded infographic, stock-photo look, arrows pointing nowhere

### Sports-analysis explainer `sports-analysis-explainer`
- Look: Frozen play, arrows and highlighted zones
- Signature move: Freeze, lane, replay
- What makes it this style: freeze, arrow, zone, run again
- Recipe: `credits` (edit). Story: `scene`
- Negative: real team, crowd, generic flat vector, unrelated icons, text blocks, all effects at once, real logo, unreadable caption, rights-unclear clips, unmarked recreation, decorative icons with no meaning, wrong mechanism, fake data, unreadable labels, crowded infographic, stock-photo look, arrows pointing nowhere

### Recipe-style explainer `recipe-style-explainer`
- Look: Process shown as ingredients and steps
- Signature move: Cause measured as ingredient
- What makes it this style: bowl of causes, whisk, plate result
- Recipe: `bench` (model). Story: `process`
- Negative: waste, real brand, generic flat vector, unrelated icons, text blocks, impossible liquid, melted tools, fused fingers, fake labels, floating parts, plastic look, morphing tools, extra fingers, decorative icons with no meaning, wrong mechanism, fake data, unreadable labels, crowded infographic, stock-photo look, arrows pointing nowhere

### Family-tree explainer `family-tree-explainer`
- Look: Portrait cards joined across generations
- Signature move: Branch grows generations
- What makes it this style: card joins card, line down, gap
- Recipe: `network` (code). Story: `bio`
- Negative: real family, crowd, generic flat vector, unrelated icons, text blocks, 3d bars, brand logos, random numbers, legend far away, unreadable labels, decoration, hairball graphs, all links at once, decorative icons with no meaning, wrong mechanism, fake data, crowded infographic, stock-photo look, arrows pointing nowhere

### Split-timeline explainer `split-timeline-explainer`
- Look: Two parallel stories on one axis
- Signature move: Two lives meet
- What makes it this style: two tracks, one axis, cross once
- Recipe: `credits` (edit). Story: `compare`
- Negative: one track, jump, generic flat vector, unrelated icons, text blocks, all effects at once, real logo, unreadable caption, rights-unclear clips, unmarked recreation, decorative icons with no meaning, wrong mechanism, fake data, unreadable labels, crowded infographic, stock-photo look, arrows pointing nowhere

### Letter-reading explainer `letter-reading-explainer`
- Look: Aged letter, ink and slow detail crops
- Signature move: Ink line matches voice
- What makes it this style: ink macro, fold, window, quiet voice
- Recipe: `document` (code). Story: `close`
- Negative: real letter, speed, generic flat vector, unrelated icons, text blocks, fake seals, gibberish paragraphs, floating paper, perfect clean edges, real private data, invented quotes, unreadable scroll, fake stamps, decorative icons with no meaning, wrong mechanism, fake data, unreadable labels, crowded infographic, stock-photo look, arrows pointing nowhere
