# 01 · Write the medical brief

Researches your topic in reliable sources and plans a storyboard with a source for every caption.

Use this first. Copy everything inside the box below into your coding agent. Replace anything in [BRACKETS] first.

````text
Help me plan an original 3D medical animation. This is step 1 of 5: research the topic, study my style references and propose a storyboard. Don't build anything yet.

INPUTS
- Topic: [ORGAN, BODY SYSTEM OR PROCESS]
- Audience: [WHO IT'S FOR]
- Optional style references: [REFERENCE FOLDER or "none"]
- Optional: length [DURATION] and size [SIZE]

1. Research the topic in reliable sources: government health agencies, professional medical societies, medical textbooks and peer-reviewed reviews. Avoid blogs, forums and AI-written pages.
2. Write ./analysis/MEDICAL_BRIEF.md with:
   - a plain-language explanation of what happens, in order;
   - a claim table: every statement the video will make, the exact source link that supports it, and hedged wording ("can", "may") where the sources hedge;
   - the anatomy that has to appear, and how it is positioned and connected;
   - what the animation will simplify, compress or show at a different scale;
   - what it must not imply, such as a different condition, damage that doesn't happen, a cause the topic doesn't have, or a way to self-diagnose;
   - a safety line if the symptoms could signal an emergency, using the wording the sources use;
   - a one-sentence educational disclaimer.
3. If I gave references: check which tools can read video (for example ffprobe and ffmpeg). For each clip record duration, size, frame rate and audio, sample frames across the whole clip, make a contact sheet and step through transitions, cutaways and camera moves. Don't modify the files. Write ./analysis/STYLE_SPEC.md covering composition, level of anatomical detail, materials, lighting, cutaways, scale changes, camera, timing, captions and the hook. Label each point Observed or Interpretation, with clip names and timestamps. The references are for style only: my video must not reuse their footage, graphics, captions or signature shots.
4. Propose a storyboard: a hook in the first second, 6–10 timed beats with the anatomy and camera for each, and short draft captions that each match a row of the claim table.

STOP: summarize the brief, the style and the storyboard in about 15 lines, list the sources, and wait for me to confirm or correct them. Only describe media you actually inspected.
````
