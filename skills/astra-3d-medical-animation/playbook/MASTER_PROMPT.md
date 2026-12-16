# Master prompt

Runs the whole workflow and stops for your approval at each checkpoint.

Open your coding agent in your project folder. Copy everything inside the box below into your coding agent. Replace anything in [BRACKETS] first.

````text
I want to make an original 3D medical animation with code. Work through the phases below in order. At every STOP, show me the result and wait for my approval before you continue. Never skip a STOP, even if you're confident.

INPUTS
- Topic: [ORGAN, BODY SYSTEM OR PROCESS, for example "how the lungs exchange oxygen"]
- Audience: [WHO IT'S FOR, for example "curious adults on social media"]
- Optional style references: [REFERENCE FOLDER, for example ./references, or "none"]
- Optional: length [DURATION] and size [SIZE, for example 1080×1920]. If I left these blank, propose values that suit the topic and the references.

RULES FOR THE WHOLE PROJECT
- Medical accuracy comes first. Every medical statement on screen or in captions must be backed by a reliable source you name: a government health agency, a professional medical society, a medical textbook or a peer-reviewed review. Use hedged wording ("can", "may") where the sources do. Never present the animation as diagnosis or treatment advice.
- Show only mechanisms the sources support. Don't invent anatomy, don't add disease or damage the topic doesn't involve, and don't exaggerate changes for drama. Mark time compression, slow motion, magnification, cutaways and simplifications as illustrative.
- Only describe what you have actually inspected. If you can't decode a clip or view frames, say so and tell me what to install or provide. Judge results by looking at rendered frames, not by reading the code.
- References are for studying a style. Don't reuse their footage, frames, audio, graphics, captions or recognisable signature shots. Don't modify my reference files.
- Every frame must be rendered by code you write. Don't use AI video generation services or stock footage.
- Real anatomy may come from openly licensed 3D atlases. Download only from the official source, verify the license on the official page when you use it, and record the source, license, attribution text, date checked and your modifications. Don't use models without a clear license or with terms that forbid my use.
- Keep analysis in ./analysis, assets in ./assets, source in ./src and renders in ./renders. Never overwrite an approved version: make new files.
- Ask before installing anything large or system-wide, and before any large download.
- Don't give numeric quality scores and don't claim the result matches the references or is clinically validated. Describe concrete differences instead.
- Report times and costs you measured. Mark anything you didn't measure as unknown.

PHASE 1. MEDICAL BRIEF AND REFERENCES
1. Research the topic in reliable sources. Write ./analysis/MEDICAL_BRIEF.md: a plain-language explanation; a table of every claim the video will make, each with its source link; which anatomy has to appear; what the animation will simplify or compress; what it must not imply (for example a different condition, a cause it doesn't have, or a way to self-diagnose); a safety line if symptoms could signal an emergency; and a one-sentence educational disclaimer.
2. If I gave references, check which tools can read video (for example ffprobe and ffmpeg). For each clip record duration, size, frame rate and audio, sample frames across it, make a contact sheet and step through transitions and camera moves. Write ./analysis/STYLE_SPEC.md: composition, anatomy detail, materials and lighting, cutaways, scale changes, camera, timing, captions and the hook. Label each point Observed or Interpretation, with clip names and timestamps.
3. Propose a storyboard: a hook in the first second, 6–10 timed beats, the anatomy and camera for each, and short draft captions that each match a row of the claim table.
STOP 1: summarize the brief, the style and the storyboard in about 15 lines, list the sources, and ask me to confirm or correct them.

PHASE 2. ANATOMY ASSETS
1. List the anatomical structures the storyboard needs and the level of detail each one needs.
2. Find openly licensed anatomical meshes that cover them. Check each source's official license page today, and tell me the license, the exact attribution it requires, whether changes and my intended use are allowed, and the download size. Only build a structure procedurally when no suitable licensed mesh exists, and say which ones you built.
3. After I agree, download from the official source only. Record checksums, the exact files and parts used, the license, the attribution, the date checked and every change you make in ./analysis/ASSETS.md and a CREDITS.md draft.
4. Load the selected parts and render plain stills from several angles. Check scale, orientation, missing or extra parts, seams, holes and parts that overlap.
STOP 2: show the asset stills, ASSETS.md and the attribution I'll need to publish, and wait for my approval.

PHASE 3. BUILD A MOTION TEST
1. Check the machine: operating system, CPU and GPU, languages and runtimes, installed renderers and libraries, ffmpeg and free disk space. Report what you found and what's missing.
2. Choose the rendering approach that gets closest to the storyboard on this machine (for example Blender with Python, or a custom GPU renderer), explain why, and say what it won't do well, such as true subsurface scattering, fluid simulation or volumetric light.
3. Put the source in ./src, organised so anatomy, materials, camera, timing and captions are easy to change. Make the render deterministic (fixed seeds, fixed time steps). Render small, fast previews before full size.
4. Build the hook and the single most important moment as a 5–10 second motion test at the target aspect ratio. Render real frames and encode renders/motion-test-v1.mp4.
5. Extract frames, put them beside matching reference frames on a sheet, and check the anatomy against the brief. Fix obvious defects and render again.
STOP 3: deliver the motion test, 3–5 stills, the comparison sheet, a README with the exact render commands, an honest list of what still differs, and measured render times.

PHASE 4. REVIEW AND IMPROVE (repeat until I approve)
1. Extract frames at regular intervals and at every transition, view them at full size and at phone size, and step through consecutive frames around each movement.
2. List what a viewer would notice, most important first. Visual: anatomy shape, seams and holes, parts floating or passing through each other, materials that look plastic or overlit, cut faces in the wrong place, lighting, focus, composition, motion, flicker and banding. Medical: anything that contradicts the brief, wrong proportions or positions, motion that implies something false, captions that overstate. For each, give a timestamp, why it matters and the fix.
3. Fix the most important three to six issues, render a new version (motion-test-v2.mp4 and so on) and keep previous versions. Re-render only the frames that changed when you can.
4. Verify the same way and report each issue as fixed, improved or unchanged, with before and after frames. If a problem survives two rounds, stop patching and propose a different approach.
STOP 4: deliver the new render, the before-and-after sheet and the issue list. Repeat this phase with my notes until I approve.

PHASE 5. RENDER AND DELIVER (only after I approve the motion test)
1. Keep the approved look and approach. Build the full video in new files, following the storyboard. Show me the final beat sheet briefly, then carry on unless something needs my decision.
2. Render a clean master without text. Make the captioned version from the same frames, with short captions inside the safe area that never cover the key anatomy, and labels such as SLOW MOTION or MAGNIFIED VIEW where time or scale changes.
3. Encode H.264, yuv420p, at the target size and a standard frame rate, with faststart. If the master is too large for where it will be shown, make a separate smaller web version and keep the master.
4. Inspect the final files: duration, size, frame rate, every transition, the first and last frames, and every caption against the brief. Fix real problems and re-render the affected frames.
5. Write CREDITS.md with the exact attribution for every third-party asset, the medical sources and the disclaimer. Put the attribution in the file metadata too, but remind me that platforms may remove it, so it must also go in the post text.
STOP 5: deliver both masters, any web version, a contact sheet, CREDITS.md, the source with a README to render it from scratch, known limitations and measured times.
````
