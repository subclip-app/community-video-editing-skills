# Your Heart During a Panic Attack: production record

What was made, how, with what, and what it cost. Everything here comes from the project's own files: its README, timing report, asset record, medical source list, visual QA report and the files it rendered. Nothing is estimated.

## The film

- A silent 30-second vertical short: 1080 × 1920, 30 fps, 900 frames, H.264.
- Two versions from the same frames: a clean master without text, and a captioned version for social media.
- Made from the single prompt in `original_prompt.md`, sent to GPT-6.3 Astra in the Codex desktop app, which then worked on its own through research, implementation, rendering and review.

## Time and cost

Measured on 15 December 2026, from the first reference inspection (11:31:15 UTC) to the end of output checks (11:57:35 UTC).

| Activity | Elapsed |
| --- | ---: |
| Research, reference review, device and source checks | 2 min 29 s |
| Implementation through the first working cutaway | 8 min 47 s |
| Visual refinement up to the full render | 7 min 23 s |
| More review and refinement before a partial re-render | 1 min 36 s |
| Preview rendering and small encodes (inside other stages) | 26 s |
| Full-size rendering and encoding, including corrections | 5 min 08 s |
| Final checks | 52 s |
| **Total, start to finish** | **26 min 20 s** |
| External API charges | **US$0** |
| Video generation credits | **0 (US$0)** |

The stages overlap, so they don't add up to the total; the total is measured from the first to the last timestamp. Compute, electricity and any existing assistant subscription aren't counted in either cost line.

## How it was rendered

- A custom offscreen renderer on the Mac's GPU (Metal), chosen because no Blender was installed. Python prepared the meshes; Objective-C++ drew the frames and streamed them to FFmpeg.
- Tissue look: shadow maps, screen-space occlusion, soft diffuse wrap, red-biased light diffusion, wet highlights, depth blur, halation and a filmic tone curve. These approximate tissue and lens behaviour; there's no path tracing, fluid simulation or full volumetric light.
- A 384³ volume defined the moving cut through the heart, and the texture follows the heartbeat.
- Four motion-blur samples per frame at full size; one sample at 270 × 480 for previews.
- Captions were set in a macOS system font and composited over the clean master, so caption changes didn't need a new 3D render.

## Anatomy and credit

- The heart, coronary arteries and veins, chambers, valves and surrounding anatomy come from the BodyParts3D atlas (IS-A tree, version 4.0, OBJ archive), downloaded from the official archive and checked by SHA-256.
- The lung envelopes were reconstructed from airway and vessel geometry. The three-cusp valve and red-cell inserts, materials, camera and motion were built in code for the film.
- Credit used with the film: see `THIRD_PARTY_NOTICES.md`.
- No third-party footage, audio, photographic textures, AI-generated video or watermarks appear in the film. The four style references were studied only, and aren't part of the film or this playbook.

## Medical scope

The film follows one possible panic response, compressed into 30 seconds. The illustrative heart rate rises from 66 to about 121 beats per minute and comes back down. Captions say what panic can do (trigger fight or flight, faster breathing, a faster and stronger heartbeat), show the aortic valve and red cells carrying oxygen, and end with: "Panic can feel like a heart attack. New chest pain? Call emergency services." It doesn't show a measured hormone level, an arrhythmia, a blocked artery or damaged muscle.

Sources: [NIMH: panic disorder](https://www.nimh.nih.gov/health/publications/panic-disorder-when-fear-overwhelms) · [Cleveland Clinic: epinephrine](https://my.clevelandclinic.org/health/body/22611-epinephrine-adrenaline) · [NCBI: sinoatrial node](https://www.ncbi.nlm.nih.gov/books/NBK459238/) · [Adrenergic regulation of contraction](https://pmc.ncbi.nlm.nih.gov/articles/PMC7963133/) · [NHLBI: blood flow through the heart](https://www.nhlbi.nih.gov/health/heart/blood-flow) · [NHLBI: heart attack](https://www.nhlbi.nih.gov/health/heart-attack) · [AHA: heart attack or panic attack](https://www.heart.org/en/health-topics/house-calls/heart-attack-or-panic-attack) · [AHA: warning signs](https://www.heart.org/en/health-topics/heart-attack/warning-signs-of-a-heart-attack)

## What the review rounds fixed

Six documented review passes on extracted frames:

1. Vessel trees ended abruptly, the aorta had a seam, valve cusps and blood cells were overlit. Joined matching vertices, fitted tissue to the airway trees, deepened red shadows and reshaped the cusps.
2. Lung contours covered the front of the heart. Revised the chest window and added a ghosted rib layer, coronary relief and coloured contact shadows.
3. The flat cut sliced through a solid vessel, and the fat looked too yellow. Curved the cut to spare the great vessels and reduced the light fat.
4. Changed to a two-pass chest reveal, removed loose branch ends, matched the opening and closing camera, and moved captions lower with larger labels after a caption test.
5. A small pink cut face appeared outside the ventricle at full size. Excluded the back pulmonary veins from the cut and re-rendered only frames 342–677.
6. Checked the frames on both sides of each replacement, the contraction, the valve and successive red-cell positions.

Known limits, from the project's own report: the chest, lung contours, valve leaflet motion and tissue response are simplified and illustrative; some red cells briefly fill the lens; no clinical validation or patient-specific simulation was done.

## Source code

The film's source code isn't included in this playbook. It's specific to this one film and runs only on a Mac. See `guides/rendering_and_reproduction.md` for what it would take to reuse it.
