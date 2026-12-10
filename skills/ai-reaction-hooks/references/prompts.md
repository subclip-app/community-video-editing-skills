# Prompt frames

Written for this skill. Fill the brackets, keep the structure. Every character is fictional: never describe a real person, a celebrity or the person in the reference clip.

## 1. Portrait (image, 3:4)

What matters: a phone front camera, an ordinary person, an ordinary room, and small flaws that real faces have.

```
Front-camera phone selfie at arm's length, vertical 3:4. A fictional [age]-year-old [woman / man], [skin tone], [eye colour and shape], [one or two real details: freckles, a small mole, a chipped tooth, faint acne marks, a slightly uneven nose], [eyebrows]. [Hair: colour, length, how it falls]. Wearing [one plain top] and one signature item: [thin glasses / small hoops / a nose stud / a thin chain]. In a [kitchen at night / small bedroom / dorm room] lit by [one warm lamp / window daylight], with [two or three everyday objects] behind, slightly soft. Relaxed face, looking into the lens. Phone sensor noise, visible pores, a little shine on the forehead, natural flaws. No retouching, no smoothing, no beauty filter, no studio light, no text.
```

Make two. Keep the one with believable teeth, ears, hair edges and accessories.

## 2. Sheet (image, 16:9, portrait as the reference)

```
A turnaround sheet of the person in the reference photo. Six views on one plain mid-grey background: full body from the front, the side and the back, and close-ups of the head from the front, the side and the back. Keep everything from the reference exactly: face, [details again: skin, eyes, marks, hair, accessory, top]. For the full-body views add [plain trousers or jeans] and [simple sneakers]. Even, soft light, photoreal, real skin texture. No text, labels or numbers.
```

If the face drifts between views, run it again with the portrait as the only reference and the details repeated.

## 3. Face swap (video, the filmed clip plus the sheet and the portrait)

Name what must stay from the clip, then what comes from the images, then what must not happen.

```
Keep reference video 1 exactly and change only who the person is. The new person is the one shown in reference image 1 (turnaround sheet) and reference image 2 (close-up portrait).

From the video, keep every frame as it is: framing, camera height and distance, handheld shake, motion blur, body position, [the big moves: for example a hand rising to cover the mouth, then both hands moving to the top of the head], facial expression, mouth shapes, eye moves and blinks, room, light, exposure changes and timing.

From the images, take only: the face, [eyes], [marks], [eyebrows], [hair], skin tone, [accessory] and [top]. Do not take their pose, framing or grey background.

Do not zoom, crop, reframe, stabilise or add movement. Do not add marks, moles or features the images do not show. No text, captions or watermarks. Keep a front-camera phone look: real skin texture, light noise, mild compression, no smoothing. No speech and no music.
```

Why it is built this way:

- Saying "change only who the person is" first keeps the model from rebuilding the whole scene.
- Naming the big hand moves stops the model from softening them.
- Telling it to ignore the images' pose and background stops the grey sheet background or a sheet pose from leaking in.
- Forbidding new marks fixes the most common identity error.

## 4. Reaction motion (no clip yet, image-to-video)

Use with `wan-3` and a 9:16 portrait as the start frame. Describe the reaction already happening, a handheld phone, and nothing else. For this route, write the portrait prompt above as vertical 9:16 instead of 3:4.

```
Handheld front-camera phone video, vertical, the same person and room as the image. She is already shocked from the first frame: [one reaction: her jaw drops and a hand slowly covers her mouth / both hands go to the top of her head / she leans toward the phone with wide eyes]. Small natural hand shake from holding the phone, slight auto-exposure drift, real skin texture. She does not speak. The camera does not zoom or cut. No text, no music.
```

Negative prompt: `smiling at the start, talking, lip movement, zoom, camera cut, text, subtitles, beauty filter, cartoon`.

## 5. Video shapes

- One hook: 2 to 3 seconds of reaction, then 4 to 6 seconds of demo. About 8 to 10 seconds.
- Compilation: 3 or 4 hooks with different characters and the same caption, then the demo. About 15 to 20 seconds.
- The demo shows one thing: the moment the app does what the caption promised.
