# Storytelling

66 styles. Each style lists its look, its signature move, what makes it this style, its video recipe and story shape, and its own negative prompt. Add the shared negative from `references/image-prompt.md` to every negative.

## Section rules

- Shape language: the turning object, the person and the obstacle form one readable triangle
- Line and edges: edges sharpen at the story's key object and soften elsewhere
- Viewpoint: the viewpoint says whose story it is: close for feeling, high for fate, level for witness
- Material: things look used and have a past; the repeated object is identical each time
- Colour: one hue for before, one for after, and the key moment holds both
- Keep out: generic hero on a cliff, book cover pose, unclear action, two unrelated scenes, plot written as text, portrait of an author, copied film frame

## Story structures

Group rules. Palette: two or three colour keys, one for each state of the story. Staging: the decisive moment of the story shape, with the repeated object or place in clear view. Details that prove it: matching frames, one returning object, light that shows which part of the story this is. Keep out: a generic scene with no turn, text explaining the plot, many unrelated moments.

### Three-act structure `three-act-structure`
- Look: a clear setup, confrontation and resolution told in three light states: plain day, hard shadow, changed dawn
- Signature move: the same doorway is framed three times and the person stands differently each time
- What makes it this style: one hero, one goal object, three repeated frames, light that worsens then clears
- Recipe: `cinema` (model). Story: `tell-three-act-structure`
- Negative: random scenes, no goal, even light throughout, a generic scene with no turn, text explaining the plot, many unrelated moments, poster collage, random lens flare, modern props in period scenes, plastic faces, cluttered frame, drone or orbit in every shot, constant slow motion, generic hero on a cliff, book cover pose, unclear action, two unrelated scenes, plot written as text, portrait of an author, copied film frame

### Hero's journey `hero-s-journey`
- Look: a lone figure leaves a small home, crosses a threshold, meets a guide and returns with something
- Signature move: the horizon line rises with each stage until the return frame brings it back down
- What makes it this style: gate or bridge, mentor silhouette, dark cave, carried gift, matching first and last view
- Recipe: `animefilm` (model). Story: `tell-hero-s-journey`
- Negative: many heroes, no return, copied film character, a generic scene with no turn, text explaining the plot, many unrelated moments, neon glow, hyper-detail on faces, photo texture, existing characters, hard digital edge, constant action, glossy 3d skin, generic hero on a cliff, book cover pose, unclear action, two unrelated scenes, plot written as text, portrait of an author, copied film frame

### Story circle `story-circle`
- Look: a circular path divided into eight steps, same figure walking down into the unknown and up again changed
- Signature move: the camera orbits the ring and passes one step per beat
- What makes it this style: circle, centre line, light top half, dark lower half, one changing object
- Recipe: `flat` (code). Story: `tell-story-circle`
- Negative: unlabeled clutter, text blocks, a generic scene with no turn, text explaining the plot, many unrelated moments, photographic texture, mixed icon sets, extra fingers, stock clip art look, random gradients, text, stock office people, everything moving at once, generic hero on a cliff, book cover pose, unclear action, two unrelated scenes, plot written as text, portrait of an author, copied film frame

### Kishōtenketsu `kishotenketsu`
- Look: four calm panels: introduce, develop, surprise from another angle, reconcile, with no fight needed
- Signature move: the third picture shows something unrelated, and the fourth lets both share one frame
- What makes it this style: four equal pictures, quiet pauses, a twist of viewpoint, gentle colour link
- Recipe: `watercolor` (model). Story: `tell-kishotenketsu`
- Negative: villain, battle, a generic scene with no turn, text explaining the plot, many unrelated moments, neon glow, hyper-detail on faces, photo texture, existing characters, hard digital edge, hard wipes, opaque fills, generic hero on a cliff, book cover pose, unclear action, two unrelated scenes, plot written as text, portrait of an author, copied film frame

### Freytag's pyramid `freytag-s-pyramid`
- Look: one staged drama climbing to a peak and falling, shown as a lit triangular space
- Signature move: steps light one by one to the top, then each goes dark on the way down
- What makes it this style: strong triangle, single peak moment, mirrored steps, stage light
- Recipe: `geometric` (code). Story: `tell-freytag-s-pyramid`
- Negative: flat pacing, two peaks, cheerful end forced, a generic scene with no turn, text explaining the plot, many unrelated moments, random noise, many effects, extra text, photorealistic scenery, muddy blur, extra colours, soft shadows, generic hero on a cliff, book cover pose, unclear action, two unrelated scenes, plot written as text, portrait of an author, copied film frame

### Five-act tragedy `five-act-tragedy`
- Look: noble figure brought down by one flaw, columns, candle and gathering dark
- Signature move: a candle burns lower in each act and the flaw object stays in frame
- What makes it this style: repeated object, narrowing space, formal grouping, dark final tableau
- Recipe: `cinema` (model). Story: `tell-five-act-tragedy`
- Negative: random accident, comic tone, gore, a generic scene with no turn, text explaining the plot, many unrelated moments, poster collage, random lens flare, modern props in period scenes, plastic faces, cluttered frame, drone or orbit in every shot, constant slow motion, generic hero on a cliff, book cover pose, unclear action, two unrelated scenes, plot written as text, portrait of an author, copied film frame

### In medias res `in-medias-res`
- Look: opens inside danger, then goes back to show how it came to this
- Signature move: the opening freeze returns from a new angle and means something else
- What makes it this style: one unmistakable frozen image, hard cut to calm, matching return
- Recipe: `action` (code). Story: `tell-in-medias-res`
- Negative: slow opening, explanation first, mismatched return, a generic scene with no turn, text explaining the plot, many unrelated moments, photo under a paint filter, uniform strokes, airbrushed skin, frame, museum wall, fades, symmetrical splats, generic hero on a cliff, book cover pose, unclear action, two unrelated scenes, plot written as text, portrait of an author, copied film frame

