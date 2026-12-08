# Lighting

297 styles. Each style lists its look, its signature move, what makes it this style, its video recipe and story shape, and its own negative prompt. Add the shared negative from `references/image-prompt.md` to every negative.

## Section rules

- Shape language: simple readable forms so the light can be seen
- Line and edges: shadow edges follow the size and distance of the source
- Viewpoint: the named source, direction, quality, contrast and colour are exact; everything else stays ordinary
- Material: real skin, cloth, wall and glass that answer the light correctly
- Colour: a limited palette led by the light itself
- Keep out: light with no reason, second key, lamps and stands in view, plastic skin, equal brightness everywhere, filter look, lens flare unless named

## Face patterns

Group rules. Palette: natural skin against a quiet dark or mid wall. Staging: head turned so the named shadow can be read, eyes on the upper third. Details that prove it: the exact nose shadow, cheek shadow and catchlight of the pattern. Keep out: two nose shadows, light from the wrong side, plastic skin.

### Loop lighting `loop-lighting`
- Look: A small nose shadow curves down toward the corner of the mouth
- Best for: everyday dialogue, presenters, flattering portraits
- Signature move: the head turns a little and the loop grows or shrinks
- What makes it this style: key about 35 degrees to the side and above eye level, short loop shadow that does not touch the cheek shadow
- Recipe: `cinema` (model). Story: `interview`
- Negative: nose shadow reaching the lip, flat front light, two nose shadows, light from the wrong side, poster collage, random lens flare, modern props in period scenes, plastic faces, cluttered frame, drone or orbit in every shot, constant slow motion, light with no reason, lamps and stands in view, equal brightness everywhere, filter look, lens flare unless named

### Butterfly lighting `butterfly-lighting`
- Look: A high front key puts a small wing-shaped shadow under the nose
- Best for: glamour, beauty, old Hollywood
- Signature move: chin lifts until the shadow sits exactly under the nose
- What makes it this style: key high and straight in front, symmetrical shadow under nose and chin, carved cheekbones
- Recipe: `fashion` (model). Story: `close`
- Negative: side shadow, shadow over the lips, dead eye sockets, two nose shadows, light from the wrong side, modern zips on old dress, merged layers, distorted hands, sexualised pose, mixed decades, brand logo, costume changing, melting hands, modern shoes on old dress, light with no reason, lamps and stands in view, equal brightness everywhere, filter look, lens flare unless named

### Split lighting `split-lighting`
- Look: One half of the face is lit and the other half is dark
- Best for: secrets, rivals, double lives
- Signature move: the person turns from half dark to fully lit as the truth comes out
- What makes it this style: key at 90 degrees to the face, shadow line runs down the middle of nose and chin
- Recipe: `cinema` (model). Story: `reveal`
- Negative: light on both cheeks, fill in the dark half, two nose shadows, light from the wrong side, poster collage, random lens flare, modern props in period scenes, plastic faces, cluttered frame, drone or orbit in every shot, constant slow motion, light with no reason, lamps and stands in view, equal brightness everywhere, filter look, lens flare unless named

### Broad lighting `broad-lighting`
- Look: The wide side of the face turned to camera gets the key
- Best for: thin faces, friendly presenters
- Signature move: slow turn keeps the near cheek bright
- What makes it this style: face three-quarter, near cheek and ear bright, far side in soft shadow
- Recipe: `photolive` (model). Story: `interview`
- Negative: far cheek brighter than near cheek, two nose shadows, light from the wrong side, fake blur, double limbs, hdr halo, oversaturation, composite edges, warped faces, video-game camera, light with no reason, lamps and stands in view, equal brightness everywhere, filter look, lens flare unless named

### Short lighting `short-lighting`
- Look: The narrow far side of the face is lit and the near side falls dark
- Best for: drama, sculpted faces, cinema dialogue
- Signature move: camera drifts around the shadow side
- What makes it this style: key from the far side, near cheek in shadow, bright edge along nose and brow
- Recipe: `cinema` (model). Story: `scene`
- Negative: near cheek brightest, flat face, two nose shadows, light from the wrong side, poster collage, random lens flare, modern props in period scenes, plastic faces, cluttered frame, drone or orbit in every shot, constant slow motion, light with no reason, lamps and stands in view, equal brightness everywhere, filter look, lens flare unless named

### Clamshell lighting `clamshell-lighting`
- Look: One soft light above and one softer light below close around the face
- Best for: beauty, skincare, makeup
- Signature move: tiny push in as the skin glows
- What makes it this style: large soft key high in front, weaker soft light below chin, two catchlights
- Recipe: `fashion` (model). Story: `close`
- Negative: under-chin shadow, horror underlight, two nose shadows, light from the wrong side, modern zips on old dress, merged layers, distorted hands, sexualised pose, mixed decades, brand logo, costume changing, melting hands, modern shoes on old dress, light with no reason, lamps and stands in view, equal brightness everywhere, filter look, lens flare unless named

### Rim light portrait `rim-light-portrait`
- Look: A thin bright line from behind draws the edge of the head
- Best for: mystery, heroes, posters
- Signature move: the front light arrives after the edge
- What makes it this style: bright edges on hair and shoulders, face mostly dark, dark background
- Recipe: `noirfilm` (model). Story: `reveal`
- Negative: bright face, glow without a source, two nose shadows, light from the wrong side, poster collage, random lens flare, modern props in period scenes, plastic faces, cluttered frame, flat light, bright colour, light with no reason, lamps and stands in view, equal brightness everywhere, filter look, lens flare unless named

### Hair light `hair-light`
- Look: A small light from above and behind lifts dark hair off the background
- Best for: interviews, dark hair on dark walls
- Signature move: the head moves and the highlight slides over the hair
- What makes it this style: soft highlight on crown and shoulder, no spill on nose
- Recipe: `photolive` (model). Story: `interview`
- Negative: nose lit from behind, white halo, two nose shadows, light from the wrong side, fake blur, double limbs, hdr halo, oversaturation, composite edges, warped faces, video-game camera, light with no reason, lamps and stands in view, equal brightness everywhere, filter look, lens flare unless named

### Kicker light `kicker-light`
- Look: A low light from behind and to the side scrapes the cheek and jaw
- Best for: tough characters, sports, action
- Signature move: jaw turns into and out of the kick
- What makes it this style: bright streak along jaw and cheekbone on the shadow side, warm or cool against the key
- Recipe: `cinema` (model). Story: `scene`
- Negative: front light, streak on both sides, two nose shadows, light from the wrong side, poster collage, random lens flare, modern props in period scenes, plastic faces, cluttered frame, drone or orbit in every shot, constant slow motion, light with no reason, lamps and stands in view, equal brightness everywhere, filter look, lens flare unless named

### Cross light on two people `cross-light-on-two-people`
- Look: Two keys from opposite sides each light one face and rim the other
- Best for: two-person dialogue, talk scenes
- Signature move: cut between the two singles without moving a light
- What makes it this style: each face keyed from its far side, each head rimmed by the other lamp
- Recipe: `cinema` (model). Story: `debate`
- Negative: double shadows on one face, flat front light, two nose shadows, light from the wrong side, poster collage, random lens flare, modern props in period scenes, plastic faces, cluttered frame, drone or orbit in every shot, constant slow motion, light with no reason, lamps and stands in view, equal brightness everywhere, filter look, lens flare unless named

### Underlight `underlight`
- Look: Light from below turns every shadow upside down
- Best for: fear, campfire stories, villains
- Signature move: the flame or screen lowers and the shadows climb
- What makes it this style: key below the chin, shadows of nose and brows go up, lit nostrils and lids
- Recipe: `folkhorror` (model). Story: `mystery`
- Negative: light from above, normal nose shadow, two nose shadows, light from the wrong side, gore, jump face, many monsters, clean cgi, cheap red eyes, long text, full monster reveal early, mixed cultures, light with no reason, lamps and stands in view, equal brightness everywhere, filter look, lens flare unless named

### Top light `top-light`
- Look: Light straight from above hides the eyes in their sockets
- Best for: power, crime, interrogation
- Signature move: the head lifts and the eyes appear at last
- What makes it this style: bright crown, nose and shoulders, black eye sockets, dark background
- Recipe: `cinema` (model). Story: `scene`
- Negative: catchlights while the head is down, side light, two nose shadows, light from the wrong side, poster collage, random lens flare, modern props in period scenes, plastic faces, cluttered frame, drone or orbit in every shot, constant slow motion, light with no reason, lamps and stands in view, equal brightness everywhere, filter look, lens flare unless named

### Flat front light `flat-front-light`
- Look: Light from beside the lens removes nearly every shadow
- Best for: pop, flash fashion, comedy
- Signature move: nothing in the light moves, the person does
- What makes it this style: no nose shadow, even skin, hard outline shadow right behind
- Recipe: `subculture` (model). Story: `interview`
- Negative: side shadows, moody falloff, two nose shadows, light from the wrong side, modern zips on old dress, merged layers, distorted hands, sexualised pose, mixed decades, brand logo, caricature, light with no reason, lamps and stands in view, equal brightness everywhere, filter look, lens flare unless named

### Three-quarter back key `three-quarter-back-key`
- Look: The key comes from behind the shoulder so the near side stays in shade
- Best for: serious drama, documentary portraits
- Signature move: the person turns toward the light on the key word
- What makes it this style: far cheek lit, near side two stops darker but readable, bright hair edge
- Recipe: `cinema` (model). Story: `essay`
- Negative: front light, black featureless face, two nose shadows, light from the wrong side, poster collage, random lens flare, modern props in period scenes, plastic faces, cluttered frame, drone or orbit in every shot, constant slow motion, light with no reason, lamps and stands in view, equal brightness everywhere, filter look, lens flare unless named

### Catchlight eye light `catchlight-eye-light`
- Look: A tiny reflection in the eyes brings a dark face to life
- Best for: thought, hope, the decision
- Signature move: the light in the eyes arrives with the thought
- What makes it this style: low-key face with one clear bright dot in each eye at the same clock position
- Recipe: `cinema` (model). Story: `close`
- Negative: no catchlight, many random dots, two nose shadows, light from the wrong side, poster collage, random lens flare, modern props in period scenes, plastic faces, cluttered frame, drone or orbit in every shot, constant slow motion, light with no reason, lamps and stands in view, equal brightness everywhere, filter look, lens flare unless named

### Ring light face `ring-light-face`
- Look: A ring around the lens gives circles in the eyes and a soft halo shadow
- Best for: beauty vlogs, tutorials, shorts
- Signature move: creator leans in and the circles grow
- What makes it this style: ring-shaped catchlights, even skin, thin soft shadow all around on a close wall
- Recipe: `phone` (model). Story: `interview`
- Negative: window catchlight, side shadow, two nose shadows, light from the wrong side, posing, beauty retouching, cinematic orange and teal, duplicate people, perfect set, deformed hands, cinema lighting, 16:9 bars, light with no reason, lamps and stands in view, equal brightness everywhere, filter look, lens flare unless named

### Triangle headshot light `triangle-headshot-light`
- Look: Three strips around the lens make a bright modern headshot
- Best for: actor headshots, commercials
- Signature move: the expression changes, the triangle stays in the eyes
- What makes it this style: triangle of catchlights, clean skin, white background
- Recipe: `photolive` (model). Story: `interview`
- Negative: single dull catchlight, grey background, two nose shadows, light from the wrong side, fake blur, double limbs, hdr halo, oversaturation, composite edges, warped faces, video-game camera, light with no reason, lamps and stands in view, equal brightness everywhere, filter look, lens flare unless named

### Double rim light `double-rim-light`
- Look: Two lights from behind outline both sides and leave the middle dark
- Best for: athletes, boxers, hero entrances
- Signature move: front fill rises until we know who it is
- What makes it this style: bright line on both cheeks and shoulders, dark centre, black background
- Recipe: `cinema` (model). Story: `reveal`
- Negative: one rim only, lit face, two nose shadows, light from the wrong side, poster collage, random lens flare, modern props in period scenes, plastic faces, cluttered frame, drone or orbit in every shot, constant slow motion, light with no reason, lamps and stands in view, equal brightness everywhere, filter look, lens flare unless named

### Far-side window key `far-side-window-key`
- Look: A large window beyond the person wraps the far cheek and fades toward us
- Best for: naturalistic drama, interviews
- Signature move: clouds dim and return the window
- What makes it this style: soft wide key from far side, gradual falloff across the face, dark near side
- Recipe: `cinema` (model). Story: `essay`
- Negative: hard nose shadow, flat face, two nose shadows, light from the wrong side, poster collage, random lens flare, modern props in period scenes, plastic faces, cluttered frame, drone or orbit in every shot, constant slow motion, light with no reason, lamps and stands in view, equal brightness everywhere, filter look, lens flare unless named

### Profile edge light `profile-edge-light`
- Look: A side face drawn by one line of light
- Best for: biography, title cards, contemplation
- Signature move: the profile turns into shadow at the end
- What makes it this style: forehead, nose, lips and chin traced by light, rest dark
- Recipe: `cinema` (model). Story: `bio`
- Negative: front face, broken line, two nose shadows, light from the wrong side, poster collage, random lens flare, modern props in period scenes, plastic faces, cluttered frame, drone or orbit in every shot, constant slow motion, light with no reason, lamps and stands in view, equal brightness everywhere, filter look, lens flare unless named

## Setups and ratios

Group rules. Palette: neutral key, fill and wall kept in clear steps of brightness. Staging: one person, medium close, wall far enough behind to be lit apart. Details that prove it: the stated number of sources and the stated difference between both sides. Keep out: extra sources, glow with no lamp, visible stands.

### Three-point lighting `three-point-lighting`
- Look: Key, fill and back light give a face shape, detail and separation
- Best for: the base setup for any person
- Signature move: fill fades out and the same face turns dramatic
- What makes it this style: clear key side, half-bright fill side, edge on hair and shoulder, quieter background
- Recipe: `host` (model). Story: `interview`
- Negative: flat face, missing edge, three equal shadows, extra sources, glow with no lamp, visible stands, celebrity likeness, extra fingers, warped teeth, floating microphone, channel logo, real person likeness, drifting face, light with no reason, lamps and stands in view, equal brightness everywhere, filter look, lens flare unless named

### Four-point lighting `four-point-lighting`
- Look: Three-point plus a fourth light on the background
- Best for: studio interviews, courses
- Signature move: background light comes up last
- What makes it this style: key, fill, hair light and a soft pool on the wall behind
- Recipe: `host` (model). Story: `interview`
- Negative: black hole behind the head, extra sources, glow with no lamp, visible stands, celebrity likeness, extra fingers, warped teeth, floating microphone, channel logo, real person likeness, drifting face, light with no reason, lamps and stands in view, equal brightness everywhere, filter look, lens flare unless named

### One-light setup `one-light-setup`
- Look: A single source does everything and the dark does the rest
- Best for: tension, portraits, small budgets
- Signature move: the person steps in and out of one light
- What makes it this style: one shadow direction, deep falloff, no fill
- Recipe: `cinema` (model). Story: `scene`
- Negative: invisible fill glow, extra sources, glow with no lamp, visible stands, poster collage, random lens flare, modern props in period scenes, plastic faces, cluttered frame, drone or orbit in every shot, constant slow motion, light with no reason, lamps and stands in view, equal brightness everywhere, filter look, lens flare unless named

### Ratio 2 to 1 `ratio-2-to-1`
- Look: The bright side has twice the light of the shadow side
- Best for: news, comedy, corporate
- Signature move: hold, the mood stays friendly
- What makes it this style: one stop between both sides of the face, soft visible shape
- Recipe: `host` (model). Story: `interview`
- Negative: black shadow side, no shape, extra sources, glow with no lamp, visible stands, celebrity likeness, extra fingers, warped teeth, floating microphone, channel logo, real person likeness, drifting face, light with no reason, lamps and stands in view, equal brightness everywhere, filter look, lens flare unless named

### Ratio 4 to 1 `ratio-4-to-1`
- Look: The shadow side is two stops darker and still readable
- Best for: drama, prestige interviews
- Signature move: the shadow side turns to us on the doubt
- What makes it this style: clear modelling, detail kept in the dark cheek
- Recipe: `cinema` (model). Story: `scene`
- Negative: flat face, crushed cheek, extra sources, glow with no lamp, visible stands, poster collage, random lens flare, modern props in period scenes, plastic faces, cluttered frame, drone or orbit in every shot, constant slow motion, light with no reason, lamps and stands in view, equal brightness everywhere, filter look, lens flare unless named

### Ratio 8 to 1 `ratio-8-to-1`
- Look: The shadow side is three stops down and nearly disappears
- Best for: thriller, noir, danger
- Signature move: only the bright side speaks
- What makes it this style: strong bright side, dark side with only a hint of eye
- Recipe: `noirfilm` (model). Story: `mystery`
- Negative: visible fill, grey background, extra sources, glow with no lamp, visible stands, poster collage, random lens flare, modern props in period scenes, plastic faces, cluttered frame, flat light, bright colour, light with no reason, lamps and stands in view, equal brightness everywhere, filter look, lens flare unless named

### Ratio 16 to 1 `ratio-16-to-1`
- Look: The dark side is gone and only the lit shape remains
- Best for: horror, graphic novels, final warnings
- Signature move: the dark swallows one feature at a time
- What makes it this style: four stops between sides, black shadow side, small bright area
- Recipe: `noirfilm` (model). Story: `reveal`
- Negative: grey blacks, filled eyes, extra sources, glow with no lamp, visible stands, poster collage, random lens flare, modern props in period scenes, plastic faces, cluttered frame, flat light, bright colour, light with no reason, lamps and stands in view, equal brightness everywhere, filter look, lens flare unless named

### Book light `book-light`
- Look: A light bounced off a white card then through cloth becomes very soft
- Best for: close-ups, beauty in drama
- Signature move: the person leans forward into softness
- What makes it this style: large wrapping source from one side, almost no shadow edge, smooth cheek gradient
- Recipe: `cinema` (model). Story: `essay`
- Negative: hard nose shadow, small catchlight, extra sources, glow with no lamp, visible stands, poster collage, random lens flare, modern props in period scenes, plastic faces, cluttered frame, drone or orbit in every shot, constant slow motion, light with no reason, lamps and stands in view, equal brightness everywhere, filter look, lens flare unless named

### Cove light `cove-light`
- Look: A curved wall of bounced light wraps half the room around a face
- Best for: long takes, actors who move
- Signature move: the actor walks and the light never breaks
- What makes it this style: huge curved soft source around one side, continuous wrap, tiny falloff
- Recipe: `cinema` (model). Story: `scene`
- Negative: several hard shadows, extra sources, glow with no lamp, visible stands, poster collage, random lens flare, modern props in period scenes, plastic faces, cluttered frame, drone or orbit in every shot, constant slow motion, light with no reason, lamps and stands in view, equal brightness everywhere, filter look, lens flare unless named

### Negative fill `negative-fill`
- Look: Black cloth beside the face takes light away and brings back shape
- Best for: overcast days, white rooms
- Signature move: the black card slides in and the cheek darkens
- What makes it this style: soft daylight face with one cheek deepened by a dark surface
- Recipe: `cinema` (model). Story: `essay`
- Negative: added lamp, hard edge, extra sources, glow with no lamp, visible stands, poster collage, random lens flare, modern props in period scenes, plastic faces, cluttered frame, drone or orbit in every shot, constant slow motion, light with no reason, lamps and stands in view, equal brightness everywhere, filter look, lens flare unless named

### Bounce fill `bounce-fill`
- Look: A white card returns a little light into the shadow
- Best for: sunny faces, small crews
- Signature move: the card swings in and the eyes open
- What makes it this style: one hard key and gentle lifted shadows from the other side
- Recipe: `photolive` (model). Story: `demo`
- Negative: over-filled face, extra sources, glow with no lamp, visible stands, fake blur, double limbs, hdr halo, oversaturation, composite edges, warped faces, video-game camera, light with no reason, lamps and stands in view, equal brightness everywhere, filter look, lens flare unless named

### Upstage key `upstage-key`
- Look: The key comes from the side away from camera so shadows fall toward us
- Best for: film dialogue with depth
- Signature move: coverage changes, key stays on the far side
- What makes it this style: shadow side of every face toward the lens
- Recipe: `cinema` (model). Story: `scene`
- Negative: key from camera side, extra sources, glow with no lamp, visible stands, poster collage, random lens flare, modern props in period scenes, plastic faces, cluttered frame, drone or orbit in every shot, constant slow motion, light with no reason, lamps and stands in view, equal brightness everywhere, filter look, lens flare unless named

### Background halo `background-halo`
- Look: A soft round glow on the wall sits behind the head
- Best for: portraits, podcasts, courses
- Signature move: the halo widens as the talk opens
- What makes it this style: round gradient directly behind the head, darker corners
- Recipe: `host` (model). Story: `interview`
- Negative: hard circle, off-centre glow, extra sources, glow with no lamp, visible stands, celebrity likeness, extra fingers, warped teeth, floating microphone, channel logo, real person likeness, drifting face, light with no reason, lamps and stands in view, equal brightness everywhere, filter look, lens flare unless named

