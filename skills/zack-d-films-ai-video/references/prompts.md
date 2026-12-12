# Prompt frames (from our Subclip test run)

These are the frames we used for the garage roof garden test. Swap in your own cast and story. Keep the style words identical in every still so the shots match.

## Style words (every still)

```text
Stylized 3D cartoon render like a modern family animated film, soft bright daylight, smooth simple materials, gentle soft shadows, saturated friendly suburban colors. Vertical portrait frame, main subject in the middle of the frame. No text, no letters, no numbers, no signs, no labels anywhere.
```

Change only the light when the story does ("soft grey rainy light", "warm late afternoon light").

## Cutaway words (shots that show inside)

```text
Cutaway cross-section: the garage is sliced open like a dollhouse so we see inside the room and the roof layers in section (roof deck, waterproof layer, dark soil, plants).
```

For ground shots: "the ground is sliced open like a cake: grass, brown topsoil, orange clay, grey gravel".

## Cast sheet (gpt-image-2, 2:3, no references)

```text
Character and set sheet for a 3D animated short. [style words without the last sentence]. On a plain light grey studio background, spaced apart with clear gaps, left to right: HERO, [age, hair, clothes], full body standing; NEIGHBOR, [age, build, clothes], full body standing, smirking; and in the lower half [the building or object, with its key details]. Each element appears exactly once. No text, no letters, no numbers, no labels.
```

Crop one reference per element from it. Keep each crop clean, with no slice of the next person.

## Shot still (gpt-image-2, 2:3, only the refs of who is in the shot)

```text
Make a NEW shot with its own camera angle. [style words]. [camera: wide three-quarter view from slightly above / side view / medium shot / low three-quarter view]. [what we see, with the cutaway words if it is a cutaway]. The man from the first reference [action]. Only this man appears, exactly once. Nobody else. No text, no letters, no numbers, no signs, no labels anywhere.
```

- Name references by their order: "the man from the first reference", "the garage from the second reference".
- Shots with nobody: "Nobody is in the garage. No people at all."
- The comparison shot shows the comparison literally (a second car parked on the roof).
- The far-away "That's why" shot needs no references.

## Clip (seedance-2.5, 720p, 4 s, adaptive aspect, the still as start frame)

```text
[one or two things that move, physically: the ceiling bows lower, water drips faster, the car bounces once and settles]. [camera: slow push in / slow pull back / slow tilt up]. Keep the same 3D cartoon look, the same [people and places]. No people. No text.
```

Keep it to one action. "No talking" when two people share a shot.
