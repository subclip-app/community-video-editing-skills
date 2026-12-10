# Production methods, cues and confusions

Modified file (Apache-2.0 section 4b): translated from Chinese and adapted for Subclip from `skills/rea-video/references/taxonomy.md` in JuneYaooo/rea-video at commit e8aa322. Changes: measurements that needed the rea-video command line are rewritten as things you check on Subclip contact sheets and frames; remake routes moved to `remake-in-subclip.md`.

## The 11 base methods

| Label | Method | Typical evidence | Who decides |
| --- | --- | --- | --- |
| live_action | Filmed by the author or a client | Grain that changes every frame, handheld shake, native 60 fps without repeats, hands and text correct, physics correct | Frames plus cadence |
| ai_video | AI generated video | Photo texture with no sensor grain, a 24 fps source cadence, smooth floating camera; deformed fingers, garbled text, boiling edges, texture flicker | Frames; the hardest pair is live action versus AI |
| avatar | Digital presenter | Fixed camera, frontal face, only mouth and head move, driven by the voice | Frames |
| cg_3d | 3D render | Clean materials, stable geometry with no deformation, fur and cloth move physically, can loop exactly | Frames |
| code_render | Code or template render | Big flat colour areas, few colours, many straight edges, a frozen background with local motion, smooth gradients, glows, particles or line art on dark | Frames |
| screen_capture | Screen recording or screenshot | Large light UI areas, dense small text, low saturation, whole-page scroll; game footage with a HUD also goes here | Frames |
| still_motion | Still image with pan or zoom | The whole frame moves as one rigid transform, nothing inside moves, no 24 fps cadence | Contact sheet at short steps |
| static_hold | Still frame | Almost every frame identical | Contact sheet |
| anim_2d | 2D animation | Stable lines and flat fills, characters with rigs or frame-by-frame acting, often animated on twos | Frames only |
| stop_motion | Stop motion | Real materials (clay, felt, paper), jerky steps, slight flicker, light stays constant on the same object | Frames only |
| film_footage | Clip from a film, series or drama | Recognisable actors or shows, crew-level lighting and shot-reverse-shot, many extras and full sets, letterbox, broadcaster or platform marks | Frames only |

`live_action` is only for footage the author or their client shot. Anything cut from an existing film, series or short drama is `film_footage`, however real it looks.

`anim_2d`, `stop_motion` and `film_footage` need eyes on frames. If you could only look at a few frames, keep them "to confirm".

## AI edits on top of live action

When the base is live action or stop motion, check for a second AI pass:

| Edit | What to look for |
| --- | --- |
| face_swap | Face edge and hairline flicker, face and neck light or skin do not match, features drift in profile |
| lip_sync | Mouth and chin do not follow, blurry teeth, only the mouth area has different quality |
| restyle | Real human motion but the whole picture is anime, oil paint or clay, and the texture swims between frames |
| outfit_swap | Clothing texture flickers, mush where sleeves meet arms |
| bg_replace | Halo or jagged edges on hair, light on the person and the background point different ways, wrong perspective |
| object_edit | Object edges flicker, missing shadows |
| beautify | Over-smooth skin, straight lines in the background bend near the face |

## Quick cues

| What you see | Points to |
| --- | --- |
| Neighbour frames identical, nothing changes start to end | Still frame; a flat rendered card counts as code render |
| The whole frame scales or moves as one, nothing inside moves, no 24 fps cadence | Still pan or zoom |
| Flat fills, few colours, straight edges; background frozen while parts move | Render; frozen background with local motion means 2D code motion |
| A repeated frame every 4 to 6 frames in a 30 fps file | 24 fps source: AI video, 3D or film, not a phone |
| A 16:9 or wider picture in black bars inside a vertical video, title on top, commentary below | Film commentary layout, leaning film footage; AI shorts add bars too, so look |
| A year and a show title on screen, broadcaster or platform marks, fast cuts between clips with different grades | Film or TV compilation, leaning film footage |
| Only sharpness pulses, no repeated frames | Weak clue: interpolation and recompression both cause it |
| Native 48 fps or more, no repeats | Mostly phone or camera footage |
| Visible grain that changes, handheld shake | Live action |
| Platform recompressed file, native 30 fps, no repeats in live-looking shots | Leaning phone footage; grain evidence is gone after recompression |
| Almost no colour, a handful of flat colours | UI or document motion (code render), not 3D |
| On near black, bright parts are only dots or thin lines | Particles, point clouds or wireframes (code render), not 3D, AI or night footage |
| Almost no fine texture: smooth gradients, large saturated flats, glow, colour fields | Code drawn gradients, vectors or shaders, not 3D (3D has cloth, wood or plastic texture) |
| Music under everything and a voice that sings | Music video; the song is likely AI made |
| Narration over a background track | Ordinary scoring, leaning library music (to confirm) |
| The room tone jumps at each cut | Sound comes with each clip: native AI video audio or live sound |
| A light panel with lots of small text | An embedded UI screenshot, real material |
| Mostly dark but grainy, uneven highlights, a face | Night or low light footage; flat dark areas from compression are not a render clue |
| A face over 6% of the frame through the shot, talking | Live close-up or avatar; flat walls or clothes are not render evidence |

## Easily confused pairs (check each one)

**Live action versus AI video.** Live: grain changes each frame; hands, text and distant people are right; physics correct (cloth, liquid, contact). AI: skin and light too perfect, background people or text garbled, edges boil, slow floating motion, the last frames often freeze. A 24 fps cadence means AI or film; a phone shoots native 30 or 60. AI interpolated to 60 fps leaves a sharpness pulse. This is the weakest pair for measurement, so always look at close frames.

