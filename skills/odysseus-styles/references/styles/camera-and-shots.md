# Camera and shots

204 styles. Each style lists its look, its signature move, what makes it this style, its video recipe and story shape, and its own negative prompt. Add the shared negative from `references/image-prompt.md` to every negative.

## Section rules

- Shape language: simple readable masses so size, height and distance are obvious
- Line and edges: edges follow the lens: sharp in the focus plane, natural falloff outside it
- Viewpoint: the named camera position, height, lens and movement are exact; everything else stays ordinary
- Material: real materials with consistent scale in every frame
- Colour: one calm palette per scene so the camera idea is the only thing that changes
- Keep out: camera equipment in view, guide lines, arrows, diagram labels, wrong perspective, inconsistent scale, extra limbs

## Shot sizes

Group rules. Palette: one motivated light direction, skin and clothes separated from a quieter place. Staging: size is measured on the body: name the exact top and bottom crop line. Details that prove it: correct crop, matching eye height, believable headroom. Keep out: cutting at joints, random extra people, size that does not match the name.

### Extreme wide shot `extreme-wide-shot`
- Look: The place is huge and the person is a speck inside it
- Best for: openings, loneliness, journeys
- Signature move: hold long enough for the eye to find the small figure, then let it move
- What makes it this style: figure under a tenth of the frame height, clear horizon, one readable path or landmark
- Recipe: `cinema` (model). Story: `scale`
- Negative: centred portrait, crowded foreground, cropped horizon, cutting at joints, random extra people, size that does not match the name, poster collage, random lens flare, modern props in period scenes, plastic faces, cluttered frame, drone or orbit in every shot, constant slow motion, camera equipment in view, guide lines, arrows, diagram labels, wrong perspective, inconsistent scale

### Establishing shot `establishing-shot`
- Look: One wide view that tells us where and when before the scene starts
- Best for: new scenes, location changes
- Signature move: a slow drift or still hold, one sign of life, then cut inside
- What makes it this style: whole place, time of day, weather and main landmark in one frame
- Recipe: `cinema` (model). Story: `tour`
- Negative: close faces, unclear location, night and day mixed, cutting at joints, random extra people, size that does not match the name, poster collage, random lens flare, modern props in period scenes, plastic faces, cluttered frame, drone or orbit in every shot, constant slow motion, camera equipment in view, guide lines, arrows, diagram labels, wrong perspective, inconsistent scale

### Wide shot `wide-shot`
- Look: Full people with plenty of the place around them
- Best for: group action, physical comedy
- Signature move: let the action cross the frame without cutting
- What makes it this style: head to feet visible, figures about a third of the height, setting readable
- Recipe: `cinema` (model). Story: `story`
- Negative: cropped feet, empty backdrop, distorted edges, cutting at joints, random extra people, size that does not match the name, poster collage, random lens flare, modern props in period scenes, plastic faces, cluttered frame, drone or orbit in every shot, constant slow motion, camera equipment in view, guide lines, arrows, diagram labels, wrong perspective, inconsistent scale

### Full shot `full-shot`
- Look: One person from head to shoes fills the frame height
- Best for: costume, dance, entrances
- Signature move: the body does the acting: one posture change carries the beat
- What makes it this style: shoes and hat both inside the frame, small air above and below
- Recipe: `cinema` (model). Story: `story`
- Negative: cut ankles, huge headroom, face close-up, cutting at joints, random extra people, size that does not match the name, poster collage, random lens flare, modern props in period scenes, plastic faces, cluttered frame, drone or orbit in every shot, constant slow motion, camera equipment in view, guide lines, arrows, diagram labels, wrong perspective, inconsistent scale

### Medium full shot `medium-full-shot`
- Look: Cut at the knees, the western or cowboy framing
- Best for: standoffs, walking talk
- Signature move: hand drops toward the belt, camera holds at hip height
- What makes it this style: head to just below the knee, hands visible, hip-height camera
- Recipe: `cinema` (model). Story: `story`
- Negative: cut through the knee joint, hidden hands, cutting at joints, random extra people, size that does not match the name, poster collage, random lens flare, modern props in period scenes, plastic faces, cluttered frame, drone or orbit in every shot, constant slow motion, camera equipment in view, guide lines, arrows, diagram labels, wrong perspective, inconsistent scale

### Medium shot `medium-shot`
- Look: Cut at the waist, the everyday conversation size
- Best for: dialogue, presenters
- Signature move: gesture enters the frame and leads the cut
- What makes it this style: waist to head, hands can enter, background readable but softer
- Recipe: `cinema` (model). Story: `interview`
- Negative: cut at elbow, floating head, flat wall, cutting at joints, random extra people, size that does not match the name, poster collage, random lens flare, modern props in period scenes, plastic faces, cluttered frame, drone or orbit in every shot, constant slow motion, camera equipment in view, guide lines, arrows, diagram labels, wrong perspective, inconsistent scale

### Medium close-up `medium-close-up`
- Look: Cut at the chest, the natural size for speech
- Best for: interviews, emotional dialogue
- Signature move: tiny push as the important line arrives
- What makes it this style: chest to just above the hair, eyes on the upper third, soft background
- Recipe: `cinema` (model). Story: `interview`
- Negative: top of head lost, eyes in the centre, busy background, cutting at joints, random extra people, size that does not match the name, poster collage, random lens flare, modern props in period scenes, plastic faces, cluttered frame, drone or orbit in every shot, constant slow motion, camera equipment in view, guide lines, arrows, diagram labels, wrong perspective, inconsistent scale

### Close-up shot `close-up-shot`
- Look: One face fills the frame so a small change matters
- Best for: turning points, emotion
- Signature move: hold past the line and wait for the reaction
- What makes it this style: chin to hairline, catchlight in both eyes, blurred place
- Recipe: `cinema` (model). Story: `close`
- Negative: distorted nose, dead eyes, cutting at joints, random extra people, size that does not match the name, poster collage, random lens flare, modern props in period scenes, plastic faces, cluttered frame, drone or orbit in every shot, constant slow motion, camera equipment in view, guide lines, arrows, diagram labels, wrong perspective, inconsistent scale

### Big close-up `big-close-up`
- Look: Chin and forehead are cropped, only eyes to mouth remain
- Best for: threat, intimacy, decision
- Signature move: the eyes shift, nothing else moves
- What makes it this style: forehead and chin cut, both eyes sharp, no background detail
- Recipe: `cinema` (model). Story: `close`
- Negative: wide-lens nose, crooked crop, full head, cutting at joints, random extra people, size that does not match the name, poster collage, random lens flare, modern props in period scenes, plastic faces, cluttered frame, drone or orbit in every shot, constant slow motion, camera equipment in view, guide lines, arrows, diagram labels, wrong perspective, inconsistent scale

### Extreme close-up `extreme-close-up`
- Look: One eye, mouth or fingertip fills the whole frame
- Best for: suspense, obsession, detail
- Signature move: micro movement only: pupil, breath, tremble
- What makes it this style: texture at pore level, one feature across the frame, razor focus
- Recipe: `macro` (model). Story: `reveal`
- Negative: whole face, soft focus on the feature, cutting at joints, random extra people, size that does not match the name, impossible liquid, melted tools, fused fingers, fake labels, floating parts, plastic look, plastic texture, all in focus, camera equipment in view, guide lines, arrows, diagram labels, wrong perspective, inconsistent scale

### Insert shot `insert-shot`
- Look: A separate close view of the object the story depends on
- Best for: clues, tools, phones, letters
- Signature move: cut in on the action, hold until it is read, cut back on movement
- What makes it this style: object fills the frame, hand or edge links it to the scene
- Recipe: `macro` (model). Story: `object`
- Negative: different prop, unreadable object, wrong light, cutting at joints, random extra people, size that does not match the name, impossible liquid, melted tools, fused fingers, fake labels, floating parts, plastic look, plastic texture, all in focus, camera equipment in view, guide lines, arrows, diagram labels, wrong perspective, inconsistent scale

### Cut-in shot `cut-in-shot`
- Look: A tighter view of something already seen in the wider shot
- Best for: emphasis, gestures
- Signature move: match the action across the cut, same screen direction
- What makes it this style: same light, pose and prop as the wider frame
- Recipe: `cinema` (model). Story: `close`
- Negative: new angle that flips direction, changed prop, cutting at joints, random extra people, size that does not match the name, poster collage, random lens flare, modern props in period scenes, plastic faces, cluttered frame, drone or orbit in every shot, constant slow motion, camera equipment in view, guide lines, arrows, diagram labels, wrong perspective, inconsistent scale

## Framing people

Group rules. Palette: matched light across both sides of a conversation, warm face against a cooler place. Staging: distance and overlap show the relationship, eyes meet across frames. Details that prove it: correct eye line, screen side and shoulder overlap. Keep out: crossed eyes, merged bodies, swapped sides.

### Clean single `clean-single`
- Look: One person alone in frame with nobody else intruding
- Best for: isolation, testimony
- Signature move: cut between clean singles to separate the speakers
- What makes it this style: one figure, side space in the direction of the look
- Recipe: `cinema` (model). Story: `interview`
- Negative: stray shoulder, centred stare, merged bodies, swapped sides, poster collage, random lens flare, modern props in period scenes, plastic faces, cluttered frame, drone or orbit in every shot, constant slow motion, camera equipment in view, guide lines, arrows, diagram labels, wrong perspective, inconsistent scale

### Dirty single `dirty-single`
- Look: One person in focus with a slice of the other at the edge
- Best for: tense dialogue
- Signature move: the edge figure moves and reminds us they are there
- What makes it this style: blurred shoulder or ear on one edge, sharp face opposite
- Recipe: `cinema` (model). Story: `interview`
- Negative: shoulder covering the face, two sharp people, merged bodies, swapped sides, poster collage, random lens flare, modern props in period scenes, plastic faces, cluttered frame, drone or orbit in every shot, constant slow motion, camera equipment in view, guide lines, arrows, diagram labels, wrong perspective, inconsistent scale

### Two-shot `two-shot`
- Look: Two people share one frame so their distance tells the story
- Best for: friends, rivals, comedy
- Signature move: one leans in or turns away and the balance changes
- What makes it this style: both faces readable, gap between them deliberate
- Recipe: `cinema` (model). Story: `debate`
- Negative: one hidden, equal stiff poses, merged bodies, swapped sides, poster collage, random lens flare, modern props in period scenes, plastic faces, cluttered frame, drone or orbit in every shot, constant slow motion, camera equipment in view, guide lines, arrows, diagram labels, wrong perspective, inconsistent scale

### Three-shot `three-shot`
- Look: Three people arranged so the eye knows who leads
- Best for: family, teams
- Signature move: attention passes from one to the next
- What makes it this style: triangle of heads, clear front figure, no overlap on faces
- Recipe: `cinema` (model). Story: `debate`
- Negative: line-up like a photo, hidden face, merged bodies, swapped sides, poster collage, random lens flare, modern props in period scenes, plastic faces, cluttered frame, drone or orbit in every shot, constant slow motion, camera equipment in view, guide lines, arrows, diagram labels, wrong perspective, inconsistent scale

### Group shot `group-shot`
- Look: A crowd arranged in depth around one clear person
- Best for: leaders, protests, weddings
- Signature move: the crowd reacts as one, the lead stays still
- What makes it this style: lead figure brightest or sharpest, rows in depth
- Recipe: `cinema` (model). Story: `story`
- Negative: everyone equal, cropped heads, clones, merged bodies, swapped sides, poster collage, random lens flare, modern props in period scenes, plastic faces, cluttered frame, drone or orbit in every shot, constant slow motion, camera equipment in view, guide lines, arrows, diagram labels, wrong perspective, inconsistent scale

### Over-the-shoulder shot `over-the-shoulder-shot`
- Look: We look past one person's shoulder at the other
- Best for: conversation, negotiation
- Signature move: swap sides on the reply, eye lines meet across the cut
- What makes it this style: soft near shoulder fills a third, far face sharp
- Recipe: `cinema` (model). Story: `interview`
- Negative: both sharp, wrong eye line, crossed axis, merged bodies, swapped sides, poster collage, random lens flare, modern props in period scenes, plastic faces, cluttered frame, drone or orbit in every shot, constant slow motion, camera equipment in view, guide lines, arrows, diagram labels, wrong perspective, inconsistent scale

### Reverse shot `reverse-shot`
- Look: The answer view from the other side of the same conversation
- Best for: dialogue, showdowns
- Signature move: cut on the look, same size and height as the first angle
- What makes it this style: opposite screen side, matched lens and eye line
- Recipe: `cinema` (model). Story: `interview`
- Negative: same side twice, mismatched size, merged bodies, swapped sides, poster collage, random lens flare, modern props in period scenes, plastic faces, cluttered frame, drone or orbit in every shot, constant slow motion, camera equipment in view, guide lines, arrows, diagram labels, wrong perspective, inconsistent scale

### Profile two-shot `profile-two-shot`
- Look: Two people face each other side-on in one flat frame
- Best for: confrontation, first kiss
- Signature move: both hold still, the one who moves first loses
- What makes it this style: mirrored profiles, empty gap in the centre
- Recipe: `cinema` (model). Story: `debate`
- Negative: three-quarter faces, uneven size, merged bodies, swapped sides, poster collage, random lens flare, modern props in period scenes, plastic faces, cluttered frame, drone or orbit in every shot, constant slow motion, camera equipment in view, guide lines, arrows, diagram labels, wrong perspective, inconsistent scale

### Back-of-head shot `back-of-head-shot`
- Look: The camera stays behind the person and withholds the face
- Best for: mystery, entering a place
- Signature move: hold behind until the turn is earned
- What makes it this style: head and shoulders from behind, the view beyond readable
- Recipe: `cinema` (model). Story: `journey`
- Negative: face visible, centred empty background, merged bodies, swapped sides, poster collage, random lens flare, modern props in period scenes, plastic faces, cluttered frame, drone or orbit in every shot, constant slow motion, camera equipment in view, guide lines, arrows, diagram labels, wrong perspective, inconsistent scale

### Reaction shot `reaction-shot`
- Look: The listener, not the event, is the picture
- Best for: comedy, horror, reveals
- Signature move: cut away from the event and wait for the face to understand
- What makes it this style: single face, eyes aimed just off camera, event only as light or sound
- Recipe: `cinema` (model). Story: `close`
- Negative: event in frame, posed shock, merged bodies, swapped sides, poster collage, random lens flare, modern props in period scenes, plastic faces, cluttered frame, drone or orbit in every shot, constant slow motion, camera equipment in view, guide lines, arrows, diagram labels, wrong perspective, inconsistent scale

### Hidden foreground shot `hidden-foreground-shot`
- Look: We watch through something, as if spying
- Best for: suspense, secrets
- Signature move: drift sideways until the gap opens
- What makes it this style: dark blurred object covers part of the frame, subject sharp in the gap
- Recipe: `cinema` (model). Story: `observe`
- Negative: everything sharp, random blur blob, merged bodies, swapped sides, poster collage, random lens flare, modern props in period scenes, plastic faces, cluttered frame, drone or orbit in every shot, constant slow motion, camera equipment in view, guide lines, arrows, diagram labels, wrong perspective, inconsistent scale

