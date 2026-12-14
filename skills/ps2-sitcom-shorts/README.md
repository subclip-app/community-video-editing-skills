Adapted for Subclip from https://sauce.maubaron.com/r/ps2 by Mau Baron (@maubaron), Not stated

# PS2 sitcom shorts for Subclip

<!-- cli:start -->
> Install from your terminal: `npx @subclip/community-skills install ps2-sitcom-shorts`
<!-- cli:end -->

Vertical AI sitcom shorts in PS2 graphics: the early 2000s aesthetic of a console game cutscene, with low-poly faces, soft blurry textures and flat baked light. A recurring cast of three, one deadpan joke shape, bold yellow subtitles, about 10 to 20 seconds per episode. Think of it as an AI TV show generator for one small show that you keep feeding episodes.

The method is by Mau Baron, shared for free as a kit for agents ([post on X](https://x.com/maubaron/status/2130682170108977659), [kit page](https://sauce.maubaron.com/r/ps2)). This version rewrites it in our own words, with our own sample cast and episode ideas, and runs every step in Subclip.

How it differs from `cartoon-episodes`: that skill is the general method for any recurring cartoon cast. This one is a fixed format on top of it: three set roles and one joke shape, the PS2 aesthetic in every prompt, Seedance prompts for 9:16 talking clips, and a sped-up finish with yellow captions.

## What you get

- `SKILL.md`: the workflow from cast to export on Subclip tools, with a credit quote before every paid step.
- `references/cast-and-sets.md`: the three roles, a sample cast and the sheet and empty set prompts in the PS2 aesthetic.
- `references/episode-writing.md`: the joke shape, timing rules and 20 episode ideas.
- `references/seedance-prompt.md`: the six-part Seedance prompt for a talking clip with reference images, a worked two-character example and fixes for broken takes.
- `references/subclip-finish.md`: the original finishing steps (trim, 1.5x speed, keeping the voice pitch, yellow subtitles, low-res look) mapped to native editor tools, and what is missing.

## Models

- Stills: your own Codex CLI first (no Subclip credits), otherwise Nano Banana (`nano-banana-2.1`) on Subclip, the model family the kit was built on.
- Clips: Seedance (`seedance-2.5` on Subclip) with the character sheets and the empty set as reference images, 9:16, 720p, dialogue and lip-sync generated in the same pass. These Seedance prompts are the expensive step, so the agent quotes each clip with `estimate_ai_generation` and waits for your yes.

## What was changed from the original

The kit used an outside media connector for generation and two shell scripts to finish the episode. Here, generation goes through Subclip, and the finish is native and editable: trims on the timeline, `playbackRate` 1.5 on the media item, the sped-up sound extracted with its pitch kept (a sped-up video alone exports with chipmunk voices), captions from local transcription styled yellow at the bottom. One thing has no native equivalent: the hard pixel crunch the kit made by shrinking the frame with nearest-neighbour scaling. The skill gets the look from the prompt instead and says so.

No text, prompts, scripts or characters from the kit are copied. To see the creator's own episodes, visit his X account, @maubaron.

## Tested in Subclip

On 2026-12-10 we ran the skill end to end with our own cast: one Nano Banana cast sheet for two people, one empty set, and a 4 s Seedance 2.5 clip at 480p with both images as references (about 41 credits for the generation, the clip alone 35). Faces and outfits held, lip-sync was clean and no text was baked in. What the test changed in the skill: Seedance refuses jobs under 4 s, a sped-up video exports with raised voices unless its sound is extracted with the pitch kept, and the yellow caption style has to be applied after transcription.

<!-- examples:start -->

## Examples

<p align="center"><a href="examples/ps2-sitcom-test-hot-tub.mp4"><img src="https://subclipweb.subclip.app/agent-skills/community-readme/ps2-sitcom-shorts/ps2-sitcom-test-hot-tub.gif?v=2" alt="Our test: a hot tub on floor four. Nano Banana cast and set, a 4 s Seedance 2.5 clip, 1.5x with pitch kept, yellow captions." height="480"></a><br><sub>Our test: a hot tub on floor four. Nano Banana cast and set, a 4 s Seedance 2.5 clip, 1.5x with pitch kept, yellow captions. <a href="examples/ps2-sitcom-test-hot-tub.mp4">Play with sound</a></sub></p>

<p align="center"><sub>Made with this adaptation in Subclip: two Nano Banana 2.1 stills (5.72 credits), one 4 s Seedance 2.5 clip at 480p (34.96 credits) and cloud renders, edited by Claude Opus 5.5 over MCP. Our own cast, not the creator's. The creator's own episodes are on x.com/maubaron.</sub></p>

<!-- examples:end -->

## License

The kit states no license. See `LICENSE`. Permission from the creator still has to be confirmed.

## Related skills

`cartoon-episodes` (any cartoon style, show bible method), `wan-animation-styles` (a PS1 style frame from a photo), `3d-myth-short` (narrated 3D short).