### Checkerboard lighting `checkerboard-lighting`
- Look: Bright side against dark wall and dark side against bright wall
- Best for: classic interviews, paintings
- Signature move: the person turns and the pattern flips
- What makes it this style: lit cheek over dark wall, dark cheek over lit wall
- Recipe: `cinema` (model). Story: `debate`
- Negative: same tone behind both sides, extra sources, glow with no lamp, visible stands, poster collage, random lens flare, modern props in period scenes, plastic faces, cluttered frame, drone or orbit in every shot, constant slow motion, light with no reason, lamps and stands in view, equal brightness everywhere, filter look, lens flare unless named

### White seamless lighting `white-seamless-lighting`
- Look: Subject and background are lit apart until the background is pure white
- Best for: products, ads, cutouts
- Signature move: the person walks on and nothing else exists
- What makes it this style: clean white everywhere, soft contact shadow, normal skin
- Recipe: `photolive` (model). Story: `demo`
- Negative: grey patches, blown skin, extra sources, glow with no lamp, visible stands, fake blur, double limbs, hdr halo, oversaturation, composite edges, warped faces, video-game camera, light with no reason, lamps and stands in view, equal brightness everywhere, filter look, lens flare unless named

### Black void lighting `black-void-lighting`
- Look: The background gets no light at all
- Best for: testimony, dance, luxury
- Signature move: details arrive out of nothing
- What makes it this style: subject lit from sides, background pure black, no spill
- Recipe: `noirfilm` (model). Story: `interview`
- Negative: grey wall, visible corners, extra sources, glow with no lamp, visible stands, poster collage, random lens flare, modern props in period scenes, plastic faces, cluttered frame, flat light, bright colour, light with no reason, lamps and stands in view, equal brightness everywhere, filter look, lens flare unless named

### Green screen lighting `green-screen-lighting`
- Look: An even green wall and a separately lit person
- Best for: keying, hosts, effects
- Signature move: switch from green to the finished place
- What makes it this style: flat even green, person two metres forward, matching key direction, clean edges
- Recipe: `vfxhost` (model). Story: `demo`
- Negative: green spill, shadows on green, extra sources, glow with no lamp, visible stands, poster collage, random lens flare, modern props in period scenes, plastic faces, cluttered frame, effect with no reveal, light with no reason, lamps and stands in view, equal brightness everywhere, filter look, lens flare unless named

### Overhead coop light `overhead-coop-light`
- Look: A big soft box above lights everyone in a circle
- Best for: poker tables, offices, large groups
- Signature move: people circle the table and stay lit
- What makes it this style: soft top light on heads and table, dark walls, no hard shadow
- Recipe: `cinema` (model). Story: `scene`
- Negative: side key, black eyes, extra sources, glow with no lamp, visible stands, poster collage, random lens flare, modern props in period scenes, plastic faces, cluttered frame, drone or orbit in every shot, constant slow motion, light with no reason, lamps and stands in view, equal brightness everywhere, filter look, lens flare unless named

### Background gradient light `background-gradient-light`
- Look: One grazing light makes the wall fade from bright to dark
- Best for: portraits, title shots
- Signature move: the fade moves slowly across
- What makes it this style: smooth diagonal tone change behind a steady face
- Recipe: `photolive` (model). Story: `interview`
- Negative: banding, hot spot, extra sources, glow with no lamp, visible stands, fake blur, double limbs, hdr halo, oversaturation, composite edges, warped faces, video-game camera, light with no reason, lamps and stands in view, equal brightness everywhere, filter look, lens flare unless named

### Tabletop bounce light `tabletop-bounce-light`
- Look: A light on the table or page bounces up into the faces
- Best for: map planning, reading, cards
- Signature move: the page turns and the faces brighten
- What makes it this style: warm bounce from below on faces, bright paper, dark room
- Recipe: `cinema` (model). Story: `process`
- Negative: lamp in the eyes, horror underlight, extra sources, glow with no lamp, visible stands, poster collage, random lens flare, modern props in period scenes, plastic faces, cluttered frame, drone or orbit in every shot, constant slow motion, light with no reason, lamps and stands in view, equal brightness everywhere, filter look, lens flare unless named

## Key and contrast

Group rules. Palette: the stated share of dark and bright, colour kept simple. Staging: large dark or bright shapes first, the subject where they meet. Details that prove it: the balance of tones is visible at thumbnail size. Keep out: grey blacks where black is asked, filled shadows, random bright spots.

### Chiaroscuro `chiaroscuro`
- Look: Painterly light carves forms out of darkness
- Best for: painting looks, faith, betrayal
- Signature move: one gesture passes from dark into light
- What makes it this style: one strong warm side key, rich dark brown shadows, lit hands and face only
- Recipe: `oil` (model). Story: `scene`
- Negative: even light, blue shadows, grey blacks where black is asked, filled shadows, random bright spots, photo under a paint filter, uniform strokes, airbrushed skin, frame, museum wall, photo movement under a filter, swimming texture, light with no reason, lamps and stands in view, equal brightness everywhere, filter look, lens flare unless named

### Mid-key lighting `mid-key-lighting`
- Look: A full range from dark to bright with no extreme
- Best for: everyday drama, documentary
- Signature move: hold, let performance lead
- What makes it this style: balanced tones, soft shape, detail at both ends
- Recipe: `cinema` (model). Story: `scene`
- Negative: crushed blacks, white glow, grey blacks where black is asked, filled shadows, random bright spots, poster collage, random lens flare, modern props in period scenes, plastic faces, cluttered frame, drone or orbit in every shot, constant slow motion, light with no reason, lamps and stands in view, equal brightness everywhere, filter look, lens flare unless named

### Pool of light `pool-of-light`
- Look: A small circle of light in a large darkness
- Best for: loneliness, stage, confession
- Signature move: the person walks into the pool, then out
- What makes it this style: round lit floor, one person inside, darkness all around
- Recipe: `performance` (model). Story: `parable`
- Negative: lit room, many pools, grey blacks where black is asked, filled shadows, random bright spots, generic costume, mixed culture, modern prop, distorted hands, caricature of a people, modern dance moves, random costumes, light with no reason, lamps and stands in view, equal brightness everywhere, filter look, lens flare unless named

### Multiple pools of light `multiple-pools-of-light`
- Look: Islands of light with dark between them
- Best for: corridors, car parks, suspense walks
- Signature move: someone passes light, dark, light, dark
- What makes it this style: row of separate lit circles down a space
- Recipe: `noirfilm` (model). Story: `journey`
- Negative: continuous light, grey blacks where black is asked, filled shadows, random bright spots, poster collage, random lens flare, modern props in period scenes, plastic faces, cluttered frame, flat light, bright colour, light with no reason, lamps and stands in view, equal brightness everywhere, filter look, lens flare unless named

### Practicals only `practicals-only`
- Look: Only lamps you can see light the scene
- Best for: intimate evenings, realism
- Signature move: someone switches one off
- What makes it this style: visible lamps, warm falloff, dark corners, true spill on walls
- Recipe: `cinema` (model). Story: `scene`
- Negative: light with no visible source, grey blacks where black is asked, filled shadows, random bright spots, poster collage, random lens flare, modern props in period scenes, plastic faces, cluttered frame, drone or orbit in every shot, constant slow motion, light with no reason, lamps and stands in view, equal brightness everywhere, filter look, lens flare unless named

### Underexposed night interior `underexposed-night-interior`
- Look: Exposed for the window and lamps so people are shapes
- Best for: secrets, sleep, dread
- Signature move: a face crosses the only bright spot
- What makes it this style: dim tones two stops under, readable shapes, one bright accent
- Recipe: `cinema` (model). Story: `mystery`
- Negative: noise, grey wash, lit faces, grey blacks where black is asked, filled shadows, random bright spots, poster collage, random lens flare, modern props in period scenes, plastic faces, cluttered frame, drone or orbit in every shot, constant slow motion, light with no reason, lamps and stands in view, equal brightness everywhere, filter look, lens flare unless named

### Overexposed white-out `overexposed-white-out`
- Look: Light burns past white and eats the edges
- Best for: memory, death, heaven
- Signature move: the figure dissolves into brightness
- What makes it this style: blown window, glowing edges, pale low-contrast figure
- Recipe: `dream` (model). Story: `essay`
- Negative: grey whites, dark figure, grey blacks where black is asked, filled shadows, random bright spots, generic collage, random neon, too many symbols, text, mixed aesthetics, glossy stock photo, jump scares, many objects, light with no reason, lamps and stands in view, equal brightness everywhere, filter look, lens flare unless named

### Half and half frame `half-and-half-frame`
- Look: The frame itself is split between lit and dark
- Best for: choices, opposites
- Signature move: a person crosses the line
- What makes it this style: vertical border of light and dark, one person on each side
- Recipe: `noirfilm` (model). Story: `debate`
- Negative: even frame, grey blacks where black is asked, filled shadows, random bright spots, poster collage, random lens flare, modern props in period scenes, plastic faces, cluttered frame, flat light, bright colour, light with no reason, lamps and stands in view, equal brightness everywhere, filter look, lens flare unless named

### Hot background dark subject `hot-background-dark-subject`
- Look: The room behind is bright and the person in front stays dark
- Best for: exits, uncertainty, news scrums
- Signature move: camera circles to the lit side
- What makes it this style: face three stops under a bright background, shape still readable
- Recipe: `cinema` (model). Story: `scene`
- Negative: lit front face, grey blacks where black is asked, filled shadows, random bright spots, poster collage, random lens flare, modern props in period scenes, plastic faces, cluttered frame, drone or orbit in every shot, constant slow motion, light with no reason, lamps and stands in view, equal brightness everywhere, filter look, lens flare unless named

### Dark background bright subject `dark-background-bright-subject`
- Look: The person glows and the place behind falls away
- Best for: focus, portraits, stage
- Signature move: background fades down as the story narrows
- What makes it this style: subject two stops over background, clean separation
- Recipe: `cinema` (model). Story: `bio`
- Negative: equal tones, grey blacks where black is asked, filled shadows, random bright spots, poster collage, random lens flare, modern props in period scenes, plastic faces, cluttered frame, drone or orbit in every shot, constant slow motion, light with no reason, lamps and stands in view, equal brightness everywhere, filter look, lens flare unless named

### Low-contrast veil `low-contrast-veil`
- Look: Haze and fill lift the blacks to soft grey
- Best for: dreams, mornings, nostalgia
- Signature move: slow drift, nothing sharp
- What makes it this style: milky blacks, pale light, soft edges
- Recipe: `dream` (model). Story: `essay`
- Negative: deep black, hard shadow, grey blacks where black is asked, filled shadows, random bright spots, generic collage, random neon, too many symbols, text, mixed aesthetics, glossy stock photo, jump scares, many objects, light with no reason, lamps and stands in view, equal brightness everywhere, filter look, lens flare unless named

### Hard graphic contrast `hard-graphic-contrast`
- Look: Two tones only with knife edges
- Best for: graphic novels, titles
- Signature move: shapes lock together then break
- What makes it this style: pure light and dark areas, sharp diagonals, no middle grey
- Recipe: `noirfilm` (model). Story: `story`
- Negative: gradients, soft edges, grey blacks where black is asked, filled shadows, random bright spots, poster collage, random lens flare, modern props in period scenes, plastic faces, cluttered frame, flat light, bright colour, light with no reason, lamps and stands in view, equal brightness everywhere, filter look, lens flare unless named

### Flat sitcom lighting `flat-sitcom-lighting`
- Look: Everyone is lit from everywhere so comedy can move
- Best for: sitcoms, kids shows, skits
- Signature move: actors cross, no one leaves the light
- What makes it this style: bright even room, soft multiple fills, visible faces at all marks
- Recipe: `tv` (model). Story: `comedy`
- Negative: mood shadows, dark corners, grey blacks where black is asked, filled shadows, random bright spots, celebrity likeness, extra fingers, warped teeth, floating microphone, channel logo, film grain on video eras, light with no reason, lamps and stands in view, equal brightness everywhere, filter look, lens flare unless named

## Light quality and tools

Group rules. Palette: one clean key, quiet wall that shows its shadow. Staging: subject and cast shadow both in frame. Details that prove it: shadow edge, catchlight shape and spread that the tool would make. Keep out: wrong catchlight, equipment in view unless named, mixed shadow edges.

### Hard light `hard-light`
- Look: A small source throws sharp black-edged shadows
- Best for: noir, desert sun, fashion
- Signature move: the shadow moves before the person
- What makes it this style: crisp shadow edges, bright highlights, clear texture
- Recipe: `noirfilm` (model). Story: `scene`
- Negative: soft shadow edge, blurred nose shadow, wrong catchlight, equipment in view unless named, mixed shadow edges, poster collage, random lens flare, modern props in period scenes, plastic faces, cluttered frame, flat light, bright colour, light with no reason, lamps and stands in view, equal brightness everywhere, filter look, lens flare unless named

### Soft light `soft-light`
- Look: A large close source melts shadows into gradients
- Best for: beauty, comfort, interviews
- Signature move: the face turns with no edge
- What makes it this style: smooth shadow transition, big catchlight, gentle skin
- Recipe: `photolive` (model). Story: `interview`
- Negative: sharp nose shadow, wrong catchlight, equipment in view unless named, mixed shadow edges, fake blur, double limbs, hdr halo, oversaturation, composite edges, warped faces, video-game camera, light with no reason, lamps and stands in view, equal brightness everywhere, filter look, lens flare unless named

### Softbox light `softbox-light`
- Look: A rectangle of even soft light with control at the edges
- Best for: portraits, food, products
- Signature move: box moves closer and the light softens
- What makes it this style: rectangular catchlight, soft shadow, dark surround
- Recipe: `photolive` (model). Story: `demo`
- Negative: round catchlight, wrong catchlight, equipment in view unless named, mixed shadow edges, fake blur, double limbs, hdr halo, oversaturation, composite edges, warped faces, video-game camera, light with no reason, lamps and stands in view, equal brightness everywhere, filter look, lens flare unless named

### Strip box light `strip-box-light`
- Look: A tall thin soft light paints a long edge
- Best for: body edges, bottles, athletes
- Signature move: strip slides and the edge travels down the body
- What makes it this style: long narrow highlight along arm, side or bottle
- Recipe: `fashion` (model). Story: `reveal`
- Negative: wide wrap, wrong catchlight, equipment in view unless named, mixed shadow edges, modern zips on old dress, merged layers, distorted hands, sexualised pose, mixed decades, brand logo, costume changing, melting hands, modern shoes on old dress, light with no reason, lamps and stands in view, equal brightness everywhere, filter look, lens flare unless named

### Octabox light `octabox-light`
- Look: A big round-cornered soft source for faces
- Best for: portraits, fashion
- Signature move: slow turn, catchlight stays round
- What makes it this style: near-round catchlight, soft loop shadow
- Recipe: `photolive` (model). Story: `interview`
- Negative: square catchlight, wrong catchlight, equipment in view unless named, mixed shadow edges, fake blur, double limbs, hdr halo, oversaturation, composite edges, warped faces, video-game camera, light with no reason, lamps and stands in view, equal brightness everywhere, filter look, lens flare unless named

### Beauty dish light `beauty-dish-light`
- Look: A metal bowl gives crisp glow between hard and soft
- Best for: beauty, editorial
- Signature move: chin turns, cheekbones flash
- What makes it this style: bright centre with fast falloff, crisp soft-edged nose shadow
- Recipe: `fashion` (model). Story: `close`
- Negative: flat soft fill, wrong catchlight, equipment in view unless named, mixed shadow edges, modern zips on old dress, merged layers, distorted hands, sexualised pose, mixed decades, brand logo, costume changing, melting hands, modern shoes on old dress, light with no reason, lamps and stands in view, equal brightness everywhere, filter look, lens flare unless named

### Umbrella light `umbrella-light`
- Look: A wide spilling soft source that fills the whole room
- Best for: groups, quick setups
- Signature move: group moves freely
- What makes it this style: broad soft light with spill on walls, round ribbed catchlight
- Recipe: `photolive` (model). Story: `interview`
- Negative: controlled edge, wrong catchlight, equipment in view unless named, mixed shadow edges, fake blur, double limbs, hdr halo, oversaturation, composite edges, warped faces, video-game camera, light with no reason, lamps and stands in view, equal brightness everywhere, filter look, lens flare unless named

### China ball light `china-ball-light`
- Look: A hanging paper globe glows softly in every direction
- Best for: dinners, parties, intimate rooms
- Signature move: people gather under the globe
- What makes it this style: warm round source above, soft shadows radiating out, bright walls
- Recipe: `cinema` (model). Story: `scene`
- Negative: hard beams, wrong catchlight, equipment in view unless named, mixed shadow edges, poster collage, random lens flare, modern props in period scenes, plastic faces, cluttered frame, drone or orbit in every shot, constant slow motion, light with no reason, lamps and stands in view, equal brightness everywhere, filter look, lens flare unless named

### Silk diffusion `silk-diffusion`
- Look: A cloth frame between sun and face turns noon into softness
- Best for: outdoor beauty, weddings
- Signature move: the silk flies in and the face relaxes
- What makes it this style: soft face while the ground around stays sunny
- Recipe: `photolive` (model). Story: `demo`
- Negative: hard nose shadow, wrong catchlight, equipment in view unless named, mixed shadow edges, fake blur, double limbs, hdr halo, oversaturation, composite edges, warped faces, video-game camera, light with no reason, lamps and stands in view, equal brightness everywhere, filter look, lens flare unless named

### Snoot light `snoot-light`
- Look: A tube narrows the light to a small spot
- Best for: clues, eyes, products
- Signature move: spot finds the object
- What makes it this style: small soft-edged circle on one detail, rest dark
- Recipe: `noirfilm` (model). Story: `object`
- Negative: wide spill, wrong catchlight, equipment in view unless named, mixed shadow edges, poster collage, random lens flare, modern props in period scenes, plastic faces, cluttered frame, flat light, bright colour, light with no reason, lamps and stands in view, equal brightness everywhere, filter look, lens flare unless named

### Grid honeycomb light `grid-honeycomb-light`
- Look: A honeycomb keeps soft light off the walls
- Best for: moody interviews
- Signature move: subject stays lit, room goes dark
- What makes it this style: soft face light, fast falloff, dark background
- Recipe: `photolive` (model). Story: `interview`
- Negative: spill on background, wrong catchlight, equipment in view unless named, mixed shadow edges, fake blur, double limbs, hdr halo, oversaturation, composite edges, warped faces, video-game camera, light with no reason, lamps and stands in view, equal brightness everywhere, filter look, lens flare unless named

### Barn door cut `barn-door-cut`
- Look: Metal flaps slice the beam into a straight band
- Best for: noir eyes, suspense
- Signature move: door closes to a slit across the eyes
- What makes it this style: straight-edged band of light across the face, dark above and below
- Recipe: `noirfilm` (model). Story: `close`
- Negative: soft vignette, wrong catchlight, equipment in view unless named, mixed shadow edges, poster collage, random lens flare, modern props in period scenes, plastic faces, cluttered frame, flat light, bright colour, light with no reason, lamps and stands in view, equal brightness everywhere, filter look, lens flare unless named

### Fresnel spot `fresnel-spot`
- Look: A lens spot gives a smooth-edged theatrical beam
- Best for: classic Hollywood, theatre
- Signature move: beam widens from face to figure
- What makes it this style: round beam, smooth falloff, defined shadow on wall behind
- Recipe: `performance` (model). Story: `reveal`
- Negative: square light, wrong catchlight, equipment in view unless named, mixed shadow edges, generic costume, mixed culture, modern prop, distorted hands, caricature of a people, modern dance moves, random costumes, light with no reason, lamps and stands in view, equal brightness everywhere, filter look, lens flare unless named

### Flagged light `flagged-light`
- Look: A black flag cuts light off part of the frame
- Best for: hiding background, shaping
- Signature move: the person rises out of the cut
- What makes it this style: clear soft-edged cut line across body or wall
- Recipe: `cinema` (model). Story: `scene`
- Negative: even light, wrong catchlight, equipment in view unless named, mixed shadow edges, poster collage, random lens flare, modern props in period scenes, plastic faces, cluttered frame, drone or orbit in every shot, constant slow motion, light with no reason, lamps and stands in view, equal brightness everywhere, filter look, lens flare unless named

### Dappled cookie light `dappled-cookie-light`
- Look: A cut-out board breaks light into patches
- Best for: boring walls, night interiors
- Signature move: patches drift slowly
- What makes it this style: irregular soft patches over wall and face
- Recipe: `cinema` (model). Story: `scene`
- Negative: regular grid, wrong catchlight, equipment in view unless named, mixed shadow edges, poster collage, random lens flare, modern props in period scenes, plastic faces, cluttered frame, drone or orbit in every shot, constant slow motion, light with no reason, lamps and stands in view, equal brightness everywhere, filter look, lens flare unless named

