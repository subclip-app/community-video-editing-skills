# Prompt templates

Fill the brackets, keep the rest. Every prompt ends with the negative line. Keep the same wording for the look in every prompt of one film so the style does not wander.

Look line (paste into every image and video prompt):

```
Polished 3D animated feature-film look, original characters, soft glowing skin, large expressive eyes, gently stylized proportions, warm practical light, shallow depth of field, cinematic framing.
```

Negative line (paste at the end of every prompt):

```
No on-screen text, no captions, no logos, no watermark, no speech, not photoreal.
```

## 1. Style lock (character sheet), image, 9:16

One per main character. This image is the reference for everything after it.

```
[LOOK LINE] Character sheet, one character, medium shot, facing three quarters to camera, plain warm background. [WHO: age, build, face, hair, outfit, one signature detail, e.g. a 7-year-old boy with a gap in his front teeth, messy black hair, an oversized green knitted cardigan with one wooden button]. Calm, friendly expression. 9:16. [NEGATIVE LINE]
```

## 2. Key frame (two-shot or scene), image, 9:16

Attach every character sheet as a reference. Make one key frame per shot when the video model animates from a start frame.

```
[LOOK LINE] Still frame with the characters from the reference images, same faces, hair and outfits. [SCENE: who is where, doing what, the signature prop, e.g. the boy kneels by the sofa holding a paper boat behind his back while his grandfather dozes under a reading lamp]. [LIGHT: e.g. amber lamp light with cool rain light from the window]. [FRAMING: close-up / medium / over the shoulder]. 9:16. [NEGATIVE LINE]
```

## 3. Shot, image to video, 9:16, 4 to 6 s

One small action per shot. Describe camera and light.

```
Animate the reference image in the same 3D animated feature-film look. [ONE ACTION: e.g. the grandfather opens his eyes, sees the paper boat and his tired face slowly softens into a smile]. Small, believable acting, [CAMERA: slow push in / gentle drift left / locked off], soft bokeh, warm light. Keep the characters exactly as in the reference. [NEGATIVE LINE]
```

## 4. Emotional close-up, image to video

Use it for the hook or the payoff. Budget two or three takes for this one.

```
Extreme close-up of [CHARACTER] from the reference image, [EMOTION: eyes slowly filling with happy tears / bottom lip trembling / a small smile that grows]. Very slow push in, soft background bokeh, warm light. Keep the face exactly as in the reference. [NEGATIVE LINE]
```

## 5. Music bed

```
Gentle emotional piano with soft strings, slow and warm, quiet start, builds gently to a release at [PAYOFF TIME] seconds, then settles. No vocals. [LENGTH] seconds.
```

## 6. Ad hook variants

For an ad, write three different first 2 seconds for the same film and generate only those openers again. Each is one shot that can replace shot 1:

- the face: the strongest emotion in the film, in close-up
- the action: the secret, the sneak, the thing hidden behind a back
- the before-state: the tired parent, the empty chair, the ignored kid

## Draft cheap, finish once

Draft every shot at low resolution or on a cheaper model first. Look at the drafts, fix the prompts, then render the finals once. Faces and hands must be clean in the final; it is normal to take the key emotional shot 2 or 3 times.