## Angles and height

Group rules. Palette: light that makes the height readable: long shadows from above, sky behind from below. Staging: camera height is the idea, the horizon proves it. Details that prove it: horizon position, converging verticals, visible top or underside. Keep out: angle that contradicts the horizon, random tilt.

### Eye-level shot `eye-level-shot`
- Look: The camera meets the person at their own eye height
- Best for: honesty, dialogue
- Signature move: stay level as they move, neutral and equal
- What makes it this style: horizon passes near the eyes, straight verticals
- Recipe: `cinema` (model). Story: `story`
- Negative: tilt, looming, distortion, angle that contradicts the horizon, poster collage, random lens flare, modern props in period scenes, plastic faces, cluttered frame, drone or orbit in every shot, constant slow motion, camera equipment in view, guide lines, arrows, diagram labels, wrong perspective, inconsistent scale

### Low-angle shot `low-angle-shot`
- Look: The camera looks up so the person gains power
- Best for: heroes, threat, monuments
- Signature move: they step forward and fill the sky
- What makes it this style: camera below the waist, sky or ceiling behind, converging verticals
- Recipe: `cinema` (model). Story: `story`
- Negative: eye-level horizon, tiny figure, angle that contradicts the horizon, random tilt, poster collage, random lens flare, modern props in period scenes, plastic faces, cluttered frame, drone or orbit in every shot, constant slow motion, camera equipment in view, guide lines, arrows, diagram labels, wrong perspective, inconsistent scale

### High-angle shot `high-angle-shot`
- Look: The camera looks down so the person feels small
- Best for: defeat, danger, children
- Signature move: camera stays still while they shrink into the ground
- What makes it this style: ground fills the background, short body, long shadow
- Recipe: `cinema` (model). Story: `story`
- Negative: horizon in frame, heroic scale, angle that contradicts the horizon, random tilt, poster collage, random lens flare, modern props in period scenes, plastic faces, cluttered frame, drone or orbit in every shot, constant slow motion, camera equipment in view, guide lines, arrows, diagram labels, wrong perspective, inconsistent scale

### Worm's-eye view `worm-s-eye-view`
- Look: The camera lies on the ground and looks straight up
- Best for: awe, giants, buildings
- Signature move: something passes overhead and blocks the sky
- What makes it this style: soles and height, vanishing point above
- Recipe: `cinema` (model). Story: `scale`
- Negative: eye level, floor hidden, angle that contradicts the horizon, random tilt, poster collage, random lens flare, modern props in period scenes, plastic faces, cluttered frame, drone or orbit in every shot, constant slow motion, camera equipment in view, guide lines, arrows, diagram labels, wrong perspective, inconsistent scale

### Ground-level shot `ground-level-shot`
- Look: The lens sits on the street, so feet and stones are huge
- Best for: arrivals, chases, animals
- Signature move: feet arrive, stop, turn
- What makes it this style: stones sharp in front, shoes large, low horizon
- Recipe: `cinema` (model). Story: `journey`
- Negative: waist view, empty ground, angle that contradicts the horizon, random tilt, poster collage, random lens flare, modern props in period scenes, plastic faces, cluttered frame, drone or orbit in every shot, constant slow motion, camera equipment in view, guide lines, arrows, diagram labels, wrong perspective, inconsistent scale

### Knee-level shot `knee-level-shot`
- Look: The camera rides at knee height
- Best for: menace, crowds, children
- Signature move: walk past the lens, legs dominate, face leaves the frame
- What makes it this style: knees in the centre, torso cropped or distant
- Recipe: `cinema` (model). Story: `story`
- Negative: eye level, hidden legs, angle that contradicts the horizon, random tilt, poster collage, random lens flare, modern props in period scenes, plastic faces, cluttered frame, drone or orbit in every shot, constant slow motion, camera equipment in view, guide lines, arrows, diagram labels, wrong perspective, inconsistent scale

### Hip-level shot `hip-level-shot`
- Look: The camera is at the hips, where hands and tools work
- Best for: standoffs, trades, props
- Signature move: the hand moves first, the body follows
- What makes it this style: hands and belt line centred, slight upward view of the face
- Recipe: `cinema` (model). Story: `story`
- Negative: missing hands, top view, angle that contradicts the horizon, random tilt, poster collage, random lens flare, modern props in period scenes, plastic faces, cluttered frame, drone or orbit in every shot, constant slow motion, camera equipment in view, guide lines, arrows, diagram labels, wrong perspective, inconsistent scale

### Shoulder-level shot `shoulder-level-shot`
- Look: The camera sits just under the eyes for quiet weight
- Best for: drama, portraits
- Signature move: small settle as the person stops
- What makes it this style: shoulder line level with the lens, face slightly strong
- Recipe: `cinema` (model). Story: `interview`
- Negative: looming, tilt, angle that contradicts the horizon, poster collage, random lens flare, modern props in period scenes, plastic faces, cluttered frame, drone or orbit in every shot, constant slow motion, camera equipment in view, guide lines, arrows, diagram labels, wrong perspective, inconsistent scale

### Overhead shot `overhead-shot`
- Look: The camera points straight down at the scene
- Best for: food, crafts, maps, crime scenes
- Signature move: hands and objects move in a flat plan
- What makes it this style: true top view, no horizon, shapes arranged like a diagram
- Recipe: `cinema` (model). Story: `process`
- Negative: angled view, vanishing point, tilted table, angle that contradicts the horizon, random tilt, poster collage, random lens flare, modern props in period scenes, plastic faces, cluttered frame, drone or orbit in every shot, constant slow motion, camera equipment in view, guide lines, arrows, diagram labels, wrong perspective, inconsistent scale

### Bird's-eye view `bird-s-eye-view`
- Look: A very high view that turns the place into a pattern
- Best for: towns, chases, maps
- Signature move: one small thing moves through the pattern
- What makes it this style: roofs and streets as shapes, people as dots
- Recipe: `cinema` (model). Story: `mapled`
- Negative: eye-level faces, horizon, angle that contradicts the horizon, random tilt, poster collage, random lens flare, modern props in period scenes, plastic faces, cluttered frame, drone or orbit in every shot, constant slow motion, camera equipment in view, guide lines, arrows, diagram labels, wrong perspective, inconsistent scale

### Aerial shot `aerial-shot`
- Look: A high flying view with the horizon still in frame
- Best for: openings, travel
- Signature move: steady forward flight over the place
- What makes it this style: town, coast and horizon together, long shadows
- Recipe: `cinema` (model). Story: `tour`
- Negative: straight-down plan, close faces, angle that contradicts the horizon, random tilt, poster collage, random lens flare, modern props in period scenes, plastic faces, cluttered frame, drone or orbit in every shot, constant slow motion, camera equipment in view, guide lines, arrows, diagram labels, wrong perspective, inconsistent scale

### Dutch angle `dutch-angle`
- Look: The camera is rolled so the world leans
- Best for: unease, villains, madness
- Signature move: tilt grows as the person loses control
- What makes it this style: horizon and verticals lean 15 to 25 degrees, subject stays readable
- Recipe: `cinema` (model). Story: `dread`
- Negative: level horizon, random spin, angle that contradicts the horizon, random tilt, poster collage, random lens flare, modern props in period scenes, plastic faces, cluttered frame, drone or orbit in every shot, constant slow motion, camera equipment in view, guide lines, arrows, diagram labels, wrong perspective, inconsistent scale

### Three-quarter angle `three-quarter-angle`
- Look: The face is turned about 45 degrees for shape and depth
- Best for: portraits, heroes
- Signature move: a slow turn from profile to camera
- What makes it this style: both eyes visible, near cheek lit, far cheek shaded
- Recipe: `cinema` (model). Story: `interview`
- Negative: flat front, pure profile, angle that contradicts the horizon, random tilt, poster collage, random lens flare, modern props in period scenes, plastic faces, cluttered frame, drone or orbit in every shot, constant slow motion, camera equipment in view, guide lines, arrows, diagram labels, wrong perspective, inconsistent scale

### Profile shot `profile-shot`
- Look: The subject is seen exactly side-on
- Best for: decision, journeys
- Signature move: the look travels out of frame and the cut follows
- What makes it this style: clean outline of nose and hat, empty space ahead
- Recipe: `cinema` (model). Story: `story`
- Negative: both eyes visible, busy background, angle that contradicts the horizon, random tilt, poster collage, random lens flare, modern props in period scenes, plastic faces, cluttered frame, drone or orbit in every shot, constant slow motion, camera equipment in view, guide lines, arrows, diagram labels, wrong perspective, inconsistent scale

### Rear three-quarter shot `rear-three-quarter-shot`
- Look: From behind and to one side, we see the person and what they face
- Best for: travel, games, longing
- Signature move: they look, we look with them
- What makes it this style: cheek edge visible, destination clear beyond
- Recipe: `cinema` (model). Story: `journey`
- Negative: full face, hidden destination, angle that contradicts the horizon, random tilt, poster collage, random lens flare, modern props in period scenes, plastic faces, cluttered frame, drone or orbit in every shot, constant slow motion, camera equipment in view, guide lines, arrows, diagram labels, wrong perspective, inconsistent scale

### Isometric camera angle `isometric-camera-angle`
- Look: A lens with no perspective looks down at equal angles
- Best for: games, systems, cutaways
- Signature move: things move along three fixed axes
- What makes it this style: parallel edges never meet, plan and height both readable
- Recipe: `miniature` (model). Story: `system`
- Negative: vanishing point, lens distortion, angle that contradicts the horizon, random tilt, cg smoothness, human scale depth of field, perfect symmetry, melted edges, floating pieces, human-scale physics, camera equipment in view, guide lines, arrows, diagram labels, wrong perspective, inconsistent scale

## Moves: pan, tilt, roll and zoom

Group rules. Palette: steady exposure from first to last frame. Staging: the camera body stays on one point; start and end frames are both composed. Details that prove it: no parallax between near and far, only turning or framing change. Keep out: travelling parallax, drifting height, melted background.

### Static lock-off `static-lock-off`
- Look: The camera never moves and the action comes to it
- Best for: comedy, dread, quiet
- Signature move: only people and light move inside the frame
- What makes it this style: identical frame from start to end, strong composition
- Recipe: `cinema` (model). Story: `observe`
- Negative: drift, shake, zoom, travelling parallax, drifting height, melted background, poster collage, random lens flare, modern props in period scenes, plastic faces, cluttered frame, drone or orbit in every shot, constant slow motion, camera equipment in view, guide lines, arrows, diagram labels, wrong perspective, inconsistent scale

### Pan right `pan-right`
- Look: The camera turns sideways from one fixed point to follow or reveal
- Best for: links, landscapes
- Signature move: start on one thing, sweep level, land on the next
- What makes it this style: fixed position, horizon stays level, lead space ahead
- Recipe: `cinema` (model). Story: `reveal`
- Negative: sliding position, tilting horizon, strobing speed, travelling parallax, drifting height, melted background, poster collage, random lens flare, modern props in period scenes, plastic faces, cluttered frame, drone or orbit in every shot, constant slow motion, camera equipment in view, guide lines, arrows, diagram labels, wrong perspective, inconsistent scale

### Pan left `pan-left`
- Look: A level turn against reading direction that feels like going back
- Best for: return, memory, resistance
- Signature move: start at the goal, sweep back to who is watching
- What makes it this style: fixed position, level horizon, end frame composed
- Recipe: `cinema` (model). Story: `reveal`
- Negative: travelling parallax, jerky stop, drifting height, melted background, poster collage, random lens flare, modern props in period scenes, plastic faces, cluttered frame, drone or orbit in every shot, constant slow motion, camera equipment in view, guide lines, arrows, diagram labels, wrong perspective, inconsistent scale

### Following pan `following-pan`
- Look: A pan locked to a moving subject so the background streaks
- Best for: cars, runners, animals
- Signature move: keep the subject at one spot while the world slides past
- What makes it this style: subject sharp, background blurred sideways
- Recipe: `cinema` (model). Story: `journey`
- Negative: subject drifting, sharp background, travelling parallax, drifting height, melted background, poster collage, random lens flare, modern props in period scenes, plastic faces, cluttered frame, drone or orbit in every shot, constant slow motion, camera equipment in view, guide lines, arrows, diagram labels, wrong perspective, inconsistent scale

### Tilt up `tilt-up`
- Look: The camera pivots upward to reveal height
- Best for: towers, entrances
- Signature move: begin on feet or ground, rise to the top
- What makes it this style: fixed position, verticals stay centred, reveal at the end
- Recipe: `cinema` (model). Story: `scale`
- Negative: rising camera, sideways drift, travelling parallax, drifting height, melted background, poster collage, random lens flare, modern props in period scenes, plastic faces, cluttered frame, drone or orbit in every shot, constant slow motion, camera equipment in view, guide lines, arrows, diagram labels, wrong perspective, inconsistent scale

### Tilt down `tilt-down`
- Look: The camera pivots downward to arrive at someone or something
- Best for: openings, discoveries
- Signature move: begin on sky or sign, settle on the person
- What makes it this style: fixed position, sky to ground, settle on subject
- Recipe: `cinema` (model). Story: `reveal`
- Negative: descending camera, spin, travelling parallax, drifting height, melted background, poster collage, random lens flare, modern props in period scenes, plastic faces, cluttered frame, drone or orbit in every shot, constant slow motion, camera equipment in view, guide lines, arrows, diagram labels, wrong perspective, inconsistent scale

### Zoom in `zoom-in`
- Look: The lens narrows while the camera stays, so the picture flattens closer
- Best for: focus, documentary, unease
- Signature move: smooth lens push to one detail, background grows with the subject
- What makes it this style: same position, perspective unchanged, crop tightens
- Recipe: `cinema` (model). Story: `close`
- Negative: parallax change, moving camera, travelling parallax, drifting height, melted background, poster collage, random lens flare, modern props in period scenes, plastic faces, cluttered frame, drone or orbit in every shot, constant slow motion, camera equipment in view, guide lines, arrows, diagram labels, wrong perspective, inconsistent scale

### Zoom out `zoom-out`
- Look: The lens widens to show what surrounds the detail
- Best for: reveals, comedy, irony
- Signature move: begin tight, widen until the context changes the meaning
- What makes it this style: same position, perspective unchanged, frame opens
- Recipe: `cinema` (model). Story: `reveal`
- Negative: moving camera, cut, travelling parallax, drifting height, melted background, poster collage, random lens flare, modern props in period scenes, plastic faces, cluttered frame, drone or orbit in every shot, constant slow motion, camera equipment in view, guide lines, arrows, diagram labels, wrong perspective, inconsistent scale

### Slow zoom `slow-zoom`
- Look: A zoom so slow it is felt before it is seen
- Best for: paranoia, seventies drama
- Signature move: many seconds for a small change, never stops
- What makes it this style: tiny size change over time, locked horizon
- Recipe: `cinema` (model). Story: `dread`
- Negative: fast move, wobble, travelling parallax, drifting height, melted background, poster collage, random lens flare, modern props in period scenes, plastic faces, cluttered frame, drone or orbit in every shot, constant slow motion, camera equipment in view, guide lines, arrows, diagram labels, wrong perspective, inconsistent scale