### Silver reflector `silver-reflector`
- Look: A shiny board throws back hard bright light
- Best for: sport, sun, action
- Signature move: board tilts and eyes light up
- What makes it this style: crisp bright fill from below side, sparkly catchlight
- Recipe: `photolive` (model). Story: `demo`
- Negative: matte fill, wrong catchlight, equipment in view unless named, mixed shadow edges, fake blur, double limbs, hdr halo, oversaturation, composite edges, warped faces, video-game camera, light with no reason, lamps and stands in view, equal brightness everywhere, filter look, lens flare unless named

### Gold reflector `gold-reflector`
- Look: A gold board adds a warm kick to skin
- Best for: sunset looks, beach
- Signature move: board tilts and skin turns gold
- What makes it this style: warm fill from below side against neutral key
- Recipe: `photolive` (model). Story: `demo`
- Negative: cool fill, orange everywhere, wrong catchlight, equipment in view unless named, mixed shadow edges, fake blur, double limbs, hdr halo, oversaturation, composite edges, warped faces, video-game camera, light with no reason, lamps and stands in view, equal brightness everywhere, filter look, lens flare unless named

### Bare bulb light `bare-bulb-light`
- Look: A naked bulb throws light and shadow everywhere
- Best for: interrogation, cellars
- Signature move: bulb swings and shadows swing
- What makes it this style: visible bulb, hard radiating shadows, bright ceiling
- Recipe: `noirfilm` (model). Story: `scene`
- Negative: soft shadows, hidden source, wrong catchlight, equipment in view unless named, mixed shadow edges, poster collage, random lens flare, modern props in period scenes, plastic faces, cluttered frame, flat light, bright colour, light with no reason, lamps and stands in view, equal brightness everywhere, filter look, lens flare unless named

### LED tube light `led-tube-light`
- Look: Thin glowing tubes stand in the picture as light and design
- Best for: music videos, tech, dance
- Signature move: tubes switch on one by one
- What makes it this style: visible long tubes, reflections in eyes, coloured edges
- Recipe: `wave` (code). Story: `story`
- Negative: hidden source, wrong catchlight, equipment in view unless named, mixed shadow edges, generic collage, random neon, too many symbols, text, mixed aesthetics, glossy stock photo, mixed palettes, modern phones, light with no reason, lamps and stands in view, equal brightness everywhere, filter look, lens flare unless named

### Eyelight panel `eyelight-panel`
- Look: A small weak panel under the lens only serves the eyes
- Best for: close drama
- Signature move: tears catch it
- What makes it this style: dark face plus soft low catchlight, no change to shadow pattern
- Recipe: `cinema` (model). Story: `close`
- Negative: bright chin, wrong catchlight, equipment in view unless named, mixed shadow edges, poster collage, random lens flare, modern props in period scenes, plastic faces, cluttered frame, drone or orbit in every shot, constant slow motion, light with no reason, lamps and stands in view, equal brightness everywhere, filter look, lens flare unless named

### Projector texture light `projector-texture-light`
- Look: A projected picture lies across skin and wall
- Best for: memories, music videos
- Signature move: image changes over a still face
- What makes it this style: picture pattern wrapped over face, strong colour blocks
- Recipe: `wave` (code). Story: `essay`
- Negative: screen rectangle beside the person, wrong catchlight, equipment in view unless named, mixed shadow edges, generic collage, random neon, too many symbols, text, mixed aesthetics, glossy stock photo, mixed palettes, modern phones, light with no reason, lamps and stands in view, equal brightness everywhere, filter look, lens flare unless named

### Light through glass blocks `light-through-glass-blocks`
- Look: Textured glass breaks the light into ripples
- Best for: offices, retro, secrets
- Signature move: silhouette passes behind
- What makes it this style: wavy bright patches, blurred shape
- Recipe: `cinema` (model). Story: `mystery`
- Negative: clear window, wrong catchlight, equipment in view unless named, mixed shadow edges, poster collage, random lens flare, modern props in period scenes, plastic faces, cluttered frame, drone or orbit in every shot, constant slow motion, light with no reason, lamps and stands in view, equal brightness everywhere, filter look, lens flare unless named

## Daylight and weather

Group rules. Palette: sky colour and sun colour agree with the hour. Staging: sun position readable from shadows, place large in frame. Details that prove it: shadow length, sky and haze fit one time and one weather. Keep out: two suns, night sky with day shadows, postcard saturation.

### Pre-dawn light `pre-dawn-light`
- Look: Deep blue light before any sun with one warm window
- Best for: departure, work, waiting
- Signature move: first window turns on
- What makes it this style: blue sky glow, no shadows, warm small lights
- Recipe: `cinema` (model). Story: `tour`
- Negative: visible sun, black sky, two suns, night sky with day shadows, postcard saturation, poster collage, random lens flare, modern props in period scenes, plastic faces, cluttered frame, drone or orbit in every shot, constant slow motion, light with no reason, lamps and stands in view, equal brightness everywhere, filter look, lens flare unless named

### Dawn light `dawn-light`
- Look: Low pink-gold light arrives with long cool shadows
- Best for: beginnings, recovery
- Signature move: sun edge clears the roofs
- What makes it this style: low warm rim, long blue shadows, pale sky
- Recipe: `phototime` (code). Story: `journey`
- Negative: high sun, orange wash, two suns, night sky with day shadows, postcard saturation, fake blur, double limbs, hdr halo, oversaturation, composite edges, trails with no source, light with no reason, lamps and stands in view, equal brightness everywhere, filter look, lens flare unless named

### Golden hour `golden-hour`
- Look: Low warm sun rakes across everything
- Best for: romance, travel, hope
- Signature move: person walks with the sun behind
- What makes it this style: low sun, long shadows, warm edges and cool shade
- Recipe: `phototime` (code). Story: `journey`
- Negative: noon shadow, flat orange filter, two suns, night sky with day shadows, postcard saturation, fake blur, double limbs, hdr halo, oversaturation, composite edges, trails with no source, light with no reason, lamps and stands in view, equal brightness everywhere, filter look, lens flare unless named

### Golden hour backlight `golden-hour-backlight`
- Look: The sun sits behind the person and turns hair to fire
- Best for: romance, nostalgia
- Signature move: the sun flares past the head
- What makes it this style: glowing hair edge, soft lit front, warm haze
- Recipe: `phototime` (code). Story: `essay`
- Negative: front sun, black face, two suns, night sky with day shadows, postcard saturation, fake blur, double limbs, hdr halo, oversaturation, composite edges, trails with no source, light with no reason, lamps and stands in view, equal brightness everywhere, filter look, lens flare unless named

### High noon light `high-noon-light`
- Look: Sun straight above makes small black shadows
- Best for: standoffs, heat, exhaustion
- Signature move: nobody moves, shadows hide under hats
- What makes it this style: short shadows under feet, dark eye sockets, white ground
- Recipe: `cinema` (model). Story: `debate`
- Negative: long shadows, soft face, two suns, night sky with day shadows, postcard saturation, poster collage, random lens flare, modern props in period scenes, plastic faces, cluttered frame, drone or orbit in every shot, constant slow motion, light with no reason, lamps and stands in view, equal brightness everywhere, filter look, lens flare unless named

### Hard side sun `hard-side-sun`
- Look: Clear afternoon sun from one side shapes streets into planes
- Best for: streets, architecture
- Signature move: a person crosses from shade to sun
- What makes it this style: sharp building shadows, one bright side and one shaded side
- Recipe: `phototime` (code). Story: `tour`
- Negative: overcast sky, two suns, night sky with day shadows, postcard saturation, fake blur, double limbs, hdr halo, oversaturation, composite edges, trails with no source, light with no reason, lamps and stands in view, equal brightness everywhere, filter look, lens flare unless named

### Open shade `open-shade`
- Look: Soft skylight on a face while sun stays outside
- Best for: outdoor portraits
- Signature move: person steps back into shade
- What makes it this style: even cool face, bright sunny background, soft catchlight
- Recipe: `photolive` (model). Story: `interview`
- Negative: hard sun spots on face, two suns, night sky with day shadows, postcard saturation, fake blur, double limbs, hdr halo, oversaturation, composite edges, warped faces, video-game camera, light with no reason, lamps and stands in view, equal brightness everywhere, filter look, lens flare unless named

### Overcast light `overcast-light`
- Look: A whole white sky becomes one softbox
- Best for: honest drama, northern stories
- Signature move: nothing shifts, colours stay true
- What makes it this style: no shadow edges, gentle top-down shape, muted sky
- Recipe: `cinema` (model). Story: `observe`
- Negative: sun patches, blue sky, two suns, night sky with day shadows, postcard saturation, poster collage, random lens flare, modern props in period scenes, plastic faces, cluttered frame, drone or orbit in every shot, constant slow motion, light with no reason, lamps and stands in view, equal brightness everywhere, filter look, lens flare unless named

### Dappled light `dappled-light`
- Look: Sun through leaves scatters spots over people
- Best for: childhood, gardens, summer
- Signature move: leaves move and spots swim
- What makes it this style: round soft sun spots, green-tinted shade
- Recipe: `photolive` (model). Story: `essay`
- Negative: even shade, hard grid, two suns, night sky with day shadows, postcard saturation, fake blur, double limbs, hdr halo, oversaturation, composite edges, warped faces, video-game camera, light with no reason, lamps and stands in view, equal brightness everywhere, filter look, lens flare unless named

### Forest shafts `forest-shafts`
- Look: Sun breaks through trees in visible beams
- Best for: fairy tale, discovery
- Signature move: someone walks from beam to beam
- What makes it this style: parallel beams in mist, dark trunks, lit ground patches
- Recipe: `animefilm` (model). Story: `journey`
- Negative: beams without source direction, two suns, night sky with day shadows, postcard saturation, neon glow, hyper-detail on faces, photo texture, existing characters, hard digital edge, constant action, glossy 3d skin, light with no reason, lamps and stands in view, equal brightness everywhere, filter look, lens flare unless named

### Storm light `storm-light`
- Look: Dark sky with one strange bright side
- Best for: warning, epic
- Signature move: the last sun leaves the wall
- What makes it this style: slate sky, sunlit foreground, high contrast
- Recipe: `cinema` (model). Story: `reveal`
- Negative: blue sky, even grey, two suns, night sky with day shadows, postcard saturation, poster collage, random lens flare, modern props in period scenes, plastic faces, cluttered frame, drone or orbit in every shot, constant slow motion, light with no reason, lamps and stands in view, equal brightness everywhere, filter look, lens flare unless named

### Sunset backlight `sunset-backlight`
- Look: The sun touches the horizon and people become dark shapes with bright edges
- Best for: endings, farewells
- Signature move: sun slides under the edge
- What makes it this style: orange to purple sky, rimmed figures, sun path on water
- Recipe: `cinema` (model). Story: `tour`
- Negative: front light, two suns, night sky with day shadows, postcard saturation, poster collage, random lens flare, modern props in period scenes, plastic faces, cluttered frame, drone or orbit in every shot, constant slow motion, light with no reason, lamps and stands in view, equal brightness everywhere, filter look, lens flare unless named

### Blue hour `blue-hour`
- Look: The sun is gone and the sky glows deep blue
- Best for: city mood, melancholy
- Signature move: street lamps come on
- What makes it this style: saturated blue ambient, warm lamps, no shadows
- Recipe: `phototime` (code). Story: `tour`
- Negative: black sky, day sun, two suns, night sky with day shadows, postcard saturation, fake blur, double limbs, hdr halo, oversaturation, composite edges, trails with no source, light with no reason, lamps and stands in view, equal brightness everywhere, filter look, lens flare unless named

### Dusk with lit windows `dusk-with-lit-windows`
- Look: Sky and windows match in brightness for a few minutes
- Best for: homes, longing, establishing
- Signature move: one window after another lights
- What makes it this style: even balance of blue outside and amber inside
- Recipe: `phototime` (code). Story: `tour`
- Negative: black sky, blown windows, two suns, night sky with day shadows, postcard saturation, fake blur, double limbs, hdr halo, oversaturation, composite edges, trails with no source, light with no reason, lamps and stands in view, equal brightness everywhere, filter look, lens flare unless named

### Moonlight `moonlight`
- Look: Cold hard light from one small high source
- Best for: night suspense, romance
- Signature move: a shadow moves on the pale ground
- What makes it this style: cool hard key from above, deep readable shadows, dark sky
- Recipe: `cinema` (model). Story: `mystery`
- Negative: bright blue day, soft shadow, two suns, night sky with day shadows, postcard saturation, poster collage, random lens flare, modern props in period scenes, plastic faces, cluttered frame, drone or orbit in every shot, constant slow motion, light with no reason, lamps and stands in view, equal brightness everywhere, filter look, lens flare unless named

### Starlight night `starlight-night`
- Look: Barely any light, shapes against a sky of stars
- Best for: wonder, deserts
- Signature move: figure stands against the sky
- What makes it this style: star field, dark land shape, faint edge
- Recipe: `phototime` (code). Story: `scale`
- Negative: lit ground, moon, two suns, night sky with day shadows, postcard saturation, fake blur, double limbs, hdr halo, oversaturation, composite edges, trails with no source, light with no reason, lamps and stands in view, equal brightness everywhere, filter look, lens flare unless named

### Snow bounce light `snow-bounce-light`
- Look: White ground throws light up under every chin
- Best for: winter, survival
- Signature move: the person exhales in the glare
- What makes it this style: bright low fill, no dark eye sockets, pale blue shade
- Recipe: `photolive` (model). Story: `journey`
- Negative: black shadows, warm ground, two suns, night sky with day shadows, postcard saturation, fake blur, double limbs, hdr halo, oversaturation, composite edges, warped faces, video-game camera, light with no reason, lamps and stands in view, equal brightness everywhere, filter look, lens flare unless named

### Fog light `fog-light`
- Look: Fog turns every source into a soft glowing ball
- Best for: suspense, harbours
- Signature move: a figure grows out of grey
- What makes it this style: pale layers, glowing lamps, low contrast with distance
- Recipe: `cinema` (model). Story: `mystery`
- Negative: clear horizon, two suns, night sky with day shadows, postcard saturation, poster collage, random lens flare, modern props in period scenes, plastic faces, cluttered frame, drone or orbit in every shot, constant slow motion, light with no reason, lamps and stands in view, equal brightness everywhere, filter look, lens flare unless named

### Rain night light `rain-night-light`
- Look: Wet ground doubles every lamp
- Best for: city drama, noir
- Signature move: feet break the reflections
- What makes it this style: streaks of lamp reflections, bright rain in backlight
- Recipe: `cinema` (model). Story: `scene`
- Negative: dry street, two suns, night sky with day shadows, postcard saturation, poster collage, random lens flare, modern props in period scenes, plastic faces, cluttered frame, drone or orbit in every shot, constant slow motion, light with no reason, lamps and stands in view, equal brightness everywhere, filter look, lens flare unless named

### Desert heat light `desert-heat-light`
- Look: Pale burning sky and dusty bounce from sand
- Best for: survival, westerns
- Signature move: horizon trembles
- What makes it this style: warm bounce from below, white sky, small sharp shadow
- Recipe: `cinema` (model). Story: `journey`
- Negative: green tint, soft cloud, two suns, night sky with day shadows, postcard saturation, poster collage, random lens flare, modern props in period scenes, plastic faces, cluttered frame, drone or orbit in every shot, constant slow motion, light with no reason, lamps and stands in view, equal brightness everywhere, filter look, lens flare unless named

### North window light `north-window-light`
- Look: Cool steady window light like a painter's studio
- Best for: portraits, craft, still life
- Signature move: work goes on in unchanging light
- What makes it this style: large cool side key, slow falloff, quiet dark room
- Recipe: `oil` (model). Story: `process`
- Negative: sun patch, warm lamp, two suns, night sky with day shadows, postcard saturation, photo under a paint filter, uniform strokes, airbrushed skin, frame, museum wall, photo movement under a filter, swimming texture, light with no reason, lamps and stands in view, equal brightness everywhere, filter look, lens flare unless named

### Window sun shaft `window-sun-shaft`
- Look: A block of sun enters a room and lies on the floor
- Best for: memory, abandoned places
- Signature move: dust drifts through the shaft
- What makes it this style: visible beam, window shape on floor, dark room
- Recipe: `cinema` (model). Story: `essay`
- Negative: lamp light, no window, two suns, night sky with day shadows, postcard saturation, poster collage, random lens flare, modern props in period scenes, plastic faces, cluttered frame, drone or orbit in every shot, constant slow motion, light with no reason, lamps and stands in view, equal brightness everywhere, filter look, lens flare unless named

### Doorway light `doorway-light`
- Look: An open door cuts a bright slab into a dark room
- Best for: arrivals, threat, escape
- Signature move: door opens, slab grows, figure enters
- What makes it this style: bright doorway, long slab on floor, silhouette in it
- Recipe: `cinema` (model). Story: `reveal`
- Negative: lit room, two suns, night sky with day shadows, postcard saturation, poster collage, random lens flare, modern props in period scenes, plastic faces, cluttered frame, drone or orbit in every shot, constant slow motion, light with no reason, lamps and stands in view, equal brightness everywhere, filter look, lens flare unless named

### Light under the door `light-under-the-door`
- Look: A thin line at the floor and two moving shadows
- Best for: suspense
- Signature move: two feet stop in the line
- What makes it this style: bright strip below door, dark room, foot shadows
- Recipe: `folkhorror` (model). Story: `mystery`
- Negative: lit door face, two suns, night sky with day shadows, postcard saturation, gore, jump face, many monsters, clean cgi, cheap red eyes, long text, full monster reveal early, mixed cultures, light with no reason, lamps and stands in view, equal brightness everywhere, filter look, lens flare unless named

### Curtain glow `curtain-glow`
- Look: Daylight through thin curtains fills the room with milk
- Best for: mornings, tenderness
- Signature move: curtain breathes
- What makes it this style: glowing soft window, pale wrap, low contrast
- Recipe: `photolive` (model). Story: `essay`
- Negative: hard sun on face, two suns, night sky with day shadows, postcard saturation, fake blur, double limbs, hdr halo, oversaturation, composite edges, warped faces, video-game camera, light with no reason, lamps and stands in view, equal brightness everywhere, filter look, lens flare unless named

### Skylight light `skylight-light`
- Look: A roof opening drops a soft column into a dark room
- Best for: museums, lofts, prison
- Signature move: person enters the column
- What makes it this style: soft vertical light, bright floor square, dark walls
- Recipe: `cinema` (model). Story: `reveal`
- Negative: side light, two suns, night sky with day shadows, postcard saturation, poster collage, random lens flare, modern props in period scenes, plastic faces, cluttered frame, drone or orbit in every shot, constant slow motion, light with no reason, lamps and stands in view, equal brightness everywhere, filter look, lens flare unless named

### Sun flare light `sun-flare-light`
- Look: The sun shines into the lens and washes the frame
- Best for: freedom, youth, music
- Signature move: head covers and uncovers the sun
- What makes it this style: veiling flare, warm streaks, backlit figure
- Recipe: `handheld` (model). Story: `journey`
- Negative: sun out of frame without cause, two suns, night sky with day shadows, postcard saturation, posing, beauty retouching, cinematic orange and teal, duplicate people, perfect set, deformed hands, smooth gimbal, beauty light, light with no reason, lamps and stands in view, equal brightness everywhere, filter look, lens flare unless named

### Underwater sun rays `underwater-sun-rays`
- Look: Rippling beams fall through blue water
- Best for: ocean, dreams, wonder
- Signature move: beams sweep as waves pass
- What makes it this style: shimmering beams from above, blue-green fade to dark
- Recipe: `cgfilm` (model). Story: `scale`
- Negative: dry clear air, two suns, night sky with day shadows, postcard saturation, uncanny skin, dead eyes, existing characters, noisy background, harsh shadow, doll stare, mouth too wide, constant camera, light with no reason, lamps and stands in view, equal brightness everywhere, filter look, lens flare unless named

### Water reflection light `water-reflection-light`
- Look: Ripples of light dance up onto a face or ceiling
- Best for: pools, boats, thought
- Signature move: ripples swim across the face
- What makes it this style: moving bright net from below, darker room
- Recipe: `cinema` (model). Story: `essay`
- Negative: still light, two suns, night sky with day shadows, postcard saturation, poster collage, random lens flare, modern props in period scenes, plastic faces, cluttered frame, drone or orbit in every shot, constant slow motion, light with no reason, lamps and stands in view, equal brightness everywhere, filter look, lens flare unless named

### Eclipse light `eclipse-light`
- Look: Dim metallic daylight with sharp strange shadows
- Best for: omens, science, awe
- Signature move: light drains in seconds
- What makes it this style: dark blue sky, black sun with white ring, silver low light
- Recipe: `cinema` (model). Story: `reveal`
- Negative: normal blue day, two suns, night sky with day shadows, postcard saturation, poster collage, random lens flare, modern props in period scenes, plastic faces, cluttered frame, drone or orbit in every shot, constant slow motion, light with no reason, lamps and stands in view, equal brightness everywhere, filter look, lens flare unless named

