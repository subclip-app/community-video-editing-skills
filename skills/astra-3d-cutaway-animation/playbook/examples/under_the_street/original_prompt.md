# Under the Street: original prompt (sanitized)

**A historical example, not a template.** This is the first prompt used to make Under the Street. It is written for one specific video (a city street, a 3D cutaway and a fixed output size). For your own videos, use `universal-prompts/` instead.

It produced the approved 8-second motion test.

**This is a sanitized version of the original prompt.** One private folder path was replaced with `[LOCAL_REFERENCE_DIRECTORY]`, and the role, goal and plans were reworded to leave out promotional aims. Everything else is as sent.

````text
Act as a world-class 3D animation director, procedural graphics engineer, and motion designer.

# PROJECT: MiniWorld Engine

The goal is to create exceptionally high-quality, code-generated 3D cutaway animations in the short-form format of the reference channels, without AI video generation services.

Focus exclusively on creating one outstanding video. Do not build a website, UI, generalized engine, or distribution package yet.

# LOCAL VIDEO REFERENCES

All reference videos have already been downloaded and are available in:

[LOCAL_REFERENCE_DIRECTORY]

Inspect every video in this directory before making any creative or technical decisions.

Analyze the actual videos, not just their filenames, thumbnails, or descriptions.

Use video analysis, frame extraction, contact sheets, and other available tools to understand their visual language and motion.

Identify:

- Recurring visual style and aesthetic.
- Geometry and level of detail.
- Materials, textures, lighting, and shadows.
- Camera angles, movement, zoom, and framing.
- Cutaway and cross-section techniques.
- How hidden structures are progressively revealed.
- How objects appear, move, assemble, or transform.
- Animation timing and pacing.
- Opening hooks and final reveals.
- The visual mechanics that make these videos satisfying and engaging.

Determine which characteristics are shared across the reference videos.

The references are the primary authority for the visual direction. Do not replace their aesthetic with your own generic interpretation of miniature worlds.

If any video cannot be analyzed, explain the limitation rather than pretending to have inspected it.

# CORE CONTENT FORMAT

The format is animated 3D cutaways and cross-sections that reveal hidden structures, internal mechanisms, and underground environments.

I want to recreate this specific animation format and its visual quality while using original scenarios, geometry, assets, and storytelling.

The result should feel like it belongs to the same category of highly engaging professional animations as the references.

Do not turn this into a generic isometric city simulation, infographic, slideshow, or low-poly animation.

# FIRST VIDEO

"What's underneath a city street?"

Start with an ordinary functioning city street. Gradually reveal the hidden world underneath it.

Possible elements include:

- Roads and sidewalks.
- Moving cars and pedestrians.
- Underground utility cables.
- Water pipes with visible water flow.
- Sewer infrastructure.
- Underground parking.
- Subway tunnels.
- A moving subway train.
- Building foundations.

Research how these systems can realistically coexist. Use a plausible illustrative city rather than falsely presenting one underground arrangement as universal.

The underground world should be revealed progressively, with each new layer introducing an interesting visual discovery.

You may improve the storytelling, sequence, and composition after analyzing the reference videos.

# VISUAL QUALITY

Match the reference videos as closely as possible in overall visual quality, camera language, rendering aesthetic, motion, and cutaway presentation.

Prioritize:

- Detailed, recognizable 3D objects.
- Convincing architectural and engineering structures.
- High-quality materials and lighting.
- Clean and visually satisfying cross-sections.
- Smooth, deliberate object transformations.
- Dynamic camera choreography.
- Animated machinery and infrastructure.
- Secondary environmental details.
- Clear visual hierarchy.
- Consistent visual identity throughout the entire video.

Avoid:

- Primitive cubes pretending to be buildings.
- Generic low-poly environments.
- Cheap cartoon aesthetics unless supported by the references.
- Static camera shots.
- Empty or poorly detailed scenes.
- Excessive text and labels.
- Presentation-style animations.
- Disconnected scenes.
- AI slop aesthetics.

Do not use visual complexity for its own sake. Every detail should contribute to the composition, storytelling, or viewer curiosity.

# RETENTION AND ENTERTAINMENT

This is primarily an entertainment video, not a technical demonstration.

The opening must create immediate curiosity.

The viewer should constantly discover something new.

Use progressive reveals, anticipation, satisfying motion, unexpected details, and a strong final payoff.

Study the pacing of the reference videos and use it to determine the optimal timing of each reveal.

The animation should remain engaging even without narration.

A technically impressive but boring animation is a failed result.

# TECHNICAL IMPLEMENTATION

Inspect the local environment and choose the technology that best reproduces the reference aesthetic.

Consider:

- Blender Python.
- Three.js.
- Procedural geometry.
- Custom shaders.
- Physically based materials and rendering.
- Geometry Nodes.
- Programmatic animation.
- FFmpeg.
- Other appropriate rendering technologies.

You have complete technical freedom.

Use original, procedural, or explicitly redistributable 3D assets where appropriate.

Do not use Kling, Veo, Sora, or any paid AI video generation APIs.

The animation itself must be generated through reproducible code and 3D rendering.

# OUTPUT REQUIREMENTS

- Vertical 9:16.
- Final resolution: 1080 × 1920.
- 30 FPS.
- Target duration: approximately 25–40 seconds, adjusted according to reference pacing.
- H.264 MP4.
- Complete reproducible source code.
- All required assets and dependencies.
- No watermarks.

# PHASE 1 — REFERENCE ANALYSIS AND VISUAL DEVELOPMENT

1. Inspect all local reference videos.
2. Extract representative frames and analyze their motion.
3. Document the recurring visual and storytelling characteristics.
4. Develop an original storyboard for the first video.
5. Select the most appropriate rendering technology.
6. Build an actual working 3D scene.
7. Produce high-quality rendered previews of the opening, intermediate reveal, and final cutaway.
8. Produce a 5–8 second motion test demonstrating the most important camera movement and cutaway transition.
9. Inspect your own rendered output and compare it directly against the reference videos.
10. Improve obvious visual, composition, and motion weaknesses before delivery.

Deliver actual rendered images and an MP4 motion test, not conceptual mockups or descriptions.

Include a side-by-side contact sheet comparing representative reference frames with your rendered frames.

Explain the remaining differences in visual quality and how they could be improved.

Stop for my visual approval before rendering the complete video.

Do not build the generalized engine yet.

Do not claim success based solely on technical QA, successful rendering, or the absence of errors.

The most important success criteria are visual quality, resemblance to the reference animation format, entertainment value, and viewer curiosity.

Make something that people would genuinely want to watch, even if they had no interest in AI or coding.

````
