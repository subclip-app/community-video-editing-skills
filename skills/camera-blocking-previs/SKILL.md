---
name: camera-blocking-previs
description: Camera blocking and previs for AI video. Plan the shot second by second, build the camera move as a grey 3D blockout (cones and boxes, one lens, a seconds counter), render the camera view, and give that render to the video model as the camera path and timing reference while reference images carry the look. Built on Diana's free "3D blockout to AI ad" guide, Melika Zaghari's lens numbers (U-swing, rising spiral orbit, dolly zoom from 74 to 29 mm) and Yuichiro Tsuchiya's 0.1 second one-take chase prompt. In Subclip the blockout is a three.js layer, no Blender needed. Use when someone wants previs or previz for AI video, a 3D blockout as a motion reference, exact camera control in Seedance or HappyWan, a dolly zoom, orbit or one-take shot, or wants to stop paying for random takes.
---

# Camera blocking and previs for AI video

The idea from Diana's guide: before you spend a single generation, build the camera move as a grey 3D blockout and give it to the video model as a motion reference. The model stops guessing where the camera goes, and you stop paying for random takes.

Three free guides, copied unchanged:

- [diana/3d-blockout-to-ai-ad.md](diana/3d-blockout-to-ai-ad.md): Diana's full method. Timing table, the blockout request, how to run it, six reference images, the Seedance prompt skeleton, sound, and "Mistakes that cost me credits".
- [melika/camera-in-motion-blender-seedance.md](melika/camera-in-motion-blender-seedance.md): Melika Zaghari's three moves with real numbers and a short motion prompt each.
- [yuichiro/chase-prompt.md](yuichiro/chase-prompt.md): Yuichiro Tsuchiya's full prompt for a 21 s first-person one-take chase through four countries. The page's @-mentions of the guide video did not export, so a few sentences have a blank where `@video1` was ("follow its camera path ... in ."). Read those blanks as the blockout video.

## The method

1. **Write the shot by the second.** Where the camera is, what it sees and where it moves, every second, for the whole clip. "The camera flies to the girl" gives a random take; seconds give a shot. Diana's train ad table and Yuichiro's 0.1 s beats are the models.
2. **Build the grey blockout.** Simple shapes only: cones and spheres for people, boxes for objects, flat grey plus a few flat colours to tell things apart. One focal length while the camera is inside a space (no zooms, unless the zoom is the move, like a dolly zoom). Lock the camera to moving objects when it travels with them. A seconds counter on the preview.
3. **Check it, then correct it in plain words.** Watch the frames at every beat. Fix "too short", "too slow", "first frame should show only the locomotive" and render again.
4. **Make the references.** The blockout gives only motion. The look comes from images: the exact first frame (composition in positions and percentages), the person with an original face, the outfit, the product with its real size written in words.
5. **Give each reference one job.** Upload the images first and the blockout video last. The line that matters: `@video1` is the CAMERA PATH AND TIMING MASTER ONLY, a grey 3D blockout whose grey shapes never appear. Then CAMERA in the same words as the blockout timing, ACTION for every second the person is seen, LIGHTING in Kelvin, OUTPUT SETTINGS, POSITIVE LOCKS. Diana's full skeleton is in her guide.
6. **Sound separately.** Effects in the video model; music made to the timing, about 12 to 15 dB under the effects.

## Moves with numbers

- **Dolly zoom** (Melika): the camera pushes from 3.12 m to 1.26 m while the lens widens from 74 mm to 29 mm. The face keeps its size, the gap between the flowers opens. Her check: cover the top half and watch only the flowers; if the move still reads, the shot works.
- **Profile U-swing** (Melika): a U in front of her with her feet planted, the lens opens to 10 mm at shoe level, the climb ends on the opposite profile.
- **Rising spiral orbit** (Melika): one camera guide reused for four performances (guitar, violin, drums, piano), 15 cuts in 6 s, each cut as the camera passes behind her shoulder.
- **Train flight and orbit** (Diana): behind firs, along the carriages, through the open window, a 180 degree orbit that stops 45 degrees off her face, slow motion, a glance into the lens, the same orbit back out.
- **One-take chase** (Yuichiro): a 14 mm first-person chase. Every time she passes through something (a taxi, a bus, an izakaya, a wall of leaves) the far side is a new country. His reference note tells the model the yellow block is the heroine, the grey blocks are pedestrians and the empty jungle is only there for the camera path.