### Aurora light `aurora-light`
- Look: Green and violet curtains in the sky tint the snow
- Best for: wonder, north
- Signature move: curtain ripples and colours change
- What makes it this style: green sky bands, tinted ground, dark figure
- Recipe: `phototime` (code). Story: `scale`
- Negative: street light, white sky, two suns, night sky with day shadows, postcard saturation, fake blur, double limbs, hdr halo, oversaturation, composite edges, trails with no source, light with no reason, lamps and stands in view, equal brightness everywhere, filter look, lens flare unless named

### Volcanic ember light `volcanic-ember-light`
- Look: Red glow from below the clouds and ground
- Best for: danger, fantasy
- Signature move: glow pulses with the eruption
- What makes it this style: red-orange low light, black rock, dark smoke
- Recipe: `cgfilm` (model). Story: `journey`
- Negative: blue daylight, two suns, night sky with day shadows, postcard saturation, uncanny skin, dead eyes, existing characters, noisy background, harsh shadow, doll stare, mouth too wide, constant camera, light with no reason, lamps and stands in view, equal brightness everywhere, filter look, lens flare unless named

## Lamps and practical sources

Group rules. Palette: colour of the real lamp, falling off fast into the dark. Staging: the lamp or its spill is in frame and people sit inside its reach. Details that prove it: brightness drops with distance from the source, shadows point away from it. Keep out: light with no source, even room, wrong lamp colour.

### Candlelight `candlelight`
- Look: One flame lights only what is near it
- Best for: history, romance, prayer
- Signature move: flame leans when someone moves
- What makes it this style: orange small source, fast falloff, soft flicker on faces
- Recipe: `cinema` (model). Story: `scene`
- Negative: white light, lit walls, light with no source, even room, wrong lamp colour, poster collage, random lens flare, modern props in period scenes, plastic faces, cluttered frame, drone or orbit in every shot, constant slow motion, light with no reason, lamps and stands in view, equal brightness everywhere, filter look, lens flare unless named

### Candle cluster `candle-cluster`
- Look: Dozens of small flames make a soft golden field
- Best for: ritual, vigil, fantasy
- Signature move: more flames appear as we pull back
- What makes it this style: many visible flames, warm wrap, dark top
- Recipe: `cinema` (model). Story: `reveal`
- Negative: single lamp, light with no source, even room, wrong lamp colour, poster collage, random lens flare, modern props in period scenes, plastic faces, cluttered frame, drone or orbit in every shot, constant slow motion, light with no reason, lamps and stands in view, equal brightness everywhere, filter look, lens flare unless named

### Campfire light `campfire-light`
- Look: Low orange firelight on faces with night behind
- Best for: stories, survival
- Signature move: fire jumps at the scare
- What makes it this style: light from below front, moving shadows, black forest
- Recipe: `cinema` (model). Story: `scene`
- Negative: even light, light with no source, even room, wrong lamp colour, poster collage, random lens flare, modern props in period scenes, plastic faces, cluttered frame, drone or orbit in every shot, constant slow motion, light with no reason, lamps and stands in view, equal brightness everywhere, filter look, lens flare unless named

### Fireplace light `fireplace-light`
- Look: A glow from one low side of the room
- Best for: winter homes, secrets
- Signature move: logs fall and light jumps
- What makes it this style: orange low side key, dark far side, warm floor
- Recipe: `cinema` (model). Story: `bio`
- Negative: ceiling light, light with no source, even room, wrong lamp colour, poster collage, random lens flare, modern props in period scenes, plastic faces, cluttered frame, drone or orbit in every shot, constant slow motion, light with no reason, lamps and stands in view, equal brightness everywhere, filter look, lens flare unless named

### Match strike light `match-strike-light`
- Look: A sudden tiny flame makes a face appear
- Best for: noir entrance
- Signature move: strike, flare, settle, dark
- What makes it this style: small flame near face, hand-shaped shadow, black around
- Recipe: `noirfilm` (model). Story: `reveal`
- Negative: lit room, light with no source, even room, wrong lamp colour, poster collage, random lens flare, modern props in period scenes, plastic faces, cluttered frame, flat light, bright colour, light with no reason, lamps and stands in view, equal brightness everywhere, filter look, lens flare unless named

### Torch flame light `torch-flame-light`
- Look: A carried flame sweeps cave or castle walls
- Best for: quests, caves
- Signature move: walls appear as the torch passes
- What makes it this style: moving warm source in hand, rough wall texture, black distance
- Recipe: `cinema` (model). Story: `journey`
- Negative: static lamp, light with no source, even room, wrong lamp colour, poster collage, random lens flare, modern props in period scenes, plastic faces, cluttered frame, drone or orbit in every shot, constant slow motion, light with no reason, lamps and stands in view, equal brightness everywhere, filter look, lens flare unless named

### Oil lantern light `oil-lantern-light`
- Look: A swinging hand lantern lights a small warm circle
- Best for: harbours, night watches
- Signature move: circle walks through the dark
- What makes it this style: visible lantern, warm low light, long leg shadows
- Recipe: `animefilm` (model). Story: `journey`
- Negative: white beam, light with no source, even room, wrong lamp colour, neon glow, hyper-detail on faces, photo texture, existing characters, hard digital edge, constant action, glossy 3d skin, light with no reason, lamps and stands in view, equal brightness everywhere, filter look, lens flare unless named

### Table lamp light `table-lamp-light`
- Look: A shaded lamp makes warm light up and down
- Best for: homes, offices, night work
- Signature move: lamp clicks off at the end
- What makes it this style: bright shade, warm circle on table and wall, dark room
- Recipe: `cinema` (model). Story: `scene`
- Negative: ceiling light, light with no source, even room, wrong lamp colour, poster collage, random lens flare, modern props in period scenes, plastic faces, cluttered frame, drone or orbit in every shot, constant slow motion, light with no reason, lamps and stands in view, equal brightness everywhere, filter look, lens flare unless named

### Desk lamp work light `desk-lamp-work-light`
- Look: A bent lamp lights only paper and hands
- Best for: study, forgery, craft
- Signature move: hands enter and leave the light
- What makes it this style: bright page, lit hands, face by bounce
- Recipe: `cinema` (model). Story: `process`
- Negative: lit room, light with no source, even room, wrong lamp colour, poster collage, random lens flare, modern props in period scenes, plastic faces, cluttered frame, drone or orbit in every shot, constant slow motion, light with no reason, lamps and stands in view, equal brightness everywhere, filter look, lens flare unless named

### Ceiling fluorescent light `ceiling-fluorescent-light`
- Look: Rows of cold tubes flatten a room
- Best for: offices, hospitals, dread
- Signature move: one tube flickers
- What makes it this style: green-white top light, visible tubes, pale skin
- Recipe: `analog` (code). Story: `observe`
- Negative: warm lamps, light with no source, even room, wrong lamp colour, gore, jump face, many monsters, clean cgi, cheap red eyes, long text, clean digital edges, light with no reason, lamps and stands in view, equal brightness everywhere, filter look, lens flare unless named

### Flickering fluorescent `flickering-fluorescent`
- Look: A dying tube cuts the room on and off
- Best for: horror, basements
- Signature move: each flash something has changed
- What makes it this style: one lit frame beside one dark frame, cold colour
- Recipe: `folkhorror` (model). Story: `mystery`
- Negative: steady warm light, light with no source, even room, wrong lamp colour, gore, jump face, many monsters, clean cgi, cheap red eyes, long text, full monster reveal early, mixed cultures, light with no reason, lamps and stands in view, equal brightness everywhere, filter look, lens flare unless named

### Sodium street light `sodium-street-light`
- Look: Orange street lamps drain every other colour
- Best for: old city nights
- Signature move: person passes under lamp after lamp
- What makes it this style: monochrome orange pools, black sky, dark gaps
- Recipe: `cinema` (model). Story: `scene`
- Negative: white street, blue moon, light with no source, even room, wrong lamp colour, poster collage, random lens flare, modern props in period scenes, plastic faces, cluttered frame, drone or orbit in every shot, constant slow motion, light with no reason, lamps and stands in view, equal brightness everywhere, filter look, lens flare unless named

### Mercury vapour light `mercury-vapour-light`
- Look: Blue-green lamps make yards and factories look sick
- Best for: industrial nights
- Signature move: lamp buzzes and dims
- What makes it this style: cyan-green top pools, dull skin, dark edges
- Recipe: `cinema` (model). Story: `mystery`
- Negative: warm orange lamps, light with no source, even room, wrong lamp colour, poster collage, random lens flare, modern props in period scenes, plastic faces, cluttered frame, drone or orbit in every shot, constant slow motion, light with no reason, lamps and stands in view, equal brightness everywhere, filter look, lens flare unless named

### LED street light `led-street-light`
- Look: Cool white modern lamps with crisp cut-off
- Best for: today's cities
- Signature move: cyclist passes pools
- What makes it this style: neutral-cool pools, sharp shadow, dark sky
- Recipe: `cinema` (model). Story: `observe`
- Negative: orange tint, light with no source, even room, wrong lamp colour, poster collage, random lens flare, modern props in period scenes, plastic faces, cluttered frame, drone or orbit in every shot, constant slow motion, light with no reason, lamps and stands in view, equal brightness everywhere, filter look, lens flare unless named

### Car headlights `car-headlights`
- Look: Two low beams hit people from the front at night
- Best for: roads, witnesses, threat
- Signature move: beams turn the corner and find someone
- What makes it this style: low white beams, long shadows behind, flare
- Recipe: `cinema` (model). Story: `reveal`
- Negative: high light, light with no source, even room, wrong lamp colour, poster collage, random lens flare, modern props in period scenes, plastic faces, cluttered frame, drone or orbit in every shot, constant slow motion, light with no reason, lamps and stands in view, equal brightness everywhere, filter look, lens flare unless named

### Brake-light red `brake-light-red`
- Look: Red glow from stopped cars fills the frame
- Best for: parting, decision
- Signature move: glow dies and he drives off
- What makes it this style: red low light on face and wet road
- Recipe: `noirfilm` (model). Story: `scene`
- Negative: white headlights, light with no source, even room, wrong lamp colour, poster collage, random lens flare, modern props in period scenes, plastic faces, cluttered frame, flat light, bright colour, light with no reason, lamps and stands in view, equal brightness everywhere, filter look, lens flare unless named

### Dashboard light `dashboard-light`
- Look: Faint instrument glow on a driver's face
- Best for: night drives
- Signature move: passing lamps sweep over
- What makes it this style: dim coloured under-light, dark car, moving streaks outside
- Recipe: `cinema` (model). Story: `essay`
- Negative: bright car interior, light with no source, even room, wrong lamp colour, poster collage, random lens flare, modern props in period scenes, plastic faces, cluttered frame, drone or orbit in every shot, constant slow motion, light with no reason, lamps and stands in view, equal brightness everywhere, filter look, lens flare unless named

### Television glow `television-glow`
- Look: Blue shifting light from a screen in a dark room
- Best for: loneliness, news shock
- Signature move: brightness jumps with the cuts
- What makes it this style: cool changing front light, dark room, big shadow behind
- Recipe: `cinema` (model). Story: `scene`
- Negative: warm steady lamp, light with no source, even room, wrong lamp colour, poster collage, random lens flare, modern props in period scenes, plastic faces, cluttered frame, drone or orbit in every shot, constant slow motion, light with no reason, lamps and stands in view, equal brightness everywhere, filter look, lens flare unless named

### Computer screen glow `computer-screen-glow`
- Look: Cold monitor light on a face with code or text in the eyes
- Best for: hackers, work at night
- Signature move: screen changes colour with the result
- What makes it this style: cool front light, screen reflection in eyes, dark room
- Recipe: `cinema` (model). Story: `how`
- Negative: ceiling light, light with no source, even room, wrong lamp colour, poster collage, random lens flare, modern props in period scenes, plastic faces, cluttered frame, drone or orbit in every shot, constant slow motion, light with no reason, lamps and stands in view, equal brightness everywhere, filter look, lens flare unless named

### Phone glow `phone-glow`
- Look: A small cold screen lights one face from below
- Best for: messages, bedrooms, shorts
- Signature move: screen goes dark and so does the face
- What makes it this style: small cool low key, dark surroundings
- Recipe: `phone` (model). Story: `scene`
- Negative: room light, light with no source, even room, wrong lamp colour, posing, beauty retouching, cinematic orange and teal, duplicate people, perfect set, deformed hands, cinema lighting, 16:9 bars, light with no reason, lamps and stands in view, equal brightness everywhere, filter look, lens flare unless named

### Fridge light `fridge-light`
- Look: Cold light spills from an opened fridge into a dark kitchen
- Best for: late night, comedy
- Signature move: door opens, door closes
- What makes it this style: tall cold rectangle, lit front, dark behind
- Recipe: `cinema` (model). Story: `comedy`
- Negative: kitchen lit, light with no source, even room, wrong lamp colour, poster collage, random lens flare, modern props in period scenes, plastic faces, cluttered frame, drone or orbit in every shot, constant slow motion, light with no reason, lamps and stands in view, equal brightness everywhere, filter look, lens flare unless named

### Flashlight beam `flashlight-beam`
- Look: A hand torch carves a moving cone
- Best for: search, horror
- Signature move: beam stops on something
- What makes it this style: narrow cone, bright circle with hot centre, black around
- Recipe: `foundfoot` (model). Story: `mystery`
- Negative: wide glow, light with no source, even room, wrong lamp colour, posing, beauty retouching, cinematic orange and teal, duplicate people, perfect set, deformed hands, clean coverage, score, light with no reason, lamps and stands in view, equal brightness everywhere, filter look, lens flare unless named

### Neon sign light `neon-sign-light`
- Look: Coloured sign light paints faces and wet walls
- Best for: bars, cities, romance
- Signature move: sign buzzes, colour drops out
- What makes it this style: visible tube shapes, saturated spill, dark night
- Recipe: `noirfilm` (model). Story: `scene`
- Negative: white key, light with no source, even room, wrong lamp colour, poster collage, random lens flare, modern props in period scenes, plastic faces, cluttered frame, flat light, bright colour, light with no reason, lamps and stands in view, equal brightness everywhere, filter look, lens flare unless named

### Christmas string light `christmas-string-light`
- Look: Many tiny coloured bulbs make soft bokeh and sparkle
- Best for: holidays, homes
- Signature move: lights switch on in a wave
- What makes it this style: small bulbs, warm low glow, blurred dots
- Recipe: `photolive` (model). Story: `story`
- Negative: one strong lamp, light with no source, even room, wrong lamp colour, fake blur, double limbs, hdr halo, oversaturation, composite edges, warped faces, video-game camera, light with no reason, lamps and stands in view, equal brightness everywhere, filter look, lens flare unless named

### Paper lantern light `paper-lantern-light`
- Look: Floating paper globes glow warm over people
- Best for: festivals, weddings
- Signature move: lanterns rise
- What makes it this style: soft warm globes, gentle top light, blue night
- Recipe: `animefilm` (model). Story: `reveal`
- Negative: hard shadow, light with no source, even room, wrong lamp colour, neon glow, hyper-detail on faces, photo texture, existing characters, hard digital edge, constant action, glossy 3d skin, light with no reason, lamps and stands in view, equal brightness everywhere, filter look, lens flare unless named

### Police light `police-light`
- Look: Red and blue sweeps turn over everything
- Best for: crime, accident
- Signature move: colours alternate on one face
- What makes it this style: red on one side and blue on the other, dark gaps
- Recipe: `cinema` (model). Story: `scene`
- Negative: one colour only, light with no source, even room, wrong lamp colour, poster collage, random lens flare, modern props in period scenes, plastic faces, cluttered frame, drone or orbit in every shot, constant slow motion, light with no reason, lamps and stands in view, equal brightness everywhere, filter look, lens flare unless named

### Emergency red light `emergency-red-light`
- Look: A room lit only by red warning lamps
- Best for: submarines, alarms
- Signature move: siren turns, red sweeps
- What makes it this style: deep red light, black shadows, no other colour
- Recipe: `cinema` (model). Story: `minute`
- Negative: white light, light with no source, even room, wrong lamp colour, poster collage, random lens flare, modern props in period scenes, plastic faces, cluttered frame, drone or orbit in every shot, constant slow motion, light with no reason, lamps and stands in view, equal brightness everywhere, filter look, lens flare unless named

### Welding light `welding-light`
- Look: Blue-white flashes and flying sparks in a dark shop
- Best for: industry, makers
- Signature move: arc on, arc off
- What makes it this style: blinding blue source, spark trails, hard shadows
- Recipe: `fxlight` (code). Story: `process`
- Negative: warm soft light, light with no source, even room, wrong lamp colour, random noise, many effects, extra text, photorealistic scenery, muddy blur, glow without source, light with no reason, lamps and stands in view, equal brightness everywhere, filter look, lens flare unless named

### Lightning flash `lightning-flash`
- Look: One white instant shows everything
- Best for: storms, horror reveal
- Signature move: dark, flash, something there, dark
- What makes it this style: hard white-blue light, sharp shadow, next to darkness
- Recipe: `cinema` (model). Story: `reveal`
- Negative: warm light, light with no source, even room, wrong lamp colour, poster collage, random lens flare, modern props in period scenes, plastic faces, cluttered frame, drone or orbit in every shot, constant slow motion, light with no reason, lamps and stands in view, equal brightness everywhere, filter look, lens flare unless named

### Explosion light `explosion-light`
- Look: Orange light swells from one side and outshines the scene
- Best for: action
- Signature move: light arrives before sound
- What makes it this style: huge warm side light, long moving shadows, dark far side
- Recipe: `vfxhost` (model). Story: `minute`
- Negative: even light, light with no source, even room, wrong lamp colour, poster collage, random lens flare, modern props in period scenes, plastic faces, cluttered frame, effect with no reveal, light with no reason, lamps and stands in view, equal brightness everywhere, filter look, lens flare unless named

### Projector beam light `projector-beam-light`
- Look: A beam crosses a dark hall above heads
- Best for: cinema love, memory
- Signature move: dust dances in the beam
- What makes it this style: visible cone from back to front, dark seats, glowing screen
- Recipe: `cinema` (model). Story: `essay`
- Negative: lit hall, light with no source, even room, wrong lamp colour, poster collage, random lens flare, modern props in period scenes, plastic faces, cluttered frame, drone or orbit in every shot, constant slow motion, light with no reason, lamps and stands in view, equal brightness everywhere, filter look, lens flare unless named

### Lighthouse sweep `lighthouse-sweep`
- Look: A turning beam passes over fog and water
- Best for: coast, suspense
- Signature move: beam passes, returns, finds a boat
- What makes it this style: visible rotating beam, dark sea, brief bright wall
- Recipe: `animefilm` (model). Story: `mystery`
- Negative: steady lamp, light with no source, even room, wrong lamp colour, neon glow, hyper-detail on faces, photo texture, existing characters, hard digital edge, constant action, glossy 3d skin, light with no reason, lamps and stands in view, equal brightness everywhere, filter look, lens flare unless named

### Elevator light `elevator-light`
- Look: Flat top light in a small metal box
- Best for: tension, offices
- Signature move: floor lights count down
- What makes it this style: bright ceiling, reflections in metal, shadowed eyes
- Recipe: `cinema` (model). Story: `scene`
- Negative: side window, light with no source, even room, wrong lamp colour, poster collage, random lens flare, modern props in period scenes, plastic faces, cluttered frame, drone or orbit in every shot, constant slow motion, light with no reason, lamps and stands in view, equal brightness everywhere, filter look, lens flare unless named

### Shop window light `shop-window-light`
- Look: Display light spills onto a dark pavement
- Best for: longing, night walks
- Signature move: the window goes off
- What makes it this style: bright tall panel of light, person lit from shop side, dark street
- Recipe: `cinema` (model). Story: `scene`
- Negative: street lit, light with no source, even room, wrong lamp colour, poster collage, random lens flare, modern props in period scenes, plastic faces, cluttered frame, drone or orbit in every shot, constant slow motion, light with no reason, lamps and stands in view, equal brightness everywhere, filter look, lens flare unless named

### Vending machine light `vending-machine-light`
- Look: One glowing box in an empty night
- Best for: solitude, city nights
- Signature move: insect circles the light
- What makes it this style: bright coloured panel, lit pavement, dark street
- Recipe: `animefilm` (model). Story: `essay`
- Negative: busy street, light with no source, even room, wrong lamp colour, neon glow, hyper-detail on faces, photo texture, existing characters, hard digital edge, constant action, glossy 3d skin, light with no reason, lamps and stands in view, equal brightness everywhere, filter look, lens flare unless named

