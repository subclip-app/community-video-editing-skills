# Your Heart During a Panic Attack: original prompt (sanitized)

**A historical example, not a template.** This is the prompt that produced the heart animation, sent once to GPT-6.3 Astra in the Codex desktop app. It was written for one specific video (one topic, four local style references, a 9:16 short). For your own animations, use `MASTER_PROMPT.md` or `universal-prompts/` instead.

**This is a sanitized version of the original production prompt.** Changes from the original:

- Two private folder paths were replaced with `[PROJECT_DIRECTORY]`.
- Two promotional goals were replaced with neutral goals for a high-quality educational animation, and the reference channel's view count was removed.
- The backslashes the paste added before Markdown characters were removed.

Everything else is as sent, including the format and platform requirements and the title line that ended up at the bottom. The reference videos it mentions are not included in this playbook.

````text
## Project directory

`[PROJECT_DIRECTORY]/`

## Reference videos

All four reference videos are already downloaded and located in:

`[PROJECT_DIRECTORY]/references/`

They are from the YouTube channel Human Body Anatomy 3D.

Inspect all four local videos. Do not download additional copies.

## Objective

Create a visually stunning, original, professional-quality 3D medical animation entirely through code.

Topic:

**What Happens Inside Your Heart During a Panic Attack?**

The animation should demonstrate how far code-generated 3D medical visualization can go without using AI video generation services.

The final result should be a high-quality educational 3D animation that explains the topic clearly and accurately, in a vertical format suitable for short-form video platforms.

Visual quality is the highest priority.

## Phase 1 — Reference analysis

Use FFmpeg to inspect the reference videos.

Extract representative frames, contact sheets and relevant motion sequences. Visually inspect them rather than relying only on metadata or filenames.

Analyze:

- Anatomical complexity and realism.
- Organ geometry and proportions.
- Surface textures and materials.
- Lighting and shadows.
- Subsurface scattering.
- Blood flow visualization.
- Camera movement and transitions.
- Cutaway techniques.
- Depth of field.
- Composition.
- Animation timing.
- Color grading.
- Visual storytelling.
- First-second hook.
- Production quality.

Identify what makes these videos visually compelling and engaging.

Use the references as a quality benchmark, not as content to reproduce. Create an original animation with original composition, narrative and scene design.

## Phase 2 — Technical research

Inspect the available hardware, installed software and rendering capabilities.

Evaluate the best technical approach for achieving genuinely high-quality medical visualization:

- Blender with Python scripting.
- Metal-based rendering.
- Procedural geometry.
- Physically based rendering.
- Custom shaders.
- Volumetric rendering.
- Other suitable local rendering technologies.

Choose the approach based on achievable visual quality, anatomical complexity and performance.

Do not automatically reuse the rendering architecture from previous projects if a different approach would produce better results.

Free, appropriately licensed anatomical assets are permitted if necessary for anatomical accuracy. Document their sources and licenses.

Do not use paid video generation APIs or AI-generated video footage.

## Phase 3 — Scientific accuracy

Research the physiological processes involved in panic attacks using reliable medical sources.

Accurately distinguish a panic attack from a heart attack.

The animation may visualize:

- Activation of the sympathetic nervous system.
- Adrenaline release.
- Increased heart rate.
- Changes in cardiac contraction.
- Changes in breathing patterns.
- The body's fight-or-flight response.
- Gradual return toward normal physiological activity.

Only visualize mechanisms supported by medical evidence.

Do not invent anatomy, imply that panic attacks cause heart attacks, or introduce misleading physiological changes for dramatic effect.

## Phase 4 — Creative direction

Create a cinematic journey inside the human body.

Potential visual progression:

1. A realistic human torso with visible internal anatomy.
2. A cinematic camera transition through the chest toward the heart.
3. A highly detailed, beating human heart.
4. A transition between normal activity and an increased heart rate.
5. A close-up cross-section showing internal cardiac structures and blood movement.
6. Visualization of the nervous system and adrenaline response.
7. Coordinated visualization of heart activity and breathing.
8. A visually satisfying final transition.

Use this progression as inspiration, not a rigid storyboard. Improve it if you discover a more impressive visual approach.

The viewer should feel as though the camera is genuinely traveling inside a living human body.

## Visual quality requirements

The final video must look comparable to professional 3D medical visualization, not a basic programming demonstration.

Prioritize:

