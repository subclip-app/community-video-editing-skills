Adapted for Subclip from the 3D Family Moment format of the free AI video kit (https://linusscales.com/) by Linus (https://x.com/linusscales), Not stated

# 3D family moment shorts for Subclip

<!-- cli:start -->
> Install from your terminal: `npx @subclip/community-skills install 3d-family-moment-shorts`
<!-- cli:end -->

Make an AI short film in a polished 3D animated-film look about one small family moment: a tired dad and a kid with a crayon drawing, a grandma and a gift, siblings making up. It runs 15 to 25 seconds, opens on the most emotional face in the story, asks one question and answers it in the last 3 seconds, then holds the hug. Your agent writes the plan, locks the characters with a style-lock image, generates the 3D animation AI clips and cuts the emotional short film on Subclip's timeline, where every shot, sound and caption stays editable.

Linus (@linusscales) shared this format in his free kit of three AI video formats for YouTube Shorts, TikTok and Reels, made for organic pages and paid ads ([his post](https://x.com/linusscales/status/2130265564014645565)). This skill covers format 3 only, the 3D family moment, rewritten for Subclip: Codex CLI or Nano Banana for the style lock and key frames, Kling 3 or Seedance 2.5 for final clips, Wan 3 for cheap drafts, Lyria or a free track for music, an optional soft voice and native captions.

People often search for this look as "pixar style animation" or "ai pixar". This skill makes original characters in a 3D animated feature-film look. It does not copy any studio's characters and is not affiliated with any studio.

## Use it

Tell your agent: "Use 3d-family-moment-shorts to make a short about <a moment>", or "give me 5 family moment ideas about <topic>". Say if it is an ad and what the product is.

The agent:

1. Asks only what is missing: the idea, organic or ad, length, voice or silent, and which image and video generators to use.
2. Sends a package for approval: 3 titles, the beat plan with the one question, a shot list, the cast and style-lock prompt, shot prompts, voice and music direction, ad hook variants, and a credit quote.
3. Makes the style-lock image, then key frames and clips with the style lock as a reference in every generation. Drafts cheap, finishes once.
4. Cuts the shots in order on the timeline, lines the music build up with the payoff, adds the optional voice, 1 to 3 word captions with a pop at about 70% height, sets levels with ducking, reviews real frames and exports a 1080 x 1920 MP4 when you ask.

## Which skill?

- Warm, mostly wordless 3D family moments: this skill.
- Fast deadpan history: [history-i-guess](../history-i-guess/).
- Cartoon true stories in 2D ink: [ink-true-story-shorts](../ink-true-story-shorts/).
- Stick figure explainers: [stickman-video-director](../stickman-video-director/).
- True or what-if stories with flat cartoon people in 3D sets: [stickman-whatif-studio](../stickman-whatif-studio/) or [bean-head-2-5d-shorts](../bean-head-2-5d-shorts/).
- Narrated 3D myth-busting shorts: [3d-myth-short](../3d-myth-short/).

The kit's other two formats (cartoon history and stickman explainer) are not part of this skill; the skills above cover those styles.

## What you get

- `SKILL.md`: the workflow from idea to export, with the approval step and a credit quote before every paid step.
- `references/look-and-story.md`: the look, the 5 beat story shape, hooks, titles, sound, captions and mistakes to avoid.
- `references/prompt-templates.md`: the look line, style lock, key frame, shot and close-up prompts, music bed and ad hook variants.
- `references/models-and-budget.md`: which Subclip models to use for each step, rough prices and a budget formula.
- `references/subclip-assembly.md`: the native edit, step by step: cuts, music, voice, ducking, captions, ad extras, review and export.

## What changed for Subclip

The original kit ends with a terminal script that stitches clips, burns in captions and mixes audio. Here every step is a native Subclip edit: shots are timeline items trimmed with `trim_media_item`, captions come from `transcribe_project` and `update_caption_style`, levels from `normalize_audio_loudness`, `update_audio_item` and `duck_audio_under_speech`, and the export from `export_video`. Generation runs through `generate_ai_media` with a credit quote first, or through your own Codex CLI for images.

## Test status

A Subclip test of this skill (style lock, 4 short clips at 720p, local voice, captions) and our own hero video are still to be made. They will be added here as examples.

<!-- examples:start -->

## Examples

<p align="center"><a href="examples/creator-dad-and-daughter-setup.mp4"><img src="https://subclipweb.subclip.app/agent-skills/community-readme/3d-family-moment-shorts/creator-dad-and-daughter-setup.gif" alt="Original author's 3D family moment, first half: a tired dad, a toddler and her teddy. Cropped from his launch post, sound removed." width="480"></a><br><sub>Original author's 3D family moment, first half: a tired dad, a toddler and her teddy. Cropped from his launch post, sound removed. <a href="examples/creator-dad-and-daughter-setup.mp4">Play with sound</a></sub></p>

<p align="center"><a href="examples/creator-dad-and-daughter-payoff.mp4"><img src="https://subclipweb.subclip.app/agent-skills/community-readme/3d-family-moment-shorts/creator-dad-and-daughter-payoff.gif" alt="Original author's 3D family moment, second half: the crayon drawing, his smile and the hug. Cropped from his post, sound removed." width="480"></a><br><sub>Original author's 3D family moment, second half: the crayon drawing, his smile and the hug. Cropped from his post, sound removed. <a href="examples/creator-dad-and-daughter-payoff.mp4">Play with sound</a></sub></p>

<p align="center"><sub>Videos by Linus (@linusscales), from x.com/linusscales/status/2130265564014645565: the 3D family panel of his launch video, cut into two 10 s halves, silent. Models not stated by the author.</sub></p>

<!-- examples:end -->

## License

No license is stated for the original kit. This skill is written in our own words; see [LICENSE](LICENSE). The two example clips are the creator's own video, shown with credit. Permission from the creator is being confirmed.