### Scanner light bar `scanner-light-bar`
- Look: A narrow moving bar of light reads a face
- Best for: sci-fi, documents
- Signature move: bar travels from chin to hair
- What makes it this style: thin bright band, cool colour, dark elsewhere
- Recipe: `hud` (code). Story: `how`
- Negative: wide light, light with no source, even room, wrong lamp colour, real brands, lorem ipsum, broken windows, random icons, tiny text, modern parts in old screens, meaningless numbers, full-screen clutter, light with no reason, lamps and stands in view, equal brightness everywhere, filter look, lens flare unless named

## Colour of light

Group rules. Palette: the named hues only, with black or skin as relief. Staging: face or object turned so each colour owns a side. Details that prove it: shadows hold the other colour, whites are tinted by the source. Keep out: colour filter over the whole picture, muddy mixes, random neon.

### Tungsten warmth `tungsten-warmth`
- Look: Old-bulb orange fills an evening room
- Best for: home, past, comfort
- Signature move: warmth fades when someone leaves
- What makes it this style: 3200 kelvin look, amber whites, brown shadows
- Recipe: `cinema` (model). Story: `scene`
- Negative: white walls, blue light, colour filter over the whole picture, muddy mixes, random neon, poster collage, random lens flare, modern props in period scenes, plastic faces, cluttered frame, drone or orbit in every shot, constant slow motion, light with no reason, lamps and stands in view, equal brightness everywhere, filter look, lens flare unless named

### Cool daylight interior `cool-daylight-interior`
- Look: Blue-white day leaks into a room without lamps
- Best for: grief, clean, modern
- Signature move: day goes by
- What makes it this style: 6500 kelvin look, grey-blue shade
- Recipe: `cinema` (model). Story: `observe`
- Negative: amber lamps, colour filter over the whole picture, muddy mixes, random neon, poster collage, random lens flare, modern props in period scenes, plastic faces, cluttered frame, drone or orbit in every shot, constant slow motion, light with no reason, lamps and stands in view, equal brightness everywhere, filter look, lens flare unless named

### Mixed colour temperature `mixed-colour-temperature`
- Look: Warm lamp and blue window share one face
- Best for: dusk rooms, two worlds
- Signature move: person moves from blue to amber
- What makes it this style: amber one side, blue other side, natural sources visible
- Recipe: `cinema` (model). Story: `debate`
- Negative: one colour, colour filter over the whole picture, muddy mixes, random neon, poster collage, random lens flare, modern props in period scenes, plastic faces, cluttered frame, drone or orbit in every shot, constant slow motion, light with no reason, lamps and stands in view, equal brightness everywhere, filter look, lens flare unless named

### Teal and orange `teal-and-orange`
- Look: Warm skin against cold blue-green surroundings
- Best for: action, thrillers
- Signature move: warm figure crosses cool space
- What makes it this style: orange key on skin, teal shadows and background
- Recipe: `cinema` (model). Story: `scene`
- Negative: orange background, green skin, colour filter over the whole picture, muddy mixes, random neon, poster collage, random lens flare, modern props in period scenes, plastic faces, cluttered frame, drone or orbit in every shot, constant slow motion, light with no reason, lamps and stands in view, equal brightness everywhere, filter look, lens flare unless named

### Complementary gels `complementary-gels`
- Look: Two opposite colours from two sides
- Best for: music, posters
- Signature move: colours swap sides on the beat
- What makes it this style: clear two-colour split with black between
- Recipe: `wave` (code). Story: `reveal`
- Negative: three mixed colours, colour filter over the whole picture, muddy mixes, random neon, generic collage, too many symbols, text, mixed aesthetics, glossy stock photo, mixed palettes, modern phones, light with no reason, lamps and stands in view, equal brightness everywhere, filter look, lens flare unless named

### Single-colour light `single-colour-light`
- Look: One colour and black, nothing else
- Best for: danger, love, club
- Signature move: colour changes when mood does
- What makes it this style: monochrome saturated light, all objects same hue
- Recipe: `wave` (code). Story: `scene`
- Negative: white highlights, colour filter over the whole picture, muddy mixes, random neon, generic collage, too many symbols, text, mixed aesthetics, glossy stock photo, mixed palettes, modern phones, light with no reason, lamps and stands in view, equal brightness everywhere, filter look, lens flare unless named

### Red room light `red-room-light`
- Look: A room soaked in red as if inside the body
- Best for: photo labs, dread, desire
- Signature move: red deepens
- What makes it this style: deep red on everything, black shadows
- Recipe: `bodyhorror` (model). Story: `mystery`
- Negative: natural skin, white, colour filter over the whole picture, muddy mixes, random neon, gore, jump face, many monsters, clean cgi, cheap red eyes, long text, graphic injury, fast attack, light with no reason, lamps and stands in view, equal brightness everywhere, filter look, lens flare unless named

### Blue night wash `blue-night-wash`
- Look: Film night painted blue
- Best for: classic night scenes
- Signature move: only a warm window breaks it
- What makes it this style: blue ambient with readable shadow, one warm accent
- Recipe: `cinema` (model). Story: `scene`
- Negative: black crush, purple, colour filter over the whole picture, muddy mixes, random neon, poster collage, random lens flare, modern props in period scenes, plastic faces, cluttered frame, drone or orbit in every shot, constant slow motion, light with no reason, lamps and stands in view, equal brightness everywhere, filter look, lens flare unless named

### Green sick light `green-sick-light`
- Look: A green cast makes the normal feel wrong
- Best for: paranoia, virtual worlds
- Signature move: cast grows slowly
- What makes it this style: green-yellow top light, pale skin, dirty whites
- Recipe: `cinema` (model). Story: `mystery`
- Negative: clean white, colour filter over the whole picture, muddy mixes, random neon, poster collage, random lens flare, modern props in period scenes, plastic faces, cluttered frame, drone or orbit in every shot, constant slow motion, light with no reason, lamps and stands in view, equal brightness everywhere, filter look, lens flare unless named

### Magenta and cyan light `magenta-and-cyan-light`
- Look: Pink and cyan from two sides
- Best for: youth, tech, music
- Signature move: head turns through both
- What makes it this style: pink cheek, cyan cheek, violet blend, dark wall
- Recipe: `wave` (code). Story: `story`
- Negative: warm white, colour filter over the whole picture, muddy mixes, random neon, generic collage, too many symbols, text, mixed aesthetics, glossy stock photo, mixed palettes, modern phones, light with no reason, lamps and stands in view, equal brightness everywhere, filter look, lens flare unless named

### Triple colour shadows `triple-colour-shadows`
- Look: Red, green and blue lamps make white light and coloured shadows
- Best for: science, art, kids
- Signature move: hand moves and colours separate
- What makes it this style: one object, three coloured shadows overlapping to other colours, pale lit wall
- Recipe: `bench` (model). Story: `demo`
- Negative: black shadow, colour filter over the whole picture, muddy mixes, random neon, impossible liquid, melted tools, fused fingers, fake labels, floating parts, plastic look, morphing tools, extra fingers, light with no reason, lamps and stands in view, equal brightness everywhere, filter look, lens flare unless named

### Rainbow prism light `rainbow-prism-light`
- Look: A prism throws a small spectrum over skin
- Best for: beauty, dreams, music
- Signature move: spectrum slides over the eyes
- What makes it this style: narrow band of all colours, soft daylight
- Recipe: `photolive` (model). Story: `essay`
- Negative: full-screen rainbow, colour filter over the whole picture, muddy mixes, random neon, fake blur, double limbs, hdr halo, oversaturation, composite edges, warped faces, video-game camera, light with no reason, lamps and stands in view, equal brightness everywhere, filter look, lens flare unless named

### Pastel soft wash `pastel-soft-wash`
- Look: Pale pink, peach and mint light with no hard shadow
- Best for: candy worlds, ads
- Signature move: hues drift
- What makes it this style: low-saturation coloured softness, bright frame
- Recipe: `aesthetic` (model). Story: `story`
- Negative: neon, black, colour filter over the whole picture, muddy mixes, generic collage, too many symbols, text, mixed aesthetics, glossy stock photo, plot twists, busy captions, light with no reason, lamps and stands in view, equal brightness everywhere, filter look, lens flare unless named

### Sunset gradient light `sunset-gradient-light`
- Look: One light fades from yellow to pink to violet over the wall
- Best for: lo-fi, music, portraits
- Signature move: gradient slides down
- What makes it this style: smooth warm gradient behind a figure
- Recipe: `aesthetic` (model). Story: `story`
- Negative: white wall, hard edge, colour filter over the whole picture, muddy mixes, random neon, generic collage, too many symbols, text, mixed aesthetics, glossy stock photo, plot twists, busy captions, light with no reason, lamps and stands in view, equal brightness everywhere, filter look, lens flare unless named

### Amber and green nostalgia `amber-and-green-nostalgia`
- Look: Amber lamps with green shadows like old film stock
- Best for: seventies, memory
- Signature move: slow push into memory
- What makes it this style: amber highlights, green-tinted darks
- Recipe: `cinema` (model). Story: `essay`
- Negative: neutral greys, colour filter over the whole picture, muddy mixes, random neon, poster collage, random lens flare, modern props in period scenes, plastic faces, cluttered frame, drone or orbit in every shot, constant slow motion, light with no reason, lamps and stands in view, equal brightness everywhere, filter look, lens flare unless named

### Candle warm against moon cold `candle-warm-against-moon-cold`
- Look: Fire and moon fight on one face
- Best for: fantasy, farewell
- Signature move: fire dies, moon wins
- What makes it this style: orange near side, pale blue far side
- Recipe: `cinema` (model). Story: `debate`
- Negative: same colour both sides, colour filter over the whole picture, muddy mixes, random neon, poster collage, random lens flare, modern props in period scenes, plastic faces, cluttered frame, drone or orbit in every shot, constant slow motion, light with no reason, lamps and stands in view, equal brightness everywhere, filter look, lens flare unless named

### Colour-coded characters `colour-coded-characters`
- Look: Each person owns a light colour
- Best for: ensembles, rivals
- Signature move: colours meet when they do
- What makes it this style: two people, each with own hue, blend between
- Recipe: `cinema` (model). Story: `debate`
- Negative: same light on both, colour filter over the whole picture, muddy mixes, random neon, poster collage, random lens flare, modern props in period scenes, plastic faces, cluttered frame, drone or orbit in every shot, constant slow motion, light with no reason, lamps and stands in view, equal brightness everywhere, filter look, lens flare unless named

### White light intrusion `white-light-intrusion`
- Look: Clean white breaks into a coloured world
- Best for: waking, truth
- Signature move: door opens, colour dies
- What makes it this style: coloured room cut by a hard white slab
- Recipe: `wave` (code). Story: `reveal`
- Negative: all colour, colour filter over the whole picture, muddy mixes, random neon, generic collage, too many symbols, text, mixed aesthetics, glossy stock photo, mixed palettes, modern phones, light with no reason, lamps and stands in view, equal brightness everywhere, filter look, lens flare unless named

### Skin glow warm fill `skin-glow-warm-fill`
- Look: A warm low fill keeps skin alive inside a cool scene
- Best for: tender night scenes
- Signature move: warmth returns at the touch
- What makes it this style: cool key, subtle warm cheek fill
- Recipe: `cinema` (model). Story: `scene`
- Negative: all blue skin, colour filter over the whole picture, muddy mixes, random neon, poster collage, random lens flare, modern props in period scenes, plastic faces, cluttered frame, drone or orbit in every shot, constant slow motion, light with no reason, lamps and stands in view, equal brightness everywhere, filter look, lens flare unless named

### UV blacklight `uv-blacklight`
- Look: Dark violet light makes white and neon paints burn
- Best for: clubs, clues
- Signature move: shapes appear when the lamp comes on
- What makes it this style: violet ambience, glowing paint or clothes, dark skin
- Recipe: `wave` (code). Story: `reveal`
- Negative: white key, colour filter over the whole picture, muddy mixes, random neon, generic collage, too many symbols, text, mixed aesthetics, glossy stock photo, mixed palettes, modern phones, light with no reason, lamps and stands in view, equal brightness everywhere, filter look, lens flare unless named

## Shadows and cut light

Group rules. Palette: one hard key, warm or cool, on a plain surface. Staging: the shadow has as much space as the subject. Details that prove it: shadow bends over every surface it crosses and fits the source. Keep out: flat pattern pasted on top, shadow with no object, double pattern.

### Venetian blind shadows `venetian-blind-shadows`
- Look: Bars of light and dark lie across a face
- Best for: noir, guilt
- Signature move: blinds tilt shut
- What makes it this style: parallel soft-edged stripes bending over face and wall
- Recipe: `noirfilm` (model). Story: `mystery`
- Negative: random stripes, straight over curves, flat pattern pasted on top, shadow with no object, double pattern, poster collage, random lens flare, modern props in period scenes, plastic faces, cluttered frame, flat light, bright colour, light with no reason, lamps and stands in view, equal brightness everywhere, filter look, lens flare unless named

### Window-pane shadow `window-pane-shadow`
- Look: The cross of a window lies on wall or floor
- Best for: home, faith, time
- Signature move: cross slides as the day passes
- What makes it this style: four bright panes with dark cross, slanted
- Recipe: `cinema` (model). Story: `essay`
- Negative: no source direction, flat pattern pasted on top, shadow with no object, double pattern, poster collage, random lens flare, modern props in period scenes, plastic faces, cluttered frame, drone or orbit in every shot, constant slow motion, light with no reason, lamps and stands in view, equal brightness everywhere, filter look, lens flare unless named

### Prison bar shadows `prison-bar-shadows`
- Look: Vertical bars hold a person in stripes
- Best for: trapped, jail, marriage
- Signature move: person steps forward into the stripes
- What makes it this style: regular vertical dark bars over body
- Recipe: `noirfilm` (model). Story: `bio`
- Negative: horizontal blinds, flat pattern pasted on top, shadow with no object, double pattern, poster collage, random lens flare, modern props in period scenes, plastic faces, cluttered frame, flat light, bright colour, light with no reason, lamps and stands in view, equal brightness everywhere, filter look, lens flare unless named

### Leaf shadows `leaf-shadows`
- Look: Branches and leaves print on a bright wall
- Best for: summer, calm, product walls
- Signature move: leaves sway
- What makes it this style: soft plant shadows, warm wall
- Recipe: `photolive` (model). Story: `essay`
- Negative: grid, black frame, flat pattern pasted on top, shadow with no object, double pattern, fake blur, double limbs, hdr halo, oversaturation, composite edges, warped faces, video-game camera, light with no reason, lamps and stands in view, equal brightness everywhere, filter look, lens flare unless named

### Lattice screen shadows `lattice-screen-shadows`
- Look: A carved screen throws a net of pattern
- Best for: palaces, privacy
- Signature move: pattern slides over cloth
- What makes it this style: diamond or star lattice across face and floor
- Recipe: `cinema` (model). Story: `scene`
- Negative: plain light, flat pattern pasted on top, shadow with no object, double pattern, poster collage, random lens flare, modern props in period scenes, plastic faces, cluttered frame, drone or orbit in every shot, constant slow motion, light with no reason, lamps and stands in view, equal brightness everywhere, filter look, lens flare unless named

### Lace shadow `lace-shadow`
- Look: Fine lace pattern covers skin
- Best for: weddings, mystery
- Signature move: veil moves and pattern swims
- What makes it this style: small broken pattern on face, hard source
- Recipe: `fashion` (model). Story: `close`
- Negative: blurred blobs, flat pattern pasted on top, shadow with no object, double pattern, modern zips on old dress, merged layers, distorted hands, sexualised pose, mixed decades, brand logo, costume changing, melting hands, modern shoes on old dress, light with no reason, lamps and stands in view, equal brightness everywhere, filter look, lens flare unless named

### Giant wall shadow `giant-wall-shadow`
- Look: A small person throws a huge shadow
- Best for: threat, ambition, children
- Signature move: shadow grows before person enters
- What makes it this style: low near lamp, big sharp shadow on wall, small figure
- Recipe: `silhouette` (code). Story: `reveal`
- Negative: small shadow, flat pattern pasted on top, shadow with no object, double pattern, clean digital cut-outs, 3d shading, method hidden, extra text, faces with light on them, grey shades, light with no reason, lamps and stands in view, equal brightness everywhere, filter look, lens flare unless named

### Shadow tells another story `shadow-tells-another-story`
- Look: The shadow shows what the person hides
- Best for: fantasy, psychology
- Signature move: person still, shadow moves
- What makes it this style: figure and clearly different shadow shape
- Recipe: `silhouette` (code). Story: `reveal`
- Negative: matching shadow, flat pattern pasted on top, shadow with no object, double pattern, clean digital cut-outs, 3d shading, method hidden, extra text, faces with light on them, grey shades, light with no reason, lamps and stands in view, equal brightness everywhere, filter look, lens flare unless named

### Approaching shadow `approaching-shadow`
- Look: A shadow arrives on a wall or floor before its owner
- Best for: suspense
- Signature move: shadow stretches toward us
- What makes it this style: long human shadow entering frame, owner unseen
- Recipe: `noirfilm` (model). Story: `minute`
- Negative: visible owner, flat pattern pasted on top, shadow with no object, double pattern, poster collage, random lens flare, modern props in period scenes, plastic faces, cluttered frame, flat light, bright colour, light with no reason, lamps and stands in view, equal brightness everywhere, filter look, lens flare unless named

### Hand shadow over face `hand-shadow-over-face`
- Look: A hand's shadow covers the eyes
- Best for: shame, threat
- Signature move: fingers slide off the eyes
- What makes it this style: finger-shaped shadow across face, hard light
- Recipe: `noirfilm` (model). Story: `close`
- Negative: real hand covering, flat pattern pasted on top, shadow with no object, double pattern, poster collage, random lens flare, modern props in period scenes, plastic faces, cluttered frame, flat light, bright colour, light with no reason, lamps and stands in view, equal brightness everywhere, filter look, lens flare unless named

### Long evening shadows `long-evening-shadows`
- Look: Shadows become longer than people
- Best for: westerns, children, endings
- Signature move: shadows cross before people meet
- What makes it this style: very long parallel shadows on ground, low sun
- Recipe: `phototime` (code). Story: `journey`
- Negative: short shadow, flat pattern pasted on top, shadow with no object, double pattern, fake blur, double limbs, hdr halo, oversaturation, composite edges, trails with no source, light with no reason, lamps and stands in view, equal brightness everywhere, filter look, lens flare unless named

### Shadow behind paper screen `shadow-behind-paper-screen`
- Look: A person seen only as a shape on a glowing screen
- Best for: theatre, secrets
- Signature move: shape grows as it nears
- What makes it this style: crisp figure shape on pale lit screen, dark frame
- Recipe: `silhouette` (code). Story: `scene`
- Negative: visible face, flat pattern pasted on top, shadow with no object, double pattern, clean digital cut-outs, 3d shading, method hidden, extra text, faces with light on them, grey shades, light with no reason, lamps and stands in view, equal brightness everywhere, filter look, lens flare unless named

### Slit of light `slit-of-light`
- Look: One thin line of light in black
- Best for: doors, eyes, discovery
- Signature move: line widens
- What makes it this style: narrow vertical band over half the face
- Recipe: `noirfilm` (model). Story: `reveal`
- Negative: wide light, flat pattern pasted on top, shadow with no object, double pattern, poster collage, random lens flare, modern props in period scenes, plastic faces, cluttered frame, flat light, bright colour, light with no reason, lamps and stands in view, equal brightness everywhere, filter look, lens flare unless named

### Eye band light `eye-band-light`
- Look: A band of light over the eyes only
- Best for: suspicion
- Signature move: eyes widen inside the band
- What makes it this style: horizontal band across eyes, rest dark
- Recipe: `noirfilm` (model). Story: `close`
- Negative: lit mouth, flat pattern pasted on top, shadow with no object, double pattern, poster collage, random lens flare, modern props in period scenes, plastic faces, cluttered frame, flat light, bright colour, light with no reason, lamps and stands in view, equal brightness everywhere, filter look, lens flare unless named

### Raking texture light `raking-texture-light`
- Look: Light almost parallel to a surface shows every bump
- Best for: evidence, walls, craft
- Signature move: lamp sweeps and letters appear
- What makes it this style: grazing light, long tiny shadows, rough relief
- Recipe: `macro` (model). Story: `hidden`
- Negative: front light, flat pattern pasted on top, shadow with no object, double pattern, impossible liquid, melted tools, fused fingers, fake labels, floating parts, plastic look, plastic texture, all in focus, light with no reason, lamps and stands in view, equal brightness everywhere, filter look, lens flare unless named

### Shadowless light `shadowless-light`
- Look: Light from all sides leaves objects floating
- Best for: catalogues, icons
- Signature move: objects turn, no shadow
- What makes it this style: no shadow, even white, clear edges
- Recipe: `sizes` (code). Story: `demo`
- Negative: contact shadow, flat pattern pasted on top, shadow with no object, double pattern, cheated scale, different horizons, crowded text, scale cheats, light with no reason, lamps and stands in view, equal brightness everywhere, filter look, lens flare unless named

