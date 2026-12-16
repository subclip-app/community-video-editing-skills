# Guide: medical accuracy and visual QA

Medical animations are judged on two things: whether they look real, and whether they're true. Use this guide with prompts 01, 04 and 05.

## Medical accuracy

**Sources, best first:** government health agencies (for example NIH, NHS, CDC), professional medical societies, medical textbooks, peer-reviewed reviews. Avoid blogs, forums, influencer content and AI-written pages.

**The claim table is the backbone.** Every caption and every visible mechanism should map to a row in `analysis/MEDICAL_BRIEF.md` with its source link. If a caption has no row, cut it or find a source.

**Wording**

- Use the sources' hedges: "can", "may", "often". Not everyone experiences a process the same way.
- Describe, don't diagnose. Never suggest viewers can identify a condition from the video.
- Keep emergency advice in the sources' own words. The example film ends: "Panic can feel like a heart attack. New chest pain? Call emergency services."

**What to show**

- Only mechanisms the sources support. Don't add damage, disease or abnormal rhythms the topic doesn't involve.
- Don't exaggerate changes for drama. The example film's heart rate goes from 66 to about 121 beats per minute, a change the sources support, rather than something extreme.
- Label changes of time and scale on screen: SLOW MOTION, MAGNIFIED VIEW.
- Say in the credits what's illustrative: compressed timing, cleared cutaways, reduced cell density, simplified tissue.
- No gore or shock imagery.

**Disclaimer.** Add one sentence where the video is published, for example: "Educational illustration, not medical advice. Rates, timing and scale are simplified."

If you can, ask a clinician to review the brief and the final captions. Don't claim a review or clinical validation that didn't happen.

## Visual QA

Look at real frames, not code. Extract frames at regular intervals and at every transition, view them at full size and at phone size, and step through consecutive frames around each movement.

**Anatomy and geometry**

- Seams where parts meet, holes, faceting on close-ups.
- Vessel or airway branches that end abruptly in view.
- Parts floating, disconnected or passing through each other.
- Cut faces in the wrong place: a cutaway that slices a solid vessel or leaves a stray coloured face.
- Wrong proportions or positions compared with the atlas and the brief.

**Materials and light**

- Plastic or overlit surfaces. In the example, valve cusps and blood cells were too bright at first; deeper red shadows fixed them.
- Fat, tissue or vessels in the wrong colour.
- Tissue that looks hard: thin areas should let some light through, and shadow edges should be soft.

**Composition and motion**

- Other organs hiding the subject. In the example, lung outlines covered the front of the heart until the chest window was revised.
- Captions covering key anatomy. Test caption placement on real frames early.
- Motion that implies something false, for example a valve that leaks or a contraction out of order.
- Flicker, popping, banding, and foreground objects that fill the lens for too long.
- Frames on both sides of every cut and every re-rendered stretch.

**Final files**

- Check with ffprobe: duration, resolution, frame rate, pixel format, frame count.
- Decode the whole file to catch corruption.
- Make a contact sheet at fixed frame numbers, so versions can be compared.
- Read every caption once more against the claim table.
