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
- `references/subclip-finish.md`: the original finishing steps (trim, 1.5x speed with pitch kept, yellow subtitles, low-res look) mapped to native editor tools, and what is missing.

## Models

- Stills: your own Codex CLI first (no Subclip credits), otherwise Nano Banana (`nano-banana-2.1`) on Subclip, the model family the kit was built on.
- Clips: Seedance (`seedance-2.5` on Subclip) with the character sheets and the empty set as reference images, 9:16, 720p, dialogue and lip-sync generated in the same pass. These Seedance prompts are the expensive step, so the agent quotes each clip with `estimate_ai_generation` and waits for your yes.

## What was changed from the original

The kit used an outside media connector for generation and two shell scripts to finish the episode. Here, generation goes through Subclip, and the finish is native and editable: trims on the timeline, `playbackRate` 1.5 on the media item (the export keeps the voice pitch), captions from local transcription styled yellow at the bottom. One thing has no native equivalent: the hard pixel crunch the kit made by shrinking the frame with nearest-neighbour scaling. The skill gets the look from the prompt instead and says so.

No text, prompts, scripts or characters from the kit are copied. To see the creator's own episodes, visit his X account, @maubaron.

<!-- examples:start -->

## Examples

<p align="center"><a href="examples/maubaron-pitch-part1.mp4"><img src="https://subclipweb.subclip.app/agent-skills/community-readme/ps2-sitcom-shorts/maubaron-pitch-part1.gif" alt="By the original author: a startup pitch episode with his own cast, first 10 s, sound removed." width="480"></a><br><sub>By the original author: a startup pitch episode with his own cast, first 10 s, sound removed. <a href="examples/maubaron-pitch-part1.mp4">Play with sound</a></sub></p>

<p align="center"><a href="examples/maubaron-pitch-part2.mp4"><img src="https://subclipweb.subclip.app/agent-skills/community-readme/ps2-sitcom-shorts/maubaron-pitch-part2.gif" alt="By the original author: the same episode, last 10 s, sound removed. Yellow subtitles are his." width="480"></a><br><sub>By the original author: the same episode, last 10 s, sound removed. Yellow subtitles are his. <a href="examples/maubaron-pitch-part2.mp4">Play with sound</a></sub></p>

<p align="center"><sub>Clips by Mau Baron (@maubaron), from his post on X (x.com/maubaron/status/2130366284785414592), trimmed to 10 s with the sound removed and linked back to the creator. No license is stated; shown with credit.</sub></p>

<!-- examples:end -->

## License

The kit states no license. See `LICENSE`. Permission from the creator still has to be confirmed.

## Related skills

`cartoon-episodes` (any cartoon style, show bible method), `wan-animation-styles` (a PS1 style frame from a photo), `3d-myth-short` (narrated 3D short).