### Snap zoom `snap-zoom`
- Look: An instant lens jump onto the thing that matters
- Best for: comedy, action, mockumentary
- Signature move: fast zoom, tiny overshoot, settle
- What makes it this style: wide start, tight end, hint of smear between
- Recipe: `handheld` (model). Story: `gag`
- Negative: smooth ease, dolly parallax, travelling parallax, drifting height, melted background, posing, beauty retouching, cinematic orange and teal, duplicate people, perfect set, deformed hands, smooth gimbal, beauty light, camera equipment in view, guide lines, arrows, diagram labels, wrong perspective, inconsistent scale

### Dolly zoom `dolly-zoom`
- Look: The camera moves one way while the lens zooms the other, so the background warps
- Best for: shock, vertigo, realisation
- Signature move: subject stays the same size, background stretches or crushes
- What makes it this style: same face size, background grows or shrinks behind it
- Recipe: `cinema` (model). Story: `dread`
- Negative: subject changing size, plain zoom, travelling parallax, drifting height, melted background, poster collage, random lens flare, modern props in period scenes, plastic faces, cluttered frame, drone or orbit in every shot, constant slow motion, camera equipment in view, guide lines, arrows, diagram labels, wrong perspective, inconsistent scale

### Camera roll `camera-roll`
- Look: The camera rotates around its own lens axis
- Best for: dreams, falls, disorientation
- Signature move: slow rotation until up is no longer up
- What makes it this style: same position and framing, horizon rotates
- Recipe: `cinema` (model). Story: `dread`
- Negative: pan, tilt, sideways travel, travelling parallax, drifting height, melted background, poster collage, random lens flare, modern props in period scenes, plastic faces, cluttered frame, drone or orbit in every shot, constant slow motion, camera equipment in view, guide lines, arrows, diagram labels, wrong perspective, inconsistent scale

### Barrel roll shot `barrel-roll-shot`
- Look: A full spin on the lens axis during forward movement
- Best for: transitions, flying
- Signature move: complete one turn and land level on the next scene
- What makes it this style: radial smear, centre stays sharp, level start and end
- Recipe: `cinema` (model). Story: `trans`
- Negative: flat spin, lost subject, travelling parallax, drifting height, melted background, poster collage, random lens flare, modern props in period scenes, plastic faces, cluttered frame, drone or orbit in every shot, constant slow motion, camera equipment in view, guide lines, arrows, diagram labels, wrong perspective, inconsistent scale

### Pan and scan reveal `pan-and-scan-reveal`
- Look: Two-step move: pan to an object, hold, pan on to its owner
- Best for: clues, comedy
- Signature move: first stop gives the clue, second gives the answer
- What makes it this style: two clear stops on one line
- Recipe: `cinema` (model). Story: `reveal`
- Negative: one continuous blur, third stop, travelling parallax, drifting height, melted background, poster collage, random lens flare, modern props in period scenes, plastic faces, cluttered frame, drone or orbit in every shot, constant slow motion, camera equipment in view, guide lines, arrows, diagram labels, wrong perspective, inconsistent scale

### Pan 360 `pan-360`
- Look: The camera turns one full circle on the spot
- Best for: isolation, sudden change
- Signature move: complete circle, something has changed when we return
- What makes it this style: whole surroundings from one point, matching first and last frame
- Recipe: `cinema` (model). Story: `tour`
- Negative: orbit around subject, cut, travelling parallax, drifting height, melted background, poster collage, random lens flare, modern props in period scenes, plastic faces, cluttered frame, drone or orbit in every shot, constant slow motion, camera equipment in view, guide lines, arrows, diagram labels, wrong perspective, inconsistent scale

## Moves: dolly, track and arc

Group rules. Palette: steady exposure, layered near, middle and far tones. Staging: the camera body travels; near things move faster than far ones. Details that prove it: parallax, changing overlap, constant speed. Keep out: lens zoom pretending to be travel, sliding feet, warped walls.

### Push-in `push-in`
- Look: The camera travels toward the person and the room grows around them
- Best for: decisions, realisation
- Signature move: steady forward move ending as the thought lands
- What makes it this style: perspective changes, near edges leave the frame
- Recipe: `cinema` (model). Story: `close`
- Negative: lens zoom, wobble, lens zoom pretending to be travel, sliding feet, warped walls, poster collage, random lens flare, modern props in period scenes, plastic faces, cluttered frame, drone or orbit in every shot, constant slow motion, camera equipment in view, guide lines, arrows, diagram labels, wrong perspective, inconsistent scale

### Pull-out `pull-out`
- Look: The camera travels back and leaves the person in the place
- Best for: endings, loneliness
- Signature move: start close, retreat, let emptiness arrive
- What makes it this style: new foreground enters, figure shrinks in place
- Recipe: `cinema` (model). Story: `reveal`
- Negative: lens zoom, cut, lens zoom pretending to be travel, sliding feet, warped walls, poster collage, random lens flare, modern props in period scenes, plastic faces, cluttered frame, drone or orbit in every shot, constant slow motion, camera equipment in view, guide lines, arrows, diagram labels, wrong perspective, inconsistent scale

### Track left `track-left`
- Look: The whole camera slides sideways to the left
- Best for: streets, rows, passing time
- Signature move: near things pass fast, far things slow
- What makes it this style: strong parallax layers, level frame
- Recipe: `cinema` (model). Story: `story`
- Negative: pan from one point, no foreground, lens zoom pretending to be travel, sliding feet, warped walls, poster collage, random lens flare, modern props in period scenes, plastic faces, cluttered frame, drone or orbit in every shot, constant slow motion, camera equipment in view, guide lines, arrows, diagram labels, wrong perspective, inconsistent scale

### Track right `track-right`
- Look: The whole camera slides sideways to the right
- Best for: journeys, reveals
- Signature move: move with the reading direction past layers
- What makes it this style: near poles cross the frame, far town barely moves
- Recipe: `cinema` (model). Story: `story`
- Negative: pan, tilt, lens zoom pretending to be travel, sliding feet, warped walls, poster collage, random lens flare, modern props in period scenes, plastic faces, cluttered frame, drone or orbit in every shot, constant slow motion, camera equipment in view, guide lines, arrows, diagram labels, wrong perspective, inconsistent scale

### Follow shot `follow-shot`
- Look: The camera travels behind the person at a fixed distance
- Best for: arrivals, games, dread
- Signature move: match their pace, stop when they stop
- What makes it this style: back of figure same size, world comes toward us
- Recipe: `cinema` (model). Story: `journey`
- Negative: face visible, drifting distance, lens zoom pretending to be travel, sliding feet, warped walls, poster collage, random lens flare, modern props in period scenes, plastic faces, cluttered frame, drone or orbit in every shot, constant slow motion, camera equipment in view, guide lines, arrows, diagram labels, wrong perspective, inconsistent scale

### Leading shot `leading-shot`
- Look: The camera moves backward in front of the walking person
- Best for: dialogue on the move, heroes
- Signature move: retreat at walking speed, face held
- What makes it this style: face same size, street opens behind
- Recipe: `cinema` (model). Story: `journey`
- Negative: camera passing them, static background, lens zoom pretending to be travel, sliding feet, warped walls, poster collage, random lens flare, modern props in period scenes, plastic faces, cluttered frame, drone or orbit in every shot, constant slow motion, camera equipment in view, guide lines, arrows, diagram labels, wrong perspective, inconsistent scale

### Side tracking shot `side-tracking-shot`
- Look: The camera walks beside the subject in profile
- Best for: runs, parades, long walks
- Signature move: subject fixed in frame, street scrolls behind
- What makes it this style: profile at constant size, scrolling layers
- Recipe: `cinema` (model). Story: `journey`
- Negative: pan, growing subject, lens zoom pretending to be travel, sliding feet, warped walls, poster collage, random lens flare, modern props in period scenes, plastic faces, cluttered frame, drone or orbit in every shot, constant slow motion, camera equipment in view, guide lines, arrows, diagram labels, wrong perspective, inconsistent scale

### Arc shot `arc-shot`
- Look: The camera curves part way around the subject
- Best for: romance, tension
- Signature move: quarter circle, subject stays centred, background swings
- What makes it this style: same subject size, three clear viewpoints on one curve
- Recipe: `cinema` (model). Story: `reveal`
- Negative: straight slide, zoom, lens zoom pretending to be travel, sliding feet, warped walls, poster collage, random lens flare, modern props in period scenes, plastic faces, cluttered frame, drone or orbit in every shot, constant slow motion, camera equipment in view, guide lines, arrows, diagram labels, wrong perspective, inconsistent scale

### 360 orbit `360-orbit`
- Look: The camera circles completely around the subject
- Best for: heroes, kisses, products
- Signature move: one full smooth circle, background streams past
- What makes it this style: front, side and back of the same still subject
- Recipe: `cinema` (model). Story: `reveal`
- Negative: subject turning instead, pan on the spot, lens zoom pretending to be travel, sliding feet, warped walls, poster collage, random lens flare, modern props in period scenes, plastic faces, cluttered frame, drone or orbit in every shot, constant slow motion, camera equipment in view, guide lines, arrows, diagram labels, wrong perspective, inconsistent scale

### Opposing orbit `opposing-orbit`
- Look: The camera circles one way while the subject turns the other
- Best for: fashion, music video
- Signature move: two rotations cross and speed feels doubled
- What makes it this style: subject and background rotate in opposite directions
- Recipe: `cinema` (model). Story: `reveal`
- Negative: same direction, static subject, lens zoom pretending to be travel, sliding feet, warped walls, poster collage, random lens flare, modern props in period scenes, plastic faces, cluttered frame, drone or orbit in every shot, constant slow motion, camera equipment in view, guide lines, arrows, diagram labels, wrong perspective, inconsistent scale

### Push-through `push-through`
- Look: The camera passes through a gap into the next space
- Best for: entrances, transitions
- Signature move: approach the opening, edges fill and leave, arrive beyond
- What makes it this style: frame of window or railing passes the lens
- Recipe: `cinema` (model). Story: `trans`
- Negative: cut, zoom, wall collision, lens zoom pretending to be travel, sliding feet, warped walls, poster collage, random lens flare, modern props in period scenes, plastic faces, cluttered frame, drone or orbit in every shot, constant slow motion, camera equipment in view, guide lines, arrows, diagram labels, wrong perspective, inconsistent scale

### Reveal from behind `reveal-from-behind`
- Look: The camera slides out from behind an object to show the scene
- Best for: openings, suspense
- Signature move: dark edge clears sideways, subject appears last
- What makes it this style: foreground covers the frame at first, then a third, then none
- Recipe: `cinema` (model). Story: `reveal`
- Negative: fade, cut, lens zoom pretending to be travel, sliding feet, warped walls, poster collage, random lens flare, modern props in period scenes, plastic faces, cluttered frame, drone or orbit in every shot, constant slow motion, camera equipment in view, guide lines, arrows, diagram labels, wrong perspective, inconsistent scale

### Parallax slide `parallax-slide`
- Look: A short slider move that makes foreground and background separate
- Best for: interviews, products, B-roll
- Signature move: small, even slide, close object passes far object
- What makes it this style: shallow distance, three depth layers
- Recipe: `cinema` (model). Story: `object`
- Negative: long travel, flat background, lens zoom pretending to be travel, sliding feet, warped walls, poster collage, random lens flare, modern props in period scenes, plastic faces, cluttered frame, drone or orbit in every shot, constant slow motion, camera equipment in view, guide lines, arrows, diagram labels, wrong perspective, inconsistent scale

### Dolly out to black `dolly-out-to-black`
- Look: The camera retreats through a doorway into darkness
- Best for: endings
- Signature move: bright scene shrinks inside a growing dark frame
- What makes it this style: lit picture small, black all round
- Recipe: `cinema` (model). Story: `reveal`
- Negative: fade, zoom, lens zoom pretending to be travel, sliding feet, warped walls, poster collage, random lens flare, modern props in period scenes, plastic faces, cluttered frame, drone or orbit in every shot, constant slow motion, camera equipment in view, guide lines, arrows, diagram labels, wrong perspective, inconsistent scale

### Counter dolly `counter-dolly`
- Look: The camera moves against the walking direction
- Best for: farewells, meetings
- Signature move: subject and camera pass each other, then separate
- What makes it this style: subject large, level, then small behind
- Recipe: `cinema` (model). Story: `journey`
- Negative: following at same speed, lens zoom pretending to be travel, sliding feet, warped walls, poster collage, random lens flare, modern props in period scenes, plastic faces, cluttered frame, drone or orbit in every shot, constant slow motion, camera equipment in view, guide lines, arrows, diagram labels, wrong perspective, inconsistent scale

### Zigzag track `zigzag-track`
- Look: The camera weaves between people or objects as it advances
- Best for: markets, parties, pursuit
- Signature move: slip left, slip right, keep the goal in sight
- What makes it this style: near figures cross alternate edges, goal centred
- Recipe: `handheld` (model). Story: `journey`
- Negative: straight line, collision, lens zoom pretending to be travel, sliding feet, warped walls, posing, beauty retouching, cinematic orange and teal, duplicate people, perfect set, deformed hands, smooth gimbal, beauty light, camera equipment in view, guide lines, arrows, diagram labels, wrong perspective, inconsistent scale

### Double dolly shot `double-dolly-shot`
- Look: Actor and camera ride together, so the person floats through the world
- Best for: trance, grief, fate
- Signature move: body still, background glides
- What makes it this style: figure fixed and rigid, background moves smoothly
- Recipe: `cinema` (model). Story: `dread`
- Negative: walking legs, bounce, lens zoom pretending to be travel, sliding feet, warped walls, poster collage, random lens flare, modern props in period scenes, plastic faces, cluttered frame, drone or orbit in every shot, constant slow motion, camera equipment in view, guide lines, arrows, diagram labels, wrong perspective, inconsistent scale

## Moves: crane, drone and aerial

Group rules. Palette: clear sun direction, long shadows, readable ground pattern. Staging: start frame and end frame tell two different scales. Details that prove it: true height change, horizon in the right place, small consistent people. Keep out: floating low-altitude look, toy blur, melting roofs.

### Pedestal up `pedestal-up`
- Look: The camera body rises straight up, lens level
- Best for: reveals, introductions
- Signature move: rise from hands to eyes without tilting
- What makes it this style: level horizon at each height, vertical travel only
- Recipe: `cinema` (model). Story: `reveal`
- Negative: tilt, forward travel, floating low-altitude look, toy blur, melting roofs, poster collage, random lens flare, modern props in period scenes, plastic faces, cluttered frame, drone or orbit in every shot, constant slow motion, camera equipment in view, guide lines, arrows, diagram labels, wrong perspective, inconsistent scale

### Pedestal down `pedestal-down`
- Look: The camera body sinks straight down, lens level
- Best for: clues, hands, children
- Signature move: sink from face to what the hands hold
- What makes it this style: level lens, vertical travel only
- Recipe: `cinema` (model). Story: `reveal`
- Negative: tilt, zoom, floating low-altitude look, toy blur, melting roofs, poster collage, random lens flare, modern props in period scenes, plastic faces, cluttered frame, drone or orbit in every shot, constant slow motion, camera equipment in view, guide lines, arrows, diagram labels, wrong perspective, inconsistent scale

