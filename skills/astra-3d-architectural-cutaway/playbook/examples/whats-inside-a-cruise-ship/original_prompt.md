# What's Inside a Cruise Ship?: the production prompt

**A worked example, not a template.** This is the prompt that produced the film, sent once to GPT-6.3 Astra in Codex. It was written for this one video. For your own film, use `MASTER_PROMPT.md` or `universal-prompts/` instead.

The project folder held three reference videos, which aren't included. The film's complete source is in `source/`.

````text
# Cinematic 3D Animation — What's Inside a Cruise Ship?

Create a complete, cinematic, photorealistic 3D animated short revealing the interior of an enormous modern luxury cruise ship.

## Project directory

Work entirely inside the current project folder.

The following reference videos are available locally:

- `references/01-basement-cutaway.mp4`
- `references/02-ship-dry-dock.mp4`
- `references/03-house-cutaway.mp4`

Study all three reference videos before starting production. Extract representative frames and analyze their visual composition, lighting, material quality, camera movement, environmental detail, spatial transitions, water rendering, and cross-section presentation.

Use these observations as general artistic and technical inspiration. Create an original animation, original composition, original ship design, and original sequence of shots. Do not reuse footage or reproduce specific scenes from the references.

## Core objective

The animation should feel like a high-end architectural visualization combined with a cinematic engineering documentary.

The viewer should immediately recognize an enormous luxury cruise ship and then be taken inside it, discovering the different layers of the floating city.

The primary goal is visual impact, curiosity, realism, and a satisfying cinematic reveal.

This is a fictional cruise ship. Do not reproduce an existing vessel, research specific cruise ship blueprints, or spend time reconstructing actual engineering specifications.

Create a visually convincing and spatially coherent interpretation of a modern cruise ship.

## Film specifications

- Title: What's Inside a Cruise Ship?
- Aspect ratio: vertical 9:16
- Resolution: 1080 × 1920
- Frame rate: 30 fps
- Duration: approximately 24 seconds
- Smooth cinematic animation
- Photorealistic materials and lighting
- Original sound design
- No paid video generation APIs

Produce the animation using programmatic 3D rendering and locally available tools. Choose the rendering approach that delivers the best achievable visual quality.

## Visual direction

Create a massive white luxury cruise ship sailing through a beautiful deep turquoise ocean.

The environment should feature:

- Realistic ocean waves and reflections
- Natural sunlight
- Detailed white hull geometry
- Multiple passenger decks
- Glass balconies and panoramic windows
- Realistic architectural proportions
- Subtle atmospheric depth
- Detailed shadows and ambient occlusion
- Water displacement and a visible wake
- Rich, realistic materials throughout the ship

Avoid anything that looks like a low-poly game, a cartoon, a plastic toy, a generic technical diagram, or a collection of primitive geometric shapes.

The ship must feel enormous, expensive, and believable.

## Animation sequence

### Shot 1 — The exterior (0–3 seconds)

Open immediately with a spectacular three-quarter aerial view of the cruise ship sailing across the ocean.

The ship should occupy a substantial portion of the vertical composition.

Show its enormous scale, upper decks, swimming pools, glass balconies, and wake.

The camera should already be moving when the video begins.

Optional minimal on-screen hook:

"What's inside a cruise ship?"

Do not waste time on an introduction or title screen.

### Shot 2 — The reveal (3–7 seconds)

As the camera smoothly approaches the ship, reveal a longitudinal cross-section through its hull and superstructure.

The exterior sections should move away in an elegant, controlled architectural cutaway, exposing multiple floors and interior spaces.

The transition must feel intentional and physically coherent.

Make the exposed interior visually rich. The viewer should immediately see that the cruise ship contains an entire city within its hull.

Hold the complete cutaway composition long enough for the viewer to appreciate the scale and complexity.

### Shot 3 — Inside the floating city (7–14 seconds)

Move the camera into the exposed interior of the ship.

Reveal a small selection of visually distinct luxury spaces:

- A rooftop swimming pool with sun loungers
- A large multi-level atrium with panoramic elevators
- A restaurant with floor-to-ceiling ocean-view windows
- Passenger cabins with beds, furniture, and balconies

Prioritize depth, realistic architecture, furniture, materials, and lighting.

Use visually connected camera transitions rather than a slideshow of disconnected rooms.

The spaces must feel like they belong to the same ship.

### Shot 4 — Below the passenger decks (14–20 seconds)

The camera descends through the lower decks, revealing the hidden infrastructure beneath the luxury spaces.

Show selected environments such as:

- A commercial kitchen
- Service corridors and practical crew facilities
- A large machinery room with pipes and industrial equipment

Create a strong visual contrast between the luxurious passenger areas above and the functional industrial environment below.

Keep the machinery room visually convincing without attempting to reproduce a specific real-world ship or detailed technical layout.

### Shot 5 — Final hero shot (20–24 seconds)

Return to a wider cinematic perspective showing the entire cruise ship and its detailed interior cross-section.

Gradually restore the exterior hull and transition back to the ship sailing through the ocean.

End on a visually satisfying composition that connects naturally with the opening frame.

## Quality requirements

The following elements are particularly important:

- The ship must have a recognizable, coherent cruise ship silhouette.
- The interior must contain genuinely modeled rooms, not flat textures representing rooms.
- The decks must align consistently throughout the animation.
- Furniture, railings, windows, doors, and interior details must have believable scale.
- The ocean must look natural and dimensional.
- Exterior and interior lighting must remain coherent.
- Camera movement must be smooth, controlled, and cinematic.
- Cross-section transitions must not have broken geometry, disappearing objects, or distracting clipping.
- The animation must remain visually interesting throughout its duration.

Spend more effort on a smaller number of exceptionally polished spaces rather than creating dozens of poorly detailed rooms.

## Sound design

Create subtle, original sound design synchronized with the animation.

Consider ocean ambience, soft mechanical movement, cinematic transition sounds, and subtle interior environmental sounds.

Avoid exaggerated cartoon effects, copyrighted music, distracting narration, or generic stock-video audio.

## Production workflow

1. Inspect the reference videos and available local tools.
2. Establish a coherent visual direction and shot sequence.
3. Create the original cruise ship geometry, interior environments, materials, lighting, and ocean.
4. Implement the complete camera animation and cross-section transitions.
5. Render a low-resolution animated preview.
6. Inspect representative frames and the entire preview for visual and continuity problems.
7. Fix weak materials, lighting, geometry, camera movement, clipping, and composition.
8. Render the final high-quality vertical video.
9. Verify the final video's resolution, duration, frame rate, playback, and audio.

Use original procedural geometry and appropriately licensed local assets where useful. Avoid unnecessary dependencies, paid APIs, excessive asset downloads, and external research unrelated to the visual result.

If external assets are used, document their sources and licenses.

## Deliverables

Save everything inside the project directory:

- The final rendered MP4
- Editable 3D scene and source files
- Animation and rendering scripts
- Materials and required assets
- Preview render
- README with the exact commands needed to build and render the animation
- Asset credits and licenses

Keep the project clean, organized, reproducible, and reusable for future cinematic architectural cutaway animations.

Do not stop after producing a plan, storyboard, static image, or initial prototype. Complete the actual animation, render it, inspect the result, and refine it until it is visually convincing.

Prioritize the quality of the finished film over technical complexity.
````