### Double shadow `double-shadow`
- Look: Two lamps give one person two shadows
- Best for: split minds, stage
- Signature move: shadows separate
- What makes it this style: two clear shadows at different angles
- Recipe: `noirfilm` (model). Story: `debate`
- Negative: one shadow, flat pattern pasted on top, shadow with no object, double pattern, poster collage, random lens flare, modern props in period scenes, plastic faces, cluttered frame, flat light, bright colour, light with no reason, lamps and stands in view, equal brightness everywhere, filter look, lens flare unless named

### Shadow line across the room `shadow-line-across-the-room`
- Look: A straight border of light cuts the room in two
- Best for: decisions
- Signature move: someone crosses the line
- What makes it this style: hard straight edge over floor, table and wall
- Recipe: `cinema` (model). Story: `debate`
- Negative: soft fade, flat pattern pasted on top, shadow with no object, double pattern, poster collage, random lens flare, modern props in period scenes, plastic faces, cluttered frame, drone or orbit in every shot, constant slow motion, light with no reason, lamps and stands in view, equal brightness everywhere, filter look, lens flare unless named

### Cucoloris night foliage `cucoloris-night-foliage`
- Look: Broken moon patches suggest trees outside
- Best for: night bedrooms
- Signature move: patches sway
- What makes it this style: cool irregular patches on wall and bed
- Recipe: `cinema` (model). Story: `mystery`
- Negative: grid, flat pattern pasted on top, shadow with no object, double pattern, poster collage, random lens flare, modern props in period scenes, plastic faces, cluttered frame, drone or orbit in every shot, constant slow motion, light with no reason, lamps and stands in view, equal brightness everywhere, filter look, lens flare unless named

### Cage light shadows `cage-light-shadows`
- Look: A wire lamp throws a spinning net over a room
- Best for: cellars, ships
- Signature move: lamp swings, net spins
- What makes it this style: grid lines radiating from a bulb on walls
- Recipe: `folkhorror` (model). Story: `mystery`
- Negative: parallel bars, flat pattern pasted on top, shadow with no object, double pattern, gore, jump face, many monsters, clean cgi, cheap red eyes, long text, full monster reveal early, mixed cultures, light with no reason, lamps and stands in view, equal brightness everywhere, filter look, lens flare unless named

## Air and surface

Group rules. Palette: light from behind, darker place in front. Staging: air, drops or cloth between the lamp and the camera. Details that prove it: particles bright only inside the light, surface highlights in the right place. Keep out: fog everywhere, glitter, front-lit smoke.

### Haze beams `haze-beams`
- Look: Thin haze shows the body of each light
- Best for: concerts, churches, stages
- Signature move: beams switch on in turn
- What makes it this style: visible cones, dark between, soft air
- Recipe: `performance` (model). Story: `reveal`
- Negative: clear air, fog wall, fog everywhere, glitter, front-lit smoke, generic costume, mixed culture, modern prop, distorted hands, caricature of a people, modern dance moves, random costumes, light with no reason, lamps and stands in view, equal brightness everywhere, filter look, lens flare unless named

### Backlit smoke `backlit-smoke`
- Look: Smoke glows because the lamp is behind it
- Best for: mystery, action
- Signature move: figure walks through the glow
- What makes it this style: bright smoke edge, silhouette, dark top
- Recipe: `fxmatter` (model). Story: `scene`
- Negative: front-lit grey smoke, fog everywhere, glitter, front-lit smoke, impossible liquid, melted tools, fused fingers, fake labels, floating parts, plastic look, light with no reason, lamps and stands in view, equal brightness everywhere, filter look, lens flare unless named

### Backlit rain `backlit-rain`
- Look: Rain only shows when lit from behind
- Best for: drama, noir
- Signature move: drops flash past a lamp
- What makes it this style: bright streaks, dark background, rim on person
- Recipe: `cinema` (model). Story: `scene`
- Negative: invisible rain, fog everywhere, glitter, front-lit smoke, poster collage, random lens flare, modern props in period scenes, plastic faces, cluttered frame, drone or orbit in every shot, constant slow motion, light with no reason, lamps and stands in view, equal brightness everywhere, filter look, lens flare unless named

### Backlit dust `backlit-dust`
- Look: Floating specks shine in a beam
- Best for: attics, westerns
- Signature move: hand stirs the dust
- What makes it this style: bright dots in shaft, dark room
- Recipe: `cinema` (model). Story: `essay`
- Negative: snow flakes, fog everywhere, glitter, front-lit smoke, poster collage, random lens flare, modern props in period scenes, plastic faces, cluttered frame, drone or orbit in every shot, constant slow motion, light with no reason, lamps and stands in view, equal brightness everywhere, filter look, lens flare unless named

### Backlit breath `backlit-breath`
- Look: Cold air and warm breath glow in edge light
- Best for: cold, fear
- Signature move: breath leaves on the line
- What makes it this style: small bright cloud at mouth, rim light, dark
- Recipe: `cinema` (model). Story: `journey`
- Negative: no back light, fog everywhere, glitter, front-lit smoke, poster collage, random lens flare, modern props in period scenes, plastic faces, cluttered frame, drone or orbit in every shot, constant slow motion, light with no reason, lamps and stands in view, equal brightness everywhere, filter look, lens flare unless named

### Steam glow `steam-glow`
- Look: Steam rises bright over food or drains
- Best for: food, streets
- Signature move: steam curls up
- What makes it this style: white soft plume lit from behind, dark background
- Recipe: `photolive` (model). Story: `process`
- Negative: flat grey, fog everywhere, glitter, front-lit smoke, fake blur, double limbs, hdr halo, oversaturation, composite edges, warped faces, video-game camera, light with no reason, lamps and stands in view, equal brightness everywhere, filter look, lens flare unless named

### Snow in backlight `snow-in-backlight`
- Look: Falling snow sparkles against night
- Best for: winter, romance
- Signature move: flakes drift by a lamp
- What makes it this style: bright flakes, dark sky, rim on figure
- Recipe: `cinema` (model). Story: `essay`
- Negative: grey dots, fog everywhere, glitter, front-lit smoke, poster collage, random lens flare, modern props in period scenes, plastic faces, cluttered frame, drone or orbit in every shot, constant slow motion, light with no reason, lamps and stands in view, equal brightness everywhere, filter look, lens flare unless named

### Wet-down reflections `wet-down-reflections`
- Look: Wet ground turns a plain street into a mirror
- Best for: night city
- Signature move: step breaks the mirror
- What makes it this style: long reflections, dark ground, lamp shapes
- Recipe: `cinema` (model). Story: `tour`
- Negative: dry matte ground, fog everywhere, glitter, front-lit smoke, poster collage, random lens flare, modern props in period scenes, plastic faces, cluttered frame, drone or orbit in every shot, constant slow motion, light with no reason, lamps and stands in view, equal brightness everywhere, filter look, lens flare unless named

### Halation glow `halation-glow`
- Look: Bright edges bleed a soft red-orange ring
- Best for: film nostalgia
- Signature move: lamp enters and blooms
- What makes it this style: warm ring around bright points, soft detail
- Recipe: `cinema` (model). Story: `essay`
- Negative: sharp digital edge, fog everywhere, glitter, front-lit smoke, poster collage, random lens flare, modern props in period scenes, plastic faces, cluttered frame, drone or orbit in every shot, constant slow motion, light with no reason, lamps and stands in view, equal brightness everywhere, filter look, lens flare unless named

### Bloom highlight `bloom-highlight`
- Look: Bright areas spill soft light over dark
- Best for: fantasy, games
- Signature move: brightness swells
- What makes it this style: soft glow around windows and lamps
- Recipe: `dream` (model). Story: `reveal`
- Negative: crisp edges, fog everywhere, glitter, front-lit smoke, generic collage, random neon, too many symbols, text, mixed aesthetics, glossy stock photo, jump scares, many objects, light with no reason, lamps and stands in view, equal brightness everywhere, filter look, lens flare unless named

### Light through leaves glow `light-through-leaves-glow`
- Look: Leaves shine green because the sun is behind them
- Best for: nature, hope
- Signature move: wind turns leaves on and off
- What makes it this style: glowing translucent leaves, dark stems
- Recipe: `animefilm` (model). Story: `tour`
- Negative: grey leaves, fog everywhere, glitter, front-lit smoke, neon glow, hyper-detail on faces, photo texture, existing characters, hard digital edge, constant action, glossy 3d skin, light with no reason, lamps and stands in view, equal brightness everywhere, filter look, lens flare unless named

### Light through skin glow `light-through-skin-glow`
- Look: Ears, fingers and lids glow red with light behind
- Best for: life, children, wonder
- Signature move: hand covers a lamp
- What makes it this style: warm red glow at thin edges
- Recipe: `macro` (model). Story: `close`
- Negative: opaque wax, fog everywhere, glitter, front-lit smoke, impossible liquid, melted tools, fused fingers, fake labels, floating parts, plastic look, plastic texture, all in focus, light with no reason, lamps and stands in view, equal brightness everywhere, filter look, lens flare unless named

### Wet skin highlights `wet-skin-highlights`
- Look: Water and sweat turn skin into bright points
- Best for: sport, tropics
- Signature move: drop runs through the highlight
- What makes it this style: small hard highlights, darker skin, rim light
- Recipe: `fashion` (model). Story: `minute`
- Negative: matte skin, fog everywhere, glitter, front-lit smoke, modern zips on old dress, merged layers, distorted hands, sexualised pose, mixed decades, brand logo, costume changing, melting hands, modern shoes on old dress, light with no reason, lamps and stands in view, equal brightness everywhere, filter look, lens flare unless named

### Metal reflection light `metal-reflection-light`
- Look: Long soft strips show the shape of metal
- Best for: cars, knives, watches
- Signature move: strip travels along the edge
- What makes it this style: clean gradient strips, dark gaps
- Recipe: `photolive` (model). Story: `teardown`
- Negative: noisy reflections, fog everywhere, glitter, front-lit smoke, fake blur, double limbs, hdr halo, oversaturation, composite edges, warped faces, video-game camera, light with no reason, lamps and stands in view, equal brightness everywhere, filter look, lens flare unless named

### Fabric sheen light `fabric-sheen-light`
- Look: Side light shows weave and folds
- Best for: costume, luxury
- Signature move: cloth falls through light
- What makes it this style: raking soft side key, visible folds
- Recipe: `fashion` (model). Story: `close`
- Negative: flat front, fog everywhere, glitter, front-lit smoke, modern zips on old dress, merged layers, distorted hands, sexualised pose, mixed decades, brand logo, costume changing, melting hands, modern shoes on old dress, light with no reason, lamps and stands in view, equal brightness everywhere, filter look, lens flare unless named

### Eye reflection light `eye-reflection-light`
- Look: The whole scene is seen in an eye
- Best for: discovery
- Signature move: reflection changes
- What makes it this style: clear window or screen shape in iris
- Recipe: `macro` (model). Story: `reveal`
- Negative: empty eye, fog everywhere, glitter, front-lit smoke, impossible liquid, melted tools, fused fingers, fake labels, floating parts, plastic look, plastic texture, all in focus, light with no reason, lamps and stands in view, equal brightness everywhere, filter look, lens flare unless named

## Stage and screen genres

Group rules. Palette: the palette that genre uses, kept to three colours. Staging: people placed on their marks for that kind of show. Details that prove it: the light of the genre is recognisable without titles or logos. Keep out: real programme logos, mixed genres, flat stock look.

### Film noir key `film-noir-key`
- Look: Hard key, deep black and a cut of light on the wall
- Best for: crime
- Signature move: smoke and a turn into shadow
- What makes it this style: hard side key, hat or brow shadow, shape on wall
- Recipe: `noirfilm` (model). Story: `mystery`
- Negative: soft fill, colour, real programme logos, mixed genres, flat stock look, poster collage, random lens flare, modern props in period scenes, plastic faces, cluttered frame, flat light, bright colour, light with no reason, lamps and stands in view, equal brightness everywhere, filter look, lens flare unless named

### Horror low key `horror-low-key`
- Look: A little wrong-angled light and a lot of black
- Best for: horror
- Signature move: the black moves
- What makes it this style: low or top source, hidden corners, one cold accent
- Recipe: `folkhorror` (model). Story: `mystery`
- Negative: lit corners, real programme logos, mixed genres, flat stock look, gore, jump face, many monsters, clean cgi, cheap red eyes, long text, full monster reveal early, mixed cultures, light with no reason, lamps and stands in view, equal brightness everywhere, filter look, lens flare unless named

### Thriller side key `thriller-side-key`
- Look: Cold hard side light with no comfort
- Best for: thriller
- Signature move: half face turns away
- What makes it this style: cool side key, dark half, sparse background
- Recipe: `cinema` (model). Story: `minute`
- Negative: warm fill, real programme logos, mixed genres, flat stock look, poster collage, random lens flare, modern props in period scenes, plastic faces, cluttered frame, drone or orbit in every shot, constant slow motion, light with no reason, lamps and stands in view, equal brightness everywhere, filter look, lens flare unless named

### Romance glow `romance-glow`
- Look: Soft warm backlight and gentle front fill
- Best for: love
- Signature move: foreheads touch in the flare
- What makes it this style: warm rim, soft bright faces, creamy background
- Recipe: `cinema` (model). Story: `story`
- Negative: hard shadow, real programme logos, mixed genres, flat stock look, poster collage, random lens flare, modern props in period scenes, plastic faces, cluttered frame, drone or orbit in every shot, constant slow motion, light with no reason, lamps and stands in view, equal brightness everywhere, filter look, lens flare unless named

### Rom-com bright `rom-com-bright`
- Look: Clean airy light with warm windows
- Best for: comedy romance
- Signature move: everyone glows
- What makes it this style: bright soft key, white windows, light shadows
- Recipe: `cinema` (model). Story: `comedy`
- Negative: noir contrast, real programme logos, mixed genres, flat stock look, poster collage, random lens flare, modern props in period scenes, plastic faces, cluttered frame, drone or orbit in every shot, constant slow motion, light with no reason, lamps and stands in view, equal brightness everywhere, filter look, lens flare unless named

### Sci-fi panel light `sci-fi-panel-light`
- Look: Walls and floors themselves are the lamps
- Best for: spaceships, labs
- Signature move: panels wake along the corridor
- What makes it this style: glowing strips, cool even light, reflections
- Recipe: `cgfilm` (model). Story: `tour`
- Negative: visible bulbs, real programme logos, mixed genres, flat stock look, uncanny skin, dead eyes, existing characters, noisy background, harsh shadow, doll stare, mouth too wide, constant camera, light with no reason, lamps and stands in view, equal brightness everywhere, filter look, lens flare unless named

### Fantasy ray light `fantasy-ray-light`
- Look: Glowing shafts and colour from magic things
- Best for: fantasy
- Signature move: the object lights the finder
- What makes it this style: strong glow from one object, soft rays, dark wood
- Recipe: `cgfilm` (model). Story: `journey`
- Negative: studio light, real programme logos, mixed genres, flat stock look, uncanny skin, dead eyes, existing characters, noisy background, harsh shadow, doll stare, mouth too wide, constant camera, light with no reason, lamps and stands in view, equal brightness everywhere, filter look, lens flare unless named

### Western interior `western-interior`
- Look: White door glare and brown darkness
- Best for: western
- Signature move: doors swing, dust glows
- What makes it this style: bright door behind, warm dark room, hat edges
- Recipe: `cinema` (model). Story: `debate`
- Negative: blue light, real programme logos, mixed genres, flat stock look, poster collage, random lens flare, modern props in period scenes, plastic faces, cluttered frame, drone or orbit in every shot, constant slow motion, light with no reason, lamps and stands in view, equal brightness everywhere, filter look, lens flare unless named

### War documentary light `war-documentary-light`
- Look: Grey natural light and dust
- Best for: war, reportage
- Signature move: light never helps
- What makes it this style: flat natural source, dirty air, muted tones
- Recipe: `field` (model). Story: `observe`
- Negative: beauty rim, real programme logos, mixed genres, flat stock look, posing, beauty retouching, cinematic orange and teal, duplicate people, perfect set, deformed hands, commercial smiles, drone shot every scene, light with no reason, lamps and stands in view, equal brightness everywhere, filter look, lens flare unless named

### News studio light `news-studio-light`
- Look: Even bright faces with cool screens behind
- Best for: news
- Signature move: camera moves desk to wall
- What makes it this style: soft frontal keys, edge light, blue background
- Recipe: `broadcast` (code). Story: `doc`
- Negative: moody face, real programme logos, mixed genres, flat stock look, all effects at once, real logo, unreadable caption, real network marks, light with no reason, lamps and stands in view, equal brightness everywhere, filter look, lens flare unless named

### Talk show light `talk-show-light`
- Look: Warm even sofa light with a bright skyline behind
- Best for: talk shows
- Signature move: guest enters into warmth
- What makes it this style: warm front wash, hair lights, colourful back
- Recipe: `broadcast` (code). Story: `interview`
- Negative: dark host, real programme logos, mixed genres, flat stock look, all effects at once, real logo, unreadable caption, real network marks, light with no reason, lamps and stands in view, equal brightness everywhere, filter look, lens flare unless named

### Game show light `game-show-light`
- Look: Moving beams, colour and bright podiums
- Best for: quiz
- Signature move: all lights go red on a wrong answer
- What makes it this style: saturated beams, glowing floor, lit faces
- Recipe: `broadcast` (code). Story: `challenge`
- Negative: natural light, real programme logos, mixed genres, flat stock look, all effects at once, real logo, unreadable caption, real network marks, light with no reason, lamps and stands in view, equal brightness everywhere, filter look, lens flare unless named

### Soap opera light `soap-opera-light`
- Look: Glossy bright faces with strong hair light
- Best for: soaps
- Signature move: hold on the look
- What makes it this style: bright key, bright fill, strong back light, plain set
- Recipe: `tv` (model). Story: `debate`
- Negative: cinema contrast, real programme logos, mixed genres, flat stock look, celebrity likeness, extra fingers, warped teeth, floating microphone, channel logo, film grain on video eras, light with no reason, lamps and stands in view, equal brightness everywhere, filter look, lens flare unless named

### Music video light `music-video-light`
- Look: Bold colour, beams and rhythm
- Best for: music
- Signature move: change on every bar
- What makes it this style: coloured backlights, haze, dark body, flare
- Recipe: `wave` (code). Story: `story`
- Negative: natural room, real programme logos, mixed genres, flat stock look, generic collage, random neon, too many symbols, text, mixed aesthetics, glossy stock photo, mixed palettes, modern phones, light with no reason, lamps and stands in view, equal brightness everywhere, filter look, lens flare unless named

### Documentary available light `documentary-available-light`
- Look: What was there is what we use
- Best for: documentary
- Signature move: person moves, exposure holds
- What makes it this style: window or street only, honest exposure
- Recipe: `field` (model). Story: `observe`
- Negative: added edge, real programme logos, mixed genres, flat stock look, posing, beauty retouching, cinematic orange and teal, duplicate people, perfect set, deformed hands, commercial smiles, drone shot every scene, light with no reason, lamps and stands in view, equal brightness everywhere, filter look, lens flare unless named

### True-crime interview light `true-crime-interview-light`
- Look: One soft side key, dark room, small warm lamp behind
- Best for: true crime
- Signature move: slow push
- What makes it this style: dark room, side key, practical in background
- Recipe: `cinema` (model). Story: `interview`
- Negative: bright studio, real programme logos, mixed genres, flat stock look, poster collage, random lens flare, modern props in period scenes, plastic faces, cluttered frame, drone or orbit in every shot, constant slow motion, light with no reason, lamps and stands in view, equal brightness everywhere, filter look, lens flare unless named

### Podcast studio light `podcast-studio-light`
- Look: Soft key, coloured wall wash and a visible lamp
- Best for: podcasts
- Signature move: cut between matching singles
- What makes it this style: soft side key, coloured wall gradient, practical
- Recipe: `host` (model). Story: `interview`
- Negative: white wall, flat, real programme logos, mixed genres, flat stock look, celebrity likeness, extra fingers, warped teeth, floating microphone, channel logo, real person likeness, drifting face, light with no reason, lamps and stands in view, equal brightness everywhere, filter look, lens flare unless named

### Vlog window light `vlog-window-light`
- Look: A creator facing a window
- Best for: vlogs
- Signature move: creator leans in
- What makes it this style: soft frontal daylight, big catchlight, cosy background
- Recipe: `phone` (model). Story: `interview`
- Negative: ceiling light, real programme logos, mixed genres, flat stock look, posing, beauty retouching, cinematic orange and teal, duplicate people, perfect set, deformed hands, cinema lighting, 16:9 bars, light with no reason, lamps and stands in view, equal brightness everywhere, filter look, lens flare unless named

### Commercial beauty light `commercial-beauty-light`
- Look: Perfect soft wrap with sparkling edges
- Best for: ads
- Signature move: turn and smile in slow motion
- What makes it this style: soft front, double edge, clean pale background
- Recipe: `fashion` (model). Story: `close`
- Negative: hard pores shadow, real programme logos, mixed genres, flat stock look, modern zips on old dress, merged layers, distorted hands, sexualised pose, mixed decades, brand logo, costume changing, melting hands, modern shoes on old dress, light with no reason, lamps and stands in view, equal brightness everywhere, filter look, lens flare unless named