### Crane up `crane-up`
- Look: The camera lifts up and away until the whole place appears
- Best for: endings, crowds
- Signature move: start at the person, rise and look down
- What makes it this style: figure shrinks, street plan opens
- Recipe: `cinema` (model). Story: `reveal`
- Negative: flat zoom, cut, floating low-altitude look, toy blur, melting roofs, poster collage, random lens flare, modern props in period scenes, plastic faces, cluttered frame, drone or orbit in every shot, constant slow motion, camera equipment in view, guide lines, arrows, diagram labels, wrong perspective, inconsistent scale

### Crane down `crane-down`
- Look: The camera descends from the place to one person
- Best for: openings
- Signature move: rooftops first, land at eye level
- What makes it this style: high wide start, eye-level end on one person
- Recipe: `cinema` (model). Story: `tour`
- Negative: zoom, tilt only, floating low-altitude look, toy blur, melting roofs, poster collage, random lens flare, modern props in period scenes, plastic faces, cluttered frame, drone or orbit in every shot, constant slow motion, camera equipment in view, guide lines, arrows, diagram labels, wrong perspective, inconsistent scale

### Boom over `boom-over`
- Look: The camera lifts over an obstacle and drops into the scene
- Best for: reveals, sneaking
- Signature move: edge passes under the lens, scene opens
- What makes it this style: obstacle fills the low frame then clears
- Recipe: `cinema` (model). Story: `reveal`
- Negative: cut, pan, floating low-altitude look, toy blur, melting roofs, poster collage, random lens flare, modern props in period scenes, plastic faces, cluttered frame, drone or orbit in every shot, constant slow motion, camera equipment in view, guide lines, arrows, diagram labels, wrong perspective, inconsistent scale

### Jib sweep `jib-sweep`
- Look: A low, wide curved swing of a jib arm over the action
- Best for: concerts, events
- Signature move: one curve mixing rise and side travel
- What makes it this style: low near foreground to high wide view
- Recipe: `cinema` (model). Story: `tour`
- Negative: straight rise, floating low-altitude look, toy blur, melting roofs, poster collage, random lens flare, modern props in period scenes, plastic faces, cluttered frame, drone or orbit in every shot, constant slow motion, camera equipment in view, guide lines, arrows, diagram labels, wrong perspective, inconsistent scale

### Drone reveal `drone-reveal`
- Look: The camera flies up from behind something and the landscape opens
- Best for: travel, openings
- Signature move: rise past a roof or hill, horizon appears
- What makes it this style: near edge first, then huge view beyond
- Recipe: `cinema` (model). Story: `reveal`
- Negative: zoom, ground view, floating low-altitude look, toy blur, melting roofs, poster collage, random lens flare, modern props in period scenes, plastic faces, cluttered frame, drone or orbit in every shot, constant slow motion, camera equipment in view, guide lines, arrows, diagram labels, wrong perspective, inconsistent scale

### Drone fly-over `drone-fly-over`
- Look: A straight flight over the subject toward the horizon
- Best for: places, property
- Signature move: constant height and speed, subject passes below
- What makes it this style: ground flows under, horizon fixed
- Recipe: `cinema` (model). Story: `tour`
- Negative: hover, bank, floating low-altitude look, toy blur, melting roofs, poster collage, random lens flare, modern props in period scenes, plastic faces, cluttered frame, drone or orbit in every shot, constant slow motion, camera equipment in view, guide lines, arrows, diagram labels, wrong perspective, inconsistent scale

### Drone orbit `drone-orbit`
- Look: A wide aerial circle around a landmark
- Best for: landmarks, property
- Signature move: landmark centred, land rotates behind
- What makes it this style: same landmark from three sides, high and wide
- Recipe: `cinema` (model). Story: `tour`
- Negative: ground-level orbit, floating low-altitude look, toy blur, melting roofs, poster collage, random lens flare, modern props in period scenes, plastic faces, cluttered frame, drone or orbit in every shot, constant slow motion, camera equipment in view, guide lines, arrows, diagram labels, wrong perspective, inconsistent scale

### Drone top-down rise `drone-top-down-rise`
- Look: The camera climbs straight up looking straight down
- Best for: isolation, maps
- Signature move: person becomes a dot in a pattern
- What makes it this style: vertical view, growing plan, centred figure
- Recipe: `cinema` (model). Story: `scale`
- Negative: horizon, tilt, floating low-altitude look, toy blur, melting roofs, poster collage, random lens flare, modern props in period scenes, plastic faces, cluttered frame, drone or orbit in every shot, constant slow motion, camera equipment in view, guide lines, arrows, diagram labels, wrong perspective, inconsistent scale

### Drone pull-away `drone-pull-away`
- Look: The camera flies back and up from the subject
- Best for: endings, selfies
- Signature move: begin at face level, retreat until the land takes over
- What makes it this style: subject centred, shrinking, more land each moment
- Recipe: `cinema` (model). Story: `reveal`
- Negative: zoom, pan, floating low-altitude look, toy blur, melting roofs, poster collage, random lens flare, modern props in period scenes, plastic faces, cluttered frame, drone or orbit in every shot, constant slow motion, camera equipment in view, guide lines, arrows, diagram labels, wrong perspective, inconsistent scale

### Drone follow `drone-follow`
- Look: The camera trails a moving subject from above and behind
- Best for: cars, bikes, runs
- Signature move: hold height and distance as the road turns
- What makes it this style: subject small and steady, road leads ahead
- Recipe: `cinema` (model). Story: `journey`
- Negative: side view, drifting subject, floating low-altitude look, toy blur, melting roofs, poster collage, random lens flare, modern props in period scenes, plastic faces, cluttered frame, drone or orbit in every shot, constant slow motion, camera equipment in view, guide lines, arrows, diagram labels, wrong perspective, inconsistent scale

### Dive shot `dive-shot`
- Look: The camera drops steeply from the sky to the ground
- Best for: action, openings
- Signature move: nose down, accelerate, level out at the subject
- What makes it this style: steep roofs, growing target, level end
- Recipe: `cinema` (model). Story: `journey`
- Negative: slow descent, floating low-altitude look, toy blur, melting roofs, poster collage, random lens flare, modern props in period scenes, plastic faces, cluttered frame, drone or orbit in every shot, constant slow motion, camera equipment in view, guide lines, arrows, diagram labels, wrong perspective, inconsistent scale

### Spiral ascent `spiral-ascent`
- Look: The camera rises while circling
- Best for: monuments, triumph
- Signature move: corkscrew up around the subject
- What makes it this style: subject centred, higher and rotated each moment
- Recipe: `cinema` (model). Story: `reveal`
- Negative: straight rise, floating low-altitude look, toy blur, melting roofs, poster collage, random lens flare, modern props in period scenes, plastic faces, cluttered frame, drone or orbit in every shot, constant slow motion, camera equipment in view, guide lines, arrows, diagram labels, wrong perspective, inconsistent scale

### Fly-through `fly-through`
- Look: A continuous flight through narrow gaps and rooms
- Best for: venues, property, games
- Signature move: thread street, window and door without a cut
- What makes it this style: close edges rush past, clear path ahead
- Recipe: `cinema` (model). Story: `tour`
- Negative: collision, cut, floating low-altitude look, toy blur, melting roofs, poster collage, random lens flare, modern props in period scenes, plastic faces, cluttered frame, drone or orbit in every shot, constant slow motion, camera equipment in view, guide lines, arrows, diagram labels, wrong perspective, inconsistent scale

### Cable-cam run `cable-cam-run`
- Look: The camera flies along a wire above the action
- Best for: sport, concerts
- Signature move: fast straight run above heads
- What makes it this style: high straight line, people below, level
- Recipe: `cinema` (model). Story: `journey`
- Negative: curve, shake, floating low-altitude look, toy blur, melting roofs, poster collage, random lens flare, modern props in period scenes, plastic faces, cluttered frame, drone or orbit in every shot, constant slow motion, camera equipment in view, guide lines, arrows, diagram labels, wrong perspective, inconsistent scale

## Rigs and operating styles

Group rules. Palette: natural light the rig would really meet. Staging: the rig leaves its own fingerprint on movement. Details that prove it: correct sway, steadiness, mounting height and edge objects. Keep out: perfect computer glide on a hand rig, shake on a tripod.

### Tripod frame `tripod-frame`
- Look: Solid, weighty shots with deliberate pans and tilts
- Best for: interviews, landscape
- Signature move: begin still, move once, end still
- What makes it this style: exact horizon, no sway
- Recipe: `cinema` (model). Story: `observe`
- Negative: float, shake, perfect computer glide on a hand rig, shake on a tripod, poster collage, random lens flare, modern props in period scenes, plastic faces, cluttered frame, drone or orbit in every shot, constant slow motion, camera equipment in view, guide lines, arrows, diagram labels, wrong perspective, inconsistent scale

### Steadicam walk `steadicam-walk`
- Look: A stabilised operator floats with the actor through space
- Best for: long takes, entrances
- Signature move: smooth human glide, slight breathing, corners taken without cuts
- What makes it this style: eye-height path, steady horizon, deep space
- Recipe: `cinema` (model). Story: `journey`
- Negative: footstep bounce, mechanical slide, perfect computer glide on a hand rig, shake on a tripod, poster collage, random lens flare, modern props in period scenes, plastic faces, cluttered frame, drone or orbit in every shot, constant slow motion, camera equipment in view, guide lines, arrows, diagram labels, wrong perspective, inconsistent scale

### Gimbal glide `gimbal-glide`
- Look: A light electronic stabiliser moves smoothly at any height
- Best for: weddings, travel, property
- Signature move: low to high in one smooth path
- What makes it this style: level horizon during fast turns
- Recipe: `cinema` (model). Story: `tour`
- Negative: shake, rolled frame, perfect computer glide on a hand rig, shake on a tripod, poster collage, random lens flare, modern props in period scenes, plastic faces, cluttered frame, drone or orbit in every shot, constant slow motion, camera equipment in view, guide lines, arrows, diagram labels, wrong perspective, inconsistent scale

### Handheld shot `handheld-shot`
- Look: The camera breathes with the operator's body
- Best for: documentary, drama
- Signature move: small reframes follow the action late
- What makes it this style: slightly off level, active reframing
- Recipe: `handheld` (model). Story: `observe`
- Negative: tripod stillness, violent shake, perfect computer glide on a hand rig, shake on a tripod, posing, beauty retouching, cinematic orange and teal, duplicate people, perfect set, deformed hands, smooth gimbal, beauty light, camera equipment in view, guide lines, arrows, diagram labels, wrong perspective, inconsistent scale

### Shaky-cam `shaky-cam`
- Look: Violent hand movement puts us inside the chaos
- Best for: action, war, panic
- Signature move: jolts on impacts, subject half lost
- What makes it this style: tilt, smear, partial framing
- Recipe: `handheld` (model). Story: `journey`
- Negative: smooth glide, readable pose, perfect computer glide on a hand rig, shake on a tripod, posing, beauty retouching, cinematic orange and teal, duplicate people, perfect set, deformed hands, smooth gimbal, beauty light, camera equipment in view, guide lines, arrows, diagram labels, wrong perspective, inconsistent scale

### Shoulder rig news shot `shoulder-rig-news-shot`
- Look: Weighty shoulder camera with quick zoom corrections
- Best for: news, reportage
- Signature move: find the subject, zoom, refocus
- What makes it this style: shoulder height, direct light, imperfect frame
- Recipe: `handheld` (model). Story: `witness`
- Negative: dolly smoothness, perfect computer glide on a hand rig, shake on a tripod, posing, beauty retouching, cinematic orange and teal, duplicate people, perfect set, deformed hands, smooth gimbal, beauty light, camera equipment in view, guide lines, arrows, diagram labels, wrong perspective, inconsistent scale

### Slider shot `slider-shot`
- Look: A short, precise rail move
- Best for: products, interviews
- Signature move: a few centimetres of travel, perfectly even
- What makes it this style: small parallax, exact level
- Recipe: `cinema` (model). Story: `object`
- Negative: long travel, bounce, perfect computer glide on a hand rig, shake on a tripod, poster collage, random lens flare, modern props in period scenes, plastic faces, cluttered frame, drone or orbit in every shot, constant slow motion, camera equipment in view, guide lines, arrows, diagram labels, wrong perspective, inconsistent scale

### Probe lens shot `probe-lens-shot`
- Look: A long thin lens travels between tiny things
- Best for: food, miniatures, products
- Signature move: push through small gaps at insect height
- What makes it this style: huge foreground, deep detail, tiny world scale
- Recipe: `macro` (model). Story: `journey`
- Negative: high viewpoint, shallow blur everywhere, perfect computer glide on a hand rig, shake on a tripod, impossible liquid, melted tools, fused fingers, fake labels, floating parts, plastic look, plastic texture, all in focus, camera equipment in view, guide lines, arrows, diagram labels, wrong perspective, inconsistent scale

### Car mount shot `car-mount-shot`
- Look: The camera is fixed to the vehicle and the road streams past
- Best for: driving, chases
- Signature move: car steady, world moves
- What makes it this style: body panel fixed in frame, road streaks
- Recipe: `cinema` (model). Story: `journey`
- Negative: static road, floating camera, perfect computer glide on a hand rig, shake on a tripod, poster collage, random lens flare, modern props in period scenes, plastic faces, cluttered frame, drone or orbit in every shot, constant slow motion, camera equipment in view, guide lines, arrows, diagram labels, wrong perspective, inconsistent scale

### Hood mount shot `hood-mount-shot`
- Look: The camera sits on the bonnet looking at the driver or road
- Best for: driving dialogue
- Signature move: reflections slide over glass
- What makes it this style: windscreen centred, reflections crossing
- Recipe: `cinema` (model). Story: `journey`
- Negative: side view, empty glass, perfect computer glide on a hand rig, shake on a tripod, poster collage, random lens flare, modern props in period scenes, plastic faces, cluttered frame, drone or orbit in every shot, constant slow motion, camera equipment in view, guide lines, arrows, diagram labels, wrong perspective, inconsistent scale

### Motion-control shot `motion-control-shot`
- Look: A computer repeats the same move exactly so layers can join
- Best for: clones, products, effects
- Signature move: same path twice, different action in each pass
- What makes it this style: identical framing, doubled person, exact alignment
- Recipe: `cinema` (model). Story: `process`
- Negative: drift between passes, perfect computer glide on a hand rig, shake on a tripod, poster collage, random lens flare, modern props in period scenes, plastic faces, cluttered frame, drone or orbit in every shot, constant slow motion, camera equipment in view, guide lines, arrows, diagram labels, wrong perspective, inconsistent scale