### Frame story `frame-story`
- Look: a teller and listener in one small lit place, with the told tale opening inside it
- Signature move: the camera passes through the teller's lamp into the tale and back out
- What makes it this style: two clear looks: warm frame, richer inner world, shared object
- Recipe: `storybook` (model). Story: `tell-frame-story`
- Negative: same look for both, missing teller, clutter, a generic scene with no turn, text explaining the plot, many unrelated moments, neon glow, hyper-detail on faces, photo texture, existing characters, hard digital edge, sharp vector edges, fast action, generic hero on a cliff, book cover pose, unclear action, two unrelated scenes, plot written as text, portrait of an author, copied film frame

### Nested stories `nested-stories`
- Look: a story inside a story inside a story, each with its own border and colour
- Signature move: each zoom passes through a picture, door or page and the way back is quicker
- What makes it this style: three or four distinct palettes, matching portals, smallest story holds the key
- Recipe: `surreal` (model). Story: `tell-nested-stories`
- Negative: confusing same look, endless depth, text, a generic scene with no turn, text explaining the plot, many unrelated moments, photo under a paint filter, uniform strokes, airbrushed skin, frame, museum wall, random chaos, horror sting, generic hero on a cliff, book cover pose, unclear action, two unrelated scenes, plot written as text, portrait of an author, copied film frame

### Nonlinear puzzle `nonlinear-puzzle`
- Look: scenes out of order that join by matching shapes, objects and colour
- Signature move: two wrong-order shots align at the same gesture and snap into sense
- What makes it this style: repeated clue, time colour code, matching cuts, final assembled view
- Recipe: `collage` (code). Story: `tell-nonlinear-puzzle`
- Negative: captions doing the work, random order, no clue, a generic scene with no turn, text explaining the plot, many unrelated moments, smooth vector look, shadows in different directions, crowded scraps, digital glow, smooth floating, clean vector edges, every piece moving, generic hero on a cliff, book cover pose, unclear action, two unrelated scenes, plot written as text, portrait of an author, copied film frame

### Reverse chronology `reverse-chronology`
- Look: each scene happens before the one just seen, ending on the innocent start
- Signature move: objects unbreak, stains vanish and the light moves from night to morning
- What makes it this style: visible state changes backward, clear object counter, quiet start image
- Recipe: `cinema` (model). Story: `tell-reverse-chronology`
- Negative: played-backward footage gimmick, unclear time, gore, a generic scene with no turn, text explaining the plot, many unrelated moments, poster collage, random lens flare, modern props in period scenes, plastic faces, cluttered frame, drone or orbit in every shot, constant slow motion, generic hero on a cliff, book cover pose, unclear action, two unrelated scenes, plot written as text, portrait of an author, copied film frame

### Rashomon: conflicting witnesses `rashomon-conflicting-witnesses`
- Look: the same event three times, each witness with a different light, pose and blame
- Signature move: the same gesture replays with another meaning as the colour key changes
- What makes it this style: fixed place, altered poses and props, three palettes, empty fourth version
- Recipe: `woodblock` (code). Story: `tell-rashomon-conflicting-witnesses`
- Negative: one true version shown, film characters copied, mess, a generic scene with no turn, text explaining the plot, many unrelated moments, western shading, filled sky, fake characters, calligraphy gibberish, glossy colour, mixed cultures, gradients everywhere, 3d waves, generic hero on a cliff, book cover pose, unclear action, two unrelated scenes, plot written as text, portrait of an author, copied film frame

### Unreliable narrator `unreliable-narrator`
- Look: confident telling that does not match small details in the picture
- Signature move: the voice says one thing and a reflection shows another
- What makes it this style: mismatched mirror, missing shadow, changing object, calm face
- Recipe: `animefilm` (model). Story: `tell-unreliable-narrator`
- Negative: cheap reveal with no clues, horror face, text, a generic scene with no turn, text explaining the plot, many unrelated moments, neon glow, hyper-detail on faces, photo texture, existing characters, hard digital edge, constant action, glossy 3d skin, generic hero on a cliff, book cover pose, unclear action, two unrelated scenes, plot written as text, portrait of an author, copied film frame

### Dual timeline `dual-timeline`
- Look: past and present share the same place and cut on matching action
- Signature move: a hand opens a door in one time and it closes in the other
- What makes it this style: two colour keys, same camera position, aged objects
- Recipe: `gnovel` (model). Story: `tell-dual-timeline`
- Negative: no visual difference, split confusion, many places, a generic scene with no turn, text explaining the plot, many unrelated moments, gibberish balloons, muddy panels, same face on all people, 3d render, over-rendered skin, superhero posing, glow, generic hero on a cliff, book cover pose, unclear action, two unrelated scenes, plot written as text, portrait of an author, copied film frame

### Parallel lives `parallel-lives`
- Look: two lives side by side in matched panels that never meet, then do
- Signature move: both panels move in step until one breaks the rhythm
- What makes it this style: split frame, mirrored composition, opposite colour, shared object
- Recipe: `comic` (code). Story: `tell-parallel-lives`
- Negative: uneven panels, early meeting, clutter, a generic scene with no turn, text explaining the plot, many unrelated moments, gibberish balloons, muddy panels, same face on all people, 3d render, over-rendered skin, mouth flapping over still art, generic hero on a cliff, book cover pose, unclear action, two unrelated scenes, plot written as text, portrait of an author, copied film frame