- Anatomically convincing organ geometry.
- Realistic organic shapes.
- Detailed heart chambers and major blood vessels.
- Convincing muscular contractions.
- Realistic tissue materials.
- Subsurface scattering or an appropriate approximation.
- Cinematic lighting.
- Smooth camera movement.
- Realistic depth and spatial relationships.
- Sophisticated cutaway transitions.
- Visually coherent blood flow.
- High-quality composition and color grading.
- Consistent visual quality throughout the video.

Avoid:

- Low-poly anatomy.
- Primitive geometric organs.
- Cartoonish models.
- Plastic-looking surfaces.
- Generic glowing particles used as a substitute for anatomy.
- Excessive neon effects.
- Unnecessary visual clutter.
- Floating or disconnected anatomical structures.
- Unnatural camera movement.
- Anatomically incorrect organs.
- Gore or graphic shock content.
- Anything that looks like an unfinished Three.js demo.

Make the result visually impressive even when watched without sound.

## Phase 5 — Implementation

Implement the actual rendering pipeline and animation.

Do not stop after producing a concept, storyboard, research document or implementation plan.

Write the necessary code, create the assets, construct the scenes, animate the organs, implement the camera movements and render the video.

Organize the project cleanly.

Keep all work inside the project directory.

Preserve the original reference files unchanged.

Make the animation reproducible through a documented command.

## Video specification

- Aspect ratio: 9:16.
- Resolution: 1080 × 1920.
- Frame rate: 30 FPS.
- Duration: approximately 25–35 seconds.
- Format: MP4, H.264.
- Compatible with X, TikTok, Instagram Reels and YouTube Shorts.
- No third-party watermarks.
- No reference footage in the final render.
- No paid video generation credits.
- Strong visual hook within the first second.
- A meaningful visual development every 2–4 seconds.

Create a clean cinematic version without narration or captions.

Also create a social-media-ready version with minimal, medically accurate on-screen captions if they improve the result.

Do not let captions cover important anatomy.

## Phase 6 — Mandatory visual QA

Do not consider the task finished simply because the rendering process completes.

Render preliminary versions and inspect the actual output visually.

Extract frames and contact sheets throughout the timeline.

Evaluate:

- Anatomical accuracy.
- Geometry quality.
- Materials and textures.
- Lighting.
- Camera composition.
- Organ movement.
- Blood flow.
- Transitions.
- Temporal consistency.
- Visual artifacts.
- Overall cinematic quality.

Compare the result against the reference videos.

Identify weaknesses and fix them.

Perform at least three meaningful visual review and refinement iterations unless the quality requirements are already demonstrably satisfied.

Do not merely check whether files exist or whether the code executes successfully.

If a scene looks primitive, unnatural, inaccurate or visually weak, improve it before proceeding.

Do not claim photorealism or professional quality unless the rendered result actually supports that description.

## Phase 7 — Final deliverables

Create the following:

- `output/final_clean.mp4`
- `output/final_social.mp4`
- `output/preview.jpg`
- `output/contact_sheet.jpg`
- Complete rendering source code.
- Reproduction instructions.
- Reference analysis.
- Medical source list.
- Asset and license documentation.
- Visual QA report.
- Production timing report.

Record separately:

- Research time.
- Implementation time.
- Preview rendering time.
- Refinement time.
- Final rendering time.
- Total end-to-end production time.
- External API costs.
- Video generation credit costs.

Report actual measurements, not estimates presented as measurements.

## Execution instructions

Work autonomously through all phases.

Make reasonable technical and creative decisions independently.

Do not ask me to approve intermediate concepts unless a genuinely blocking decision requires my involvement.

Do not install paid software or use paid APIs without permission.

Do not publish anything externally.

Your goal is not merely to demonstrate that code can generate a beating heart.

Your goal is to create a high-quality educational 3D medical animation: anatomically credible, medically accurate, easy to follow and visually polished from the first frame to the last.

Start by inspecting the four local reference videos, then proceed through implementation, rendering and visual refinement until the actual final MP4 files are ready.

## Efficiency and usage constraints

- Prioritize visual quality over extensive documentation.
- Avoid unnecessary research and excessive reasoning loops.
- Use low-resolution previews before full-resolution rendering.
- Reuse existing assets and code between iterations.
- Do not regenerate scenes that already meet the quality requirements.
- Inspect representative frames rather than every frame individually.
- Save progress incrementally so the task can be resumed if usage limits are reached.
- Focus on delivering the final MP4 rather than producing lengthy reports.# Task: Create a premium 3D medical animation entirely with code
````
