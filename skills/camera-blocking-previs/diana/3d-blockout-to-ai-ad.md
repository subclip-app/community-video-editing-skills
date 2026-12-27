3D blockout to AI ad
@dia.ai.studio Free guide
How to save credits on AI video
3D first — then magic
Before you spend a single generation, build the camera move as a grey 3D blockout. Then give it to the video model as a motion reference. The model stops guessing where the camera goes — and you stop paying for random takes.
This is exactly how I made my winter lipstick ad: a red night train on a viaduct, a flight into one carriage window, an orbit around a woman painting her lips, a slow-motion beat and a glance into the lens. One continuous 15-second shot.
What you need 1 · Timing 2 · Blockout Install Blender 3 · References 4 · Video prompt 5 · Sound Mistakes
What you need
No 3D skills. You never open Blender yourself — you describe the scene in words, Claude builds it.
Claude With code execution turned on. It writes and runs the Blender scene and sends you an MP4.
Seedream 5.0 For stills: the first frame and the model.
Seedance 2.5 The video model. It takes your blockout as a camera reference.
ElevenLabs Optional, for music made to your timing.
one Write the shot by the second
"The camera flies to the girl" gives you a random take. Seconds give you a shot. Decide where the camera is, what it sees and where it moves — every second, for the whole clip (Seedance takes up to 15 s). This is the timing of my train ad:
0–1 s Behind snowy firs. Only the locomotive has come out onto the viaduct.
1–4 s The camera leaves the trees, catches the train two carriages back, passes 1–2 carriages.
4–4.6 s Through her open window into the carriage.
4.6–6.9 s 180° orbit around her, past the back of the compact lid, stops at 45° to her face.
6.9–9.7 s Slow motion. The camera is completely still. Lipstick across the lower lip.
9.7–10.7 s Her eyes slide into the lens.
10.7–13 s The same orbit in reverse, then back out through the window.
13–15 s The camera stops by the track, the red carriages rush past, the train leaves.
two Ask Claude for the blockout
Paste your timing into this prompt. Claude builds a grey scene from simple shapes — cones for people, boxes for train cars — animates the camera and renders a preview video.
Prompt for Claude Copy Build a grey 3D blockout in Blender for a vertical 9:16 video, 24 fps, [LENGTH] seconds.
Use simple shapes only: cones and spheres for people, boxes for objects, flat grey and a few flat colors to tell things apart.
Scene: [WHERE, WHAT IS IN IT, WHO IS WHERE AND WHERE THEY FACE].
Camera, second by second:
[PASTE YOUR TIMING]
Rules: keep one focal length while the camera is inside a space (no zooms), keep the camera locked to moving objects when it travels with them, mark each beat on the timeline.
Run it, render a preview MP4 with a seconds counter, check the frames yourself, and send me the video and the script.
Then correct it in plain words, like I did:
"The train is too short and too slow."
"Shorter start: 1 second behind the trees, then 1–2 carriages and straight to her."
"No zoom after the orbit — orbit, stop, then the same orbit back."
"In the first frame only the locomotive is visible, like on my reference."
This is what my blockout looked like — grey shapes, the right camera, the right timing:
1 s · firs and train
4.5 s · at the window
6 s · past the compact lid
8 s · slow-mo at 45°
Claude can't run Blender in your chat? Ask it for the script only and run it in Blender yourself — the next section shows how.
extra Run it in Blender yourself
Blender is free and you only need five clicks of it. Menu names can differ slightly between versions.
Install Download Blender from blender.org (Windows, Mac or Linux), install it and open it. Choose “General” on the splash screen.
Load Click the “Scripting” tab at the top → “Open” → pick the .py file Claude gave you.
Run Press the ▶ “Run Script” button. The whole scene, camera and animation appear.
Watch Go back to the “Layout” tab, hover over the 3D view, press Numpad 0 (or View → Cameras → Active Camera) to look through the camera, then Space to play.
Export Output Properties (the printer icon) → set the output folder and File Format to “FFmpeg Video”, container MPEG-4. Then View → Viewport Render Animation. You get a quick grey MP4 — that's your blockout.
Want to change something? Don't fix it by hand — tell Claude what to change and run the new script.
three Make the references
The blockout only gives motion. Everything you see comes from images. I used six:
First frame — the exact opening shot. Describe the composition in positions and percentages ("the left fir fills 40% of the frame"), not "like the reference". A small screenshot as a reference gets copied with all its blur, so use it for mood only, or not at all.
Model — an original face. Take styling, makeup and light from a reference, never the face of a real person.
Outfit — dress, fur, necklace in one image.
Product — the compact and the lipstick, on clean backgrounds.
Final result — a close-up of the finished red lips, so the colour stays exact.
My references for this ad:
First frame · Seedream
Model · original face
Outfit
Compact
Lipstick
Finished lips
Look up the real product size and write it in. My lipstick is about 7.5 cm long and 1.5 cm wide — "slightly shorter than her index finger". Without it, AI products grow or shrink.
four Give each reference one job
Upload the images first and the blockout video last. Then tell the model, loudly, what each one is for. The most important line is the one that keeps the grey shapes out of your video:
Seedance prompt skeleton Copy SCENE CONTEXT
[One or two sentences: what happens, where, when.]
ACTIVE REFERENCES
@image1 — the opening frame. 100% matches the reference.
@video1 — CAMERA PATH AND TIMING MASTER ONLY. IT IS A GREY 3D BLOCKOUT; ITS GREY SHAPES NEVER APPEAR. Follow its camera route, speed and timing exactly; everything you see is photoreal.
@image2 — the woman: [age, hair, 2–3 key features]. 100% matches the reference.
@image3 — [product, with its key details in words]. 100% matches the reference.
FORMAT MODE
One continuous shot, the camera does not cut on its own.
CAMERA
[Your timing, second by second, in the same words as for the blockout.]
ACTION
[What the person does in each time range. Keep her busy: hands always doing something.]
LIGHTING
[Sources, directions, colour temperature in Kelvin.]
OUTPUT SETTINGS
9:16, [length] seconds, real time except [x–y s] at 50% slow motion.
POSITIVE LOCKS
[What must stay the same: face, hair length, outfit, product size and colour, bare fingers…]
Write what you want, never what you don't: "her fingers are bare", not "no rings".
Give the person something to do from the first second. Otherwise she sits like a statue while the camera flies in.
Hair drifts between takes: describe its length and where it falls ("long waves lie forward over her shoulder").
five Sound: effects in the video, music separately
If Seedance says the audio didn't pass its check, ask for ambient sound and effects only: wind, train wheels, the rustle of fur, the click of the compact, the glide of lipstick. Make the music separately in ElevenLabs with your timing, and mark the slow motion musically — a tape-stop slow-down at the start of it and a tape-start rush back at the end, right into a brass hit on the glance.
Put the music about 12–15 dB under the effects. The lipstick sound is the hero.
Mistakes that cost me credits
Zooms inside the blockout A lens change reads as a weird push-in. Keep one focal length and zoom in the edit.
Speed changes mid-move Slow motion in a continuous shot can break. If it does, split the video into 2–3 clips and cut on camera motion.
The video reference decides the first frame Tie the first frame to the opening image, and make sure the blockout starts the same way.
A statue in the scene Give the person an action for every second the camera sees her.
Copying a low-res reference Describe the composition in words and use the reference only for mood.
"Enhance prompt" button It rewrites your timing and locks. Fix the prompt by hand instead.
Happy creating
Made by @dia.ai.studio — AI creative direction for fashion and beauty brands. Save this guide and tag me when you try it.