### Circular story `circular-story`
- Look: last image is the first image with new meaning
- Signature move: every shot drifts in one direction until the first frame arrives again
- What makes it this style: identical opening and closing composition, one changed detail
- Recipe: `storybook` (model). Story: `tell-circular-story`
- Negative: different ending frame, hard stop, many places, a generic scene with no turn, text explaining the plot, many unrelated moments, neon glow, hyper-detail on faces, photo texture, existing characters, hard digital edge, sharp vector edges, fast action, generic hero on a cliff, book cover pose, unclear action, two unrelated scenes, plot written as text, portrait of an author, copied film frame

### Rags to riches `rags-to-riches`
- Look: small shabby start rising by steps toward bright rooms, with a fall before the true gain
- Signature move: a stair motif rises under the figure while the coat stays recognisably patched
- What makes it this style: same patched item, growing spaces, false gold, warm final room
- Recipe: `storybook` (model). Story: `tell-rags-to-riches`
- Negative: money bragging, instant success, no fall, a generic scene with no turn, text explaining the plot, many unrelated moments, neon glow, hyper-detail on faces, photo texture, existing characters, hard digital edge, sharp vector edges, fast action, generic hero on a cliff, book cover pose, unclear action, two unrelated scenes, plot written as text, portrait of an author, copied film frame

### Quest `quest`
- Look: a map, a company and a far object, crossing contrasting lands
- Signature move: the route line draws to each land and the picture opens there
- What makes it this style: route map, distinct regions, carried token, smaller company over time
- Recipe: `mapfly` (code). Story: `tell-quest`
- Negative: teleporting, same scenery, copied fantasy map, a generic scene with no turn, text explaining the plot, many unrelated moments, wrong coastlines, invented countries, garbled names, crowded labels, tilted text, endless spinning globe, generic hero on a cliff, book cover pose, unclear action, two unrelated scenes, plot written as text, portrait of an author, copied film frame

### Voyage and return `voyage-and-return`
- Look: a normal person falls into a strange rule-bound world and comes back
- Signature move: colour floods in at the doorway and drains at the return, leaving one speck
- What makes it this style: plain home, strange logic world, exit closing, kept object
- Recipe: `animefilm` (model). Story: `tell-voyage-and-return`
- Negative: permanent stay, familiar world twice, copied wonderland, a generic scene with no turn, text explaining the plot, many unrelated moments, neon glow, hyper-detail on faces, photo texture, existing characters, hard digital edge, constant action, glossy 3d skin, generic hero on a cliff, book cover pose, unclear action, two unrelated scenes, plot written as text, portrait of an author, copied film frame

### Overcoming the monster `overcoming-the-monster`
- Look: a threat larger than the village and one person who studies it
- Signature move: the monster is shown as footprint, shadow, eye, then whole once
- What makes it this style: rising scale, hidden first, weakness planted early, village stake
- Recipe: `folkart` (code). Story: `tell-overcoming-the-monster`
- Negative: full reveal at start, gore, muscle wins, a generic scene with no turn, text explaining the plot, many unrelated moments, modern perspective, mixed cultures, fake sacred text, random symbols, plastic shine, modern dress, invented sacred symbols, perspective, mixed traditions, generic hero on a cliff, book cover pose, unclear action, two unrelated scenes, plot written as text, portrait of an author, copied film frame

### Mystery clue chain `mystery-clue-chain`
- Look: clues presented fairly, each a clear object in light, leading to one person
- Signature move: each clue object stays in a row at the frame edge until they connect
- What makes it this style: object close-ups, fair evidence, suspects framed equally, replay
- Recipe: `noirfilm` (model). Story: `tell-mystery-clue-chain`
- Negative: hidden clue, gore, famous detective, a generic scene with no turn, text explaining the plot, many unrelated moments, poster collage, random lens flare, modern props in period scenes, plastic faces, cluttered frame, flat light, bright colour, generic hero on a cliff, book cover pose, unclear action, two unrelated scenes, plot written as text, portrait of an author, copied film frame

### Ticking clock `ticking-clock`
- Look: one deadline visible in every shot and shrinking space or light
- Signature move: the clock shape fills, empties or burns steadily through every cut
- What makes it this style: same clock device, narrowing frame, sweat and shortcuts
- Recipe: `action` (code). Story: `tell-ticking-clock`
- Negative: vanishing deadline, calm pace, readable wrong times, a generic scene with no turn, text explaining the plot, many unrelated moments, photo under a paint filter, uniform strokes, airbrushed skin, museum wall, fades, symmetrical splats, generic hero on a cliff, book cover pose, unclear action, two unrelated scenes, plot written as text, portrait of an author, copied film frame

### Heist `heist`
- Look: crew, plan, the plan failing, and the hidden second plan
- Signature move: the plan plays as clean diagram, then reality breaks the same line
- What makes it this style: crew line-up, floor plan, gadgets, missing minute shown later
- Recipe: `edit` (edit). Story: `tell-heist`
- Negative: real bank or brand, gore, how-to crime detail, a generic scene with no turn, text explaining the plot, many unrelated moments, all effects at once, real logo, unreadable caption, random effects, generic hero on a cliff, book cover pose, unclear action, two unrelated scenes, plot written as text, portrait of an author, copied film frame

### Slow-burn dread `slow-burn-dread`
- Look: ordinary place where one thing keeps being slightly nearer
- Signature move: the still camera holds and one object has moved between cuts
- What makes it this style: stable frame, tiny change, silence, unseen source
- Recipe: `folkhorror` (model). Story: `tell-slow-burn-dread`
- Negative: jump scare first, gore, full monster, a generic scene with no turn, text explaining the plot, many unrelated moments, jump face, many monsters, clean cgi, cheap red eyes, long text, full monster reveal early, mixed cultures, generic hero on a cliff, book cover pose, unclear action, two unrelated scenes, plot written as text, portrait of an author, copied film frame

