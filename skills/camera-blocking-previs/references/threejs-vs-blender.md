# three.js in Subclip vs Blender: our test notes

Written by Subclip after our own free tests on 2026-12-28. The creators in this skill block their moves in Blender. We built two of their moves as grey three.js scenes in Subclip Remotion layers instead, and put them next to their Blender versions. Watch them: [dolly zoom side by side](../examples/test-threejs-vs-blender-dolly-zoom.mp4), [train and orbit side by side](../examples/test-threejs-vs-blender-train-orbit.mp4).

## Test A: Melika Zaghari's dolly zoom

Her numbers: camera from 3.12 m to 1.26 m, lens from 74 mm to 29 mm, a red poppy close to the lens on the right, two banks of white flowers behind her. We rendered it 9:16 for 5 s, then a 3.54 s version next to her Blender panel (10.00 to 13.54 s of her reel).

- The move reads. Her head keeps the same size from 0 s to 5 s while the flower rows spread apart and the poppy grows from a small ball to a big red shape at the frame edge.
- Hitting her exact numbers took one formula (field of view from the focal length on the 36 mm long side). In Blender you type the lens and the distance into the camera panel; in three.js you convert them yourself, and that is easy to get wrong.
- Her Blender panel is a viewport seen from the side, with a posed human figure, a camera gizmo and a cyan path. three.js has none of these built in: we modeled the camera body, a see-through frustum and the path line, and used cylinders and spheres for her. It looks rougher than hers, but the camera path is the same.
- Something we noticed in her reel: the Blender panel pushes in, while the edited Seedance shot below it starts wide and close and ends long. She says she reversed another move in the edit, so this one may be reversed too. Check your result's direction against the blockout.

## Test B: Diana's train, window and orbit

Her timing for the first 7 s: behind snowy firs with only the locomotive on the viaduct (0 to 1 s), out of the trees and along the carriages (1 to 4 s), through her open window (4 to 4.6 s), a 180 degree orbit that stops 45 degrees off her face (4.6 to 6.9 s). We kept one lens (30 mm) the whole time, as her guide says.

- Locking the camera to a moving train was simple: we wrote the camera path in the train's own space and added the train's offset each frame.
- Flying through a window needs a real hole. three.js has no boolean cut, so the carriage side is four wall panels around an opening, drawn double sided so the walls also show from inside.
- Getting the opening right took three rounds of frame checks: the first firs were out of frame, then the camera flew through a tree, then the path hugged the carriages too closely. Each round was a short source edit and a `view_frame` call, a few seconds each.
- Side by side with her blockout, the beats line up: firs, carriages, window, cone and sphere woman, compact and lipstick. Her reel runs faster than her seconds counter (her counter reads 8 s at 6.9 s of the reel), so the two halves drift a little in time.

## What was easier in three.js

- Nothing to install. The scene lives in the Subclip project next to the edit, and the render is a normal export (our 26 s reference exported in about 2.5 minutes).
- Frame checks are instant: `view_frame` returned a frame in 0.2 to 0.6 s, so we could fix framing by looking, not guessing.
- Numbers are exact and repeatable. Distance, lens and timing come from props, so a new take is a prop change.
- One layer gives both views: `mode: pov` for the motion reference and `mode: rig` for the reel's "how it was made" panel.

## What was harder in three.js

- No ready assets. Blender users pull in a posed mannequin or a model; we built people from cones and spheres. A GLB model could be added with Subclip's 3D tools, which we did not test here.
- No viewport gizmos. The camera body, frustum and path are things you model yourself.
- No booleans, no physical camera panel, no depth of field or motion blur unless you write them.
- Framing by code takes a few rounds. Aim points and rig camera angles were trial and error.

## What did not matter

The grey look. The video model only takes the camera route and timing from the blockout, as Diana's prompt says, so rough shapes are fine. Keep a few flat colours to tell things apart (red train, yellow lit windows, a red poppy).

## Still to test (paid)

We prepared, but did not run, one Seedance 2.6 shot (5 s, 720p, 9:16) with the clean three.js dolly zoom as `@video1`, and the same move as text only. Both are quoted at about 88 credits each. Until then we have not proven that a three.js render steers the model as well as a Blender render.
