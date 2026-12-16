# 05 · Render and deliver

Renders the clean and captioned versions, a web copy if needed, and the credits.

Use this after prompt 04. Copy everything inside the box below into your coding agent. Replace anything in [BRACKETS] first.

````text
Step 5 of 5: render and deliver the full video. Only start once I've approved the motion test.

1. Keep the approved look, approach, materials and camera language. Build the full video in new files so the approved test can still be rendered exactly as it was. Show me the final beat sheet briefly, then carry on unless something needs my decision.
2. Render a clean master without text.
3. Make the captioned version from the same frames. Keep captions short, readable at phone size, inside the safe area and clear of the key anatomy. Every caption must match a sourced claim in ./analysis/MEDICAL_BRIEF.md. Add labels such as SLOW MOTION or MAGNIFIED VIEW where time or scale changes. End with the safety line if the brief has one.
4. Encode H.264, yuv420p, at the target size and a standard frame rate, with faststart. If a file is too large for where it will be shown (for example a website with a per-file limit), make a separate smaller web version and keep the master for upload.
5. Inspect every final file: duration, size, frame rate, the first and last frames, every transition and every caption. Look for flicker, popping, black or repeated frames and broken text. Fix real problems and re-render only the affected frames.
6. Write CREDITS.md: the exact attribution for every third-party asset with its license link, what you changed, the medical sources and the disclaimer. Also write the attribution into the file metadata, and remind me that platforms may strip metadata, so the credit must go in the post text too.

STOP: deliver both masters, any web version, a contact sheet, CREDITS.md, the source with a README to render it from scratch, known limitations and measured times. Mark anything you didn't measure as unknown.
````