### Anime night light `anime-night-light`
- Look: Deep blue night with one intense coloured source
- Best for: anime
- Signature move: source pulses with emotion
- What makes it this style: clean blue shadows, strong rim, glowing accent
- Recipe: `animefilm` (model). Story: `scene`
- Negative: grey night, real programme logos, mixed genres, flat stock look, neon glow, hyper-detail on faces, photo texture, existing characters, hard digital edge, constant action, glossy 3d skin, light with no reason, lamps and stands in view, equal brightness everywhere, filter look, lens flare unless named

### Follow spot `follow-spot`
- Look: One hard circle follows a performer
- Best for: stage, comedy
- Signature move: circle misses, finds, holds
- What makes it this style: round hard-edged spot, black stage
- Recipe: `performance` (model). Story: `story`
- Negative: even stage, real programme logos, mixed genres, flat stock look, generic costume, mixed culture, modern prop, distorted hands, caricature of a people, modern dance moves, random costumes, light with no reason, lamps and stands in view, equal brightness everywhere, filter look, lens flare unless named

### Front stage wash `front-stage-wash`
- Look: Even warm light over a whole stage
- Best for: theatre
- Signature move: wash fades to blue
- What makes it this style: bright even actors and floor, soft shadow behind
- Recipe: `performance` (model). Story: `scene`
- Negative: black gaps, real programme logos, mixed genres, flat stock look, generic costume, mixed culture, modern prop, distorted hands, caricature of a people, modern dance moves, random costumes, light with no reason, lamps and stands in view, equal brightness everywhere, filter look, lens flare unless named

### Footlights `footlights`
- Look: A row of low lamps lights actors from the stage edge
- Best for: old theatre, vaudeville
- Signature move: shadow giants on curtain
- What makes it this style: low front warm light, big shadows up curtain
- Recipe: `performance` (model). Story: `comedy`
- Negative: top light, real programme logos, mixed genres, flat stock look, generic costume, mixed culture, modern prop, distorted hands, caricature of a people, modern dance moves, random costumes, light with no reason, lamps and stands in view, equal brightness everywhere, filter look, lens flare unless named

### Ballet side light `ballet-side-light`
- Look: Low lamps from both wings carve bodies
- Best for: dance
- Signature move: dancer turns through edges
- What makes it this style: side edges on limbs, dark front, dark floor
- Recipe: `performance` (model). Story: `story`
- Negative: front wash, real programme logos, mixed genres, flat stock look, generic costume, mixed culture, modern prop, distorted hands, caricature of a people, modern dance moves, random costumes, light with no reason, lamps and stands in view, equal brightness everywhere, filter look, lens flare unless named

### Concert back light `concert-back-light`
- Look: Coloured beams from behind the band
- Best for: concerts
- Signature move: blackout, hit, beams
- What makes it this style: beams toward us, silhouettes, haze
- Recipe: `performance` (model). Story: `reveal`
- Negative: front lit band, real programme logos, mixed genres, flat stock look, generic costume, mixed culture, modern prop, distorted hands, caricature of a people, modern dance moves, random costumes, light with no reason, lamps and stands in view, equal brightness everywhere, filter look, lens flare unless named

### Disco mirror ball `disco-mirror-ball`
- Look: A hundred little spots swim round the room
- Best for: parties
- Signature move: spots circle
- What makes it this style: many small round spots on walls and people
- Recipe: `performance` (model). Story: `story`
- Negative: large beams, real programme logos, mixed genres, flat stock look, generic costume, mixed culture, modern prop, distorted hands, caricature of a people, modern dance moves, random costumes, light with no reason, lamps and stands in view, equal brightness everywhere, filter look, lens flare unless named

### Strobe light `strobe-light`
- Look: Flashes freeze movement into separate poses
- Best for: clubs, panic
- Signature move: pose, black, pose, black
- What makes it this style: bright frozen frame next to black and other pose
- Recipe: `performance` (model). Story: `minute`
- Negative: motion blur, real programme logos, mixed genres, flat stock look, generic costume, mixed culture, modern prop, distorted hands, caricature of a people, modern dance moves, random costumes, light with no reason, lamps and stands in view, equal brightness everywhere, filter look, lens flare unless named

### Laser show `laser-show`
- Look: Thin coloured lines draw planes in haze
- Best for: concerts
- Signature move: fan opens
- What makes it this style: sharp thin beams, haze, dark hall
- Recipe: `performance` (model). Story: `reveal`
- Negative: wide beams, real programme logos, mixed genres, flat stock look, generic costume, mixed culture, modern prop, distorted hands, caricature of a people, modern dance moves, random costumes, light with no reason, lamps and stands in view, equal brightness everywhere, filter look, lens flare unless named

### Museum spot `museum-spot`
- Look: One precise spot on one treasure
- Best for: exhibits
- Signature move: spot fades up
- What makes it this style: small soft-edged spot, dark room, lit object
- Recipe: `photolive` (model). Story: `object`
- Negative: even room, real programme logos, mixed genres, flat stock look, fake blur, double limbs, hdr halo, oversaturation, composite edges, warped faces, video-game camera, light with no reason, lamps and stands in view, equal brightness everywhere, filter look, lens flare unless named

### Opera colour wash `opera-colour-wash`
- Look: Huge colour fields change with the music
- Best for: opera, dance
- Signature move: blue to blood red
- What makes it this style: coloured backdrop, small figure, gradient
- Recipe: `performance` (model). Story: `story`
- Negative: white stage, real programme logos, mixed genres, flat stock look, generic costume, mixed culture, modern prop, distorted hands, caricature of a people, modern dance moves, random costumes, light with no reason, lamps and stands in view, equal brightness everywhere, filter look, lens flare unless named

## Product and food

Group rules. Palette: clean background, honest product colour. Staging: one object, edges separated from the ground. Details that prove it: reflections and edges describe the material. Keep out: brand names, dirty reflections, floating object, cut edge.

### Dark-field glass light `dark-field-glass-light`
- Look: Bright edges outline glass on black
- Best for: glass, perfume
- Signature move: edges appear first
- What makes it this style: black background, white edges along glass
- Recipe: `photolive` (model). Story: `object`
- Negative: grey glass, brand names, dirty reflections, floating object, cut edge, fake blur, double limbs, hdr halo, oversaturation, composite edges, warped faces, video-game camera, light with no reason, lamps and stands in view, equal brightness everywhere, filter look, lens flare unless named

### Bright-field glass light `bright-field-glass-light`
- Look: Glass stands dark-edged on a glowing white ground
- Best for: glass, science
- Signature move: liquid pours in
- What makes it this style: white background, thin dark edges
- Recipe: `photolive` (model). Story: `object`
- Negative: black background, brand names, dirty reflections, floating object, cut edge, fake blur, double limbs, hdr halo, oversaturation, composite edges, warped faces, video-game camera, light with no reason, lamps and stands in view, equal brightness everywhere, filter look, lens flare unless named

### Backlit bottle `backlit-bottle`
- Look: Light through liquid makes the bottle glow
- Best for: drinks
- Signature move: glow rises
- What makes it this style: glowing liquid, dark surround, label readable
- Recipe: `photolive` (model). Story: `reveal`
- Negative: dull liquid, brand names, dirty reflections, floating object, cut edge, fake blur, double limbs, hdr halo, oversaturation, composite edges, warped faces, video-game camera, light with no reason, lamps and stands in view, equal brightness everywhere, filter look, lens flare unless named

### Gradient sweep product light `gradient-sweep-product-light`
- Look: A soft gradient behind a clean object
- Best for: tech, cosmetics
- Signature move: gradient slides
- What makes it this style: smooth dark to light backdrop, clean highlight
- Recipe: `photolive` (model). Story: `reveal`
- Negative: banding, brand names, dirty reflections, floating object, cut edge, fake blur, double limbs, hdr halo, oversaturation, composite edges, warped faces, video-game camera, light with no reason, lamps and stands in view, equal brightness everywhere, filter look, lens flare unless named

### Light tent `light-tent`
- Look: Soft light from every side in a white box
- Best for: shops
- Signature move: turntable spins
- What makes it this style: even white, soft reflections, small shadow
- Recipe: `sizes` (code). Story: `demo`
- Negative: hard highlights, brand names, dirty reflections, floating object, cut edge, cheated scale, different horizons, crowded text, scale cheats, light with no reason, lamps and stands in view, equal brightness everywhere, filter look, lens flare unless named

### Underlit table `underlit-table`
- Look: A glowing table lights things from below
- Best for: glass, film, parts
- Signature move: parts arrive on light
- What makes it this style: white glowing surface, dark-edged objects
- Recipe: `photolive` (model). Story: `teardown`
- Negative: top shadow, brand names, dirty reflections, floating object, cut edge, fake blur, double limbs, hdr halo, oversaturation, composite edges, warped faces, video-game camera, light with no reason, lamps and stands in view, equal brightness everywhere, filter look, lens flare unless named

### Top-down soft light `top-down-soft-light`
- Look: Soft light straight down for flat lays
- Best for: food, unboxing
- Signature move: items slide in
- What makes it this style: soft even top light, small shadow around
- Recipe: `photolive` (model). Story: `process`
- Negative: long shadow, brand names, dirty reflections, floating object, cut edge, fake blur, double limbs, hdr halo, oversaturation, composite edges, warped faces, video-game camera, light with no reason, lamps and stands in view, equal brightness everywhere, filter look, lens flare unless named

### Food side window `food-side-window`
- Look: Window light from the side and slightly behind
- Best for: food
- Signature move: steam rises
- What makes it this style: side-back soft light, texture, dark front side
- Recipe: `photolive` (model). Story: `process`
- Negative: flash, brand names, dirty reflections, floating object, cut edge, fake blur, double limbs, hdr halo, oversaturation, composite edges, warped faces, video-game camera, light with no reason, lamps and stands in view, equal brightness everywhere, filter look, lens flare unless named

### Metal strip reflections `metal-strip-reflections`
- Look: Two long softboxes shape a metal thing
- Best for: watches, cars
- Signature move: strips roll over
- What makes it this style: long clean highlights, dark core
- Recipe: `photolive` (model). Story: `teardown`
- Negative: spots, brand names, dirty reflections, floating object, cut edge, fake blur, double limbs, hdr halo, oversaturation, composite edges, warped faces, video-game camera, light with no reason, lamps and stands in view, equal brightness everywhere, filter look, lens flare unless named

### Jewellery sparkle light `jewellery-sparkle-light`
- Look: Many tiny hard lamps make stones flash
- Best for: jewellery
- Signature move: stone turns, sparks jump
- What makes it this style: small star highlights, dark ground
- Recipe: `macro` (model). Story: `reveal`
- Negative: soft flat, brand names, dirty reflections, floating object, cut edge, impossible liquid, melted tools, fused fingers, fake labels, floating parts, plastic look, plastic texture, all in focus, light with no reason, lamps and stands in view, equal brightness everywhere, filter look, lens flare unless named

### Product silhouette to light `product-silhouette-to-light`
- Look: Only the outline, then the thing
- Best for: launches
- Signature move: outline, sweep, full
- What makes it this style: one dark outline frame, one lit frame
- Recipe: `photolive` (model). Story: `reveal`
- Negative: fully lit start, brand names, dirty reflections, floating object, cut edge, fake blur, double limbs, hdr halo, oversaturation, composite edges, warped faces, video-game camera, light with no reason, lamps and stands in view, equal brightness everywhere, filter look, lens flare unless named

### Light sweep over logo-free object `light-sweep-over-logo-free-object`
- Look: A moving band of light crosses a product
- Best for: teasers
- Signature move: band travels once
- What makes it this style: one bright band on dark object
- Recipe: `photolive` (model). Story: `reveal`
- Negative: even light, brand names, dirty reflections, floating object, cut edge, fake blur, double limbs, hdr halo, oversaturation, composite edges, warped faces, video-game camera, light with no reason, lamps and stands in view, equal brightness everywhere, filter look, lens flare unless named

### Wet product rim `wet-product-rim`
- Look: Drops and edges shine from behind
- Best for: drinks, sport
- Signature move: drop slides
- What makes it this style: backlit drops, glowing edge, dark ground
- Recipe: `photolive` (model). Story: `minute`
- Negative: dry, brand names, dirty reflections, floating object, cut edge, fake blur, double limbs, hdr halo, oversaturation, composite edges, warped faces, video-game camera, light with no reason, lamps and stands in view, equal brightness everywhere, filter look, lens flare unless named

### Coloured product backdrop light `coloured-product-backdrop-light`
- Look: Object neutral, wall in strong colour
- Best for: social ads
- Signature move: wall colour changes
- What makes it this style: clean object, saturated gradient wall
- Recipe: `photolive` (model). Story: `story`
- Negative: colour spill on object, brand names, dirty reflections, floating object, cut edge, fake blur, double limbs, hdr halo, oversaturation, composite edges, warped faces, video-game camera, light with no reason, lamps and stands in view, equal brightness everywhere, filter look, lens flare unless named

### Hard sun product light `hard-sun-product-light`
- Look: One hard lamp like summer sun with a crisp shadow
- Best for: summer ads
- Signature move: shadow turns like a day
- What makes it this style: sharp long shadow, bright colour ground
- Recipe: `photolive` (model). Story: `story`
- Negative: soft shadow, brand names, dirty reflections, floating object, cut edge, fake blur, double limbs, hdr halo, oversaturation, composite edges, warped faces, video-game camera, light with no reason, lamps and stands in view, equal brightness everywhere, filter look, lens flare unless named

### Window gobo product light `window-gobo-product-light`
- Look: Plant or window shadow over a product wall
- Best for: cosmetics
- Signature move: shadow sways
- What makes it this style: soft pattern on pastel wall, product lit
- Recipe: `photolive` (model). Story: `essay`
- Negative: plain wall, brand names, dirty reflections, floating object, cut edge, fake blur, double limbs, hdr halo, oversaturation, composite edges, warped faces, video-game camera, light with no reason, lamps and stands in view, equal brightness everywhere, filter look, lens flare unless named

### Car rim light `car-rim-light`
- Look: Long edge lights draw a dark car
- Best for: car teasers
- Signature move: edges draw, then headlights
- What makes it this style: bright roof and side line, black room
- Recipe: `photolive` (model). Story: `reveal`
- Negative: lit car, brand names, dirty reflections, floating object, cut edge, fake blur, double limbs, hdr halo, oversaturation, composite edges, warped faces, video-game camera, light with no reason, lamps and stands in view, equal brightness everywhere, filter look, lens flare unless named

### Macro raking light `macro-raking-light`
- Look: Grazing light on the surface of a thing
- Best for: craft, food
- Signature move: lamp circles
- What makes it this style: long tiny shadows, rich texture
- Recipe: `macro` (model). Story: `hidden`
- Negative: flat, brand names, dirty reflections, floating object, cut edge, impossible liquid, melted tools, fused fingers, fake labels, floating parts, plastic look, plastic texture, all in focus, light with no reason, lamps and stands in view, equal brightness everywhere, filter look, lens flare unless named

## Moving light

Group rules. Palette: same colours in every step unless the light is the change. Staging: same camera and same place in each step so only light moves. Details that prove it: the steps show a clear start, middle and end. Keep out: moving camera, changed pose without reason, flashing above three per second.

### Light switch on `light-switch-on`
- Look: Dark, click, everything there
- Best for: surprise
- Signature move: one frame change
- What makes it this style: dark half and lit half of the same view
- Recipe: `cinema` (model). Story: `reveal`
- Negative: fade, moving camera, changed pose without reason, poster collage, random lens flare, modern props in period scenes, plastic faces, cluttered frame, drone or orbit in every shot, constant slow motion, light with no reason, lamps and stands in view, equal brightness everywhere, filter look, lens flare unless named

### Lights out `lights-out`
- Look: The scene dies and one thing still glows
- Best for: suspense
- Signature move: lights drop bank by bank
- What makes it this style: lit, half lit, dark sequence
- Recipe: `cinema` (model). Story: `minute`
- Negative: random dark, moving camera, changed pose without reason, poster collage, random lens flare, modern props in period scenes, plastic faces, cluttered frame, drone or orbit in every shot, constant slow motion, light with no reason, lamps and stands in view, equal brightness everywhere, filter look, lens flare unless named

### Slow fade up `slow-fade-up`
- Look: Light grows until we understand
- Best for: openings
- Signature move: one long rise
- What makes it this style: three stages of same view, dark to clear
- Recipe: `cinema` (model). Story: `reveal`
- Negative: sudden, moving camera, changed pose without reason, poster collage, random lens flare, modern props in period scenes, plastic faces, cluttered frame, drone or orbit in every shot, constant slow motion, light with no reason, lamps and stands in view, equal brightness everywhere, filter look, lens flare unless named

### Power cut `power-cut`
- Look: Normal light fails and emergency light takes over
- Best for: thrillers
- Signature move: off, pause, red on
- What makes it this style: normal, black, red sequence
- Recipe: `cinema` (model). Story: `minute`
- Negative: normal only, moving camera, changed pose without reason, poster collage, random lens flare, modern props in period scenes, plastic faces, cluttered frame, drone or orbit in every shot, constant slow motion, light with no reason, lamps and stands in view, equal brightness everywhere, filter look, lens flare unless named

### Swinging lamp `swinging-lamp`
- Look: A lamp swings and shadows rush from side to side
- Best for: fights, ships
- Signature move: swing on the beat
- What makes it this style: three views, lamp left, middle, right
- Recipe: `folkhorror` (model). Story: `minute`
- Negative: still lamp, moving camera, changed pose without reason, gore, jump face, many monsters, clean cgi, cheap red eyes, long text, full monster reveal early, mixed cultures, light with no reason, lamps and stands in view, equal brightness everywhere, filter look, lens flare unless named

### Passing light sweep `passing-light-sweep`
- Look: Lights from outside slide over a room or face
- Best for: trains, cars
- Signature move: band crosses face
- What makes it this style: bright band left, centre, right
- Recipe: `cinema` (model). Story: `essay`
- Negative: static, moving camera, changed pose without reason, poster collage, random lens flare, modern props in period scenes, plastic faces, cluttered frame, drone or orbit in every shot, constant slow motion, light with no reason, lamps and stands in view, equal brightness everywhere, filter look, lens flare unless named

### Orbiting key light `orbiting-key-light`
- Look: The key circles the face and the pattern changes
- Best for: music, demos
- Signature move: one full circle
- What makes it this style: same face in three key angles
- Recipe: `photolive` (model). Story: `demo`
- Negative: moving head, moving camera, changed pose without reason, fake blur, double limbs, hdr halo, oversaturation, composite edges, warped faces, video-game camera, light with no reason, lamps and stands in view, equal brightness everywhere, filter look, lens flare unless named

### Sunrise time-lapse light `sunrise-time-lapse-light`
- Look: A window shadow crosses the room in seconds
- Best for: passing time
- Signature move: shadow runs along the wall
- What makes it this style: low, mid, high sun positions
- Recipe: `timelapse` (model). Story: `timeline`
- Negative: jump cuts, moving camera, changed pose without reason, fake blur, double limbs, hdr halo, oversaturation, composite edges, subject teleporting, flicker, light with no reason, lamps and stands in view, equal brightness everywhere, filter look, lens flare unless named

### Day to night change `day-to-night-change`
- Look: The same place from noon to night
- Best for: time
- Signature move: lights on at the end
- What makes it this style: three times of day, same view
- Recipe: `timelapse` (model). Story: `timeline`
- Negative: different place, moving camera, changed pose without reason, fake blur, double limbs, hdr halo, oversaturation, composite edges, subject teleporting, flicker, light with no reason, lamps and stands in view, equal brightness everywhere, filter look, lens flare unless named

### Lightning sequence `lightning-sequence`
- Look: Night still lit by a single lightning flash, scene in harsh blue-white light against near-black surroundings, hard shadows thrown sideways, rain streaks frozen mid-air, dark frame, flash frame, dark frame, the world visibly changed in the flash
- Best for: horror
- Signature move: flash on the beat
- What makes it this style: dark, flash, dark
- Recipe: `cinema` (model). Story: `reveal`
- Negative: steady, moving camera, changed pose without reason, poster collage, random lens flare, modern props in period scenes, plastic faces, cluttered frame, drone or orbit in every shot, constant slow motion, light with no reason, lamps and stands in view, equal brightness everywhere, filter look, lens flare unless named

### Searchlight sweep `searchlight-sweep`
- Look: A hunting beam crosses and returns
- Best for: escape
- Signature move: beam passes, stops
- What makes it this style: beam left, middle, on person
- Recipe: `cinema` (model). Story: `minute`
- Negative: still, moving camera, changed pose without reason, poster collage, random lens flare, modern props in period scenes, plastic faces, cluttered frame, drone or orbit in every shot, constant slow motion, light with no reason, lamps and stands in view, equal brightness everywhere, filter look, lens flare unless named