### Robot-arm whip `robot-arm-whip`
- Look: A high-speed arm swings around an object and stops dead
- Best for: food, drinks, products
- Signature move: fast curve, freeze on the hero angle
- What makes it this style: object sharp, background streaked in a curve
- Recipe: `highspeed` (model). Story: `object`
- Negative: hand shake, soft stop, perfect computer glide on a hand rig, shake on a tripod, impossible liquid, melted tools, fused fingers, fake labels, floating parts, plastic look, morphing debris, reversed gravity, camera equipment in view, guide lines, arrows, diagram labels, wrong perspective, inconsistent scale

### Bolted-on prop cam `bolted-on-prop-cam`
- Look: The camera rides on a moving object
- Best for: doors, tools, comedy
- Signature move: object fixed, the room moves around it
- What makes it this style: rigid foreground object, tilted world
- Recipe: `cinema` (model). Story: `gag`
- Negative: hand movement, perfect computer glide on a hand rig, shake on a tripod, poster collage, random lens flare, modern props in period scenes, plastic faces, cluttered frame, drone or orbit in every shot, constant slow motion, camera equipment in view, guide lines, arrows, diagram labels, wrong perspective, inconsistent scale

### Invisible camera pass `invisible-camera-pass`
- Look: The camera moves through solid things as if they were air
- Best for: explainers, thrillers
- Signature move: enter the wall, see inside, exit the other side
- What makes it this style: cutaway edge, both spaces in view
- Recipe: `cinema` (model). Story: `journey`
- Negative: collision, cut, perfect computer glide on a hand rig, shake on a tripod, poster collage, random lens flare, modern props in period scenes, plastic faces, cluttered frame, drone or orbit in every shot, constant slow motion, camera equipment in view, guide lines, arrows, diagram labels, wrong perspective, inconsistent scale

### Camera on a swing `camera-on-a-swing`
- Look: The camera hangs and sways in a wide arc
- Best for: dreams, play
- Signature move: swing forward and back, rhythm slows
- What makes it this style: curved path, tilted ends, centre lowest
- Recipe: `cinema` (model). Story: `loop`
- Negative: straight dolly, perfect computer glide on a hand rig, shake on a tripod, poster collage, random lens flare, modern props in period scenes, plastic faces, cluttered frame, drone or orbit in every shot, constant slow motion, camera equipment in view, guide lines, arrows, diagram labels, wrong perspective, inconsistent scale

### Lazy Susan table spin `lazy-susan-table-spin`
- Look: A turntable carries the objects or the lens around a table
- Best for: dinners, food
- Signature move: continuous circle, faces or dishes pass
- What makes it this style: one centre, matched distance
- Recipe: `cinema` (model). Story: `debate`
- Negative: uneven circle, perfect computer glide on a hand rig, shake on a tripod, poster collage, random lens flare, modern props in period scenes, plastic faces, cluttered frame, drone or orbit in every shot, constant slow motion, camera equipment in view, guide lines, arrows, diagram labels, wrong perspective, inconsistent scale

## Lenses

Group rules. Palette: highlights rendered the way that glass renders them. Staging: face, middle and distance placed so the lens effect can be compared. Details that prove it: correct distortion, compression, blur shape and flare for the focal length. Keep out: generic blur, wrong distortion, flare with no source.

### Ultra-wide lens `ultra-wide-lens`
- Look: A very short lens stretches space and edges
- Best for: interiors, tension, landscapes
- Signature move: small moves feel fast, near things loom
- What makes it this style: huge foreground, tiny distance, stretched corners
- Recipe: `cinema` (model). Story: `scale`
- Negative: flat perspective, blurred background, generic blur, wrong distortion, flare with no source, poster collage, random lens flare, modern props in period scenes, plastic faces, cluttered frame, drone or orbit in every shot, constant slow motion, camera equipment in view, guide lines, arrows, diagram labels, wrong perspective, inconsistent scale

### Wide-angle lens `wide-angle-lens`
- Look: A short lens shows the person and the place with depth
- Best for: reportage, action
- Signature move: move close, space opens behind
- What makes it this style: near subject large, street deep, mild stretch
- Recipe: `cinema` (model). Story: `story`
- Negative: compressed background, generic blur, wrong distortion, flare with no source, poster collage, random lens flare, modern props in period scenes, plastic faces, cluttered frame, drone or orbit in every shot, constant slow motion, camera equipment in view, guide lines, arrows, diagram labels, wrong perspective, inconsistent scale

### Standard lens `standard-lens`
- Look: Space looks like it does to the eye
- Best for: dialogue, everyday
- Signature move: calm, natural movement
- What makes it this style: natural proportions, gentle background blur
- Recipe: `cinema` (model). Story: `story`
- Negative: stretch, compression, generic blur, wrong distortion, flare with no source, poster collage, random lens flare, modern props in period scenes, plastic faces, cluttered frame, drone or orbit in every shot, constant slow motion, camera equipment in view, guide lines, arrows, diagram labels, wrong perspective, inconsistent scale

### Portrait lens `portrait-lens`
- Look: A short telephoto flatters the face and softens the place
- Best for: beauty, interviews
- Signature move: still camera, focus breathing on the eyes
- What makes it this style: natural features, round soft lights behind
- Recipe: `cinema` (model). Story: `close`
- Negative: big nose, sharp background, generic blur, wrong distortion, flare with no source, poster collage, random lens flare, modern props in period scenes, plastic faces, cluttered frame, drone or orbit in every shot, constant slow motion, camera equipment in view, guide lines, arrows, diagram labels, wrong perspective, inconsistent scale

### Super telephoto `super-telephoto`
- Look: An extremely long lens spies from far away
- Best for: wildlife, sport, surveillance
- Signature move: tiny corrections, shimmer of air
- What makes it this style: very flat layers, blurred foreground, far subject
- Recipe: `cinema` (model). Story: `observe`
- Negative: wide view, sharp everything, generic blur, wrong distortion, flare with no source, poster collage, random lens flare, modern props in period scenes, plastic faces, cluttered frame, drone or orbit in every shot, constant slow motion, camera equipment in view, guide lines, arrows, diagram labels, wrong perspective, inconsistent scale

### Fisheye lens `fisheye-lens`
- Look: The world bends into a circle
- Best for: music, skate, dreams
- Signature move: get very close, edges wrap
- What makes it this style: curved horizon, bulging centre, dark circle edge
- Recipe: `cinema` (model). Story: `gag`
- Negative: straight lines, mild wide angle, generic blur, wrong distortion, flare with no source, poster collage, random lens flare, modern props in period scenes, plastic faces, cluttered frame, drone or orbit in every shot, constant slow motion, camera equipment in view, guide lines, arrows, diagram labels, wrong perspective, inconsistent scale

### Macro lens `macro-lens`
- Look: Tiny things become landscapes
- Best for: nature, products, clues
- Signature move: focus crawls across texture
- What makes it this style: very thin focus, texture visible, huge scale
- Recipe: `macro` (model). Story: `object`
- Negative: whole object sharp, distance, generic blur, wrong distortion, flare with no source, impossible liquid, melted tools, fused fingers, fake labels, floating parts, plastic look, plastic texture, all in focus, camera equipment in view, guide lines, arrows, diagram labels, wrong perspective, inconsistent scale

### Anamorphic lens `anamorphic-lens`
- Look: Wide frame, oval lights and horizontal flares
- Best for: epics, night scenes
- Signature move: lights flare as the camera moves
- What makes it this style: oval highlights, thin blue streak, very wide frame
- Recipe: `cinema` (model). Story: `story`
- Negative: round lights, tall frame, generic blur, wrong distortion, flare with no source, poster collage, random lens flare, modern props in period scenes, plastic faces, cluttered frame, drone or orbit in every shot, constant slow motion, camera equipment in view, guide lines, arrows, diagram labels, wrong perspective, inconsistent scale

### Tilt lens slice `tilt-lens-slice`
- Look: The focus plane is tilted into one thin band
- Best for: toy-town looks, portraits
- Signature move: band of sharpness slides across
- What makes it this style: one sharp strip, blur above and below
- Recipe: `miniature` (model). Story: `scale`
- Negative: uniform blur, deep focus, generic blur, wrong distortion, flare with no source, cg smoothness, human scale depth of field, perfect symmetry, melted edges, floating pieces, human-scale physics, camera equipment in view, guide lines, arrows, diagram labels, wrong perspective, inconsistent scale

### Petzval swirl `petzval-swirl`
- Look: An old lens makes the background whirl around the face
- Best for: romance, fantasy
- Signature move: subject still, swirl turns as camera moves
- What makes it this style: sharp centre, blur curling in rings
- Recipe: `cinema` (model). Story: `close`
- Negative: flat smooth blur, generic blur, wrong distortion, flare with no source, poster collage, random lens flare, modern props in period scenes, plastic faces, cluttered frame, drone or orbit in every shot, constant slow motion, camera equipment in view, guide lines, arrows, diagram labels, wrong perspective, inconsistent scale

### Mirror lens rings `mirror-lens-rings`
- Look: Background lights become small rings
- Best for: nature, dreamy details
- Signature move: slow rack makes rings grow
- What makes it this style: doughnut highlights, long-lens flatness
- Recipe: `photolive` (model). Story: `close`
- Negative: solid discs, deep focus, generic blur, wrong distortion, flare with no source, double limbs, hdr halo, oversaturation, composite edges, warped faces, video-game camera, camera equipment in view, guide lines, arrows, diagram labels, wrong perspective, inconsistent scale

### Pinhole camera shot `pinhole-camera-shot`
- Look: A hole instead of a lens: soft, endless depth, dark corners
- Best for: memory, experiments
- Signature move: long exposure drift
- What makes it this style: soft everywhere, heavy corner falloff, no blur difference
- Recipe: `photolive` (model). Story: `photo`
- Negative: crisp lens, shallow focus, generic blur, wrong distortion, flare with no source, double limbs, hdr halo, oversaturation, composite edges, warped faces, video-game camera, camera equipment in view, guide lines, arrows, diagram labels, wrong perspective, inconsistent scale

### Vintage soft lens `vintage-soft-lens`
- Look: Old glass glows, softens and flares
- Best for: memory, romance
- Signature move: highlights bloom as they cross the lens
- What makes it this style: glowing edges, low contrast, coloured flare
- Recipe: `cinema` (model). Story: `story`
- Negative: clinical sharpness, generic blur, wrong distortion, flare with no source, poster collage, random lens flare, modern props in period scenes, plastic faces, cluttered frame, drone or orbit in every shot, constant slow motion, camera equipment in view, guide lines, arrows, diagram labels, wrong perspective, inconsistent scale

### Prism filter `prism-filter`
- Look: A glass prism splits the picture into repeats and rainbows
- Best for: music, dreams
- Signature move: turn the prism, ghosts rotate
- What makes it this style: two or three offset copies, spectrum edges
- Recipe: `cinema` (model). Story: `music`
- Negative: clean single image, generic blur, wrong distortion, flare with no source, poster collage, random lens flare, modern props in period scenes, plastic faces, cluttered frame, drone or orbit in every shot, constant slow motion, camera equipment in view, guide lines, arrows, diagram labels, wrong perspective, inconsistent scale

### Star filter `star-filter`
- Look: Lights become four- or six-point stars
- Best for: concerts, glamour, night
- Signature move: stars turn as the filter turns
- What makes it this style: thin crossed rays only on bright lights
- Recipe: `cinema` (model). Story: `music`
- Negative: glow without rays, generic blur, wrong distortion, flare with no source, poster collage, random lens flare, modern props in period scenes, plastic faces, cluttered frame, drone or orbit in every shot, constant slow motion, camera equipment in view, guide lines, arrows, diagram labels, wrong perspective, inconsistent scale

### Diffusion filter `diffusion-filter`
- Look: A mist filter makes highlights bloom and skin soft
- Best for: romance, night
- Signature move: glow breathes with the light
- What makes it this style: halo round lamps, lifted blacks, sharp eyes
- Recipe: `cinema` (model). Story: `close`
- Negative: full blur, harsh black, generic blur, wrong distortion, flare with no source, poster collage, random lens flare, modern props in period scenes, plastic faces, cluttered frame, drone or orbit in every shot, constant slow motion, camera equipment in view, guide lines, arrows, diagram labels, wrong perspective, inconsistent scale

### Lens-baby spot `lens-baby-spot`
- Look: Only one spot is sharp and the rest smears outward
- Best for: dreams, food
- Signature move: sweet spot moves to the next thing
- What makes it this style: one sharp disc, radial smear
- Recipe: `photolive` (model). Story: `close`
- Negative: even blur, generic blur, wrong distortion, flare with no source, double limbs, hdr halo, oversaturation, composite edges, warped faces, video-game camera, camera equipment in view, guide lines, arrows, diagram labels, wrong perspective, inconsistent scale

## Focus, shutter and speed

Group rules. Palette: bright points placed in the blur, side light on particles. Staging: one thing sharp or frozen, everything else explains why. Details that prove it: sharp plane, streak length or frozen droplets that match the setting. Keep out: whole frame blurred, double faces, effect without a mover.

### Deep focus `deep-focus`
- Look: Everything from near to far is sharp
- Best for: staging, comedy, mystery
- Signature move: action in front and behind at the same time
- What makes it this style: foreground and distance both crisp
- Recipe: `cinema` (model). Story: `story`
- Negative: blurred background, whole frame blurred, double faces, effect without a mover, poster collage, random lens flare, modern props in period scenes, plastic faces, cluttered frame, drone or orbit in every shot, constant slow motion, camera equipment in view, guide lines, arrows, diagram labels, wrong perspective, inconsistent scale

### Shallow focus `shallow-focus`
- Look: Only one thin layer is sharp
- Best for: emotion, beauty
- Signature move: subject leans out of focus and back
- What makes it this style: eyes sharp, background soft discs
- Recipe: `cinema` (model). Story: `close`
- Negative: everything sharp, whole frame blurred, double faces, effect without a mover, poster collage, random lens flare, modern props in period scenes, plastic faces, cluttered frame, drone or orbit in every shot, constant slow motion, camera equipment in view, guide lines, arrows, diagram labels, wrong perspective, inconsistent scale

### Rack focus `rack-focus`
- Look: Focus shifts from one person to another inside one shot
- Best for: links, clues
- Signature move: sharpness leaves the near subject and lands on the far one
- What makes it this style: near blurred and far sharp, then swapped
- Recipe: `cinema` (model). Story: `reveal`
- Negative: both sharp, cut, whole frame blurred, double faces, effect without a mover, poster collage, random lens flare, modern props in period scenes, plastic faces, cluttered frame, drone or orbit in every shot, constant slow motion, camera equipment in view, guide lines, arrows, diagram labels, wrong perspective, inconsistent scale

### Pull focus follow `pull-focus-follow`
- Look: Focus travels with someone walking toward the lens
- Best for: entrances
- Signature move: subject stays sharp as they grow
- What makes it this style: three sizes, always sharp, background always soft
- Recipe: `cinema` (model). Story: `journey`
- Negative: subject drifting soft, whole frame blurred, double faces, effect without a mover, poster collage, random lens flare, modern props in period scenes, plastic faces, cluttered frame, drone or orbit in every shot, constant slow motion, camera equipment in view, guide lines, arrows, diagram labels, wrong perspective, inconsistent scale

