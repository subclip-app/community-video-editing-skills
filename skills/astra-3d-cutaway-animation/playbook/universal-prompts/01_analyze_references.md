# 01 · Analyze your references

Studies your reference clips and writes a style spec and a plan for your video.

Use this first. Copy everything inside the box below into your coding agent. Replace anything in [BRACKETS] first.

````text
I want to make an original animation with code, in the style of some reference videos. In this step, only analyze the references and write a style specification. Don't build anything yet.

INPUTS
- Reference clips: [REFERENCE FOLDER, for example ./references]
- My new video is about: [NEW SUBJECT]
- Optional: length [DURATION] and size [SIZE, for example 1080×1920]. If I left these blank, propose values that suit the references.

GROUND RULES
- Only describe what you have actually inspected. First, check what this environment lets you do: list the files in the reference folder, check for tools that can read video and audio (for example ffprobe and ffmpeg, or Python video libraries), and check whether you can view images. Tell me what is available. If you can't decode a clip, hear its audio or view frames, say so plainly and tell me what to install or provide instead (for example exported frames). Never guess the contents of a clip you couldn't open.
- Don't modify, move or re-encode the originals. Save everything you create in ./analysis.
- The references are for studying a format. My video must be original: don't plan to reuse their footage, frames, audio, characters, logos, scripts or recognisable signature scenes.

METHOD
1. For each clip, record duration, resolution, frame rate and whether it has audio.
2. Sample frames across the whole clip (about one every 0.5–1 s) and make a contact sheet for each clip. Then look closely at moments where something changes: cuts, transitions, reveals, camera moves, new text. Step through those frame by frame.
3. If you can analyze the audio, note the music, voice and sound effects, and where sound lines up with motion.
4. Compare the clips: what repeats in all of them (the format) and what belongs to one episode only. With a single clip, you can't tell these apart from evidence, so mark that split as Interpretation.

Write ./analysis/STYLE_SPEC.md with the sections below. Back every point with clip names and timestamps. Label each point Observed (you saw or heard it directly) or Interpretation (your inference, with how confident you are).

1. Format in one paragraph: what this kind of video is and why viewers keep watching.
2. Frame and composition: aspect ratio, framing, where the subject sits, depth, empty space, safe areas for text.
3. Visual language: shapes and geometry, level of detail, characters if any and how they are drawn, textures and materials, colour palette with approximate values, lighting and shadows, line work or rendering style.
4. Camera: angles, perceived lens, types and speed of movement, how shots connect. Write "no camera movement" if that's the case.
5. Motion and timing: how things appear, move and change; easing; physical weight; typical shot length; how often something new happens.
6. Transitions and reveals.
7. Text and captions: when they appear, how long they are, style, position, time on screen.
8. Sound: music, voice, effects, sync points. Write "not analyzed" if you couldn't.
9. Structure: the hook in the first 1–3 seconds, how it progresses, the payoff, the ending, whether it loops.
10. A table of recurring elements versus episode-specific elements.
11. What will be hardest to reproduce with code, and why.
12. Plan for my subject: how this format could carry [NEW SUBJECT]. Give a hook, 4–8 beats with rough timings, and an ending. Propose length and size if I didn't give them. If the subject involves real facts, places or data, list what needs a reliable source.
13. Two or three ways to build it with code on this machine (for example Blender Python, Three.js, Canvas or SVG, a physics or mapping library, a native graphics API), with trade-offs and a recommendation. Don't install anything yet.
14. Questions for me.

Save the contact sheets and key frames in ./analysis and list them at the end of the spec.

Finish with a 10-line summary of the spec and ask me to confirm or correct it. Then stop.
````