### Lamp walks closer `lamp-walks-closer`
- Look: A hand lamp comes nearer and the shadows shrink
- Best for: night meeting
- Signature move: steps, steps, face
- What makes it this style: far, near, close lamp
- Recipe: `animefilm` (model). Story: `mystery`
- Negative: static, moving camera, changed pose without reason, neon glow, hyper-detail on faces, photo texture, existing characters, hard digital edge, constant action, glossy 3d skin, light with no reason, lamps and stands in view, equal brightness everywhere, filter look, lens flare unless named

### Colour change on emotion `colour-change-on-emotion`
- Look: The colour of light turns with the feeling
- Best for: music, drama
- Signature move: slow turn over one line
- What makes it this style: same face in three light colours
- Recipe: `wave` (code). Story: `story`
- Negative: cut to new place, moving camera, changed pose without reason, generic collage, random neon, too many symbols, text, mixed aesthetics, glossy stock photo, mixed palettes, modern phones, light with no reason, lamps and stands in view, equal brightness everywhere, filter look, lens flare unless named

### Pulse light `pulse-light`
- Look: Lighting study of one warm light source swelling and fading like a heartbeat, amber glow on skin and walls, three stages bright, half and dim, soft falloff into deep brown shadow, the same room shown at each pulse
- Best for: sci-fi, tension
- Signature move: bright, dim, bright
- What makes it this style: bright, half, dim
- Recipe: `wave` (code). Story: `minute`
- Negative: steady, moving camera, changed pose without reason, generic collage, random neon, too many symbols, text, mixed aesthetics, glossy stock photo, mixed palettes, modern phones, light with no reason, lamps and stands in view, equal brightness everywhere, filter look, lens flare unless named

### Silhouette to lit reveal `silhouette-to-lit-reveal`
- Look: Backlit figure in a doorway or haze, flat black silhouette against pale grey light, front light rising in stages from silhouette to half-lit to fully lit face, warm key on skin, the shape becoming a recognisable person
- Best for: entrances
- Signature move: front light rises
- What makes it this style: silhouette, half, lit
- Recipe: `cinema` (model). Story: `reveal`
- Negative: lit start, moving camera, changed pose without reason, poster collage, random lens flare, modern props in period scenes, plastic faces, cluttered frame, drone or orbit in every shot, constant slow motion, light with no reason, lamps and stands in view, equal brightness everywhere, filter look, lens flare unless named

### Flash-frame hit `flash-frame-hit`
- Look: One white-hot frame on impact
- Best for: action, music
- Signature move: two frames white
- What makes it this style: normal, burnt white, normal
- Recipe: `edit` (edit). Story: `minute`
- Negative: long white, moving camera, changed pose without reason, all effects at once, real logo, unreadable caption, random effects, light with no reason, lamps and stands in view, equal brightness everywhere, filter look, lens flare unless named

### Window blind closing `window-blind-closing`
- Look: Stripes narrow until dark
- Best for: noir
- Signature move: slats turn
- What makes it this style: wide, thin, closed stripes
- Recipe: `noirfilm` (model). Story: `minute`
- Negative: door, moving camera, changed pose without reason, poster collage, random lens flare, modern props in period scenes, plastic faces, cluttered frame, flat light, bright colour, light with no reason, lamps and stands in view, equal brightness everywhere, filter look, lens flare unless named

### Torch reveal sweep `torch-reveal-sweep`
- Look: A beam crosses a wall and finds a drawing
- Best for: discovery
- Signature move: beam moves, stops, holds
- What makes it this style: beam left, middle, on target
- Recipe: `cinema` (model). Story: `reveal`
- Negative: lit wall, moving camera, changed pose without reason, poster collage, random lens flare, modern props in period scenes, plastic faces, cluttered frame, drone or orbit in every shot, constant slow motion, light with no reason, lamps and stands in view, equal brightness everywhere, filter look, lens flare unless named

## Computer light

Group rules. Palette: colours chosen by the method named. Staging: simple forms that show the method. Details that prove it: the method can be recognised from edges, shadow and bounce. Keep out: photo lighting on a flat method, noise, mixed renderers.

### HDRI sky light `hdri-sky-light`
- Look: A photographed sky lights a 3D object from all sides
- Best for: 3D renders
- Signature move: sky turns
- What makes it this style: soft all-round light, sky in reflections
- Recipe: `cg` (model). Story: `demo`
- Negative: black background, photo lighting on a flat method, noise, mixed renderers, gore, wrong anatomy, floating debris, toy look unless named, garbled labels, extra parts, plastic float, constant orbit, light with no reason, lamps and stands in view, equal brightness everywhere, filter look, lens flare unless named

### Unlit flat shading `unlit-flat-shading`
- Look: Colour only, no light at all
- Best for: icons, flat games
- Signature move: object turns, no shade
- What makes it this style: flat colours, no shadow
- Recipe: `lowpolygame` (code). Story: `demo`
- Negative: soft shade, photo lighting on a flat method, noise, mixed renderers, smooth gradients, anti-aliasing, mixed pixel sizes, modern shaders, smooth surfaces, modern lighting, light with no reason, lamps and stands in view, equal brightness everywhere, filter look, lens flare unless named

### Ambient occlusion clay `ambient-occlusion-clay`
- Look: Only creases are dark
- Best for: model sheets
- Signature move: turntable
- What makes it this style: white clay, soft dark contacts
- Recipe: `cg` (model). Story: `teardown`
- Negative: colour, cast shadow, photo lighting on a flat method, noise, mixed renderers, gore, wrong anatomy, floating debris, toy look unless named, garbled labels, extra parts, plastic float, constant orbit, light with no reason, lamps and stands in view, equal brightness everywhere, filter look, lens flare unless named

### Baked soft light `baked-soft-light`
- Look: Light painted into the textures of a game level
- Best for: mobile games
- Signature move: walk through
- What makes it this style: soft static shadow, warm bounce, simple shapes
- Recipe: `gameplay` (model). Story: `tour`
- Negative: moving shadow, photo lighting on a flat method, noise, mixed renderers, film poster, real game character, nonsense hud, mixed resolutions, unreadable numbers, film camera, real game assets, light with no reason, lamps and stands in view, equal brightness everywhere, filter look, lens flare unless named

### Path-traced bounce `path-traced-bounce`
- Look: Coloured walls bleed colour onto white things
- Best for: render tests
- Signature move: box walls change
- What makes it this style: red and green side bleed on white shapes, soft shadow
- Recipe: `cg` (model). Story: `demo`
- Negative: no colour bleed, photo lighting on a flat method, noise, mixed renderers, gore, wrong anatomy, floating debris, toy look unless named, garbled labels, extra parts, plastic float, constant orbit, light with no reason, lamps and stands in view, equal brightness everywhere, filter look, lens flare unless named

### Cel two-tone light `cel-two-tone-light`
- Look: One hard border between light and shade
- Best for: anime, games
- Signature move: border moves over face
- What makes it this style: flat light tone, flat dark tone, crisp edge
- Recipe: `anime` (model). Story: `story`
- Negative: gradients, photo lighting on a flat method, noise, mixed renderers, off-model face, extra fingers, muddy line, 3d plastic skin, existing characters, text, floating camera, redesigning the face, light with no reason, lamps and stands in view, equal brightness everywhere, filter look, lens flare unless named

### Fresnel rim glow `fresnel-rim-glow`
- Look: Edges glow more than faces
- Best for: sci-fi, power-ups
- Signature move: glow pulses
- What makes it this style: bright coloured edge all round, dark body
- Recipe: `cg` (model). Story: `reveal`
- Negative: side key, photo lighting on a flat method, noise, mixed renderers, gore, wrong anatomy, floating debris, toy look unless named, garbled labels, extra parts, plastic float, constant orbit, light with no reason, lamps and stands in view, equal brightness everywhere, filter look, lens flare unless named

### Emissive world light `emissive-world-light`
- Look: Only glowing things light the world
- Best for: fantasy games
- Signature move: plants wake as you pass
- What makes it this style: glowing objects, dark ground, coloured spill
- Recipe: `gameplay` (model). Story: `journey`
- Negative: sun, photo lighting on a flat method, noise, mixed renderers, film poster, real game character, nonsense hud, mixed resolutions, unreadable numbers, film camera, real game assets, light with no reason, lamps and stands in view, equal brightness everywhere, filter look, lens flare unless named

### Volumetric game fog light `volumetric-game-fog-light`
- Look: Thick light shafts in dark halls
- Best for: games
- Signature move: walk through beams
- What makes it this style: shafts, dust, dark columns
- Recipe: `gameplay` (model). Story: `journey`
- Negative: clear air, photo lighting on a flat method, noise, mixed renderers, film poster, real game character, nonsense hud, mixed resolutions, unreadable numbers, film camera, real game assets, light with no reason, lamps and stands in view, equal brightness everywhere, filter look, lens flare unless named

### Caustic pool light `caustic-pool-light`
- Look: Curved bright nets under glass or water
- Best for: renders
- Signature move: net swims
- What makes it this style: bright curved caustics on table
- Recipe: `cg` (model). Story: `demo`
- Negative: plain shadow, photo lighting on a flat method, noise, mixed renderers, gore, wrong anatomy, floating debris, toy look unless named, garbled labels, extra parts, plastic float, constant orbit, light with no reason, lamps and stands in view, equal brightness everywhere, filter look, lens flare unless named

### Subsurface wax light `subsurface-wax-light`
- Look: Light enters and glows inside soft things
- Best for: wax, skin, fruit
- Signature move: lamp goes behind
- What makes it this style: inner glow at thin parts
- Recipe: `cg` (model). Story: `demo`
- Negative: hard plastic, photo lighting on a flat method, noise, mixed renderers, gore, wrong anatomy, floating debris, toy look unless named, garbled labels, extra parts, plastic float, constant orbit, light with no reason, lamps and stands in view, equal brightness everywhere, filter look, lens flare unless named

### Gradient ramp light `gradient-ramp-light`
- Look: Light mapped to chosen colours
- Best for: stylised 3D
- Signature move: ramp shifts
- What makes it this style: shade changes hue from warm to violet
- Recipe: `toon3d` (model). Story: `story`
- Negative: grey shade, photo lighting on a flat method, noise, mixed renderers, uncanny skin, dead eyes, existing characters, noisy background, harsh shadow, realistic skin, motion blur on toys, light with no reason, lamps and stands in view, equal brightness everywhere, filter look, lens flare unless named

### Iridescent light `iridescent-light`
- Look: Colour changes with the angle
- Best for: tech
- Signature move: turn
- What makes it this style: rainbow sheen on dark smooth body
- Recipe: `cg` (model). Story: `reveal`
- Negative: single hue, photo lighting on a flat method, noise, mixed renderers, gore, wrong anatomy, floating debris, toy look unless named, garbled labels, extra parts, plastic float, constant orbit, light with no reason, lamps and stands in view, equal brightness everywhere, filter look, lens flare unless named

### Hologram light `hologram-light`
- Look: Transparent blue light with lines
- Best for: sci-fi
- Signature move: flickers on
- What makes it this style: blue translucent figure, scan lines, glow on table
- Recipe: `hud` (code). Story: `how`
- Negative: solid body, photo lighting on a flat method, noise, mixed renderers, real brands, lorem ipsum, broken windows, random icons, tiny text, modern parts in old screens, meaningless numbers, full-screen clutter, light with no reason, lamps and stands in view, equal brightness everywhere, filter look, lens flare unless named

### Pixel-dither light `pixel-dither-light`
- Look: Light steps made of dots
- Best for: retro games
- Signature move: torch steps
- What makes it this style: dither bands around a light
- Recipe: `pixel` (code). Story: `journey`
- Negative: smooth gradient, photo lighting on a flat method, noise, mixed renderers, anti-aliasing, mixed pixel sizes, modern shaders, half pixels, smooth rotation, light with no reason, lamps and stands in view, equal brightness everywhere, filter look, lens flare unless named

### Lit-by-screen wall `lit-by-screen-wall`
- Look: A large LED wall lights the actors with the picture itself
- Best for: virtual production
- Signature move: the world on the wall changes, so does the light
- What makes it this style: picture wall behind, matching colour on person
- Recipe: `vfxhost` (model). Story: `demo`
- Negative: mismatched light, photo lighting on a flat method, noise, mixed renderers, poster collage, random lens flare, modern props in period scenes, plastic faces, cluttered frame, effect with no reveal, light with no reason, lamps and stands in view, equal brightness everywhere, filter look, lens flare unless named

## Light as story

Group rules. Palette: one light carries the meaning, the rest is quiet. Staging: person, light and dark arranged as a sentence. Details that prove it: meaning is clear with no words and no face. Keep out: several competing lights, symbols explained by text.

### Light as hope `light-as-hope`
- Look: A single light far away pulls someone on
- Best for: hope
- Signature move: it stays, then nears
- What makes it this style: tiny warm light in large dark, small figure facing it
- Recipe: `cinema` (model). Story: `journey`
- Negative: many lights, several competing lights, symbols explained by text, poster collage, random lens flare, modern props in period scenes, plastic faces, cluttered frame, drone or orbit in every shot, constant slow motion, light with no reason, lamps and stands in view, equal brightness everywhere, filter look, lens flare unless named

### Leaving the light `leaving-the-light`
- Look: Someone walks from warm light into dark
- Best for: fall, risk
- Signature move: warm behind, black ahead
- What makes it this style: bright doorway behind, figure toward dark
- Recipe: `cinema` (model). Story: `risefall`
- Negative: lit path, several competing lights, symbols explained by text, poster collage, random lens flare, modern props in period scenes, plastic faces, cluttered frame, drone or orbit in every shot, constant slow motion, light with no reason, lamps and stands in view, equal brightness everywhere, filter look, lens flare unless named

### Stepping into light `stepping-into-light`
- Look: A hidden person chooses to be seen
- Best for: courage
- Signature move: one step
- What makes it this style: half body in shadow, face entering light
- Recipe: `cinema` (model). Story: `reveal`
- Negative: lit all along, several competing lights, symbols explained by text, poster collage, random lens flare, modern props in period scenes, plastic faces, cluttered frame, drone or orbit in every shot, constant slow motion, light with no reason, lamps and stands in view, equal brightness everywhere, filter look, lens flare unless named

### Closing circle of dark `closing-circle-of-dark`
- Look: Darkness closes round one face
- Best for: fear, focus
- Signature move: circle tightens
- What makes it this style: lit face, wide dark falloff
- Recipe: `cinema` (model). Story: `minute`
- Negative: lit room, several competing lights, symbols explained by text, poster collage, random lens flare, modern props in period scenes, plastic faces, cluttered frame, drone or orbit in every shot, constant slow motion, light with no reason, lamps and stands in view, equal brightness everywhere, filter look, lens flare unless named

### Isolated in a crowd `isolated-in-a-crowd`
- Look: Only one of many is lit
- Best for: loneliness, fame
- Signature move: everyone dims but one
- What makes it this style: one lit figure, dark figures all round
- Recipe: `cinema` (model). Story: `bio`
- Negative: equal light, several competing lights, symbols explained by text, poster collage, random lens flare, modern props in period scenes, plastic faces, cluttered frame, drone or orbit in every shot, constant slow motion, light with no reason, lamps and stands in view, equal brightness everywhere, filter look, lens flare unless named

### Two worlds of light `two-worlds-of-light`
- Look: Warm inside and cold outside with someone between
- Best for: longing
- Signature move: choice at the window
- What makes it this style: warm half, cold half, figure at border
- Recipe: `cinema` (model). Story: `debate`
- Negative: one temperature, several competing lights, symbols explained by text, poster collage, random lens flare, modern props in period scenes, plastic faces, cluttered frame, drone or orbit in every shot, constant slow motion, light with no reason, lamps and stands in view, equal brightness everywhere, filter look, lens flare unless named

### Face hidden until the line `face-hidden-until-the-line`
- Look: The face stays dark until the key sentence
- Best for: villains, truth
- Signature move: lean forward into light
- What makes it this style: seated dark head, lit hands
- Recipe: `noirfilm` (model). Story: `reveal`
- Negative: lit face, several competing lights, symbols explained by text, poster collage, random lens flare, modern props in period scenes, plastic faces, cluttered frame, flat light, bright colour, light with no reason, lamps and stands in view, equal brightness everywhere, filter look, lens flare unless named

### Light changes sides `light-changes-sides`
- Look: Power moves and the key follows
- Best for: negotiation
- Signature move: key crosses table
- What makes it this style: two people, first one lit, then the other
- Recipe: `cinema` (model). Story: `debate`
- Negative: both lit, several competing lights, symbols explained by text, poster collage, random lens flare, modern props in period scenes, plastic faces, cluttered frame, drone or orbit in every shot, constant slow motion, light with no reason, lamps and stands in view, equal brightness everywhere, filter look, lens flare unless named

### Dead lamp `dead-lamp`
- Look: A lamp that used to glow does not
- Best for: grief
- Signature move: switch clicked, nothing
- What makes it this style: unlit lamp in centre, cold room
- Recipe: `cinema` (model). Story: `essay`
- Negative: glowing lamp, several competing lights, symbols explained by text, poster collage, random lens flare, modern props in period scenes, plastic faces, cluttered frame, drone or orbit in every shot, constant slow motion, light with no reason, lamps and stands in view, equal brightness everywhere, filter look, lens flare unless named

### Last light on `last-light-on`
- Look: One window in a dark row
- Best for: vigil, work, love
- Signature move: it goes out
- What makes it this style: row of dark houses, one lit window
- Recipe: `cinema` (model). Story: `bio`
- Negative: many windows, several competing lights, symbols explained by text, poster collage, random lens flare, modern props in period scenes, plastic faces, cluttered frame, drone or orbit in every shot, constant slow motion, light with no reason, lamps and stands in view, equal brightness everywhere, filter look, lens flare unless named

### Light motif object `light-motif-object`
- Look: The same small light returns in every act
- Best for: features
- Signature move: new, broken, mended
- What makes it this style: one lamp in three different scenes
- Recipe: `animefilm` (model). Story: `story`
- Negative: different object, several competing lights, symbols explained by text, neon glow, hyper-detail on faces, photo texture, existing characters, hard digital edge, constant action, glossy 3d skin, light with no reason, lamps and stands in view, equal brightness everywhere, filter look, lens flare unless named

### Truth under white light `truth-under-white-light`
- Look: Every flaw shows under flat white
- Best for: confession
- Signature move: lamp clicks on
- What makes it this style: bright flat top-front light, no hiding place
- Recipe: `cinema` (model). Story: `reveal`
- Negative: flattering key, several competing lights, symbols explained by text, poster collage, random lens flare, modern props in period scenes, plastic faces, cluttered frame, drone or orbit in every shot, constant slow motion, light with no reason, lamps and stands in view, equal brightness everywhere, filter look, lens flare unless named

### Warm memory cold present `warm-memory-cold-present`
- Look: The same room in two lights
- Best for: flashback
- Signature move: cut on one gesture
- What makes it this style: same view amber, same view grey-blue
- Recipe: `cinema` (model). Story: `essay`
- Negative: different room, several competing lights, symbols explained by text, poster collage, random lens flare, modern props in period scenes, plastic faces, cluttered frame, drone or orbit in every shot, constant slow motion, light with no reason, lamps and stands in view, equal brightness everywhere, filter look, lens flare unless named

### Light leads the eye `light-leads-the-eye`
- Look: The brightest spot is the subject
- Best for: direction
- Signature move: brightest place moves
- What makes it this style: one brightest place in a busy dim frame
- Recipe: `cinema` (model). Story: `hidden`
- Negative: equal brightness, several competing lights, symbols explained by text, poster collage, random lens flare, modern props in period scenes, plastic faces, cluttered frame, drone or orbit in every shot, constant slow motion, light with no reason, lamps and stands in view, equal brightness everywhere, filter look, lens flare unless named

### Equal light for equals `equal-light-for-equals`
- Look: Rivals get the same light at last
- Best for: reconciliation
- Signature move: two keys match
- What makes it this style: two people, matched light
- Recipe: `cinema` (model). Story: `debate`
- Negative: one darker, several competing lights, symbols explained by text, poster collage, random lens flare, modern props in period scenes, plastic faces, cluttered frame, drone or orbit in every shot, constant slow motion, light with no reason, lamps and stands in view, equal brightness everywhere, filter look, lens flare unless named

### Sunlight on one hand `sunlight-on-one-hand`
- Look: A small patch of sun touches only a detail
- Best for: grief, tenderness
- Signature move: hand closes on it
- What makes it this style: sun patch on hand or cup, dim room
- Recipe: `cinema` (model). Story: `close`
- Negative: lit face, several competing lights, symbols explained by text, poster collage, random lens flare, modern props in period scenes, plastic faces, cluttered frame, drone or orbit in every shot, constant slow motion, light with no reason, lamps and stands in view, equal brightness everywhere, filter look, lens flare unless named
