# Subclip Long to Short Video agent skill

<!-- cli:start -->
> Install from your terminal: `npx @subclip/community-skills install long-to-shorts`
<!-- cli:end -->

An original Subclip skill, written by Subclip and released under MIT. It was inspired by the idea behind [SupoClip](https://github.com/FujiwaraChoki/supoclip) (long video in, short clips out). No SupoClip code, prompts or text were used.

Give your agent a podcast, interview, lecture, stream or talk. It finds the moments most likely to hold a viewer, cuts them into vertical clips, adds captions and a hook, and exports several shorts. It can then schedule them to your connected accounts after you approve.

## Install

In Subclip: **Skills > Add skill**, paste `https://github.com/subclip-app/community-video-editing-skills/tree/main/skills/long-to-shorts`. The app can also install it by default.

## Try it

> Turn this 45 minute podcast into 5 shorts for TikTok and Reels.

> Find the best 3 clips in my webinar, 40 to 60 seconds each, with captions and a hook title.

The agent shows you its picks and scores before it cuts anything, so you can drop or swap a clip first.

Want clips without an agent? The free [Subclip AI clip generator](https://subclip.app/tools/ai-clipping) does the same in the browser: paste a YouTube link or upload, pick a template (Podcast Face Tracking, Aura Fill, Customised or Scale to Fit in 9:16 or 1:1, or one of four streaming face cam layouts), get scored clips, edit captions, text and style per clip, and export with no watermark.

## What happens

1. Read supplied timestamped captions or transcribe the video when needed.
2. Read the whole transcript and score every candidate segment: hook, self-contained story, emotion, payoff, length.
3. Show you a ranked list. You approve, drop or change.
4. Cut each clip non-destructively, reframe it to 9:16, add Dynamic Captions and a short hook.
5. Optional: quiet music under the speech.
6. Export one file per clip.
7. Optional: schedule the clips, one by one, after you confirm each account and time.

## Example

All examples come from [If I could start over in business, I'd do this sooner](https://www.youtube.com/watch?v=H8QfAfCbOXs) by Alex Hormozi, who allows clipping of his videos. Credit goes to him for the words and the footage.

**The free AI clip generator templates.** Five clips made with the free [Subclip AI clip generator](https://subclip.app/tools/ai-clipping) from a 3 minute part of the talk (8:12 to 11:26), with the tool's own picks, scores, hooks and 1080p export, and his original audio:

- [Podcast Face Tracking](examples/podcast-face-tracking-elimination.mp4), 9:16, 20 s: "You do it through elimination." The crop follows him and the captions stay below his chin.
- [Aura Fill](examples/aura-fill-tolerance-for-mediocrity.mp4), 9:16, 20 s: the full frame on a blurred copy of itself, hook on top, call to action at the end.
- [Customised](examples/customised-cta-high-quality-people.mp4), 9:16, 23 s: edge-to-edge video, bold hook and the CTA "Comment TEAM for the full talk".
- [Scale to Fit](examples/scale-to-fit-exceptional-salesperson.mp4), 9:16, 25 s: the whole frame stays visible, hook above, captions below.
- [Podcast Face Tracking in 1:1](examples/face-tracking-square-wealthy-lesson.mp4), 17 s: the square version of the same template.
- [Contact sheet](examples/clip-templates-contact-sheet.jpg): one frame of each template side by side.

**Built in the Subclip editor with this skill.** Three longer shorts with a hook bar, word-timed captions and a credit line: [Your worst person sets the bar](examples/worst-person-sets-the-bar.mp4), [Napoleon wanted lucky generals](examples/napoleon-lucky-generals.mp4) and [Removing the 80 beats hiring a 140](examples/remove-the-80.mp4), with a [contact sheet](examples/shorts-contact-sheet.jpg) of their first 8 seconds. The [worked example](references/worked-example.md) documents the scores, settings and frame checks for both sets.

## What is inside

- `SKILL.md`: the workflow the agent follows.
- `references/scoring-rubric.md`: how to score and choose segments, with examples of good and bad cuts.
- `references/vertical-captions-hooks.md`: reframing, captions, hook title and music rules.
- `references/export-and-schedule.md`: exporting a batch and scheduling it safely.

It uses only Subclip's own tools. No outside API keys, no scripts to run.

<!-- examples:start -->

## Examples

<p align="center"><sub>Source video: <a href="https://www.youtube.com/watch?v=H8QfAfCbOXs">If I could start over in business, I'd do this sooner</a>, Alex Hormozi, Clipping allowed by the creator</sub></p>

<p align="center"><a href="examples/podcast-face-tracking-elimination.mp4"><img src="https://subclipweb.subclip.app/agent-skills/community-readme/long-to-shorts/podcast-face-tracking-elimination.gif?v=2" alt="1. Podcast Face Tracking, 9:16, 20 s: the crop follows Alex Hormozi, captions below his chin. Free Subclip AI clip generator." height="480"></a><br><sub>1. Podcast Face Tracking, 9:16, 20 s: the crop follows Alex Hormozi, captions below his chin. Free Subclip AI clip generator. <a href="examples/podcast-face-tracking-elimination.mp4">Play with sound</a></sub></p>

<p align="center"><a href="examples/aura-fill-tolerance-for-mediocrity.mp4"><img src="https://subclipweb.subclip.app/agent-skills/community-readme/long-to-shorts/aura-fill-tolerance-for-mediocrity.gif?v=2" alt="2. Aura Fill, 9:16, 20 s: video on a blurred copy of itself, hook on top, CTA at the end. Free Subclip AI clip generator." height="480"></a><br><sub>2. Aura Fill, 9:16, 20 s: video on a blurred copy of itself, hook on top, CTA at the end. Free Subclip AI clip generator. <a href="examples/aura-fill-tolerance-for-mediocrity.mp4">Play with sound</a></sub></p>

<p align="center"><a href="examples/customised-cta-high-quality-people.mp4"><img src="https://subclipweb.subclip.app/agent-skills/community-readme/long-to-shorts/customised-cta-high-quality-people.gif?v=2" alt="3. Customised, 9:16, 23 s: edge-to-edge video, bold hook, CTA Comment TEAM for the full talk. Free Subclip AI clip generator." height="480"></a><br><sub>3. Customised, 9:16, 23 s: edge-to-edge video, bold hook, CTA Comment TEAM for the full talk. Free Subclip AI clip generator. <a href="examples/customised-cta-high-quality-people.mp4">Play with sound</a></sub></p>

<p align="center"><a href="examples/scale-to-fit-exceptional-salesperson.mp4"><img src="https://subclipweb.subclip.app/agent-skills/community-readme/long-to-shorts/scale-to-fit-exceptional-salesperson.gif?v=2" alt="4. Scale to Fit, 9:16, 25 s: the whole frame stays visible, hook above, captions below. Free Subclip AI clip generator." height="480"></a><br><sub>4. Scale to Fit, 9:16, 25 s: the whole frame stays visible, hook above, captions below. Free Subclip AI clip generator. <a href="examples/scale-to-fit-exceptional-salesperson.mp4">Play with sound</a></sub></p>

<p align="center"><a href="examples/face-tracking-square-wealthy-lesson.mp4"><img src="https://subclipweb.subclip.app/agent-skills/community-readme/long-to-shorts/face-tracking-square-wealthy-lesson.gif?v=2" alt="5. Podcast Face Tracking in 1:1, 17 s: the square crop follows the speaker, captions below the chin. Free Subclip AI clip generator." width="480"></a><br><sub>5. Podcast Face Tracking in 1:1, 17 s: the square crop follows the speaker, captions below the chin. Free Subclip AI clip generator. <a href="examples/face-tracking-square-wealthy-lesson.mp4">Play with sound</a></sub></p>

<p align="center"><img src="examples/clip-templates-contact-sheet.jpg" alt="6. The five template examples side by side: Face Tracking, Aura Fill, Customised, Scale to Fit and Face Tracking 1:1." width="720"><br><sub>6. The five template examples side by side: Face Tracking, Aura Fill, Customised, Scale to Fit and Face Tracking 1:1.</sub></p>

<p align="center"><a href="examples/worst-person-sets-the-bar.mp4"><img src="https://subclipweb.subclip.app/agent-skills/community-readme/long-to-shorts/worst-person-sets-the-bar.gif?v=2" alt="7. Your worst person sets the bar: built in the Subclip editor with this skill, hook bar and word captions. No AI model." height="480"></a><br><sub>7. Your worst person sets the bar: built in the Subclip editor with this skill, hook bar and word captions. No AI model. <a href="examples/worst-person-sets-the-bar.mp4">Play with sound</a></sub></p>

<p align="center"><a href="examples/napoleon-lucky-generals.mp4"><img src="https://subclipweb.subclip.app/agent-skills/community-readme/long-to-shorts/napoleon-lucky-generals.gif?v=2" alt="8. Napoleon wanted lucky generals: a 39 s short from the same Alex Hormozi video, pause cut, word captions. No AI model." height="480"></a><br><sub>8. Napoleon wanted lucky generals: a 39 s short from the same Alex Hormozi video, pause cut, word captions. No AI model. <a href="examples/napoleon-lucky-generals.mp4">Play with sound</a></sub></p>

<p align="center"><a href="examples/remove-the-80.mp4"><img src="https://subclipweb.subclip.app/agent-skills/community-readme/long-to-shorts/remove-the-80.gif?v=2" alt="9. Removing the 80 beats hiring a 140: Alex Hormozi on team quality, 36 s, hook bar and word captions. No AI model." height="480"></a><br><sub>9. Removing the 80 beats hiring a 140: Alex Hormozi on team quality, 36 s, hook bar and word captions. No AI model. <a href="examples/remove-the-80.mp4">Play with sound</a></sub></p>

<p align="center"><img src="examples/shorts-contact-sheet.jpg" alt="10. Contact sheet at 1 s: the first 8 s of each editor-built short with hook, captions and credit line. No AI model." width="720"><br><sub>10. Contact sheet at 1 s: the first 8 s of each editor-built short with hook, captions and credit line. No AI model.</sub></p>

<p align="center"><sub>From Alex Hormozi, If I could start over in business, I'd do this sooner (youtube.com/watch?v=H8QfAfCbOXs), clipping allowed by the creator. Clips 1 to 5: free Subclip AI clip generator. Shorts 7 to 9: this skill in the Subclip editor. No image, video or audio model.</sub></p>

<!-- examples:end -->