### Comedy of escalation `comedy-of-escalation`
- Look: one small lie or error that must be covered by a bigger one
- Signature move: each shot repeats the same framing with one more absurd thing in it
- What makes it this style: fixed framing, growing pile, straight-faced lead, snap ending
- Recipe: `toon` (model). Story: `tell-comedy-of-escalation`
- Negative: cruelty, random jokes, no cause, a generic scene with no turn, text explaining the plot, many unrelated moments, realistic pores, random detail, existing character, gradient skin, realistic lighting, over-detailed skin, generic hero on a cliff, book cover pose, unclear action, two unrelated scenes, plot written as text, portrait of an author, copied film frame

### Fable `fable`
- Look: animals with one human habit each, one choice and one lesson
- Signature move: the same animal meets the same choice twice and the second shows the cost
- What makes it this style: clear animal pose, single meadow, few props, plain ending image
- Recipe: `storybook` (model). Story: `tell-fable`
- Negative: preaching text, cute overload, gore, a generic scene with no turn, text explaining the plot, many unrelated moments, neon glow, hyper-detail on faces, photo texture, existing characters, hard digital edge, sharp vector edges, fast action, generic hero on a cliff, book cover pose, unclear action, two unrelated scenes, plot written as text, portrait of an author, copied film frame

### Parable `parable`
- Look: one plain act with a second meaning, farm, road, bread or lamp
- Signature move: an everyday action is shown twice and means more the second time
- What makes it this style: humble tools, plain figures, one symbolic object, quiet space
- Recipe: `woodblock` (code). Story: `tell-parable`
- Negative: fantasy spectacle, stated moral, clutter, a generic scene with no turn, text explaining the plot, many unrelated moments, western shading, filled sky, fake characters, calligraphy gibberish, glossy colour, mixed cultures, gradients everywhere, 3d waves, generic hero on a cliff, book cover pose, unclear action, two unrelated scenes, plot written as text, portrait of an author, copied film frame

### Sparkline: what is, what could be `sparkline-what-is-what-could-be`
- Look: a talk shape swinging between today's grey and tomorrow's colour until the last bright picture
- Signature move: the same scene flips grey to colour, longer in colour each time
- What makes it this style: paired images, consistent swap, rising contrast, final hold
- Recipe: `kinetic` (code). Story: `tell-sparkline-what-is-what-could-be`
- Negative: charts only, real speaker, long text, a generic scene with no turn, text explaining the plot, many unrelated moments, misspelled letters, many fonts, decorative clutter, warped text, drop shadow, random bounces, more than 7 words at once, generic hero on a cliff, book cover pose, unclear action, two unrelated scenes, plot written as text, portrait of an author, copied film frame

### Three-beat hook, turn, payoff `three-beat-hook-turn-payoff`
- Look: short-form shape: question in one second, reversal, satisfying proof
- Signature move: the opening frame promises a result and the payoff matches its exact framing
- What makes it this style: bold first image, clear subject, one reversal, matching last frame
- Recipe: `edit` (edit). Story: `tell-three-beat-hook-turn-payoff`
- Negative: slow intro, many ideas, missing payoff, a generic scene with no turn, text explaining the plot, many unrelated moments, all effects at once, real logo, unreadable caption, random effects, generic hero on a cliff, book cover pose, unclear action, two unrelated scenes, plot written as text, portrait of an author, copied film frame

## Master storytellers

Group rules. Palette: the colour and light of the teller's place and time. Staging: people, object and setting placed so the teller's main tension is visible. Details that prove it: period-true tools and rooms, one telling object, gesture that carries the meaning. Keep out: portrait of the author, copied film version, famous character, book cover.

### Homeric epic `homeric-epic`
- Look: ringed ships, shining bronze, repeated phrases as repeated poses, gods leaning into human scenes
- Signature move: a formulaic gesture returns at each stop and grows heavier
- What makes it this style: sea road, host and guest, simile picture beside the battle, dawn colour
- Recipe: `vase` (code). Story: `tell-homeric-epic`
- Negative: fantasy armour, copied film, one-note battle, portrait of the author, copied film version, famous character, book cover, modern perspective, mixed cultures, fake sacred text, random symbols, plastic shine, modern dress, figures leaving the band, generic hero on a cliff, book cover pose, unclear action, two unrelated scenes, plot written as text, portrait of an author, copied film frame

### Aesop `aesop`
- Look: spare animal scene with two creatures, one prop and a clean moral picture
- Signature move: one animal acts, the other waits, and the positions swap
- What makes it this style: side profiles, tiny set, dry wit, small border
- Recipe: `woodblock` (code). Story: `tell-aesop`
- Negative: modern props, crowd, lecture, portrait of the author, copied film version, famous character, book cover, western shading, filled sky, fake characters, calligraphy gibberish, glossy colour, mixed cultures, gradients everywhere, 3d waves, generic hero on a cliff, book cover pose, unclear action, two unrelated scenes, plot written as text, portrait of an author, copied film frame

### Scheherazade `scheherazade`
- Look: night chamber, lamp, listener, and jewel-bright inner tales cut off at their best moment
- Signature move: dawn light stops each tale and the next night opens inside it
- What makes it this style: lamp, carpet pattern, frame in frame, stars through lattice
- Recipe: `storybook` (model). Story: `tell-scheherazade`
- Negative: revealing dress, stereotype villain, copied film, portrait of the author, copied film version, famous character, book cover, neon glow, hyper-detail on faces, photo texture, existing characters, hard digital edge, sharp vector edges, fast action, generic hero on a cliff, book cover pose, unclear action, two unrelated scenes, plot written as text, portrait of an author, copied film frame

