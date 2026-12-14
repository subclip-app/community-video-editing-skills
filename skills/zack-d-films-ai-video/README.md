Adapted for Subclip from [the explainer3d-reel kit](https://dsrx.vercel.app/r/zack-style-explainer-skill) by Deser ([@Deserclaude](https://x.com/Deserclaude)), license not stated

# Zack D Films style AI video (Subclip edition)

<!-- cli:start -->
> Install from your terminal: `npx @subclip/community-skills install zack-d-films-ai-video`
<!-- cli:end -->

A skill for AI agents working in [Subclip](https://subclip.app) that makes the viral 3D "what happens if" story reel: a calm narrator, clean 3D cartoon cutaway shots, white captions, a fast blurry whip on every cut, a neighbor who laughs at the plan, a true "That's why" fact and a twist in the last line. It is the Zack D Films AI video workflow people search for, built on an editable Subclip timeline.

**Story, cast sheet, AI stills, AI clips, voice, captions and sound on one Subclip timeline. No outside API keys, no scripts.**

```
idea -> story beats -> voice + word times -> cast sheet -> one ref per character -> gpt-image-2 stills -> Seedance clips -> whips, captions, sound -> export
```

## Use

> Use zack-d-films-ai-video: if you plant a garden on your garage roof, you get free vegetables.

The agent writes the story in the format's beats and checks the "That's why" fact, voices it, makes a cast sheet and one reference per character, quotes the credits, generates the stills and the clips, and edits the reel in Subclip. It looks at the frames before you export.

## Models

- Stills: your Codex CLI first, else `gpt-image-2` in Subclip (the kit's own image model), 2:3, 6 credits each.
- Clips: the kit used Seedance 1.0 Pro Fast. Subclip does not list it; this skill uses `seedance-2.5` at 720p with the still as first frame (our test ran on Seedance 1.5 Pro, since retired and replaced by Seedance 2.5).
- Voice: Subclip cloud speech, or free local speech (our test used local voice `marius`). The kit used an outside cloud voice.
- Captions, whips, pushes, music and whooshes: native Subclip editing, no credits.

## What changed from the original

The original kit is a Claude Code skill that calls an outside image and video service and an outside voice service with your own API keys, then edits the reel with Python and a local video tool. In this version:

- Every generation goes through `generate_ai_media` in Subclip (or your Codex CLI for stills), with a credit quote before anything is spent.
- The narration comes from Subclip speech, and word times from Subclip's local transcription instead of the voice service's timestamps.
- The kit's code edit (stretch, camera moves, whips, punch-ins, captions, bed and whooshes) became native timeline work: media keyframes for the whips and pushes, transcript captions in the kit's white sans look, a CC0 or CC BY music bed and Subclip whooshes. Everything stays editable.
- The side-by-side comparison script and the receipt script are not included; Subclip reports operation credits itself.
- All text is rewritten in our own words. The kit's prompts, scripts and 24 story ideas are not copied; [references/story-beats.md](references/story-beats.md) has our own beat table and idea starters.

## How it compares with similar skills here

- [whatif-3d-studio](../whatif-3d-studio/) makes the same backyard "how a hole becomes ___" format, but renders it in Blender from code for 0 credits. This skill needs no Blender or Python: AI stills and clips, so any topic works (garages, ships, roofs, people), and the look is a soft family-film cartoon.
- [explainer-reel-studio](../explainer-reel-studio/) is a lecture-style reel with a lip-synced cartoon teacher and slides. Different format.
- [3d-myth-short](../3d-myth-short/) is a 30 s myth-busting short built from three 10 s AI video blocks. This skill is shot by shot (one still and one clip per line), uses the neighbor and "That's why" beat structure, crops one reference per character from a cast sheet, and adds the format's whip cuts and word-timed white captions.

## Files

- `SKILL.md`: the workflow the agent follows.
- `references/story-beats.md`: the beat table, rules and our own idea starters.
- `references/prompts.md`: style, cutaway, cast sheet, still and clip prompt frames from our test.
- `references/subclip-build.md`: timeline layout, whip keyframes, caption style, sound and checks.

## Our test

"If you plant a garden on your garage roof, you get free vegetables", 26 s, 8 shots: [watch it with sound](examples/garage-garden-reference.mp4), the [stills sheet](examples/garage-garden-stills-sheet.jpg) and the [silent preview](preview.mp4). One cast sheet and 8 stills on `gpt-image-2` (54 credits, no redos), 5 clips on Seedance 1.5 Pro 720p (100 credits; now retired, the skill uses `seedance-2.5`), a local voice, local captions, "short ukulele loop" by reasanka (Freesound, CC0) and Subclip whooshes.

<!-- examples:start -->

## Examples

<p align="center"><a href="examples/garage-garden-reference.mp4"><img src="https://subclipweb.subclip.app/agent-skills/community-readme/zack-d-films-ai-video/garage-garden-reference.gif?v=2" alt="Our example: garage roof garden, 26 s, 8 shots. Stills: gpt-image-2. 5 clips: Seedance 1.5 Pro 720p. Local voice. 154 credits." height="480"></a><br><sub>Our example: garage roof garden, 26 s, 8 shots. Stills: gpt-image-2. 5 clips: Seedance 1.5 Pro 720p. Local voice. 154 credits. <a href="examples/garage-garden-reference.mp4">Play with sound</a></sub></p>

<p align="center"><img src="examples/garage-garden-stills-sheet.jpg" alt="Our 8 gpt-image-2 stills, no redos: hook, haul, neighbor, sagging ceiling, car on the roof, steel posts, engineer, twist." width="720"><br><sub>Our 8 gpt-image-2 stills, no redos: hook, haul, neighbor, sagging ceiling, car on the roof, steel posts, engineer, twist.</sub></p>

<p align="center"><img src="examples/creator-stills-sheet.jpg" alt="The creator's 19 stills for the kit's worked example, bury a shipping container as a bunker, made with gpt-image-2." width="720"><br><sub>The creator's 19 stills for the kit's worked example, bury a shipping container as a bunker, made with gpt-image-2.</sub></p>

<p align="center"><sub>Our reel was made in Subclip with this skill: gpt-image-2 stills, Seedance 1.5 Pro clips (since retired; the skill now uses seedance-2.5), local voice marius, short ukulele loop by reasanka (Freesound, CC0) and Subclip whooshes. Last image by Deser (@Deserclaude), from the kit.</sub></p>

<!-- examples:end -->

## The format this copies

The kit's creator announced it in [this post on X](https://x.com/Deserclaude/status/2131088324253344150), with a demo of the viral originals. The format was made popular by [Zack D. Films](https://www.youtube.com/@zackdfilms) and accounts like mildly elsewhere, whose videos the post shows. Links only; none of their videos are hosted here, and this skill is not affiliated with them.

## Credits

The explainer3d-reel kit ("The Claude 3D explainer skill") by Deser, [@Deserclaude](https://x.com/Deserclaude): [kit page](https://dsrx.vercel.app/r/zack-style-explainer-skill) and [post on X](https://x.com/Deserclaude/status/2131088324253344150). The kit states no license; see [LICENSE](LICENSE). The stills sheet in `examples/creator-stills-sheet.jpg` is from the kit's worked example ("bury a shipping container as a bunker") and is the creator's. Please confirm permission with the creator before relying on this skill.
