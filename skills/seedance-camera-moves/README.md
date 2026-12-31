Original guides by <a href="https://www.instagram.com/andyhan.ai/" rel="nofollow">Andy Han</a> from <a href="https://www.instagram.com/reels/DhPe7qlxyEE/" rel="nofollow">his 6 camera moves reel</a> and <a href="https://www.instagram.com/reels/DhWCNiXRO2Y/" rel="nofollow">his 6 more camera moves reel</a>, and by <a href="https://www.instagram.com/sferro21/" rel="nofollow">Simone Ferretti</a> from <a href="https://www.instagram.com/reels/DhQq6zvs2JE/" rel="nofollow">his 10 car camera moves reel</a>, copied unchanged with credit.

# Seedance camera moves: 12 camera movements and 10 car chase shots, with the exact prompts

<!-- cli:start -->
> Install from your terminal: `npx @subclip/community-skills install seedance-camera-moves`
<!-- cli:end -->

Twenty two camera moves for AI video, each with the exact Seedance prompt behind the shot. The trick is in one line from Andy Han's guide: a camera term is only a name tag. "Dolly in" does not say where the camera starts, how fast it moves or where it stops, so every prompt spells that out in seconds. Andy blocks each move in Blender first with grey stand-ins and a camera path, then Seedance shoots it. Simone Ferretti shoots one car chase ten ways and gives the lens for each move: a dolly zoom from 46 to 24 mm, a wheel cam 25 cm above the road, an FPV drone dive at 24 mm.

Both free guides are copied unchanged: Andy's in [andyhan/](andyhan/) (the 12 move guide and the earlier 6 move guide) and Simone's in [sferro21/](sferro21/). The examples start with our own orbit test made in Subclip ([prompt](examples/test-orbit-prompt.txt)), then every move from their reels, plus each new reel in full.

