# 05 · Build a reusable animation system

Optional. Turns the project into a system for more videos, and proves it with a second one.

Use this after prompt 04. Copy everything inside the box below into your coding agent. Replace anything in [BRACKETS] first.

````text
Turn this finished animation into a reusable system for making new videos in the same format. Only call it reusable once it has rendered a second, different video.

1. AUDIT
Read the current source. List the parts that are general to the format (render setup, styles and materials, camera moves, transitions, timing helpers, captions, sound, export) and the parts that belong only to this video (subject, scenes, objects, text, story beats).

2. RESTRUCTURE
- Move the general parts into a library with a small, documented interface.
- Describe each video in a structured config file, for example JSON or YAML: subject, size and length, beats with timings, scene elements, camera moves, captions, sound cues and colours. Keep code out of the config where practical. Where a scene needs custom code, give it a clear plug-in point.
- Make one command that renders a video from a config file, with a fast low-resolution preview mode and a full-quality mode.
- Re-render the original video with the new system. Compare its frames with the approved version and explain any differences.

3. PROVE IT WITH A NEW EXAMPLE
Write a config for a new, original subject: [NEW EXAMPLE SUBJECT, or propose one that is clearly different from the first video]. Render it with the system. A short version is fine. Try not to edit library code to do this. If you had to, say what you changed and why, and fold the change back into the library.

4. DOCUMENT
Write a README with setup steps, the render command, the config format with an annotated example, how to add a new scene or element type, and what each style setting does.
Add an honest "Limits" section covering: what still needs manual work (for example new models or characters, writing the story, sound design), what the system can't do reliably, and what has only been tested once.

Deliver the system, both configs, both renders and the README.
````