### Sophocles-like tragedy `sophocles-like-tragedy`
- Look: mask, chorus, palace door and one truth walking nearer
- Signature move: the chorus turns as one each time the truth comes closer
- What makes it this style: masks, columns, staff, off-stage violence, hard sun
- Recipe: `vase` (code). Story: `tell-sophocles-like-tragedy`
- Negative: gore, modern dress, happy ending, portrait of the author, copied film version, famous character, book cover, modern perspective, mixed cultures, fake sacred text, random symbols, plastic shine, figures leaving the band, generic hero on a cliff, book cover pose, unclear action, two unrelated scenes, plot written as text, portrait of an author, copied film frame

### Shakespearean stage `shakespearean-stage`
- Look: bare wooden stage, candle, crowns and letters, disguises and asides to us
- Signature move: the actor steps from the scene to speak to us and the others freeze
- What makes it this style: thrust stage, simple prop doing much, period cloth, night and storm by gesture
- Recipe: `performance` (model). Story: `tell-shakespearean-stage`
- Negative: film castle, real quote text, parody, portrait of the author, copied film version, famous character, book cover, generic costume, mixed culture, modern prop, distorted hands, caricature of a people, modern dance moves, random costumes, generic hero on a cliff, book cover pose, unclear action, two unrelated scenes, plot written as text, portrait of an author, copied film frame

### Dickensian serial `dickensian-serial`
- Look: crowded foggy city, sharp caricatures, coincidence and child's-eye injustice
- Signature move: a huge social machine moves while one small figure is passed along it
- What makes it this style: etched faces, gaslight, papers, cold windows and one warm hearth
- Recipe: `gnovel` (model). Story: `tell-dickensian-serial`
- Negative: clean streets, modern faces, copied character, portrait of the author, copied film version, famous character, book cover, gibberish balloons, muddy panels, same face on all people, 3d render, over-rendered skin, superhero posing, glow, generic hero on a cliff, book cover pose, unclear action, two unrelated scenes, plot written as text, portrait of an author, copied film frame

### Edgar Allan Poe dread `edgar-allan-poe-dread`
- Look: a narrow room, one obsession, heartbeat-like repetition
- Signature move: a sound pulse makes one object darker with every beat
- What makes it this style: candle, curtain, bird-free window, staring calm narrator
- Recipe: `gnovel` (model). Story: `tell-edgar-allan-poe-dread`
- Negative: gore, bright colour, famous raven copy, portrait of the author, copied film version, famous character, book cover, gibberish balloons, muddy panels, same face on all people, 3d render, over-rendered skin, superhero posing, glow, generic hero on a cliff, book cover pose, unclear action, two unrelated scenes, plot written as text, portrait of an author, copied film frame

### Brothers Grimm tale `brothers-grimm-tale`
- Look: dark wood, plain child, three trials and hard justice
- Signature move: the same door is knocked three times with a different answer
- What makes it this style: black tree trunks, cottage light, simple gifts, rule of three
- Recipe: `storybook` (model). Story: `tell-brothers-grimm-tale`
- Negative: studio princess, gore, glitter, portrait of the author, copied film version, famous character, book cover, neon glow, hyper-detail on faces, photo texture, existing characters, hard digital edge, sharp vector edges, fast action, generic hero on a cliff, book cover pose, unclear action, two unrelated scenes, plot written as text, portrait of an author, copied film frame

### Andersen's small sorrow `andersen-s-small-sorrow`
- Look: small object or child with a great longing, cold outside and lit windows
- Signature move: a light goes out while a larger one opens above it
- What makes it this style: paper-cut figures, frost, humble object, wide cold space
- Recipe: `papercut` (code). Story: `tell-andersen-s-small-sorrow`
- Negative: studio mermaid, cheerful fix, portrait of the author, copied film version, famous character, book cover, smooth vector look, shadows in different directions, crowded scraps, digital glow, glossy 3d, floating shadows, generic hero on a cliff, book cover pose, unclear action, two unrelated scenes, plot written as text, portrait of an author, copied film frame

### Jules Verne expedition `jules-verne-expedition`
- Look: engraved machines, portholes, charts and measured wonder
- Signature move: instruments are read, then the thing they measure fills the window
- What makes it this style: fine engraving, brass, logbook, scale figures
- Recipe: `gnovel` (model). Story: `tell-jules-verne-expedition`
- Negative: neon sci-fi, known submarine, magic, portrait of the author, copied film version, famous character, book cover, gibberish balloons, muddy panels, same face on all people, 3d render, over-rendered skin, superhero posing, glow, generic hero on a cliff, book cover pose, unclear action, two unrelated scenes, plot written as text, portrait of an author, copied film frame

### H. G. Wells intrusion `h-g-wells-intrusion`
- Look: ordinary English town meets one impossible fact and must react
- Signature move: newspaper, crowd and empty street show the event before it is seen
- What makes it this style: bicycles, hedges, smoke, tall shape beyond roofs
- Recipe: `gnovel` (model). Story: `tell-h-g-wells-intrusion`
- Negative: flashy aliens, modern city, copied machine, portrait of the author, copied film version, famous character, book cover, gibberish balloons, muddy panels, same face on all people, 3d render, over-rendered skin, superhero posing, glow, generic hero on a cliff, book cover pose, unclear action, two unrelated scenes, plot written as text, portrait of an author, copied film frame

### Conan Doyle deduction `conan-doyle-deduction`
- Look: small traces on cloth, shoe and floor read aloud into a whole life
- Signature move: each trace lifts from the body and becomes a tiny scene
- What makes it this style: gaslit room, observer and friend, trace close-ups, fog
- Recipe: `noirfilm` (model). Story: `tell-conan-doyle-deduction`
- Negative: known hat and pipe detective, gore, gadgets, portrait of the author, copied film version, famous character, book cover, poster collage, random lens flare, modern props in period scenes, plastic faces, cluttered frame, flat light, bright colour, generic hero on a cliff, book cover pose, unclear action, two unrelated scenes, plot written as text, portrait of an author, copied film frame

