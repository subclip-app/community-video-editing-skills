# Our test: the last order at a rainy night market

Written by Subclip with the Visual Skills Video skill ([visual-skills/video/SKILL.md](../visual-skills/video/SKILL.md)) on a fresh brief: a street-food cook gets the last order out as the rain starts, one 5 s clip. Read in the order the skill asks: dramaturgy.md, universal-rules.md, then seedance.md (the 11-block production skeleton and the 5-second shot timeline). No reference images.

Generated once in Subclip with Seedance 2.6 Flash, text to video, 5 s, 720p, 16:9, audio on. Result: [examples/night-market-last-order-test.mp4](../examples/night-market-last-order-test.mp4).

## Direction (before the prompt)

Model: Seedance (seedance.md, 11-block production skeleton). One generation, 5 s, 16:9, 720p, audio on. Format A, single prompt.

Five anchors (dramaturgy.md section 13)
- Emotion: resolve under pressure.
- Visual motif: steam meeting falling rain.
- Anchor object: the takeaway box of noodles.
- Break: one flame burst from the wok at 2.4 s.
- Final image: steam curling up between her hands and his gloved hands under the red neon.

Scene formula (section 1)
- Desire: the cook wants the last order out hot before the rain soaks the stall.
- Obstacle: the rain and the waiting rider's clock.
- Space geometry: cook behind the wok at frame left, rider under the awning edge at frame right, rain falls beyond the awning line.
- Controlled gaze: the flame, then the box.
- Editing rhythm: 1.4 s, 1.4 s, then a 2.2 s hold for the hand-off.

Non-progressive test (SKILL.md step 5)
- Shot 1, 0.0 to 1.4 s: starts on an unfinished order, ends with the noodles tossed and rain hissing on the steel. Story moves: the cook is racing.
- Shot 2, 1.4 to 2.8 s: starts with the rider waiting, ends with the flame burst lighting his visor. Story moves: pressure peaks, she answers it.
- Shot 3, 2.8 to 5.0 s: starts with the box on the counter, ends in his hands. Story moves: the order is delivered.
No shot stalls.

Peak and end
- Peak: 2.4 s, the flame burst lights his rain-streaked visor.
- Final image: 5.0 s, steam rising between their hands under the red neon.

## Prompt

```text
Important direction:
This must be a clearly edited multi-shot sequence of three shots with two visible hard cuts. Each shot has a different camera angle and framing. Keep the same two people, the same clothes and the same rainy night stall in every shot. The tone is grounded street-food realism.

Character lock: the cook is a woman in her sixties with a round face, dark brown eyes and grey hair tied back under a navy headscarf; she wears a maroon cardigan with rolled sleeves, a white apron with one grease stain and a jade bangle on her left wrist. The rider is a young man in a black rain jacket and a matte grey helmet with the visor up, wearing wet black gloves. Only these two people appear.

Generate a 5-second multi-shot street-food drama with a staircase rhythm: two quick shots, then a held hand-off.

Story:
Rain starts over a night market stall. The cook races to finish the last order in a roaring wok while a delivery rider waits at the edge of the awning. She answers his glance with one hard toss that throws a burst of flame, then slides the steaming takeaway box into his gloved hands.

Visual style:
Wet night street, red neon and orange flame against cool blue rain. Real skin texture, steam and water droplets, fine film grain, natural contrast.

Camera style:
Handheld with slight micro-shake. 50mm for the wok, 35mm over the shoulder, 85mm low angle for the hand-off. Hard cuts between shots.

Editing style:
Hard cuts. 1.4 s, 1.4 s, then a 2.2 s hold. The flame burst at 2.4 s is the peak; the hand-off is the release.

Audio:
Gas burner roar, metal spatula scraping the wok, rain drumming on the canvas awning, a flame whoosh at 2.4 s, the cardboard box sliding on wet steel, a distant scooter idling. No music. No dialogue. No subtitles. No on-screen text.

Shot 1, 0.0 to 1.4 sec: Close-up, 50mm, of the black wok over a roaring blue gas ring. Her hands toss the noodles high, the jade bangle sliding on her wrist; raindrops hiss into steam as they hit the hot steel rim of the stall.
Cut to.
Shot 2, 1.4 to 2.8 sec: Over-the-shoulder from behind her, 35mm, focus racks from her shoulder to the rider under the awning edge, rain streaming off his helmet. He glances at his wrist. Her shoulders tighten and she flicks the wok once more: at 2.4 sec a burst of orange flame leaps up and lights his wet visor.
Cut to.
Shot 3, 2.8 to 5.0 sec: Low angle medium close-up, 85mm, slow push-in. She slides a closed takeaway box of steaming noodles across the wet steel counter into his gloved hands. Steam rises off the box and meets the falling rain in the red neon light. He gives one short nod. Final image: steam curling up between her hands and his gloves under the red neon.

Lighting:
Main source is the orange flame and a bare bulb over the wok, warm 3200K on her face; red neon spill from a sign with a noodle bowl symbol behind the stall; cool blue street light on the rain beyond the awning.

Composition:
She holds frame left behind the wok, he holds frame right under the awning edge, rain falls beyond the awning line. Negative space of dark wet street behind him. The final image is the steam between their hands.

Output: 5 seconds, 16:9, realistic live action.
```
