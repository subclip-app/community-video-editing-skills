Adapted for Subclip from the free self-install reel kit (https://dsrx.vercel.app/) by Deser (https://x.com/Deserclaude), Not stated

# Self-install reel for Subclip

<!-- cli:start -->
> Install from your terminal: `npx @subclip/community-skills install self-install-reel`
<!-- cli:end -->

Photo to video AI for trades: turn a few job photos into the viral "watch this job install itself" reel. The bracket flies out of the box onto the wall, the shelf slides on, the plants land on top, and nobody touches a thing. Your agent makes the step photos (or uses your real ones), animates every pair with a start frame and end frame AI video model so the joins disappear, stitches the clips with no gaps on Subclip's timeline, adds the black "How to install / A ___" hook box for exactly 3 seconds and a music bed, and exports a 1080 x 1920 reel. It works as an AI reel generator for electrician marketing and trades marketing in general, and as an AI video from photos of any step by step job.

## The format this copies

The format comes from electrician Suneel Singh Basi on Instagram, [@suneelbasi](https://www.instagram.com/suneelbasi/). His reel "How to install / A bathroom fan" (about 5.7M views) animates his own job-site photos into each other, with a black two-line hook box on top; "How to install a bathroom fan part 2" and "How to install a motion light" on the same account use the same style. Watch them there; we only link to them.

[@Deserclaude](https://x.com/Deserclaude) broke the format down in [this post](https://x.com/Deserclaude/status/2130424842985873538) (the original reel and the account grid side by side) and shared a free Claude skill for it through [dsrx.vercel.app](https://dsrx.vercel.app/). This skill is our own rewrite of that kit for Subclip.

## Use it

Tell your agent: "Use self-install-reel. Here are my job photos: <folder>", or "Use self-install-reel to make a reel of installing <a job>, starting from this photo", or just "make a self-install reel of mounting a TV".

The agent:

1. Asks only what is missing: the job and the two hook lines, your photos (or the steps), the length, and which image generator to use.
2. Makes the step photos one change at a time: a first photo if you have none, then each step as an edit of the one before. Close-ups are cut out of the wide photo with Subclip's screenshot crop (free and exact), and edited close-ups are pasted back to return to the wide shot.
3. Writes one clip prompt per pair of photos that names the end state, quotes the credits and waits for your yes.
4. Animates each pair with the earlier photo as the start frame and the next photo as the end frame, checks every clip for hands, melting parts and snapping, and redoes the bad ones.
5. Places the clips back to back with one frame trimmed at each join, adds the hook box and a free music bed, checks every join frame by frame and exports 1080 x 1920 when you ask.

## Models

Codex CLI images come first when your Codex is signed in. In Subclip:

| Step | Kit's pick | Subclip model |
| --- | --- | --- |
| First photo | GPT Image 2.6 | `gpt-image-2.6-flare` (the kit's own model) |
| Step edits | Seedream 5.0 Flash | `seedream-5-lite` (same family) |
| Clips | Wan 3.0 480p, start + end frame | `p-video` 720p, start + end frame. Subclip's `wan-3` takes no end frame, and the end frame is the whole trick. `seedance-2.5` 480p (it replaced the retired Seedance 1.5 Pro) for heavy rigid parts. |
| Music | a free track | `search_public_audio` (CC0) or `generate_music` |

A 15 s test (4 photos, 3 clips of 5 s) is about 43 credits plus a retry; a 35 to 40 s reel with 8 photos is about 100. With your own photos the image part is free.

## Which skill?

- A job that builds itself from step photos: this skill.
- A character story from key frames: [3d-family-moment-shorts](../3d-family-moment-shorts/).
- Camera moves on one image: [ai-camera-shots](../ai-camera-shots/).
- Short AI ads in set formats: [ai-ad-formats](../ai-ad-formats/).

## What you get

- `SKILL.md`: the workflow from photos to export, with the quote and approval step and the checks.
- `references/format.md`: the format, why it works, who it is for and the lessons, in our words.
- `references/subclip-models.md`: which Subclip model for each step, why each swap, prices and a budget formula.
- `references/prompts.md`: first photo, step edit, clip and hook patterns.
- `references/subclip-assembly.md`: the native edit: crop and paste, no-gap joins, hook box, music, checks, export.

## What changed for Subclip

The kit generated through outside services with an API key and stitched, drew the hook box and mixed music with local scripts. Here every generation runs through `generate_ai_media` (or your own Codex CLI for images) with a credit quote first, the crop and paste tricks use `edit_screenshot`, and the stitch, hook box, music and export are native, editable Subclip edits. No API keys, no scripts.

## Finished reference

[How to install a floating shelf](examples/floating-shelf-test.mp4): our 14.5 s test, made with this skill in Subclip. The bracket rises out of its box and fixes itself to the wall, the oak board glides onto it, and the plant, books and vase land on the finished shelf. One GPT Image 2.5 Flare photo, three Seedream 5 Lite edits (one through the crop and one through the paste trick), three P-Video clips with start and end frames, a CC0 beat: 52.94 credits for generation including one retake, plus the cloud render. [Watch the silent hero](preview.mp4).

<!-- examples:start -->

## Examples

<p align="center"><a href="examples/floating-shelf-test.mp4"><img src="https://subclipweb.subclip.app/agent-skills/community-readme/self-install-reel/floating-shelf-test.gif?v=2" alt="Our example: a floating shelf installs itself, 14.5 s with music. Photos: gpt-image-2.5-flare, seedream-5-lite. Clips: p-video." height="480"></a><br><sub>Our example: a floating shelf installs itself, 14.5 s with music. Photos: gpt-image-2.5-flare, seedream-5-lite. Clips: p-video. <a href="examples/floating-shelf-test.mp4">Play with sound</a></sub></p>

<p align="center"><img src="examples/floating-shelf-test-sheet.jpg" alt="The same reel at one frame a second: bracket, board, decor, with the 3 s hook box at the start." width="720"><br><sub>The same reel at one frame a second: bracket, board, decor, with the 3 s hook box at the start.</sub></p>

<p align="center"><sub>Made in Subclip with this skill: 1 first photo on gpt-image-2.5-flare, 3 edits on seedream-5-lite (crop and paste with edit_screenshot), 3 p-video 720p clips with start and end frames (one retake), CC0 beat by kontraamusic (Freesound).</sub></p>

<!-- examples:end -->

## License

No license is stated for the original kit. This skill is written in our own words; see [LICENSE](LICENSE). Permission from the creator is being confirmed. The bundled TikTok Sans font of the kit (SIL OFL) is not included; the hook box uses a font from Subclip's own list.
