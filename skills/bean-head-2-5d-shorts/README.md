Adapted for Subclip from [Ricks Clips Style Kit](https://stickstyle.pages.dev/) by caesar ([@caesarscales](https://x.com/caesarscales)), MIT

# Bean-head 2.5D story shorts for Subclip

<!-- cli:start -->
> Install from your terminal: `npx @subclip/community-skills install bean-head-2-5d-shorts`
<!-- cli:end -->

2.5D animation for story shorts: flat bean-head cartoon people drawn in code, acting inside a detailed, inked 3D town built with three.js, filmed as one continuous camera flight. A local narrator tells a true story with a trick and a twist, and 1 to 2 word captions pop on every word. It suits history shorts, AI history videos, loophole and money stories, and any three.js animation where 2D characters live in a 3D world.

The creator's X article calls it "2.5D stickman animation". The characters are bean-heads with chunky limbs, not stick figures, so this skill is listed as 2.5D animation. Read the article: [How To Make Viral 2.5D Stickman Animations With Claude](https://x.com/caesarscales/status/2125199782557991411).

## What makes this one different

- **The look:** a locked bean-head renderer (white faces that stay white in every light, thick brown brush outline) on unlit cards, inside a world with a black ink outline on every edge, painted textures, depth of field and a bright grade.
- **One continuous camera flight:** no cuts, a fast eased move into each composition and a slow drift with a little roll, a new composition at least every 2.2 s.
- **The method:** the triple hook, a story skeleton built on "You see," and a twist, the 7 motion layers rule and targets measured frame by frame on 19 videos of a popular channel in this style.

Close skills: [stickman-whatif-studio](../stickman-whatif-studio/README.md) (the same true-story format with Blender sets and quick cuts), [story-video-studio](../story-video-studio/README.md) (three.js stick people for survival thrillers), `whatif-3d-studio`, `old-problem-short`, `stickman-video-director` and `threejs-3d-scenes`. Further reading on subclip.app: [Claude Blender 3D animation](https://www.subclip.app/blogs/claude-blender-3d-animation), [How to make stickman animation videos](https://www.subclip.app/blogs/how-to-make-stickman-animation-videos) and [Can Claude make videos?](https://www.subclip.app/blogs/can-claude-make-videos).

## What you get

- [SKILL.md](SKILL.md): the workflow from story to export with Subclip's voice, timing, layer, caption, sound and export tools.
- [assets/bean-world-layer.html](assets/bean-world-layer.html): a ready HyperFrames layer. The kit's three.js engine and character renderer, ported to Subclip's pinned three.js and the seek protocol, with a worked example story ("The Dancing Plague", Strasbourg 1518).
- [references/style-and-motion.md](references/style-and-motion.md): the look, the 7 motion layers, camera rules, measured targets and the pre-delivery checklist.
- [references/script-and-hooks.md](references/script-and-hooks.md): the idea and title test, the triple hook, the story skeleton and the line rules.
- [references/subclip-build.md](references/subclip-build.md): voice first, word times as beats, how to rewrite the layer's story block, captions, sound and export.

## Examples

- [dancing-plague-reference.mp4](examples/dancing-plague-reference.mp4): our 19.3 s test made with this skill in Subclip, local voice and captions. No AI model.
- [our-layer-stills-sheet.jpg](examples/our-layer-stills-sheet.jpg): the same layer, one frame per second. No AI model.
- [creator-soldier-stills.jpg](examples/creator-soldier-stills.jpg): stills from the creator's three.js example "The Soldier Who Never Left", from the kit.
- [creator-cast-roster.jpg](examples/creator-cast-roster.jpg): the creator's character roster sheet, drawn with the same renderer, from the kit.

## What was changed from the original

The original is a folder for Claude Code with a rulebook, a 19-video style study, Python tools, a three.js engine, a Blender world builder and a one-click batch file that renders on the creator's PC. In this version:

- **Blender is left out.** The original also builds every set in Blender from Python and renders frames with EEVEE on your GPU (`blender/`). That stage exists in the original kit; get it from [the creator's page](https://stickstyle.pages.dev/) if you want it. Here the three.js engine draws the whole world in a Subclip layer.
- **The PC and cloud render scripts are replaced by Subclip export.** Frames are drawn by the layer during `export_video`.
- **Voice:** Subclip local speech by default; a paid cloud voice only after a quote and a yes. No account or key is needed.
- **Word timing, captions, glow and mix:** Subclip transcription, dynamic captions, the layer's own grade, and native audio items with ducking and loudness. The command-line finishing steps are gone.
- **Motion QA:** the creator's measuring script is not included; the same targets are checked with Subclip contact sheets.
- **The character renderer** (`characters/rick.js` and the dress outfit from `rick_ext.js`) is included inside the layer. Changes: module exports removed, and the outfit colour field `top` renamed to `coat` because Subclip's layer validator blocks any `.top` property access.

Not included, on purpose: the study frame sheets, transcripts, scripts and stats of the studied channel's videos and the set-quality reference frames from another channel (`reference/`): those frames and words belong to their creators. Also not included: the Lilita One font file, the kit's Python tools and the vendored `toon.ts` from claude-animated-shorts (the layer does not use it). The two videos the creator posted alongside the article are the studied channel's own videos, so they are not used as examples here.

The kit is not affiliated with or endorsed by the channel it studies, and neither is this adaptation. LICENSE and THIRD_PARTY_NOTICES.md are kept exactly as in the original.

## The format this copies

- [Ricks Clips (@RicksClips3000)](https://www.youtube.com/@RicksClips3000) on YouTube, the channel the kit studies. Caesar's newer post gives about 500M views over its last 48 Shorts, a top Short of 36M and an average of 3.3M.
- [Caesar's newer post](https://x.com/caesarscales/status/2132908066027036967): he now makes these videos with GPT 6.3 Astra plus Blender and schedules them in batches.

Links only. None of their videos are hosted here.

## Test status

Tested in Subclip on 2026-12-10 with local speech, local transcription, captions and one world layer, exported in the Subclip cloud (saver tier, `lite: true`, 4 credits). In the first export one camera move passed through a roof for about 0.2 s; we fixed the template's camera keys and exported the test again. See the Reference section of SKILL.md. Not yet tested: music and sound effects, and a full 40 to 65 s film with several layers.

<!-- examples:start -->

## Examples

<p align="center"><a href="examples/dancing-plague-reference.mp4"><img src="https://subclipweb.subclip.app/agent-skills/community-readme/bean-head-2-5d-shorts/dancing-plague-reference.gif?v=2" alt="Our test made with this skill in Subclip: The Dancing Plague 1518, 19.3 s, local voice, one three.js world layer and captions. No AI model." height="480"></a><br><sub>Our test made with this skill in Subclip: The Dancing Plague 1518, 19.3 s, local voice, one three.js world layer and captions. No AI model. <a href="examples/dancing-plague-reference.mp4">Play with sound</a></sub></p>

<p align="center"><img src="examples/our-layer-stills-sheet.jpg" alt="Our example layer, The Dancing Plague 1518: one frame per second, drawn in code with three.js. No AI model." width="720"><br><sub>Our example layer, The Dancing Plague 1518: one frame per second, drawn in code with three.js. No AI model.</sub></p>

<p align="center"><img src="examples/creator-soldier-stills.jpg" alt="The Soldier Who Never Left: stills from the creator's three.js example in the original kit." width="720"><br><sub>The Soldier Who Never Left: stills from the creator's three.js example in the original kit.</sub></p>

<p align="center"><img src="examples/creator-cast-roster.jpg" alt="The creator's bean-head roster, drawn in code with the same character renderer." width="720"><br><sub>The creator's bean-head roster, drawn in code with the same character renderer.</sub></p>

<p align="center"><sub>The first two examples were made for this adaptation in Subclip from the layer in assets/, no AI model. The other two are by caesar (@caesarscales), from the Ricks Clips Style Kit, MIT.</sub></p>

<!-- examples:end -->

## Credits

- Ricks Clips Style Kit by caesar ([@caesarscales](https://x.com/caesarscales)), MIT. Page: https://stickstyle.pages.dev/. Article post: https://x.com/caesarscales/status/2125199782557991411. Newer post (GPT 6.3 Astra plus Blender, batch scheduling): https://x.com/caesarscales/status/2132908066027036967.
- three.js by the three.js authors, MIT, loaded at Subclip's pinned version.
