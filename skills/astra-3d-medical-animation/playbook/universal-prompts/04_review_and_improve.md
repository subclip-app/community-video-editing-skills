# 04 · Review and improve

Checks the render for visual and medical problems and fixes them. Repeat until you approve.

Use this after prompt 03. Copy everything inside the box below into your coding agent. Replace anything in [BRACKETS] first.

````text
Step 4 of 5: review the latest render visually and medically, and improve it. Repeat this step until I approve.

1. Extract frames from the latest render at regular intervals and at every transition. View them at full size and at phone size, and step through consecutive frames around each movement.
2. List what a viewer would notice, most important first:
   - Visual: anatomy shape and silhouette, seams, holes, abrupt branch ends, parts floating or passing through each other, cut faces in the wrong place, plastic or overlit materials, lighting, focus, composition, motion, flicker, banding.
   - Medical: anything that contradicts ./analysis/MEDICAL_BRIEF.md, wrong proportions or positions, motion that implies something false, captions that overstate or don't match a sourced claim, missing labels for slow motion or magnification.
   For each, give a timestamp, why it matters and the specific fix.
3. Include my notes. Fix the most important three to six issues, keep what works, and render a new version (motion-test-v2.mp4 and so on). Keep previous versions. Re-render only the frames that changed when you can.
4. Verify the new render the same way. Report each issue as fixed, improved or unchanged, with before and after frames.
If the same problem survives two rounds of fixes, stop patching, explain whether the approach needs to change, and ask me before switching.

STOP: deliver the new render, the before-and-after sheet and the issue list.
````