### Out-of-focus reveal `out-of-focus-reveal`
- Look: A soft shape slowly becomes a person
- Best for: arrivals, dreams
- Signature move: begin as colour blobs, resolve on arrival
- What makes it this style: blurred, half, sharp in order
- Recipe: `cinema` (model). Story: `reveal`
- Negative: cut, fade, whole frame blurred, double faces, effect without a mover, poster collage, random lens flare, modern props in period scenes, plastic faces, cluttered frame, drone or orbit in every shot, constant slow motion, camera equipment in view, guide lines, arrows, diagram labels, wrong perspective, inconsistent scale

### Focus breathing pulse `focus-breathing-pulse`
- Look: The frame swells slightly as focus moves
- Best for: unease, music
- Signature move: soft swell in rhythm
- What makes it this style: tiny size change with focus change
- Recipe: `cinema` (model). Story: `loop`
- Negative: zoom, static, whole frame blurred, double faces, effect without a mover, poster collage, random lens flare, modern props in period scenes, plastic faces, cluttered frame, drone or orbit in every shot, constant slow motion, camera equipment in view, guide lines, arrows, diagram labels, wrong perspective, inconsistent scale

### Focus stack look `focus-stack-look`
- Look: Impossible sharpness on a tiny subject
- Best for: science, products
- Signature move: slow drift, no blur anywhere
- What makes it this style: tiny subject, all detail sharp
- Recipe: `macro` (model). Story: `object`
- Negative: shallow blur, whole frame blurred, double faces, effect without a mover, impossible liquid, melted tools, fused fingers, fake labels, floating parts, plastic look, plastic texture, all in focus, camera equipment in view, guide lines, arrows, diagram labels, wrong perspective, inconsistent scale

### Slow-shutter smear `slow-shutter-smear`
- Look: Long shutter turns movement into streaks
- Best for: parties, memory, chase
- Signature move: still things sharp, moving things smear
- What makes it this style: sideways trails on the mover only
- Recipe: `cinema` (model). Story: `music`
- Negative: whole frame blurred, double faces, effect without a mover, poster collage, random lens flare, modern props in period scenes, plastic faces, cluttered frame, drone or orbit in every shot, constant slow motion, camera equipment in view, guide lines, arrows, diagram labels, wrong perspective, inconsistent scale

### Staccato shutter `staccato-shutter`
- Look: Very short shutter makes movement crisp and jumpy
- Best for: battle, rain, action
- Signature move: every drop and crumb frozen between steps
- What makes it this style: sharp separated positions, flying droplets
- Recipe: `cinema` (model). Story: `witness`
- Negative: motion blur, whole frame blurred, double faces, effect without a mover, poster collage, random lens flare, modern props in period scenes, plastic faces, cluttered frame, drone or orbit in every shot, constant slow motion, camera equipment in view, guide lines, arrows, diagram labels, wrong perspective, inconsistent scale

### Slow motion `slow-motion`
- Look: Time is stretched so weight and detail can be seen
- Best for: sport, food, drama
- Signature move: impact, hang, fall
- What makes it this style: frozen droplets, cloth fold, sharp particles
- Recipe: `highspeed` (model). Story: `process`
- Negative: normal speed, whole frame blurred, double faces, effect without a mover, impossible liquid, melted tools, fused fingers, fake labels, floating parts, plastic look, morphing debris, reversed gravity, camera equipment in view, guide lines, arrows, diagram labels, wrong perspective, inconsistent scale

### Fast motion `fast-motion`
- Look: Time is compressed and people scurry
- Best for: comedy, routine
- Signature move: jerky speed, small held pauses
- What makes it this style: many positions, quick light change
- Recipe: `timelapse` (model). Story: `gag`
- Negative: slow smooth motion, whole frame blurred, double faces, effect without a mover, fake blur, double limbs, hdr halo, oversaturation, composite edges, subject teleporting, flicker, camera equipment in view, guide lines, arrows, diagram labels, wrong perspective, inconsistent scale

### Time-lapse camera `time-lapse-camera`
- Look: Hours pass in seconds from one fixed view
- Best for: cities, nature
- Signature move: shadows sweep, sky turns, lights switch on
- What makes it this style: same frame by day, dusk and night
- Recipe: `timelapse` (model). Story: `minute`
- Negative: moving frame, one time only, whole frame blurred, double faces, effect without a mover, fake blur, double limbs, hdr halo, oversaturation, composite edges, subject teleporting, flicker, camera equipment in view, guide lines, arrows, diagram labels, wrong perspective, inconsistent scale

### Hyperlapse walk `hyperlapse-walk`
- Look: A time-lapse that travels forward along a path
- Best for: cities, travel
- Signature move: landmark locked in the centre while the street rushes
- What makes it this style: fixed landmark, streaming edges
- Recipe: `timelapse` (model). Story: `journey`
- Negative: static frame, smooth video, whole frame blurred, double faces, effect without a mover, fake blur, double limbs, hdr halo, oversaturation, composite edges, subject teleporting, flicker, camera equipment in view, guide lines, arrows, diagram labels, wrong perspective, inconsistent scale

### Speed ramp `speed-ramp`
- Look: Normal time slides into slow motion and snaps back
- Best for: sport, dance
- Signature move: fast in, hang at the peak, fast out
- What makes it this style: smeared approach, crisp peak, smeared exit
- Recipe: `highspeed` (model). Story: `beatcut`
- Negative: constant speed, whole frame blurred, double faces, effect without a mover, impossible liquid, melted tools, fused fingers, fake labels, floating parts, plastic look, morphing debris, reversed gravity, camera equipment in view, guide lines, arrows, diagram labels, wrong perspective, inconsistent scale

### Step-printed motion `step-printed-motion`
- Look: Frames are repeated so movement drags and echoes
- Best for: night, longing
- Signature move: every move leaves stepped ghosts
- What makes it this style: three or four stacked ghosts, smeared light
- Recipe: `cinema` (model). Story: `music`
- Negative: smooth motion, whole frame blurred, double faces, effect without a mover, poster collage, random lens flare, modern props in period scenes, plastic faces, cluttered frame, drone or orbit in every shot, constant slow motion, camera equipment in view, guide lines, arrows, diagram labels, wrong perspective, inconsistent scale

### Reverse motion `reverse-motion`
- Look: The action runs backwards
- Best for: magic, mystery
- Signature move: pieces gather, steps undo
- What makes it this style: fragments flying toward the hand, arrows of motion inward
- Recipe: `cinema` (model). Story: `gag`
- Negative: normal fall, whole frame blurred, double faces, effect without a mover, poster collage, random lens flare, modern props in period scenes, plastic faces, cluttered frame, drone or orbit in every shot, constant slow motion, camera equipment in view, guide lines, diagram labels, wrong perspective, inconsistent scale

### Freeze camera move `freeze-camera-move`
- Look: Time stops while the camera keeps moving
- Best for: action, explainers
- Signature move: drops hang, viewpoint slides
- What makes it this style: suspended particles from shifting angles
- Recipe: `highspeed` (model). Story: `reveal`
- Negative: moving subject, whole frame blurred, double faces, effect without a mover, impossible liquid, melted tools, fused fingers, fake labels, floating parts, plastic look, morphing debris, reversed gravity, camera equipment in view, guide lines, arrows, diagram labels, wrong perspective, inconsistent scale

### Silhouette exposure `silhouette-exposure`
- Look: The camera exposes for the sky and the person goes black
- Light: Key and contrast
- Best for: endings, mystery
- Signature move: the outline alone acts
- What makes it this style: pure dark shape, bright sky, readable pose
- Recipe: `cinema` (model). Story: `story`
- Negative: face detail, grey shape, whole frame blurred, double faces, effect without a mover, poster collage, random lens flare, modern props in period scenes, plastic faces, cluttered frame, drone or orbit in every shot, constant slow motion, camera equipment in view, guide lines, arrows, diagram labels, wrong perspective, inconsistent scale

### Whip-focus montage hit `whip-focus-montage-hit`
- Look: Quick focus hits on objects in a rhythm
- Best for: products, cooking
- Signature move: snap soft to sharp on each beat
- What makes it this style: one sharp object, others soft, strong order
- Recipe: `macro` (model). Story: `beatcut`
- Negative: slow drift, whole frame blurred, double faces, effect without a mover, impossible liquid, melted tools, fused fingers, fake labels, floating parts, plastic look, plastic texture, all in focus, camera equipment in view, guide lines, arrows, diagram labels, wrong perspective, inconsistent scale

## Composition

Group rules. Palette: tone and colour lead the eye before detail does. Staging: the named geometry is visible at thumbnail size. Details that prove it: lines, gaps and masses in the exact arrangement named. Keep out: drawn guide lines in the final picture, clutter, accidental tangents.

### Rule of thirds `rule-of-thirds`
- Look: The subject sits on a third line, not the centre
- Best for: any scene
- Signature move: subject moves from one crossing to another
- What makes it this style: eyes on an upper crossing, horizon on a third
- Recipe: `cinema` (model). Story: `story`
- Negative: dead-centre subject, drawn guide lines in the final picture, clutter, accidental tangents, poster collage, random lens flare, modern props in period scenes, plastic faces, cluttered frame, drone or orbit in every shot, constant slow motion, camera equipment in view, guide lines, arrows, diagram labels, wrong perspective, inconsistent scale

### Centre framing `centre-framing`
- Look: The subject stands exactly in the middle with equal sides
- Best for: comedy, ritual, power
- Signature move: move straight toward or away on the axis
- What makes it this style: mirror balance left and right
- Recipe: `symmetry` (model). Story: `story`
- Negative: off-axis camera, drawn guide lines in the final picture, clutter, accidental tangents, poster collage, random lens flare, modern props in period scenes, plastic faces, cluttered frame, handheld, off-centre framing, camera equipment in view, guide lines, arrows, diagram labels, wrong perspective, inconsistent scale

### One-point perspective `one-point-perspective`
- Look: All lines run to one point behind the subject
- Best for: corridors, streets
- Signature move: travel straight down the axis
- What makes it this style: converging roofs and kerbs, central vanishing point
- Recipe: `symmetry` (model). Story: `story`
- Negative: two-point corner view, drawn guide lines in the final picture, clutter, accidental tangents, poster collage, random lens flare, modern props in period scenes, plastic faces, cluttered frame, handheld, off-centre framing, camera equipment in view, guide lines, arrows, diagram labels, wrong perspective, inconsistent scale

### Two-point perspective `two-point-perspective`
- Look: A corner faces us and lines run away to both sides
- Best for: buildings, rooms
- Signature move: slide past the corner
- What makes it this style: vertical edge forward, two vanishing sides
- Recipe: `building` (model). Story: `tour`
- Negative: flat front, drawn guide lines in the final picture, clutter, accidental tangents, extra floors, repeated broken windows, leaning walls, mixed periods, empty game render, drone angle unless needed, impossible flying through walls, changing columns, camera equipment in view, guide lines, arrows, diagram labels, wrong perspective, inconsistent scale

### Leading lines `leading-lines`
- Look: Edges in the place carry the eye to the subject
- Best for: streets, journeys
- Signature move: eye runs along the line and lands
- What makes it this style: kerb, rail or road points to the subject
- Recipe: `cinema` (model). Story: `journey`
- Negative: lines pointing away, drawn guide lines in the final picture, clutter, accidental tangents, poster collage, random lens flare, modern props in period scenes, plastic faces, cluttered frame, drone or orbit in every shot, constant slow motion, camera equipment in view, guide lines, arrows, diagram labels, wrong perspective, inconsistent scale

### Diagonal composition `diagonal-composition`
- Look: A strong slant gives the frame energy
- Best for: action, tension
- Signature move: action runs along the diagonal
- What makes it this style: one corner-to-corner line, balanced weight
- Recipe: `cinema` (model). Story: `story`
- Negative: level bands, drawn guide lines in the final picture, clutter, accidental tangents, poster collage, random lens flare, modern props in period scenes, plastic faces, cluttered frame, drone or orbit in every shot, constant slow motion, camera equipment in view, guide lines, arrows, diagram labels, wrong perspective, inconsistent scale

### Triangle composition `triangle-composition`
- Look: Three points build a stable shape
- Best for: groups, portraits
- Signature move: the top point changes owner
- What makes it this style: three heads or objects in a clear triangle
- Recipe: `cinema` (model). Story: `debate`
- Negative: straight row, drawn guide lines in the final picture, clutter, accidental tangents, poster collage, random lens flare, modern props in period scenes, plastic faces, cluttered frame, drone or orbit in every shot, constant slow motion, camera equipment in view, guide lines, arrows, diagram labels, wrong perspective, inconsistent scale

### Golden spiral `golden-spiral`
- Look: The eye curls through the frame to one small point
- Best for: landscape, beauty
- Signature move: movement follows the curve inward
- What makes it this style: large sweep into a tight focal point
- Recipe: `cinema` (model). Story: `reveal`
- Negative: centre stack, drawn guide lines in the final picture, clutter, accidental tangents, poster collage, random lens flare, modern props in period scenes, plastic faces, cluttered frame, drone or orbit in every shot, constant slow motion, camera equipment in view, guide lines, arrows, diagram labels, wrong perspective, inconsistent scale

### Frame within a frame `frame-within-a-frame`
- Look: A door, window or gap frames the subject again
- Best for: secrets, entrapment
- Signature move: someone enters the inner frame
- What makes it this style: dark border, lit inner picture
- Recipe: `cinema` (model). Story: `observe`
- Negative: no border, drawn guide lines in the final picture, clutter, accidental tangents, poster collage, random lens flare, modern props in period scenes, plastic faces, cluttered frame, drone or orbit in every shot, constant slow motion, camera equipment in view, guide lines, arrows, diagram labels, wrong perspective, inconsistent scale

### Negative space `negative-space`
- Look: Most of the frame is empty on purpose
- Best for: loneliness, titles
- Signature move: small subject waits, emptiness presses
- What makes it this style: one small subject, large calm field
- Recipe: `cinema` (model). Story: `story`
- Negative: clutter, centred close-up, drawn guide lines in the final picture, accidental tangents, poster collage, random lens flare, modern props in period scenes, plastic faces, cluttered frame, drone or orbit in every shot, constant slow motion, camera equipment in view, guide lines, arrows, diagram labels, wrong perspective, inconsistent scale

### Lead room `lead-room`
- Look: Space is left in front of the look or the movement
- Best for: walking, interviews
- Signature move: subject moves into the open side
- What makes it this style: more space ahead than behind
- Recipe: `cinema` (model). Story: `journey`
- Negative: nose against the edge, drawn guide lines in the final picture, clutter, accidental tangents, poster collage, random lens flare, modern props in period scenes, plastic faces, cluttered frame, drone or orbit in every shot, constant slow motion, camera equipment in view, guide lines, arrows, diagram labels, wrong perspective, inconsistent scale

### Short-sided framing `short-sided-framing`
- Look: The space is left behind the person, not in front
- Best for: conflict, unease
- Signature move: look presses into the edge
- What makes it this style: face near the edge it looks toward
- Recipe: `cinema` (model). Story: `dread`
- Negative: lead room, drawn guide lines in the final picture, clutter, accidental tangents, poster collage, random lens flare, modern props in period scenes, plastic faces, cluttered frame, drone or orbit in every shot, constant slow motion, camera equipment in view, guide lines, arrows, diagram labels, wrong perspective, inconsistent scale