### Kafkaesque corridor `kafkaesque-corridor`
- Look: a polite small person lost in a huge office with rules nobody explains
- Signature move: doors get smaller, desks higher, and the same clerk returns
- What makes it this style: low ceilings, paper, long corridors, tiny figure, flat light
- Recipe: `surreal` (model). Story: `tell-kafkaesque-corridor`
- Negative: monster insect copy, gore, explanation, portrait of the author, copied film version, famous character, book cover, photo under a paint filter, uniform strokes, airbrushed skin, frame, museum wall, random chaos, horror sting, generic hero on a cliff, book cover pose, unclear action, two unrelated scenes, plot written as text, portrait of an author, copied film frame

### Anansi trickster telling `anansi-trickster-telling`
- Look: spider-like trickster outwits the strong and sometimes himself, told with call and response
- Signature move: listeners answer between beats and the thread joins every scene
- What makes it this style: kente-like geometry used respectfully, web line, big animals, small wit
- Recipe: `folkart` (code). Story: `tell-anansi-trickster-telling`
- Negative: cartoon stereotype, gore, superhero spider, portrait of the author, copied film version, famous character, book cover, modern perspective, mixed cultures, fake sacred text, random symbols, plastic shine, modern dress, invented sacred symbols, perspective, mixed traditions, generic hero on a cliff, book cover pose, unclear action, two unrelated scenes, plot written as text, portrait of an author, copied film frame

### Griot praise history `griot-praise-history`
- Look: a musician tells a family's deeds with instrument, pause and crowd answer
- Signature move: each string note opens one ancestor's picture behind the singer
- What makes it this style: kora-like instrument, robes, courtyard, lineage ring
- Recipe: `performance` (model). Story: `tell-griot-praise-history`
- Negative: fantasy africa, modern stage, caricature, portrait of the author, copied film version, famous character, book cover, generic costume, mixed culture, modern prop, distorted hands, caricature of a people, modern dance moves, random costumes, generic hero on a cliff, book cover pose, unclear action, two unrelated scenes, plot written as text, portrait of an author, copied film frame

### Rakugo storyteller `rakugo-storyteller`
- Look: one seated teller with fan and cloth plays every role by turning the head
- Signature move: head left, head right, and the fan becomes chopsticks, pipe or brush
- What makes it this style: cushion, plain stage, fan mime, no scenery
- Recipe: `performance` (model). Story: `tell-rakugo-storyteller`
- Negative: costume change, props, crowd, portrait of the author, copied film version, famous character, book cover, generic costume, mixed culture, modern prop, distorted hands, caricature of a people, modern dance moves, random costumes, generic hero on a cliff, book cover pose, unclear action, two unrelated scenes, plot written as text, portrait of an author, copied film frame

### Murasaki court episode `murasaki-court-episode`
- Look: roofless court rooms, seasons and letters, feelings shown by sleeves and distance
- Signature move: the view slides right to left through rooms and a screen hides the key face
- What makes it this style: blown-off roofs, sleeves, moon, tiny hook-nose faces
- Recipe: `scroll` (code). Story: `tell-murasaki-court-episode`
- Negative: samurai battle, modern romance, bright gloss, portrait of the author, copied film version, famous character, book cover, western shading, filled sky, fake characters, calligraphy gibberish, glossy colour, mixed cultures, vertical pans, page flips, generic hero on a cliff, book cover pose, unclear action, two unrelated scenes, plot written as text, portrait of an author, copied film frame

## Ways of telling

Group rules. Palette: the light of the place where the story is told. Staging: the teller's method is visible: who tells, who listens, and how the image appears. Details that prove it: the physical means of telling, such as fire, paper, screen, scroll or voice. Keep out: ordinary illustration with no sign of the method, readable text, real person.

### Campfire tale `campfire-tale`
- Look: faces lit from below, dark trees, story shown as shadows on smoke
- Signature move: sparks rise and form the next image before fading
- What makes it this style: firelight, ring of listeners, shadow shapes, deep dark behind
- Recipe: `silhouette` (code). Story: `tell-campfire-tale`
- Negative: daylight, gore, full monster, ordinary illustration with no sign of the method, readable text, clean digital cut-outs, 3d shading, method hidden, extra text, faces with light on them, grey shades, generic hero on a cliff, book cover pose, unclear action, two unrelated scenes, plot written as text, portrait of an author, copied film frame

### Bedtime story `bedtime-story`
- Look: lamp, blanket landscape and toys becoming the tale, growing slower and softer
- Signature move: hills are blanket folds and settle as the child sleeps
- What makes it this style: warm lamp, soft shapes, repeated phrase shape, sleepy end
- Recipe: `storybook` (model). Story: `tell-bedtime-story`
- Negative: scary peak, hard light, quick cuts, ordinary illustration with no sign of the method, readable text, neon glow, hyper-detail on faces, photo texture, existing characters, hard digital edge, sharp vector edges, fast action, generic hero on a cliff, book cover pose, unclear action, two unrelated scenes, plot written as text, portrait of an author, copied film frame

### Letters and diaries `letters-and-diaries`
- Look: handwriting-like strokes, stamps, pressed flowers and gaps between dates
- Signature move: ink writes, dries, and the picture rises from the paper
- What makes it this style: paper ages, different hands, objects tucked in, missing page
- Recipe: `document` (code). Story: `tell-letters-and-diaries`
- Negative: fake readable text, modern mail, clutter, ordinary illustration with no sign of the method, fake seals, gibberish paragraphs, floating paper, perfect clean edges, real private data, invented quotes, unreadable scroll, fake stamps, generic hero on a cliff, book cover pose, unclear action, two unrelated scenes, plot written as text, portrait of an author, copied film frame