The format this copies: [Andy Han's reel](https://www.instagram.com/reels/DhWCNiXRO2Y/) ([@andyhan.ai](https://www.instagram.com/andyhan.ai/)) and [Simone Ferretti's reel](https://www.instagram.com/reels/DhQq6zvs2JE/) ([@sferro21](https://www.instagram.com/sferro21/)).

## Andy Han's 12 camera moves

- **Tilt shot**: the camera stays put and looks up. Start on a detail, end on the face.
- **Pan shot**: the camera stays put and turns sideways. Save the reveal for the end of the turn.
- **Dolly shot (dolly in)**: the camera moves toward someone. The room falls away until it is only them.
- **Tracking shot**: the camera runs alongside someone. You feel the rush with them.
- **Orbit shot**: the camera circles someone. Hide something in front, then come around to it.
- **Pull back**: the camera moves away. The wider it gets, the more you find out.
- **Whip pan**: the camera snaps sideways so fast the picture blurs, following a look.
- **Tilt down**: the faces tell one story, the detail below changes it.
- **Follow**: the camera walks behind someone, then they turn around.
- **Slide**: the camera moves sideways and a wall crossing the frame hides the reveal.
- **Crane up (crane shot)**: start too close to know where we are, then rise until the height explains it.
- **Push through**: the camera goes through a window or doorway and the story changes inside.

## Simone Ferretti's 10 car chase moves

Drone dive (24 mm), wheel cam (25 mm), top-down (21 mm), orbit (25 mm), push-in through the windshield (32 mm), whip pan (28 mm), car to car (28 mm), dolly zoom (46 to 24 mm), chase cam (21 mm) and free fall (24 mm). Each has a "when to use it" line and a camera block you paste as it is.

## Install

In Subclip: **Skills > Add skill**, paste `https://github.com/subclip-app/community-video-editing-skills/tree/main/skills/seedance-camera-moves`. In Claude Code, Codex or Cursor: `npx @subclip/community-skills install seedance-camera-moves`.

## Try it

- "Use the Seedance camera moves skill. Make the orbit shot with my own character on a rooftop at night."
- "Give me a whip pan prompt: she hears something and the camera snaps to him across the street, 5 seconds."
- "Keep Simone's dolly zoom camera block and put a motorbike in a tunnel around it."

## What is inside

- `SKILL.md`: the rule, all 22 moves and how to run them.
- `SUBCLIP.md`: written by Subclip. Portrait, shot, optional 3D blocking and the reel layout, all in Subclip.
- `andyhan/`: his guides, unchanged: the text of the 12 move and 6 move guides (the PDFs are in `examples/andyhan/` (installed with `--with-examples`)), with every video prompt and the portrait prompts.
- `sferro21/`: his guide, unchanged: its text with all ten prompts and lenses (the PDF is in `examples/sferro21/` (installed with `--with-examples`)).
- `examples/`: our orbit test and its prompt, then each move from their reels, and the new reels in full.

Related: [consistent-character-camera-moves](../consistent-character-camera-moves/) has 30+ more moves in a mid-century 2D style, with a character sheet and a location sheet to keep one character the same in every shot.

<!-- examples:start -->

## Examples

<p align="center"><a href="examples/test-orbit-seedance.mp4"><img src="https://subclipweb.subclip.app/agent-skills/community-readme/seedance-camera-moves/test-orbit-seedance.gif?v=2" alt="Test output: our orbit shot with his prompt structure on a new story, Seedance 2.6 Flash in Subclip, 5 s 720p with audio." width="480"></a><br><sub>Test output: our orbit shot with his prompt structure on a new story, Seedance 2.6 Flash in Subclip, 5 s 720p with audio. <a href="examples/test-orbit-seedance.mp4">Play with sound</a></sub></p>

<p align="center"><a href="examples/andyhan-1-tilt-blender-blocking.mp4"><img src="https://subclipweb.subclip.app/agent-skills/community-readme/seedance-camera-moves/andyhan-1-tilt-blender-blocking.gif?v=2" alt="From the creator's reel: tilt, blocked in Blender. The camera stays put and tilts from the boots up to the face." width="480"></a><br><sub>From the creator's reel: tilt, blocked in Blender. The camera stays put and tilts from the boots up to the face. <a href="examples/andyhan-1-tilt-blender-blocking.mp4">Play with sound</a></sub></p>

<p align="center"><a href="examples/andyhan-1-tilt-seedance.mp4"><img src="https://subclipweb.subclip.app/agent-skills/community-readme/seedance-camera-moves/andyhan-1-tilt-seedance.gif?v=2" alt="From the creator's reel: tilt shot from Prompt 1 by Andy Han, Seedance 2.6 on Higgsfield. Work boots, a gift envelope, then his face." width="480"></a><br><sub>From the creator's reel: tilt shot from Prompt 1 by Andy Han, Seedance 2.6 on Higgsfield. Work boots, a gift envelope, then his face. <a href="examples/andyhan-1-tilt-seedance.mp4">Play with sound</a></sub></p>

<p align="center"><a href="examples/andyhan-2-pan-blender-blocking.mp4"><img src="https://subclipweb.subclip.app/agent-skills/community-readme/seedance-camera-moves/andyhan-2-pan-blender-blocking.gif?v=2" alt="From the creator's reel: pan, blocked in Blender. The camera turns from her to the empty chair." width="480"></a><br><sub>From the creator's reel: pan, blocked in Blender. The camera turns from her to the empty chair. <a href="examples/andyhan-2-pan-blender-blocking.mp4">Play with sound</a></sub></p>

<p align="center"><a href="examples/andyhan-2-pan-seedance.mp4"><img src="https://subclipweb.subclip.app/agent-skills/community-readme/seedance-camera-moves/andyhan-2-pan-seedance.gif?v=2" alt="From the creator's reel: pan shot from Prompt 2 by Andy Han, Seedance 2.6 on Higgsfield. Breakfast, then a firefighter's jacket." width="480"></a><br><sub>From the creator's reel: pan shot from Prompt 2 by Andy Han, Seedance 2.6 on Higgsfield. Breakfast, then a firefighter's jacket. <a href="examples/andyhan-2-pan-seedance.mp4">Play with sound</a></sub></p>

<p align="center"><a href="examples/andyhan-3-dolly-in-blender-blocking.mp4"><img src="https://subclipweb.subclip.app/agent-skills/community-readme/seedance-camera-moves/andyhan-3-dolly-in-blender-blocking.gif?v=2" alt="From the creator's reel: dolly in, blocked in Blender. The camera travels down the long table." width="480"></a><br><sub>From the creator's reel: dolly in, blocked in Blender. The camera travels down the long table. <a href="examples/andyhan-3-dolly-in-blender-blocking.mp4">Play with sound</a></sub></p>

<p align="center"><a href="examples/andyhan-3-dolly-in-seedance.mp4"><img src="https://subclipweb.subclip.app/agent-skills/community-readme/seedance-camera-moves/andyhan-3-dolly-in-seedance.gif?v=2" alt="From the creator's reel: dolly shot from Prompt 3 by Andy Han, Seedance 2.6 on Higgsfield. A loud dinner ends on one face in tears." width="480"></a><br><sub>From the creator's reel: dolly shot from Prompt 3 by Andy Han, Seedance 2.6 on Higgsfield. A loud dinner ends on one face in tears. <a href="examples/andyhan-3-dolly-in-seedance.mp4">Play with sound</a></sub></p>

<p align="center"><a href="examples/andyhan-4-tracking-blender-blocking.mp4"><img src="https://subclipweb.subclip.app/agent-skills/community-readme/seedance-camera-moves/andyhan-4-tracking-blender-blocking.gif?v=2" alt="From the creator's reel: tracking, blocked in Blender. The camera runs beside him down the corridor." width="480"></a><br><sub>From the creator's reel: tracking, blocked in Blender. The camera runs beside him down the corridor. <a href="examples/andyhan-4-tracking-blender-blocking.mp4">Play with sound</a></sub></p>

<p align="center"><a href="examples/andyhan-4-tracking-seedance.mp4"><img src="https://subclipweb.subclip.app/agent-skills/community-readme/seedance-camera-moves/andyhan-4-tracking-seedance.gif?v=2" alt="From the creator's reel: tracking shot from Prompt 4 by Andy Han, Seedance 2.6 on Higgsfield. A graduate races a hospital bed." width="480"></a><br><sub>From the creator's reel: tracking shot from Prompt 4 by Andy Han, Seedance 2.6 on Higgsfield. A graduate races a hospital bed. <a href="examples/andyhan-4-tracking-seedance.mp4">Play with sound</a></sub></p>

<p align="center"><a href="examples/andyhan-5-orbit-blender-blocking.mp4"><img src="https://subclipweb.subclip.app/agent-skills/community-readme/seedance-camera-moves/andyhan-5-orbit-blender-blocking.gif?v=2" alt="From the creator's reel: orbit, blocked in Blender. A half circle from behind her to the front." width="480"></a><br><sub>From the creator's reel: orbit, blocked in Blender. A half circle from behind her to the front. <a href="examples/andyhan-5-orbit-blender-blocking.mp4">Play with sound</a></sub></p>

<p align="center"><a href="examples/andyhan-5-orbit-seedance.mp4"><img src="https://subclipweb.subclip.app/agent-skills/community-readme/seedance-camera-moves/andyhan-5-orbit-seedance.gif?v=2" alt="From the creator's reel: orbit shot from Prompt 5 by Andy Han, Seedance 2.6 on Higgsfield. The circle reveals the life vest she holds." width="480"></a><br><sub>From the creator's reel: orbit shot from Prompt 5 by Andy Han, Seedance 2.6 on Higgsfield. The circle reveals the life vest she holds. <a href="examples/andyhan-5-orbit-seedance.mp4">Play with sound</a></sub></p>

<p align="center"><a href="examples/andyhan-6-pull-back-blender-blocking.mp4"><img src="https://subclipweb.subclip.app/agent-skills/community-readme/seedance-camera-moves/andyhan-6-pull-back-blender-blocking.gif?v=2" alt="From the creator's reel: pull back, blocked in Blender. The camera backs straight down the aisle." width="480"></a><br><sub>From the creator's reel: pull back, blocked in Blender. The camera backs straight down the aisle. <a href="examples/andyhan-6-pull-back-blender-blocking.mp4">Play with sound</a></sub></p>

<details><summary>More example videos</summary>

<ul><li><a href="examples/andyhan-6-pull-back-seedance.mp4">From the creator's reel: pull back from Prompt 6 by Andy Han, Seedance 2.6 on Higgsfield. The groom smiles, then the dropped bouquet.</a></li><li><a href="examples/andyhan-7-whip-pan-blender-blocking.mp4">From the creator's reel: whip pan, blocked in Blender. The camera holds on her, then snaps right to him.</a></li><li><a href="examples/andyhan-7-whip-pan-seedance.mp4">From the creator's reel: whip pan from Prompt 7 by Andy Han, Seedance 2.6 on Higgsfield. Her look, then him across the street.</a></li><li><a href="examples/andyhan-8-tilt-down-blender-blocking.mp4">From the creator's reel: tilt down, blocked in Blender. The angle drops from the hug to their hands.</a></li><li><a href="examples/andyhan-8-tilt-down-seedance.mp4">From the creator's reel: tilt down from Prompt 8 by Andy Han, Seedance 2.6 on Higgsfield. The cold hug, then the handcuffs.</a></li><li><a href="examples/andyhan-9-follow-blender-blocking.mp4">From the creator's reel: follow, blocked in Blender. The camera walks behind her up the alley.</a></li><li><a href="examples/andyhan-9-follow-seedance.mp4">From the creator's reel: follow shot from Prompt 9 by Andy Han, Seedance 2.6 on Higgsfield. She drags her suitcase, then turns.</a></li><li><a href="examples/andyhan-10-slide-blender-blocking.mp4">From the creator's reel: slide, blocked in Blender. The camera moves sideways through the shared wall.</a></li><li><a href="examples/andyhan-10-slide-seedance.mp4">From the creator's reel: slide from Prompt 10 by Andy Han, Seedance 2.6 on Higgsfield. Two flats, one wall, both on the floor.</a></li><li><a href="examples/andyhan-11-crane-up-blender-blocking.mp4">From the creator's reel: crane up, blocked in Blender. The camera hangs above the bed and turns.</a></li><li><a href="examples/andyhan-11-crane-up-seedance.mp4">From the creator's reel: crane shot from Prompt 11 by Andy Han, Seedance 2.6 on Higgsfield. The couple turns out to lie in a hospital bed.</a></li><li><a href="examples/andyhan-12-push-through-blender-blocking.mp4">From the creator's reel: push through, blocked in Blender. The camera travels in through the shop window.</a></li><li><a href="examples/andyhan-12-push-through-seedance.mp4">From the creator's reel: push through from Prompt 12 by Andy Han, Seedance 2.6 on Higgsfield. The groom is really the tailor.</a></li><li><a href="examples/andyhan-full-reel-part-2-moves-7-to-12.mp4">From the creator's reel: Andy Han's second reel in full, moves 7 to 12, Blender on top and Seedance 2.6 below. End card cut.</a></li><li><a href="examples/sferro21-01-drone-dive.mp4">From the creator's reel: drone dive, 24 mm. An FPV dive off the slope that levels out behind the red sedan. Simone Ferretti, Seedance 2.6.</a></li><li><a href="examples/sferro21-02-wheel-cam.mp4">From the creator's reel: wheel cam, 25 mm. Bolted 25 cm above the road beside the front wheel. Simone Ferretti, Seedance 2.6.</a></li><li><a href="examples/sferro21-03-top-down.mp4">From the creator's reel: top-down, 21 mm. Straight down on the hairpins: who is ahead and how close. Simone Ferretti, Seedance 2.6.</a></li><li><a href="examples/sferro21-04-orbit.mp4">From the creator's reel: orbit, 25 mm. A camera car sweeps around the sedan with the SUV behind it. Simone Ferretti, Seedance 2.6.</a></li><li><a href="examples/sferro21-05-push-in.mp4">From the creator's reel: push-in, 32 mm. Through the windshield to the calm driver's face. Simone Ferretti, Seedance 2.6.</a></li><li><a href="examples/sferro21-06-whip-pan.mp4">From the creator's reel: whip pan, 28 mm. From the passenger seat, the camera snaps to the threat. Simone Ferretti, Seedance 2.6.</a></li><li><a href="examples/sferro21-07-car-to-car.mp4">From the creator's reel: car to car, 28 mm. One unbroken flight from the hunter to the hunted. Simone Ferretti, Seedance 2.6.</a></li><li><a href="examples/sferro21-08-dolly-zoom.mp4">From the creator's reel: dolly zoom, 46 to 24 mm. The truck keeps its size while the road bends. Simone Ferretti, Seedance 2.6.</a></li><li><a href="examples/sferro21-09-chase-cam.mp4">From the creator's reel: chase cam, 21 mm. A camera car a few meters behind, reacting late to every swerve. Simone Ferretti, Seedance 2.6.</a></li><li><a href="examples/sferro21-10-free-fall.mp4">From the creator's reel: free fall, 24 mm. The car flies over the lens and the camera falls after it. Simone Ferretti, Seedance 2.6.</a></li><li><a href="examples/sferro21-full-reel-10-car-camera-moves.mp4">From the creator's reel: Simone Ferretti's 10 car camera moves in full, each shot over its 3D camera map and lens, Seedance 2.6.</a></li></ul>

</details>

<p align="center"><sub>Our test made in Subclip, then clips from Andy Han's reels instagram.com/reels/DhPe7qlxyEE and instagram.com/reels/DhWCNiXRO2Y and Simone Ferretti's reel instagram.com/reels/DhQq6zvs2JE, Seedance 2.6 on Higgsfield. Andy's badge is covered by our card, Simone's header cropped.</sub></p>

<!-- examples:end -->