**Cartoon 3D style AI video versus a real 3D render.** Real 3D: geometry and materials stable every frame, fur and cloth physical, can loop exactly, many flat areas and few colours. AI: the same object deforms slightly inside a shot, textures flicker, noise looks photographic. Many "3D cartoon" accounts on short video apps are AI; without a label write a leaning.

**Particle graphics on dark versus 3D versus AI or night footage.** Particles (code render): organs, bodies, globes and molecules built from thousands of glowing dots or lines, no continuous shaded surface, often with a chapter card, leader-line labels and counting numbers. 3D: continuous shading, materials, shadows. Night or AI: bright parts are objects and light blobs with gradients, grain or deformation. In the description say what shape the particles form, their colour and how they move, or the remake turns into a blob of light.

**Code drawn gradients, glow and colour fields versus 3D.** Code: almost no fine texture, only gradients, flats, glow and type; glass cards, neon type, CSS style card flips, fractal zooms, plasma shaders. It stays code render even when the whole frame moves. 3D: material texture and shadows between objects. A flat poster with film grain is still code render under the grain. A slow gradient colour shift can look like a dissolve; a continuous background effect is one shot.

**Code render versus screen capture.** Code: large type, brand colours, crisp vectors, animated entrances. Screenshot: light background, dense small text, UI controls, often scaled or scrolled as a whole. A template with a screenshot inside: base is code render, the screenshot goes on the real material list.

**Writing a code render shot.** Number each element and say what it is and how it enters ("1 to 12: rounded icon cards, popping in one by one 0.08 s apart"), with position, timing, direction, easing and colours you can read from close frames.

**Still pan versus a slow AI push in.** Pan: every frame differs at the edit's frame rate, no 24 fps cadence, nothing inside moves. AI push in: 24 fps cadence, and the subject has small motion (breathing, blinking).

**2D animation versus code motion versus AI anime-style video.** 2D: characters that act, stable lines, exact frames, often on twos. Code motion: text, shapes and UI entrances with easing, no acting. AI anime style: lines swim between frames, details deform, 24 fps cadence.

**Stop motion versus AI versus live action.** Stop motion: the same real object moved frame by frame, constant light, small flicker and jerky steps, fingerprints and fuzz on the material. AI fake stop motion: the material itself changes between frames, no real stepped rhythm. Measurements often call stop motion AI; check whether the material stays stable.

**Film clip versus AI short drama versus own live action.** Film: known actors or shows, crew lighting (key, rim, practicals), depth of field, shot-reverse-shot, many extras, full sets, readable signs and screens, broadcaster marks, wide letterbox. AI drama: faces too perfect, characters look alike, hands, teeth and text wrong, few and blurry background people, textures drift, mostly 5 to 10 s single-person close shots. A "for effect" disclaimer appears on AI dramas too, so it is not evidence on its own. Own footage: talking head, vlog, unboxing by the author or client, phone or small crew, no crew-size sets.

**Game footage versus 3D versus screen recording.** Gameplay, commentary or montage with a HUD (health bar, minimap, crosshair, skill icons, damage numbers, chat) is `screen_capture`. A game cinematic with no HUD and film-like camera work is `cg_3d`.

**Motion comic versus 2D animation versus AI video.** Comic panels that only pan and zoom: `still_motion`. Panels with blinks, hair or mouth moving: `anim_2d`. Lines that swim and details that deform: `ai_video`. Many motion comics are AI images plus local motion; judge the image source from lines and fingers.

**Still: AI image versus real photo versus rendered card.** A flat card with few colours is code render. AI image versus photo often cannot be told apart; write "image (real or AI, to confirm)".

## Cuts and transitions

- **Hard cut:** most of the frame (over about a quarter) changes in one frame. An element popping in is not a cut.
- **Jump cut or punch-in:** same camera and background, the person's position or shot size jumps in one frame, with steady frames on both sides and no return to the old picture.
- **Flash, muzzle flash, strobe:** the frame brightens for one or two frames and returns. Not a cut. A flash that fades into a new picture is a cut.
- **Short shots:** keep shots down to about 0.12 s between two clean hard cuts (fast inserts, an opening cover frame). Boundaries closer than that belong to one transition; keep the strongest.
- **Dissolve:** middle frames are a blend of both ends; a push or pull is not a dissolve.
- **Fade:** brightness goes to near black or near white and back.
- **Soft transitions:** only count a boundary when a steady picture, a transition and a different steady picture follow each other. Light changes and camera moves inside one scene are not cuts.
- **Letterbox and fixed banners:** judge the picture inside them.
- **Motion-graphics beats:** inside one long shot, hold, animate, hold, with clearly different holds, counts as beats inside the shot, not cuts.

| Transition | On screen | How to tell |
| --- | --- | --- |
| fade | Through black or white | A flat black or white frame in the middle |
| flash | White flash or light leak into the new picture | Near white but not flat; or the first new frame is very bright then settles |
| dissolve | Cross dissolve | Every middle frame mixes both ends |
| wipe | Straight, circle, blinds or clock wipe | Each area is either old or new, and the new area grows; note the direction |
| slide | Push (both move), cover (new slides in), reveal (old slides away) | Middle frames are the two pictures shifted along one edge |
| whip | Fast pan with motion blur hiding the cut | Big same-direction shift around a hard cut, details smeared |
| zoom or spin | Scale or rotate into the next shot | Large scale or angle change across the cut |
| blur | Defocus and refocus | Both sides of the cut much softer than the shot normally is |
| glitch | Offsets, old and new flicker back and forth | Several jumps in a short range, the picture returns to the old shot |
| shake | A burst of shake around the cut | Large frame offsets that cancel out |

Whip, zoom, spin, blur and shake only count around a hard cut. The same motion with no cut is a camera move inside the shot.
