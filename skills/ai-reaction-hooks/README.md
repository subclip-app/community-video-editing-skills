Adapted for Subclip from [the AI reactions kit](https://sauce.maubaron.com/r/reactions) by Mau Baron ([@maubaron](https://x.com/maubaron)), license not stated

# AI reaction hooks (Subclip edition)

<!-- cli:start -->
> Install from your terminal: `npx @subclip/community-skills install ai-reaction-hooks`
<!-- cli:end -->

A skill for AI agents working in [Subclip](https://subclip.app) that makes AI UGC reaction hooks for app ads. A fictional character reacts to her phone in disbelief for 2 to 3 seconds, then a hard cut shows your app doing the one thing the caption promises. The face is an AI face swap video on a reaction clip you filmed yourself, so the motion, the hands and the camera shake are real. Think of it as an AI UGC video generator for short AI UGC ads, with a human-filmed clip underneath.

**Character, face swap, caption and demo cut on an editable Subclip timeline. No outside API keys, no scripts.**

```
character -> your reaction clip -> face swap -> trim, grade, caption, demo -> review -> export
```

## Consent first

- Use only reaction clips you filmed or have written consent for. Never a stranger's video from TikTok, Instagram or YouTube. If you have no clip, the skill makes the reaction from the character image instead.
- The character is made up and never looks like a real person.
- Turn on the platform's AI label when you post. The skill also adds a small "AI" tag on the hook.
- The character never claims to be a customer or to use the app.

## Use

> Make an AI UGC reaction hook for my habit tracker app. Here is my reaction clip and a screen recording of the streak screen.

The agent makes a character portrait and sheet (your Codex CLI first, then a Subclip image model), quotes the credits, swaps the face onto your clip with Subclip's P-Video Replace model, then trims, grades, captions and cuts to your demo on the timeline. It reviews the frames for the usual AI tells before you export.

## Models

- Character images: Codex CLI first, else Nano Banana 2.1 or gpt-image 2.5 in Subclip (the kit's gpt-image 2.6 is not in Subclip's catalog yet).
- Face swap: the original kit used Wan 3.0 Prime in reference-video mode (a Wan Animate style character swap). Subclip's Wan 3 has no reference-video input, so the swap runs on P-Video Replace, with Seedance 2.5 reference mode as the dearer fallback.
- No clip yet: Wan 3 image-to-video from the character portrait. Our test used 480p for 4 s (8.5 credits) and trimmed the calm first half second.

## Files

- `SKILL.md`: the workflow the agent follows, with the consent rules first.
- `references/subclip-models.md`: models, verified inputs and prices.
- `references/prompts.md`: portrait, sheet, swap and reaction prompt frames.
- `references/caption-hooks.md`: caption rules and 15 TikTok hook ideas of our own.
- `references/subclip-finish.md`: trim, grade, sound, caption, AI tag and demo cut as native edits.
- `references/realism-review.md`: the frame checklist used before export.

## How it differs from the original kit

- Outside generation accounts are replaced by Subclip's own models. Image generation offers the creator's Codex CLI first.
- The local finishing script is replaced by native, editable Subclip edits.
- The outside "real or AI?" model check is replaced by a frame review inside Subclip and a human check. The agent says plainly that its review is not a blind test.
- The kit's ready-made characters, prompts and caption lines are not included. Everything here is written new.

## Related skills

[UGC ad engine](../ugc-ad-engine/), [UGC ad director](../ugc-ad-director/), [Relight and background swap](../higgsfield-to-subclip/), [Screen recording polish](../screen-recording-polish/).

<!-- examples:start -->

## Examples

<p align="center"><a href="examples/subclip-reaction-hook-test.mp4"><img src="https://subclipweb.subclip.app/agent-skills/community-readme/ai-reaction-hooks/subclip-reaction-hook-test.gif?v=2" alt="Our example: 7 s hook, no-clip route. Portrait: nano-banana-2.1. Reaction: wan-3 480p. Caption, AI tag and demo cut in Subclip." height="480"></a><br><sub>Our example: 7 s hook, no-clip route. Portrait: nano-banana-2.1. Reaction: wan-3 480p. Caption, AI tag and demo cut in Subclip. <a href="examples/subclip-reaction-hook-test.mp4">Play with sound</a></sub></p>

<p align="center"><sub>Made in Subclip with this skill: a fictional character on nano-banana-2.1, one wan-3 reaction at 480p, native grade, caption, AI tag and a cut to the subclip.app page. Riser by magnuswaker (CC0, Freesound), whoosh from the Subclip SFX library. 11.4 credits plus a 1 credit cloud render.</sub></p>

<!-- examples:end -->

## Credit and license

Adapted for Subclip from the AI reactions kit by Mau Baron (@maubaron on X, https://sauce.maubaron.com/r/reactions, post https://x.com/maubaron/status/2130764492246327362). Rewritten in our own words. The kit states no license, so please confirm permission with the creator before relying on this skill.