### Headroom crush `headroom-crush`
- Look: Too much empty space above presses the person down
- Best for: alienation
- Signature move: person stays low, emptiness above holds
- What makes it this style: head in the lower third, blank above
- Recipe: `cinema` (model). Story: `dread`
- Negative: tight headroom, drawn guide lines in the final picture, clutter, accidental tangents, poster collage, random lens flare, modern props in period scenes, plastic faces, cluttered frame, drone or orbit in every shot, constant slow motion, camera equipment in view, guide lines, arrows, diagram labels, wrong perspective, inconsistent scale

### Layered depth `layered-depth`
- Look: Foreground, middle and background all carry a piece of the story
- Best for: staging, mystery
- Signature move: each layer acts in turn
- What makes it this style: three readable layers, overlap, size change
- Recipe: `cinema` (model). Story: `story`
- Negative: flat single layer, drawn guide lines in the final picture, clutter, accidental tangents, poster collage, random lens flare, modern props in period scenes, plastic faces, cluttered frame, drone or orbit in every shot, constant slow motion, camera equipment in view, guide lines, arrows, diagram labels, wrong perspective, inconsistent scale

### Foreground framing `foreground-framing`
- Look: A soft near object adds depth and hides part of the scene
- Best for: beauty, spying
- Signature move: slide until it clears
- What makes it this style: blurred near edge, sharp middle
- Recipe: `cinema` (model). Story: `observe`
- Negative: everything at one distance, drawn guide lines in the final picture, clutter, accidental tangents, poster collage, random lens flare, modern props in period scenes, plastic faces, cluttered frame, drone or orbit in every shot, constant slow motion, camera equipment in view, guide lines, arrows, diagram labels, wrong perspective, inconsistent scale

### Flat planimetric frame `flat-planimetric-frame`
- Look: The camera faces the wall square-on like a stage
- Best for: deadpan, storybook
- Signature move: people move left and right only
- What makes it this style: parallel planes, no diagonals, even spacing
- Recipe: `symmetry` (model). Story: `comedy`
- Negative: angled walls, drawn guide lines in the final picture, clutter, accidental tangents, poster collage, random lens flare, modern props in period scenes, plastic faces, cluttered frame, handheld, off-centre framing, camera equipment in view, guide lines, arrows, diagram labels, wrong perspective, inconsistent scale

### Repetition and break `repetition-and-break`
- Look: A pattern repeats and one thing breaks it
- Best for: comedy, ideas
- Signature move: hold the pattern, then the odd one moves
- What makes it this style: regular row, one different colour
- Recipe: `cinema` (model). Story: `reveal`
- Negative: random crowd, drawn guide lines in the final picture, clutter, accidental tangents, poster collage, random lens flare, modern props in period scenes, plastic faces, cluttered frame, drone or orbit in every shot, constant slow motion, camera equipment in view, guide lines, arrows, diagram labels, wrong perspective, inconsistent scale

### Scale contrast `scale-contrast`
- Look: Something huge beside something tiny
- Best for: awe, danger
- Signature move: small thing moves, big thing does not
- What makes it this style: clear size gap, shared ground
- Recipe: `cinema` (model). Story: `scale`
- Negative: equal sizes, drawn guide lines in the final picture, clutter, accidental tangents, poster collage, random lens flare, modern props in period scenes, plastic faces, cluttered frame, drone or orbit in every shot, constant slow motion, camera equipment in view, guide lines, arrows, diagram labels, wrong perspective, inconsistent scale

### Reflection shot `reflection-shot`
- Look: The scene is seen in water, glass or a mirror
- Best for: identity, night
- Signature move: ripple breaks the reflected person
- What makes it this style: mirrored picture as the main subject
- Recipe: `cinema` (model). Story: `reveal`
- Negative: direct view only, drawn guide lines in the final picture, clutter, accidental tangents, poster collage, random lens flare, modern props in period scenes, plastic faces, cluttered frame, drone or orbit in every shot, constant slow motion, camera equipment in view, guide lines, arrows, diagram labels, wrong perspective, inconsistent scale

### Shadow composition `shadow-composition`
- Look: The shadow tells the story instead of the body
- Light: Shadows and cut light
- Best for: noir, horror
- Signature move: shadow arrives before the person
- What makes it this style: long clear shadow shape, body cropped
- Recipe: `noirfilm` (model). Story: `dread`
- Negative: soft shapeless shadow, drawn guide lines in the final picture, clutter, accidental tangents, poster collage, random lens flare, modern props in period scenes, plastic faces, cluttered frame, flat light, bright colour, camera equipment in view, guide lines, arrows, diagram labels, wrong perspective, inconsistent scale

### Low horizon frame `low-horizon-frame`
- Look: The horizon sits near the bottom and sky dominates
- Best for: freedom, weather
- Signature move: clouds or light move above a small world
- What makes it this style: four fifths sky, small ground
- Recipe: `cinema` (model). Story: `story`
- Negative: middle horizon, drawn guide lines in the final picture, clutter, accidental tangents, poster collage, random lens flare, modern props in period scenes, plastic faces, cluttered frame, drone or orbit in every shot, constant slow motion, camera equipment in view, guide lines, arrows, diagram labels, wrong perspective, inconsistent scale

### High horizon frame `high-horizon-frame`
- Look: The horizon sits near the top and ground dominates
- Best for: burden, journeys
- Signature move: figure struggles across ground
- What makes it this style: four fifths ground, thin sky
- Recipe: `cinema` (model). Story: `story`
- Negative: middle horizon, drawn guide lines in the final picture, clutter, accidental tangents, poster collage, random lens flare, modern props in period scenes, plastic faces, cluttered frame, drone or orbit in every shot, constant slow motion, camera equipment in view, guide lines, arrows, diagram labels, wrong perspective, inconsistent scale

### Open frame `open-frame`
- Look: Things are cut by the edges so the world feels larger
- Best for: realism
- Signature move: people enter and leave the sides
- What makes it this style: figures cropped at edges, unbalanced
- Recipe: `handheld` (model). Story: `observe`
- Negative: neat closed arrangement, drawn guide lines in the final picture, clutter, accidental tangents, posing, beauty retouching, cinematic orange and teal, duplicate people, perfect set, deformed hands, smooth gimbal, beauty light, camera equipment in view, guide lines, arrows, diagram labels, wrong perspective, inconsistent scale

### Closed frame `closed-frame`
- Look: Everything is contained and arranged inside the edges
- Best for: control, fate
- Signature move: nothing crosses the border
- What makes it this style: full objects, strong border shapes
- Recipe: `symmetry` (model). Story: `story`
- Negative: cropped bodies, drawn guide lines in the final picture, clutter, accidental tangents, poster collage, random lens flare, modern props in period scenes, plastic faces, cluttered frame, handheld, off-centre framing, camera equipment in view, guide lines, arrows, diagram labels, wrong perspective, inconsistent scale

## Point of view and device

Group rules. Palette: the exposure, colour and noise that device would give. Staging: the device edge, height and distance are part of the picture. Details that prove it: mask, distortion, stamp or hand that proves who is looking. Keep out: cinema polish, wrong height, readable private data, real logos.

### Point-of-view shot `point-of-view-shot`
- Look: We see exactly what the character sees
- Best for: horror, games, empathy
- Signature move: look, blink, look again
- What makes it this style: hands or brim at the edge, eye-height movement
- Recipe: `handheld` (model). Story: `pov`
- Negative: character's face, floating view, cinema polish, wrong height, readable private data, real logos, posing, beauty retouching, cinematic orange and teal, duplicate people, perfect set, deformed hands, smooth gimbal, beauty light, camera equipment in view, guide lines, arrows, diagram labels, wrong perspective, inconsistent scale

### Over-the-hood game camera `over-the-hood-game-camera`
- Look: A third-person game view locked behind the hero
- Best for: game styles, vlogs
- Signature move: camera swings behind on each turn
- What makes it this style: hero's back low in frame, path ahead
- Recipe: `gameplay` (model). Story: `journey`
- Negative: front view, cinema polish, wrong height, readable private data, real logos, film poster, real game character, nonsense hud, mixed resolutions, unreadable numbers, film camera, real game assets, camera equipment in view, guide lines, arrows, diagram labels, wrong perspective, inconsistent scale

### Keyhole shot `keyhole-shot`
- Look: We see through a small dark shape
- Best for: secrets
- Signature move: eye shifts, edge hides part
- What makes it this style: black keyhole edge, small lit scene
- Recipe: `cinema` (model). Story: `observe`
- Negative: full frame scene, cinema polish, wrong height, readable private data, real logos, poster collage, random lens flare, modern props in period scenes, plastic faces, cluttered frame, drone or orbit in every shot, constant slow motion, camera equipment in view, guide lines, arrows, diagram labels, wrong perspective, inconsistent scale

### Binocular view `binocular-view`
- Look: Two joined circles with a far, flat picture
- Best for: spying, war
- Signature move: wobble, refocus, find
- What makes it this style: double-circle mask, long-lens flatness
- Recipe: `cinema` (model). Story: `observe`
- Negative: wide view, cinema polish, wrong height, readable private data, real logos, poster collage, random lens flare, modern props in period scenes, plastic faces, cluttered frame, drone or orbit in every shot, constant slow motion, camera equipment in view, guide lines, arrows, diagram labels, wrong perspective, inconsistent scale

### Rifle-scope style view `rifle-scope-style-view`
- Look: A round sight with a thin cross, used as observation
- Best for: thriller
- Signature move: drift and steady breathing
- What makes it this style: single circle, thin marks, far figure
- Recipe: `cinema` (model). Story: `observe`
- Negative: real weapon detail, cinema polish, wrong height, readable private data, real logos, poster collage, random lens flare, modern props in period scenes, plastic faces, cluttered frame, drone or orbit in every shot, constant slow motion, camera equipment in view, guide lines, arrows, diagram labels, wrong perspective, inconsistent scale

### Dashcam `dashcam`
- Look: A fixed camera behind a windscreen records the road
- Best for: true events
- Signature move: steady road, sudden event
- What makes it this style: bonnet edge, wide lens, time stamp
- Recipe: `sensor` (code). Story: `witness`
- Negative: cinematic angle, cinema polish, wrong height, readable private data, real logos, random rainbow, decorative glow, ordinary photo with a tint, film grain on clean data, camera equipment in view, guide lines, arrows, diagram labels, wrong perspective, inconsistent scale

### Action-cam chest mount `action-cam-chest-mount`
- Look: A wide camera on the chest shows hands and path
- Best for: sport, jobs
- Signature move: arms swing into frame each step
- What makes it this style: stretched wide view, both hands
- Recipe: `phone` (model). Story: `pov`
- Negative: face view, cinema polish, wrong height, readable private data, real logos, posing, beauty retouching, cinematic orange and teal, duplicate people, perfect set, deformed hands, cinema lighting, 16:9 bars, camera equipment in view, guide lines, arrows, diagram labels, wrong perspective, inconsistent scale

### Helmet camera `helmet-camera`
- Look: A head-mounted wide view that turns with every look
- Best for: rescue, sport
- Signature move: quick head turns, tilt with the body
- What makes it this style: brim edge, tilted horizon
- Recipe: `phone` (model). Story: `pov`
- Negative: smooth level move, cinema polish, wrong height, readable private data, real logos, posing, beauty retouching, cinematic orange and teal, duplicate people, perfect set, deformed hands, cinema lighting, 16:9 bars, camera equipment in view, guide lines, arrows, diagram labels, wrong perspective, inconsistent scale

### Selfie-stick shot `selfie-stick-shot`
- Look: A wide arm's-length view with the face near and place behind
- Best for: travel, vlogs
- Signature move: turn on the spot, place spins behind
- What makes it this style: large near face, extended arm, wide place
- Recipe: `phone` (model). Story: `tour`
- Negative: hidden arm, flat lens, cinema polish, wrong height, readable private data, real logos, posing, beauty retouching, cinematic orange and teal, duplicate people, perfect set, deformed hands, cinema lighting, 16:9 bars, camera equipment in view, guide lines, arrows, diagram labels, wrong perspective, inconsistent scale

### Webcam shot `webcam-shot`
- Look: A fixed small camera just above the screen
- Best for: calls, streams
- Signature move: stillness, sudden lean in
- What makes it this style: slightly high angle, soft detail, screen light
- Recipe: `phone` (model). Story: `interview`
- Negative: cinema depth, cinema polish, wrong height, readable private data, real logos, posing, beauty retouching, cinematic orange and teal, duplicate people, perfect set, deformed hands, cinema lighting, 16:9 bars, camera equipment in view, guide lines, arrows, diagram labels, wrong perspective, inconsistent scale

### Phone vertical shot `phone-vertical-shot`
- Look: Tall frame held in one hand
- Best for: social video
- Signature move: quick tilt to the thing
- What makes it this style: tall picture, person full height, casual level
- Recipe: `phone` (model). Story: `witness`
- Negative: wide frame, dolly, cinema polish, wrong height, readable private data, real logos, posing, beauty retouching, cinematic orange and teal, duplicate people, perfect set, deformed hands, cinema lighting, 16:9 bars, camera equipment in view, guide lines, arrows, diagram labels, wrong perspective, inconsistent scale

### Camcorder zoom `camcorder-zoom`
- Look: Home-video zooming that hunts for the subject
- Best for: memory, found footage
- Signature move: zoom, miss, refocus
- What makes it this style: soft video, date stamp, off centre
- Recipe: `phone` (model). Story: `witness`
- Negative: film grade, cinema polish, wrong height, readable private data, real logos, posing, beauty retouching, cinematic orange and teal, duplicate people, perfect set, deformed hands, cinema lighting, 16:9 bars, camera equipment in view, guide lines, arrows, diagram labels, wrong perspective, inconsistent scale

### Night-vision view `night-vision-view`
- Look: Green amplified picture with glow and noise
- Best for: night, horror
- Signature move: eyes shine, noise crawls
- What makes it this style: single green channel, blown lamps, grain
- Recipe: `sensor` (code). Story: `witness`
- Negative: normal colour, cinema polish, wrong height, readable private data, real logos, random rainbow, decorative glow, ordinary photo with a tint, film grain on clean data, camera equipment in view, guide lines, arrows, diagram labels, wrong perspective, inconsistent scale

### Drone operator screen `drone-operator-screen`
- Look: An aerial view with simple flight marks
- Best for: explainers, thriller
- Signature move: height and heading change
- What makes it this style: top view, thin marks, centred target
- Recipe: `sensor` (code). Story: `observe`
- Negative: real military logo, cinema polish, wrong height, readable private data, real logos, random rainbow, decorative glow, ordinary photo with a tint, film grain on clean data, camera equipment in view, guide lines, arrows, diagram labels, wrong perspective, inconsistent scale

