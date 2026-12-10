# The format, and what we learned making it

## Where it comes from

Instagram creator Suneel Singh Basi, an electrician posting as [@suneelbasi](https://www.instagram.com/suneelbasi/), posts install reels made from his own job-site photos. In "How to install / A bathroom fan" (about 5.7M views) the old switch pops out of the wall, the new box slides in, the cable runs itself across the attic and the fan climbs into the ceiling, step by step, with nobody touching anything. The same account has "How to install a bathroom fan part 2" and "How to install a motion light" in the same style. Watch the originals on his account; we only link to them.

@Deserclaude (Deser apps) called it "like claymation but realistic" and pointed out that it suits any step by step tutorial, in [this post](https://x.com/Deserclaude/status/2130424842985873538), with a free Claude skill that this Subclip skill is rewritten from.

## What makes it work

- **Real photos, real job.** The viewer believes it because the photos look like a phone on a real job site. The magic is only the motion between them.
- **The job finishes itself.** Every step is a small, satisfying move: a part arrives, clicks in, the mess goes away. It is a before and after video that builds itself in front of you.
- **Hook box, then nothing.** A black two-line box, "How to install" / "A bathroom fan", for exactly 3 seconds, then a hard cut off. No captions, no voice, a beat under it.
- **The camera walks in and out.** Wide to see the room, close to see the part, wide again to see the finished job.
- **The last shot holds.** The finished job stays on screen for about a second, so the loop lands.

## Who uses it

Electrician marketing and trades marketing in general: electricians, handymen, plumbers, HVAC, flooring, cabinet and shelf installers, smart home installers, cleaners (dirty to clean), landscapers, interior designers, furniture brands (flat pack to finished), and apps that teach how to make or fix things (with a call to action at the end).

## Lessons, in our words

These are the creator's measured findings from his own runs, rewritten, plus what our Subclip test showed.

1. **The end frame is the whole trick.** A clip that knows where it must end lands on the next photo, so the joins disappear. A start-frame-only model wanders off. Pick a model with `supportsEndFrame: true`.
2. **Rigid parts must stay rigid.** In the creator's tests one popular model melted a steel bracket into bent strips while another kept it solid. Check every clip for bending metal or wood; switch models or add a step photo when it happens.
3. **Name the end state.** His first cable clip said the cord "snakes down" while the end photo showed it plugged in; the model snapped it into the outlet in the last half second. Saying exactly where the plug ends up fixed it.
4. **One change per photo.** Two changes at once and the model has to guess which moves first.
5. **Crop for close-ups, paste to go back.** Asking an image model for "the same room but closer" drifts. Cutting the close-up out of the wide photo is free and exact; pasting the edited close-up back gives a wide shot that matches.
6. **Say where leaving parts go.** A part in the start photo but not the end photo melts unless the prompt sends it somewhere.
7. **Edits drift the light a little.** Over many edits the photos get greyer. It reads as time passing; if it bothers you, edit from an earlier photo.
8. **Preview only the risky pairs.** A preview is a new roll, so previewing everything doubles the bill. Preview pairs with a camera move plus a new part, or a whole object arriving.
9. **A false safety block** can happen on ordinary room words. Say it plainly ("the room", "the wall") and retry.

## Our test in Subclip (December 2026)

"How to install / A floating shelf", 14.5 s, [examples/floating-shelf-test.mp4](../examples/floating-shelf-test.mp4).

- Photos: the blank wall on `gpt-image-2.5-flare` (4 credits), then three `seedream-5-lite` edits (2.98 each): the bracket on the wall; a close-up cut out of that photo with `edit_screenshot` and edited to put the oak board on; that close-up pasted back into the wide photo and edited to blend the seam, add a plant, books and a vase and clear the floor. The paste seam was clearly visible before the edit and gone after it.
- Clips: three `p-video` clips, 720p, 5 s, start and end frame (10 credits each). Clip 1 (the bracket rising out of its box onto the wall) was right first time. Clip 2 (camera walks in while the board arrives) was the risky pair, as the lessons predict: the first take showed two hands holding a huge board. The retake (the board "glides in from the right edge of the frame", "the scene is empty: no hands, no arms, no fingers") had no hands, but the camera overshoots close to the bracket before it settles. Clip 3 (pull back, box leaves, decor lands) worked, though the decor pops in more than it floats.
- Edit: clip 1 trimmed to 4.0 s, clip 2 at 1.15x with its last frame dropped, clip 3 whole, the finished photo held 1.1 s, hook box as two black `add_text_overlay` cards for 0 to 3 s, a CC0 beat from Freesound started at its drop. The frames 0.1 s either side of every join matched.
- Spend: 12.94 credits of images, 40 of clips (one retake), 1 for the cloud render on the saver tier: 53.94 credits.

What we would do next time: keep the close-up crop tighter than half the width (our 60% crop gave the model a big camera move to invent), and preview the walk-in pair first.