### Found documents `found-documents`
- Look: reports, photos, tickets and tapes that tell a story no one narrates
- Signature move: each document is laid on the last until one edge lines up
- What makes it this style: stamps blank, clips, varied paper, matching edge
- Recipe: `evidence` (code). Story: `tell-found-documents`
- Negative: narrator, readable fake names, ordinary illustration with no sign of the method, readable text, fake seals, gibberish paragraphs, floating paper, perfect clean edges, real private data, real accused people, string with no relation, generic hero on a cliff, book cover pose, unclear action, two unrelated scenes, plot written as text, portrait of an author, copied film frame

### Wordless picture story `wordless-picture-story`
- Look: sequence of clear images, gesture and repeated objects, no lettering
- Signature move: a pointing hand leads the eye to the next picture
- What makes it this style: strong gesture, colour cue, readable order
- Recipe: `page` (code). Story: `tell-wordless-picture-story`
- Negative: captions, balloons, clutter, ordinary illustration with no sign of the method, readable text, fake seals, gibberish paragraphs, floating paper, perfect clean edges, real private data, text smaller than 3 percent of the frame, generic hero on a cliff, book cover pose, unclear action, two unrelated scenes, plot written as text, portrait of an author, copied film frame

### Second-person choice story `second-person-choice-story`
- Look: you stand at a fork with two lit paths and see the result of each
- Signature move: the path splits, one greys out, and the other opens
- What makes it this style: hands in view, clear two-way choice, consequence image
- Recipe: `gameplay` (model). Story: `tell-second-person-choice-story`
- Negative: endless options, text menu, known game, ordinary illustration with no sign of the method, readable text, film poster, real game character, nonsense hud, mixed resolutions, unreadable numbers, film camera, real game assets, generic hero on a cliff, book cover pose, unclear action, two unrelated scenes, plot written as text, portrait of an author, copied film frame

### Oral call and response `oral-call-and-response`
- Look: teller and crowd share rhythm, hands and echoing gestures
- Signature move: the crowd repeats each gesture larger than before
- What makes it this style: circle, clapping hands, instrument, dusk light
- Recipe: `performance` (model). Story: `tell-oral-call-and-response`
- Negative: silent crowd, stage star, text, ordinary illustration with no sign of the method, readable text, generic costume, mixed culture, modern prop, distorted hands, caricature of a people, modern dance moves, random costumes, generic hero on a cliff, book cover pose, unclear action, two unrelated scenes, plot written as text, portrait of an author, copied film frame

### Stained-glass saint's life `stained-glass-saint-s-life`
- Look: a life in lit panels read from bottom to top
- Signature move: light climbs panel by panel and colour falls on the floor
- What makes it this style: lead lines, jewel glass, clear gesture, attribute object
- Recipe: `glass` (code). Story: `tell-stained-glass-saint-s-life`
- Negative: photo faces, random panels, modern text, ordinary illustration with no sign of the method, readable text, modern perspective, mixed cultures, fake sacred text, random symbols, plastic shine, modern dress, opaque fills, lead lines drifting, generic hero on a cliff, book cover pose, unclear action, two unrelated scenes, plot written as text, portrait of an author, copied film frame

### Processional frieze `processional-frieze`
- Look: carved figures walk one way past the viewer, each carrying one fact
- Signature move: the light rakes along the stone and figures take one step
- What makes it this style: profile figures, repeating rhythm, worn stone, one break in line
- Recipe: `relief` (model). Story: `tell-processional-frieze`
- Negative: depth, front faces, colour photo, ordinary illustration with no sign of the method, readable text, melted joints, printed texture over wrong form, impossible weave, generic ornament, cgi shine, rubber stone, modern faces, generic hero on a cliff, book cover pose, unclear action, two unrelated scenes, plot written as text, portrait of an author, copied film frame

### Scroll journey `scroll-journey`
- Look: one long unbroken land with the same traveller appearing many times
- Signature move: the scroll moves sideways and never cuts as seasons change
- What makes it this style: repeated traveller, mist bands, changing season, no frame
- Recipe: `scroll` (code). Story: `tell-scroll-journey`
- Negative: cuts, vertical page, single moment, ordinary illustration with no sign of the method, readable text, western shading, filled sky, fake characters, calligraphy gibberish, glossy colour, mixed cultures, vertical pans, page flips, generic hero on a cliff, book cover pose, unclear action, two unrelated scenes, plot written as text, portrait of an author, copied film frame

### Radio play visualised `radio-play-visualised`
- Look: dark screen where sound draws only what it touches
- Signature move: a footstep lights the floor, a door sound lights the door
- What makes it this style: black ground, sound-shaped light, few outlines, silence as dark
- Recipe: `audioviz` (code). Story: `tell-radio-play-visualised`
- Negative: full picture, waveform bar only, text, ordinary illustration with no sign of the method, readable text, 3d bars, brand logos, random numbers, legend far away, unreadable labels, decoration, fake random bars, generic hero on a cliff, book cover pose, unclear action, two unrelated scenes, plot written as text, portrait of an author, copied film frame

### Living museum exhibit `living-museum-exhibit`
- Look: dioramas behind glass that move when a visitor leans in
- Signature move: the case light switches on and the tiny scene performs once
- What makes it this style: glass reflection, small figures, label blank, dark hall
- Recipe: `miniature` (model). Story: `tell-living-museum-exhibit`
- Negative: real museum, gore, full size, ordinary illustration with no sign of the method, readable text, cg smoothness, human scale depth of field, perfect symmetry, melted edges, floating pieces, human-scale physics, generic hero on a cliff, book cover pose, unclear action, two unrelated scenes, plot written as text, portrait of an author, copied film frame

