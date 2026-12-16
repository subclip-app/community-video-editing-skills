# 04 · Render the full video

Keeps the approved look and renders the complete video.

Use this after prompt 03. Copy everything inside the box below into your coding agent. Replace anything in [BRACKETS] first.

````text
The motion test is approved. Now make the complete video in the same visual direction.

Length and size: [DURATION] at [SIZE], or the values in ./analysis/STYLE_SPEC.md.

KEEP THE APPROVED VERSION
Keep the approved look, technology, styling and camera language. Don't overwrite the approved motion test or its source: build the full video in new files, so the approved version can still be rendered exactly as it was.

1. PLAN
Write a short beat sheet: timestamps, what's on screen, camera, captions and sound. Base it on the plan in the spec and what we learned from the motion test.
- A hook in the first 1–2 seconds.
- Something new at the rhythm the references use: a reveal, a change of scale, a new element, a twist. Don't stretch the motion test to fill time.
- A clear payoff, and an ending that fits the format (for example a final wide view, a resolution, or a loop back to the start).
- All content original: new scenes, objects, text and sound, not recreations of specific reference scenes.
- If real facts, places or data appear, check them against named sources and list the sources.
Show me the beat sheet briefly, then carry on unless something needs my decision.

2. BUILD AND RENDER
- Every new shot should match the quality of the approved shots.
- Use captions only where they help. Keep them short, readable at phone size, inside safe areas, and on screen long enough to read.
- If the format uses sound, create it in code or use licensed audio. Sync it to the key moments, keep levels even, and avoid clipping.
- Render the full video and encode an MP4 that social platforms accept: H.264, yuv420p, the target size, a standard frame rate, and AAC audio if there is sound.

3. INSPECT THE FINAL FILE
- Check duration, resolution, frame rate and audio with ffprobe or a similar tool.
- Extract and view frames across the whole video, at every transition and at the last frame.
- Look for flicker, objects passing through each other, popping, broken text, black or repeated frames, and audio that is out of sync or clipped.
- Check that every caption and claim matches what's on screen at that moment.
- Fix real problems and re-render the affected parts.

4. DELIVER
- The final MP4 in ./renders.
- Source code and assets, with a README that explains how to render the full video from scratch.
- A contact sheet of the final video.
- A short list of known weaknesses.
- Measured render and encoding times. Mark anything you didn't measure as unknown.
````
