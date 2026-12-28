Original guides by <a href="https://www.instagram.com/dia.ai.studio/" rel="nofollow">Diana</a> from <a href="https://www.instagram.com/reels/Dg9ml-RBpV0/" rel="nofollow">her blockout to AI ad reel</a>, <a href="https://www.instagram.com/melikazaghari/" rel="nofollow">Melika Zaghari</a> from <a href="https://www.instagram.com/reels/DhN77QNPz-8/" rel="nofollow">her Blender to Seedance reel</a> and <a href="https://www.instagram.com/yuichiro_tsuchiya/" rel="nofollow">Yuichiro Tsuchiya</a> from <a href="https://www.instagram.com/reels/Dd1YAlJBocb/" rel="nofollow">his one-take chase reel</a>, copied unchanged with credit.

# Camera blocking and previs for AI video: a grey 3D blockout as the camera path

<!-- cli:start -->
> Install from your terminal: `npx @subclip/community-skills install camera-blocking-previs`
<!-- cli:end -->

Stop paying for random takes. Plan the shot second by second, block the camera move in a grey 3D scene (cones for people, boxes for objects, one lens), render the camera view, and give that render to the video model as the camera path and timing master. The reference images carry the look; the grey shapes never appear.

Three creators show how: Diana's full method for a one-shot lipstick ad on a night train, Melika Zaghari's moves with real lens numbers (a dolly zoom from 74 mm to 29 mm while the camera travels from 3.12 m to 1.26 m), and Yuichiro Tsuchiya's 21 s first-person chase timed to a tenth of a second. Their guides are copied unchanged in [diana/](diana/), [melika/](melika/) and [yuichiro/](yuichiro/).

They block in Blender. In Subclip the blockout is a three.js layer in the same project as the edit, with nothing to install. We rebuilt Melika's dolly zoom and the first 7 seconds of Diana's train ad that way and put them next to their Blender versions: see the examples and our [three.js vs Blender notes](references/threejs-vs-blender.md).