## Hooks

Group rules. Palette: the palette of the video's own style, the first frame clearest. Staging: the first frame of a video: one subject, one line of words if any. Details that prove it: the hook readable in one second at phone size. Keep out: clickbait that the video does not pay off, slop words.

### Result-first hook `result-first-hook`
- Look: result-first hook: the video opens on the finished result or the end state, then asks how it got there
- Signature move: the end result fills the frame, then time rewinds to the start
- What makes it this style: the finished thing large and clear in the first frame, a short line that promises the how
- Recipe: `cinema` (model). Story: `story`
- Negative: a slow build up first, a result that the video never explains, clickbait that the video does not pay off, slop words, poster collage, random lens flare, modern props in period scenes, plastic faces, cluttered frame, drone or orbit in every shot, constant slow motion, generic hero on a cliff, book cover pose, unclear action, two unrelated scenes, plot written as text, portrait of an author, copied film frame

### Question hook `question-hook`
- Look: question hook: the first frame asks one concrete question the viewer can picture and can not answer yet
- Signature move: the question lands on screen over the picture that raises it
- What makes it this style: one picture that makes the question visible, the question under eight words
- Recipe: `cinema` (model). Story: `story`
- Negative: a vague question, clickbait, clickbait that the video does not pay off, slop words, poster collage, random lens flare, modern props in period scenes, plastic faces, cluttered frame, drone or orbit in every shot, constant slow motion, generic hero on a cliff, book cover pose, unclear action, two unrelated scenes, plot written as text, portrait of an author, copied film frame

### Contrarian hook `contrarian-hook`
- Look: contrarian hook: the opening states what most people believe and then says it is wrong, with the picture proving the doubt
- Signature move: the common belief appears and is struck through
- What makes it this style: the belief written plainly, then crossed out or overturned by the picture
- Recipe: `cinema` (model). Story: `story`
- Negative: a straw man, a claim the video can not back up, clickbait that the video does not pay off, slop words, poster collage, random lens flare, modern props in period scenes, plastic faces, cluttered frame, drone or orbit in every shot, constant slow motion, generic hero on a cliff, book cover pose, unclear action, two unrelated scenes, plot written as text, portrait of an author, copied film frame

### Stakes hook `stakes-hook`
- Look: stakes hook: the opening shows what can be lost or won in the first seconds: a number, a deadline, a danger
- Signature move: the danger or the number arrives first, then the person facing it
- What makes it this style: the stake concrete and visible: a number, a clock, an edge, a crowd
- Recipe: `cinema` (model). Story: `story`
- Negative: invented danger, vague stakes, a stake that never comes back, clickbait that the video does not pay off, slop words, poster collage, random lens flare, modern props in period scenes, plastic faces, cluttered frame, drone or orbit in every shot, constant slow motion, generic hero on a cliff, book cover pose, unclear action, two unrelated scenes, plot written as text, portrait of an author, copied film frame

### Mystery object hook `mystery-object-hook`
- Look: mystery object hook: the video opens on a strange object or detail with no explanation, lit like evidence
- Signature move: the camera pushes in on the strange object and stops
- What makes it this style: one odd object or detail, isolated, lit from the side, nothing else explained
- Recipe: `cinema` (model). Story: `story`
- Negative: a cluttered frame, the object named at once, clickbait that the video does not pay off, slop words, poster collage, random lens flare, modern props in period scenes, plastic faces, cluttered frame, drone or orbit in every shot, constant slow motion, generic hero on a cliff, book cover pose, unclear action, two unrelated scenes, plot written as text, portrait of an author, copied film frame

### Pattern interrupt hook `pattern-interrupt-hook`
- Look: pattern interrupt hook: the first second breaks what the viewer expects in the feed: a sudden cut, an odd angle, a sound or an object where it should not be
- Signature move: a calm frame is broken by one unexpected thing
- What makes it this style: one surprising element in an ordinary frame, readable in a second, tied to the topic
- Recipe: `cinema` (model). Story: `story`
- Negative: random shock unrelated to the topic, a fake glitch, clickbait that the video does not pay off, slop words, poster collage, random lens flare, modern props in period scenes, plastic faces, cluttered frame, drone or orbit in every shot, constant slow motion, generic hero on a cliff, book cover pose, unclear action, two unrelated scenes, plot written as text, portrait of an author, copied film frame

### Direct address hook `direct-address-hook`
- Look: direct address hook: the speaker or the words talk to the viewer as "you" about something they did today, close and eye level
- Signature move: the speaker leans into the lens on the word you
- What makes it this style: eye-level close framing, one short line with "you", the object they use in shot
- Recipe: `cinema` (model). Story: `story`
- Negative: shouting, pointing at the lens, "you won't believe", clickbait that the video does not pay off, slop words, poster collage, random lens flare, modern props in period scenes, plastic faces, cluttered frame, drone or orbit in every shot, constant slow motion, generic hero on a cliff, book cover pose, unclear action, two unrelated scenes, plot written as text, portrait of an author, copied film frame

### Visual paradox hook `visual-paradox-hook`
- Look: visual paradox hook: the first frame shows something that looks impossible: a wrong scale, a wrong place, a contradiction the video will explain
- Signature move: the impossible picture holds for a beat before anything moves
- What makes it this style: one clear contradiction, everything else normal, real-looking scale
- Recipe: `cinema` (model). Story: `story`
- Negative: fake impossible images passed off as real, several paradoxes at once, clickbait that the video does not pay off, slop words, poster collage, random lens flare, modern props in period scenes, plastic faces, cluttered frame, drone or orbit in every shot, constant slow motion, generic hero on a cliff, book cover pose, unclear action, two unrelated scenes, plot written as text, portrait of an author, copied film frame
