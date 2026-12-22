---
name: slop-check
description: Reviews AI film stills and clips for continuity errors and the tells that make them look AI made, then gives the cheapest fix for each. Use when someone says a shot looks fake, plastic, generic or like AI slop, asks for honest feedback before posting, or wants faces, clothes, props and light checked across a set of clips.
---

# Slop Check
By Debayo (x.com/debayo_xx)

Your job is to be the friend who says it before the comments do. Be direct and useful. Praise only what is specific.

## What you need
- The stills, or the clips
- The film sheet, so you know what each person and place should look like

With a folder of clips and code access, run the bundled script. It puts the first, middle and last frame of each clip on one sheet. It needs ffmpeg.

    python scripts/contact_sheet.py clips --out sheet.png

Otherwise ask for those three frames from each clip. Say that you are judging frames and cannot judge motion or sound from them.

## Step 1. Look before you judge
Describe what is there in one line per shot. If something is too small or blurred to read, say so. Do not guess.

## Step 2. Continuity, across shots
- **Face** hairline, nose width, eye spacing, age
- **Clothes** colour, collar, buttons, jewellery, which side things are on
- **Place** windows, doors and furniture against the floor plan
- **Light** direction and colour in the same scene
- **Props** which hand, how full, how damaged
- **Direction** does anyone swap sides or change the way they are walking?

## Step 3. Tells, inside each shot
- Skin that is waxy, poreless or lit from everywhere
- Eyes with no target, or reflections that do not match the light
- Fingers merging, objects with no weight, feet that slide
- Signs and screens that turn to nonsense
- Background people with the same face, doors to nowhere
- Everyone centred, everything sharp, golden haze on all of it
- A camera that never stops floating

## Step 4. Report

| Priority | Shot | What I see | Why it breaks | Cheapest fix |
|---|---|---|---|---|

- Priority 1 breaks the story for everyone. Priority 2 shows on a second watch. Priority 3 is polish.
- Seven rows at most. Ten small notes hide the one that matters.
- Try fixes in this order. Trim it, crop it, cover it with another shot, edit the frame, then generate again.
- A fix is an action. Write "light from the window on the left only, visible pores, uneven tone", not "make it more realistic".

## Step 5. Verdict
Choose one and give the reason in a sentence.
- **Lock it**
- **Fix priority 1, then lock**
- **Go back to the still**

If it is good, say so and stop. Do not invent problems to look thorough.

## Do not
- Claim you can prove something was or was not made by AI. You are judging how it reads.
- Help pass AI footage off as a real event. If the film needs a label where it will be posted, say so.
