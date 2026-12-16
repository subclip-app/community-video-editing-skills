# 03 · Review and improve

Fixes what you point out and renders a new version. Repeat until you approve.

Use this after prompt 02. Copy everything inside the box below into your coding agent. Replace anything in [BRACKETS] first.

````text
Review the latest motion test against the reference format and improve it. The standard is the references in [REFERENCE FOLDER] and ./analysis/STYLE_SPEC.md. The thing being judged is the latest render in ./renders.

My notes (optional): [WHAT I LIKED AND WHAT I DIDN'T]

1. INSPECT THE OUTPUT
Extract frames from the latest render at regular intervals and at every transition, and view them yourself. Don't review from the code alone. To judge motion, step through consecutive frames around each movement. Make a contact sheet with reference frames and current frames from equivalent moments side by side.

2. DIAGNOSE
List the differences a viewer would notice, most important first. Check in this order:
- Overall look: does it seem to belong to the same format?
- Readability: is the main subject clear at phone size within a second? Can captions be read in the time they're on screen?
- Composition: framing, focus, clutter, empty areas.
- Motion: timing, easing, weight, camera smoothness, anything jerky or floaty.
- Pacing: does the hook land in the first 2 seconds? Does something new happen often enough?
- Entertainment: is there a reason to keep watching, and a satisfying payoff?
- Accuracy: if a caption or graphic states something about what's shown (a pattern, a number, a result, a fact), check that the rendered frames actually show it.
- Defects: objects passing through each other, flicker, jagged edges, colour banding, wrong frame rate, audio out of sync.
For each issue, give what you see (with a timestamp), why it matters, and the specific fix. Say which differences the current technology can't close.

Don't give numeric quality scores, and don't claim the result matches the references. Describe concrete differences instead.

3. IMPROVE
Fix the most important issues, usually three to six. Keep what already works. Change the code, then re-render the affected shots (or the whole test, if it's short) as a new version, for example renders/motion-test-v2.mp4. Keep the previous version. If the same problem survives two rounds of fixes, stop patching. Explain whether the approach or the technology needs to change, and ask me before switching.

4. VERIFY
Check the new render the same way as in step 1. For each issue, say whether it's fixed, improved or unchanged, with before and after frames.

Deliver the new render, the before-and-after sheet and the issue list with each issue's status. Then stop for my approval.
````