### Periscope view `periscope-view`
- Look: A narrow round view just above water
- Best for: sea stories
- Signature move: slow rotation, water laps the glass
- What makes it this style: circle mask, waterline, far shore
- Recipe: `cinema` (model). Story: `observe`
- Negative: full frame, cinema polish, wrong height, readable private data, real logos, poster collage, random lens flare, modern props in period scenes, plastic faces, cluttered frame, drone or orbit in every shot, constant slow motion, camera equipment in view, guide lines, arrows, diagram labels, wrong perspective, inconsistent scale

### Underwater half shot `underwater-half-shot`
- Look: The waterline cuts the frame between two worlds
- Best for: sea, travel
- Signature move: line rises and falls
- What makes it this style: curved waterline, air above, blue below
- Recipe: `cinema` (model). Story: `scale`
- Negative: all above or all below, cinema polish, wrong height, readable private data, real logos, poster collage, random lens flare, modern props in period scenes, plastic faces, cluttered frame, drone or orbit in every shot, constant slow motion, camera equipment in view, guide lines, arrows, diagram labels, wrong perspective, inconsistent scale

### Little-planet 360 `little-planet-360`
- Look: A full sphere is wrapped into a tiny round world
- Best for: travel, transitions
- Signature move: planet rotates and unwraps
- What makes it this style: ground as a ball, houses pointing outward
- Recipe: `phone` (model). Story: `loop`
- Negative: flat panorama, cinema polish, wrong height, readable private data, real logos, posing, beauty retouching, cinematic orange and teal, duplicate people, perfect set, deformed hands, cinema lighting, 16:9 bars, camera equipment in view, guide lines, arrows, diagram labels, wrong perspective, inconsistent scale

### Mirror-selfie shot `mirror-selfie-shot`
- Look: The person and the recording device appear in a mirror
- Best for: fashion, gym
- Signature move: turn and show
- What makes it this style: phone hides part of face, mirror edge
- Recipe: `phone` (model). Story: `lookbook`
- Negative: camera crew, cinema polish, wrong height, readable private data, real logos, posing, beauty retouching, cinematic orange and teal, duplicate people, perfect set, deformed hands, cinema lighting, 16:9 bars, camera equipment in view, guide lines, arrows, diagram labels, wrong perspective, inconsistent scale

### Hidden camera `hidden-camera`
- Look: A concealed low-quality view from a bad place
- Best for: pranks, reports
- Signature move: nothing moves but the people
- What makes it this style: blocked corner, odd height, poor exposure
- Recipe: `sensor` (code). Story: `witness`
- Negative: perfect framing, cinema polish, wrong height, readable private data, real logos, random rainbow, decorative glow, ordinary photo with a tint, film grain on clean data, camera equipment in view, guide lines, arrows, diagram labels, wrong perspective, inconsistent scale

### Eye-of-the-object shot `eye-of-the-object-shot`
- Look: The camera sits inside a fridge, box or bag looking out
- Best for: comedy, crime
- Signature move: lid opens, light floods, face looks in
- What makes it this style: dark edges, face leaning over the opening
- Recipe: `cinema` (model). Story: `gag`
- Negative: outside view, cinema polish, wrong height, readable private data, real logos, poster collage, random lens flare, modern props in period scenes, plastic faces, cluttered frame, drone or orbit in every shot, constant slow motion, camera equipment in view, guide lines, arrows, diagram labels, wrong perspective, inconsistent scale

## Shape of frame

Group rules. Palette: one scene graded the same in every shape. Staging: blocking uses the height or width the shape gives. Details that prove it: exact picture ratio with clean bars. Keep out: stretched picture, guessed ratio, important things under bars.

### Academy 4:3 frame `academy-4-3-frame`
- Look: A nearly square frame made for faces
- Best for: period, intimacy
- Signature move: people stack vertically
- What makes it this style: 4:3 picture, side bars
- Recipe: `cinema` (model). Story: `story`
- Negative: wide composition, stretched picture, guessed ratio, important things under bars, poster collage, random lens flare, modern props in period scenes, plastic faces, cluttered frame, drone or orbit in every shot, constant slow motion, camera equipment in view, guide lines, arrows, diagram labels, wrong perspective, inconsistent scale

### Widescreen 1.85 frame `widescreen-1-85-frame`
- Look: The modern standard cinema frame
- Best for: drama, comedy
- Signature move: natural blocking across
- What makes it this style: slim top and bottom bars
- Recipe: `cinema` (model). Story: `story`
- Negative: extreme bars, stretched picture, guessed ratio, important things under bars, poster collage, random lens flare, modern props in period scenes, plastic faces, cluttered frame, drone or orbit in every shot, constant slow motion, camera equipment in view, guide lines, arrows, diagram labels, wrong perspective, inconsistent scale

### Scope 2.39 frame `scope-2-39-frame`
- Look: A very wide frame for distance and groups
- Best for: epics
- Signature move: action crosses the width
- What makes it this style: thick bars, wide spread
- Recipe: `cinema` (model). Story: `story`
- Negative: tall composition, stretched picture, guessed ratio, important things under bars, poster collage, random lens flare, modern props in period scenes, plastic faces, cluttered frame, drone or orbit in every shot, constant slow motion, camera equipment in view, guide lines, arrows, diagram labels, wrong perspective, inconsistent scale

### Tall IMAX frame `tall-imax-frame`
- Look: An almost square giant frame filled with height
- Best for: awe, space
- Signature move: eye travels up
- What makes it this style: tall picture, huge vertical space
- Recipe: `cinema` (model). Story: `scale`
- Negative: thin strip, stretched picture, guessed ratio, important things under bars, poster collage, random lens flare, modern props in period scenes, plastic faces, cluttered frame, drone or orbit in every shot, constant slow motion, camera equipment in view, guide lines, arrows, diagram labels, wrong perspective, inconsistent scale

### Vertical 9:16 frame `vertical-9-16-frame`
- Look: A full phone frame with the person stacked over the place
- Best for: Shorts, Reels, TikTok
- Signature move: move in depth, not sideways
- What makes it this style: safe space top and bottom, one subject
- Recipe: `phone` (model). Story: `story`
- Negative: wide action, stretched picture, guessed ratio, important things under bars, posing, beauty retouching, cinematic orange and teal, duplicate people, perfect set, deformed hands, cinema lighting, 16:9 bars, camera equipment in view, guide lines, arrows, diagram labels, wrong perspective, inconsistent scale

### Square 1:1 frame `square-1-1-frame`
- Look: Equal sides, calm and graphic
- Best for: feeds, portraits
- Signature move: subject stays centred
- What makes it this style: square picture, strong centre
- Recipe: `photolive` (model). Story: `story`
- Negative: wide bars, stretched picture, guessed ratio, important things under bars, fake blur, double limbs, hdr halo, oversaturation, composite edges, warped faces, video-game camera, camera equipment in view, guide lines, arrows, diagram labels, wrong perspective, inconsistent scale

### Changing aspect ratio `changing-aspect-ratio`
- Look: The frame opens or closes as the story changes
- Best for: dreams, liberation
- Signature move: bars slide away on the turn
- What makes it this style: narrow frame beside wide frame of same scene
- Recipe: `cinema` (model). Story: `reveal`
- Negative: random crop, stretched picture, guessed ratio, important things under bars, poster collage, random lens flare, modern props in period scenes, plastic faces, cluttered frame, drone or orbit in every shot, constant slow motion, camera equipment in view, guide lines, arrows, diagram labels, wrong perspective, inconsistent scale

### Triptych screen `triptych-screen`
- Look: Three frames side by side act as one
- Best for: epics, installations
- Signature move: action passes from panel to panel
- What makes it this style: three linked views, shared horizon
- Recipe: `cinema` (model). Story: `story`
- Negative: unrelated pictures, stretched picture, guessed ratio, important things under bars, poster collage, random lens flare, modern props in period scenes, plastic faces, cluttered frame, drone or orbit in every shot, constant slow motion, camera equipment in view, guide lines, arrows, diagram labels, wrong perspective, inconsistent scale

### Iris shot `iris-shot`
- Look: A black circle closes in on or opens from a detail
- Best for: silent comedy, endings
- Signature move: circle tightens, holds, closes
- What makes it this style: round black mask, centred detail
- Recipe: `silentfilm` (model). Story: `reveal`
- Negative: fade, stretched picture, guessed ratio, important things under bars, poster collage, random lens flare, modern props in period scenes, plastic faces, cluttered frame, dialogue, modern lenses, camera equipment in view, guide lines, arrows, diagram labels, wrong perspective, inconsistent scale

## Coverage and blocking

Group rules. Palette: one scene light across all angles. Staging: people are placed so the cut or the move is clear without words. Details that prove it: screen direction, eye line and positions that match between views. Keep out: swapped clothes, jumped positions, unclear axis.

### Master shot `master-shot`
- Look: One wide take that holds the whole scene
- Best for: dialogue scenes
- Signature move: everyone enters, plays and leaves in view
- What makes it this style: all people and exits visible
- Recipe: `cinema` (model). Story: `scene`
- Negative: close face, swapped clothes, jumped positions, unclear axis, poster collage, random lens flare, modern props in period scenes, plastic faces, cluttered frame, drone or orbit in every shot, constant slow motion, camera equipment in view, guide lines, arrows, diagram labels, wrong perspective, inconsistent scale

### Shot-reverse-shot `shot-reverse-shot`
- Look: Two matched angles answer each other
- Best for: dialogue
- Signature move: cut on the look, sizes match
- What makes it this style: two opposite singles, meeting eye lines
- Recipe: `cinema` (model). Story: `interview`
- Negative: same screen side, swapped clothes, jumped positions, unclear axis, poster collage, random lens flare, modern props in period scenes, plastic faces, cluttered frame, drone or orbit in every shot, constant slow motion, camera equipment in view, guide lines, arrows, diagram labels, wrong perspective, inconsistent scale

### Single-take blocking `single-take-blocking`
- Look: Actors move so one camera gets every size
- Best for: drama
- Signature move: wide becomes close because the actor walks in
- What makes it this style: three sizes in one frame path
- Recipe: `cinema` (model). Story: `scene`
- Negative: cuts, swapped clothes, jumped positions, unclear axis, poster collage, random lens flare, modern props in period scenes, plastic faces, cluttered frame, drone or orbit in every shot, constant slow motion, camera equipment in view, guide lines, arrows, diagram labels, wrong perspective, inconsistent scale

### Lateral staging `lateral-staging`
- Look: Actors are spread across the frame like a frieze
- Best for: deadpan, theatre
- Signature move: one crosses behind another
- What makes it this style: even spacing side to side, shared plane
- Recipe: `symmetry` (model). Story: `debate`
- Negative: depth stacking, swapped clothes, jumped positions, unclear axis, poster collage, random lens flare, modern props in period scenes, plastic faces, cluttered frame, handheld, off-centre framing, camera equipment in view, guide lines, arrows, diagram labels, wrong perspective, inconsistent scale

### Deep staging `deep-staging`
- Look: Actors are placed near and far in one view
- Best for: mystery, power
- Signature move: near person listens while far one acts
- What makes it this style: large near head, small far figure, both readable
- Recipe: `cinema` (model). Story: `debate`
- Negative: flat line, swapped clothes, jumped positions, unclear axis, poster collage, random lens flare, modern props in period scenes, plastic faces, cluttered frame, drone or orbit in every shot, constant slow motion, camera equipment in view, guide lines, arrows, diagram labels, wrong perspective, inconsistent scale

### Crossing the line `crossing-the-line`
- Look: The camera jumps to the far side and left becomes right
- Best for: confusion, change
- Signature move: screen direction flips on the cut
- What makes it this style: same two people swapped sides
- Recipe: `cinema` (model). Story: `dread`
- Negative: matched direction, swapped clothes, jumped positions, unclear axis, poster collage, random lens flare, modern props in period scenes, plastic faces, cluttered frame, drone or orbit in every shot, constant slow motion, camera equipment in view, guide lines, arrows, diagram labels, wrong perspective, inconsistent scale

### Eyeline match `eyeline-match`
- Look: A look, then the thing looked at
- Best for: suspense
- Signature move: look off, cut, see
- What makes it this style: face looking one way, object placed opposite
- Recipe: `cinema` (model). Story: `reveal`
- Negative: unrelated angle, swapped clothes, jumped positions, unclear axis, poster collage, random lens flare, modern props in period scenes, plastic faces, cluttered frame, drone or orbit in every shot, constant slow motion, camera equipment in view, guide lines, arrows, diagram labels, wrong perspective, inconsistent scale

### Entrance framing `entrance-framing`
- Look: An empty frame waits for someone to step in
- Best for: introductions
- Signature move: hold empty, figure enters on one side
- What makes it this style: unbalanced empty space, then filled
- Recipe: `cinema` (model). Story: `reveal`
- Negative: subject already there, swapped clothes, jumped positions, unclear axis, poster collage, random lens flare, modern props in period scenes, plastic faces, cluttered frame, drone or orbit in every shot, constant slow motion, camera equipment in view, guide lines, arrows, diagram labels, wrong perspective, inconsistent scale

### Exit framing `exit-framing`
- Look: The person leaves and the camera stays
- Best for: endings, loss
- Signature move: hold the empty place after they go
- What makes it this style: figure half out of frame, place remains
- Recipe: `cinema` (model). Story: `story`
- Negative: camera following, swapped clothes, jumped positions, unclear axis, poster collage, random lens flare, modern props in period scenes, plastic faces, cluttered frame, drone or orbit in every shot, constant slow motion, camera equipment in view, guide lines, arrows, diagram labels, wrong perspective, inconsistent scale

### Walk into close-up `walk-into-close-up`
- Look: The actor walks from far to a close-up without the camera moving
- Best for: threat, arrival
- Signature move: size grows by walking only
- What makes it this style: small, medium, huge in one fixed frame
- Recipe: `cinema` (model). Story: `reveal`
- Negative: zoom, dolly, swapped clothes, jumped positions, unclear axis, poster collage, random lens flare, modern props in period scenes, plastic faces, cluttered frame, drone or orbit in every shot, constant slow motion, camera equipment in view, guide lines, arrows, diagram labels, wrong perspective, inconsistent scale

### Background action `background-action`
- Look: The joke or danger happens behind someone who does not notice
- Best for: comedy, horror
- Signature move: front stays calm, back changes
- What makes it this style: clear front person, readable event behind
- Recipe: `cinema` (model). Story: `gag`
- Negative: front person reacting, swapped clothes, jumped positions, unclear axis, poster collage, random lens flare, modern props in period scenes, plastic faces, cluttered frame, drone or orbit in every shot, constant slow motion, camera equipment in view, guide lines, arrows, diagram labels, wrong perspective, inconsistent scale

### Circle blocking `circle-blocking`
- Look: The camera sits inside a circle of people and turns
- Best for: juries, dinners, gangs
- Signature move: each face answers the next
- What makes it this style: people around the lens, even distance
- Recipe: `cinema` (model). Story: `debate`
- Negative: outside view, swapped clothes, jumped positions, unclear axis, poster collage, random lens flare, modern props in period scenes, plastic faces, cluttered frame, drone or orbit in every shot, constant slow motion, camera equipment in view, guide lines, arrows, diagram labels, wrong perspective, inconsistent scale