The format this copies: [Diana's reel](https://www.instagram.com/reels/Dg9ml-RBpV0/) ([@dia.ai.studio](https://www.instagram.com/dia.ai.studio/)), [Melika Zaghari's reel](https://www.instagram.com/reels/DhN77QNPz-8/) ([@melikazaghari](https://www.instagram.com/melikazaghari/)) and [Yuichiro Tsuchiya's reel](https://www.instagram.com/reels/Dd1YAlJBocb/) ([@yuichiro_tsuchiya](https://www.instagram.com/yuichiro_tsuchiya/)).

## The method

1. Write the shot by the second: where the camera is, what it sees, how it moves.
2. Build the grey blockout: simple shapes, one focal length per space, a seconds counter.
3. Check every beat and correct it in plain words.
4. Make the reference images: first frame, person, outfit, product with its real size.
5. Prompt with each reference given one job, and the blockout as `@video1`, camera path and timing only.
6. Effects from the video model, music made to the timing.

## Install

In Subclip: **Skills > Add skill**, paste `https://github.com/subclip-app/community-video-editing-skills/tree/main/skills/camera-blocking-previs`. In Claude Code, Codex or Cursor: `npx @subclip/community-skills install camera-blocking-previs`.

## Try it

- "Use the camera blocking skill. Block a dolly zoom on my product on a desk, 5 seconds, 9:16, then quote the Seedance shot."
- "Plan a 10 second orbit around a dancer by the second and build the grey blockout."
- "Turn my storyboard into a one-take blockout through three rooms, then write the prompt with the blockout as @video1."

## What is inside

- `SKILL.md`: the method, the moves with numbers and the rules that save credits.
- `SUBCLIP.md`: written by Subclip. The timing table, the three.js blockout, the export, the references and the shot, all in Subclip.
- `diana/`, `melika/`, `yuichiro/`: their guides, unchanged.
- `references/threejs-dolly-zoom-layer.md`: our dolly zoom layer with Melika's numbers, ready to paste.
- `references/threejs-vs-blender.md`: what was easier and harder than Blender in our tests.
- `examples/`: our three.js tests and side by sides, then clips cut from each creator's reel and each reel in full.

<!-- examples:start -->

## Examples

<p align="center"><a href="examples/test-threejs-dolly-zoom-blockout.mp4"><img src="https://subclipweb.subclip.app/agent-skills/community-readme/camera-blocking-previs/test-threejs-dolly-zoom-blockout.gif?v=2" alt="Test output: Melika's dolly zoom numbers as a grey three.js blockout in Subclip, 3.12 to 1.26 m, 74 to 29 mm, 9:16. No AI model." height="480"></a><br><sub>Test output: Melika's dolly zoom numbers as a grey three.js blockout in Subclip, 3.12 to 1.26 m, 74 to 29 mm, 9:16. No AI model. <a href="examples/test-threejs-dolly-zoom-blockout.mp4">Play with sound</a></sub></p>

<p align="center"><a href="examples/test-threejs-vs-blender-dolly-zoom.mp4"><img src="https://subclipweb.subclip.app/agent-skills/community-readme/camera-blocking-previs/test-threejs-vs-blender-dolly-zoom.gif?v=2" alt="Test output: her Blender previz above our three.js rig, then her Seedance 2.6 shot above our camera view. No AI model in ours." height="480"></a><br><sub>Test output: her Blender previz above our three.js rig, then her Seedance 2.6 shot above our camera view. No AI model in ours. <a href="examples/test-threejs-vs-blender-dolly-zoom.mp4">Play with sound</a></sub></p>

<p align="center"><a href="examples/test-threejs-train-window-orbit-blockout.mp4"><img src="https://subclipweb.subclip.app/agent-skills/community-readme/camera-blocking-previs/test-threejs-train-window-orbit-blockout.gif?v=2" alt="Test output: Diana's first 7 s as a three.js blockout: firs, carriages, through the window, 180 degree orbit. No AI model." height="480"></a><br><sub>Test output: Diana's first 7 s as a three.js blockout: firs, carriages, through the window, 180 degree orbit. No AI model. <a href="examples/test-threejs-train-window-orbit-blockout.mp4">Play with sound</a></sub></p>

<p align="center"><a href="examples/test-threejs-vs-blender-train-orbit.mp4"><img src="https://subclipweb.subclip.app/agent-skills/community-readme/camera-blocking-previs/test-threejs-vs-blender-train-orbit.gif?v=2" alt="Test output: Diana's Blender and Claude blockout next to our three.js blockout of the same timing. No AI model in ours." height="480"></a><br><sub>Test output: Diana's Blender and Claude blockout next to our three.js blockout of the same timing. No AI model in ours. <a href="examples/test-threejs-vs-blender-train-orbit.mp4">Play with sound</a></sub></p>

<p align="center"><a href="examples/test-seedance-dolly-zoom-blockout-guided.mp4"><img src="https://subclipweb.subclip.app/agent-skills/community-readme/camera-blocking-previs/test-seedance-dolly-zoom-blockout-guided.gif?v=2" alt="Our test A: Seedance 2.6 Flash with our three.js dolly zoom as @video1. Her face holds its size, but the white balls became round flowers." height="480"></a><br><sub>Our test A: Seedance 2.6 Flash with our three.js dolly zoom as @video1. Her face holds its size, but the white balls became round flowers. <a href="examples/test-seedance-dolly-zoom-blockout-guided.mp4">Play with sound</a></sub></p>

<p align="center"><a href="examples/test-seedance-dolly-zoom-text-only.mp4"><img src="https://subclipweb.subclip.app/agent-skills/community-readme/camera-blocking-previs/test-seedance-dolly-zoom-text-only.gif?v=2" alt="Our test B: the same prompt as text only on Seedance 2.6 Flash. Real wildflowers, but it plays as a plain push in and her face grows." height="480"></a><br><sub>Our test B: the same prompt as text only on Seedance 2.6 Flash. Real wildflowers, but it plays as a plain push in and her face grows. <a href="examples/test-seedance-dolly-zoom-text-only.mp4">Play with sound</a></sub></p>

<p align="center"><a href="examples/test-seedance-dolly-zoom-a-vs-b.mp4"><img src="https://subclipweb.subclip.app/agent-skills/community-readme/camera-blocking-previs/test-seedance-dolly-zoom-a-vs-b.gif?v=2" alt="Both Seedance tests side by side: A with the blockout as the camera path (left), B text only (right). Only A keeps the dolly zoom." width="480"></a><br><sub>Both Seedance tests side by side: A with the blockout as the camera path (left), B text only (right). Only A keeps the dolly zoom. <a href="examples/test-seedance-dolly-zoom-a-vs-b.mp4">Play with sound</a></sub></p>

<p align="center"><a href="examples/test-reference-full.mp4"><img src="https://subclipweb.subclip.app/agent-skills/community-readme/camera-blocking-previs/test-reference-full.gif?v=2" alt="Test output: our full reference, both three.js tests and both side by sides, with a CC0 music bed. No AI model." height="480"></a><br><sub>Test output: our full reference, both three.js tests and both side by sides, with a CC0 music bed. No AI model. <a href="examples/test-reference-full.mp4">Play with sound</a></sub></p>

<p align="center"><img src="examples/test-reference-contact-sheet.jpg" alt="Test output: one frame per second of our reference video." width="720"><br><sub>Test output: one frame per second of our reference video.</sub></p>

<p align="center"><a href="examples/diana-1-train-to-window.mp4"><img src="https://subclipweb.subclip.app/agent-skills/community-readme/camera-blocking-previs/diana-1-train-to-window.gif?v=2" alt="From the creator's reel: Diana's blockout and Seedance 2.5 side by side. Out of the firs, along the train, to her window." width="480"></a><br><sub>From the creator's reel: Diana's blockout and Seedance 2.5 side by side. Out of the firs, along the train, to her window. <a href="examples/diana-1-train-to-window.mp4">Play with sound</a></sub></p>

<p align="center"><a href="examples/diana-2-orbit-and-glance.mp4"><img src="https://subclipweb.subclip.app/agent-skills/community-readme/camera-blocking-previs/diana-2-orbit-and-glance.gif?v=2" alt="From the creator's reel: the orbit inside the carriage, the lipstick and the glance into the lens. Diana, Seedance 2.5." width="480"></a><br><sub>From the creator's reel: the orbit inside the carriage, the lipstick and the glance into the lens. Diana, Seedance 2.5. <a href="examples/diana-2-orbit-and-glance.mp4">Play with sound</a></sub></p>

<p align="center"><a href="examples/diana-3-back-out-to-the-track.mp4"><img src="https://subclipweb.subclip.app/agent-skills/community-readme/camera-blocking-previs/diana-3-back-out-to-the-track.gif?v=2" alt="From the creator's reel: the camera stops by the track as the red carriages rush past. Diana, Seedance 2.5." width="480"></a><br><sub>From the creator's reel: the camera stops by the track as the red carriages rush past. Diana, Seedance 2.5. <a href="examples/diana-3-back-out-to-the-track.mp4">Play with sound</a></sub></p>

<p align="center"><a href="examples/diana-full-reel-blockout-to-ad.mp4"><img src="https://subclipweb.subclip.app/agent-skills/community-readme/camera-blocking-previs/diana-full-reel-blockout-to-ad.gif?v=2" alt="From the creator's reel: Diana's concept ad in full, Blender and Claude blockout left, Seedance 2.5 right." height="480"></a><br><sub>From the creator's reel: Diana's concept ad in full, Blender and Claude blockout left, Seedance 2.5 right. <a href="examples/diana-full-reel-blockout-to-ad.mp4">Play with sound</a></sub></p>

<details><summary>More example videos</summary>

<ul><li><a href="examples/melika-1-u-swing-blender-previz.mp4">From the creator's reel: Melika Zaghari's profile U-swing in Blender, from shoe level to the opposite profile.</a></li><li><a href="examples/melika-2-rising-spiral-orbit-blender-previz.mp4">From the creator's reel: the rising spiral orbit in Blender, one camera guide for four performances.</a></li><li><a href="examples/melika-3-dolly-zoom-blender-previz.mp4">From the creator's reel: the dolly zoom in Blender, camera 3.12 to 1.26 m, lens 74 to 29 mm.</a></li><li><a href="examples/melika-3-dolly-zoom-seedance.mp4">From the creator's reel: Melika Zaghari's dolly zoom shot, Seedance 2.6 on Higgsfield, with her own title type.</a></li><li><a href="examples/melika-4-crane-drop-blender-previz.mp4">From the creator's reel: a top-down crane drop through a crowd in Blender (not in her guide).</a></li><li><a href="examples/melika-5-pull-back-blender-previz.mp4">From the creator's reel: a pull back through a clothes rack in Blender (not in her guide).</a></li><li><a href="examples/melika-full-reel-camera-in-motion.mp4">From the creator's reel: Melika Zaghari's reel from the orbit on, Blender previz above, Seedance 2.6 below. Platform header cropped.</a></li><li><a href="examples/yuichiro-1-new-york-taxi.mp4">From the creator's reel: Yuichiro Tsuchiya's chase, New York into the taxi. Seedance 2.5 above, Blender blockout below.</a></li><li><a href="examples/yuichiro-2-london-bus.mp4">From the creator's reel: out of the taxi onto Westminster Bridge and the bus. Seedance 2.5 above, Blender below.</a></li><li><a href="examples/yuichiro-3-tokyo-alley.mp4">From the creator's reel: through the bus into a Tokyo alley and an izakaya. Seedance 2.5 above, Blender below.</a></li><li><a href="examples/yuichiro-4-jungle.mp4">From the creator's reel: the jungle, nearly empty in the blockout on purpose. Seedance 2.5 above, Blender below.</a></li><li><a href="examples/yuichiro-5-salt-flat.mp4">From the creator's reel: the salt flat ending, the chaser falls. Seedance 2.5 above, Blender below.</a></li><li><a href="examples/yuichiro-full-reel-one-take-chase.mp4">From the creator's reel: Yuichiro Tsuchiya's one-take chase in full. Tool logo row cropped out.</a></li></ul>

</details>

<p align="center"><sub>Our three.js tests and two Seedance 2.6 Flash tests made in Subclip, then clips from the reels of Diana instagram.com/reels/Dg9ml-RBpV0, Melika Zaghari instagram.com/reels/DhN77QNPz-8 and Yuichiro Tsuchiya instagram.com/reels/Dd1YAlJBocb. Platform headers and logo rows are cropped out.</sub></p>

<!-- examples:end -->