## Rules that save credits

From Diana's mistakes list, in short: no zooms inside the blockout, no speed changes mid-move (split into 2 or 3 clips and cut on camera motion if slow motion breaks), make the blockout start the same way as the first-frame image, give the person an action for every second, describe a low-res reference in words instead of attaching it, and do not use an "enhance prompt" button that rewrites your timing.

## One more method, linked only

HVM Lab ([@hvmudvlab](https://www.instagram.com/hvmudvlab/)) shot "five lives in one take" with a grey clay previz and HappyWan Prime ([reel](https://www.instagram.com/reels/DhWSwpezUyg/)). Their guide is personal use only, so nothing of it is copied here. In our words, the ideas worth trying: plan the route as a table of time, action and camera; time the camera keys to the music tempo so the beats land on moves; leave the clay faces blank so the model does not copy them; render one clean camera view for the model and a separate overhead view for the reel; and when stacking two clips in a split screen, hold a frame or two to fix small drift.

## Reference

Our own free tests, made in Subclip with three.js, no AI model:

- [examples/test-threejs-dolly-zoom-blockout.mp4](examples/test-threejs-dolly-zoom-blockout.mp4): Melika's dolly zoom rebuilt with her numbers, 9:16, 5 s, with a seconds and lens readout.
- [examples/test-threejs-vs-blender-dolly-zoom.mp4](examples/test-threejs-vs-blender-dolly-zoom.mp4): her Blender previz above our three.js rig view, then her Seedance 2.6 shot above our camera view.
- [examples/test-threejs-train-window-orbit-blockout.mp4](examples/test-threejs-train-window-orbit-blockout.mp4): the first 7 s of Diana's train ad timing as a three.js blockout.
- [examples/test-threejs-vs-blender-train-orbit.mp4](examples/test-threejs-vs-blender-train-orbit.mp4): her Blender and Claude blockout next to ours.
- [examples/test-reference-full.mp4](examples/test-reference-full.mp4) and its [contact sheet](examples/test-reference-contact-sheet.jpg).

What was easier and harder than Blender: [references/threejs-vs-blender.md](references/threejs-vs-blender.md). The dolly zoom layer, ready to paste: [references/threejs-dolly-zoom-layer.md](references/threejs-dolly-zoom-layer.md). The same move as a motion reference into Seedance, against the same prompt as text only (Seedance 2.6 Flash, 5 s, 9:16, 720p):

- [examples/test-seedance-dolly-zoom-blockout-guided.mp4](examples/test-seedance-dolly-zoom-blockout-guided.mp4): A, with our blockout as `@video1`. Her face stays the same size from 0 to 5 s and the poppy swells into the right edge on time, so the camera path came through. The background barely stretches, and the blockout's white balls came through literally as round white pom-pom flowers.
- [examples/test-seedance-dolly-zoom-text-only.mp4](examples/test-seedance-dolly-zoom-text-only.mp4): B, text only. Real wildflowers and a better look, but the move is a plain push in: her face grows by about a quarter and the poppy stays a soft blob in front.
- [examples/test-seedance-dolly-zoom-a-vs-b.mp4](examples/test-seedance-dolly-zoom-a-vs-b.mp4): both side by side. The blockout carries the move; the text carries the look. Tell the model what each grey shape becomes in plain words, and do not call the props "balls".

From the creators' reels: Diana's ad in three beats and in full, Melika's five Blender previz moves, her dolly zoom result and her reel in full, and Yuichiro's chase in five worlds and in full.

## In Subclip

Read [SUBCLIP.md](SUBCLIP.md). The blockout, the generation and the edit all happen in one Subclip project.

Original guides: "3D blockout to AI ad" by Diana ([@dia.ai.studio](https://www.instagram.com/dia.ai.studio/)), from her reel https://www.instagram.com/reels/Dg9ml-RBpV0/; "Camera in Motion | Blender × Seedance 2.6" by Melika Zaghari ([@melikazaghari](https://www.instagram.com/melikazaghari/)), from her reel https://www.instagram.com/reels/DhN77QNPz-8/; "chase" by Yuichiro Tsuchiya ([@yuichiro_tsuchiya](https://www.instagram.com/yuichiro_tsuchiya/)), from his reel https://www.instagram.com/reels/Dd1YAlJBocb/. License not stated, copied unchanged with credit.
