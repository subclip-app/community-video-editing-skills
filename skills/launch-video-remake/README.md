Adapted for Subclip from [Motion Kit](https://abdul-motion-kit.vercel.app/) by Abdulrahman Mousa ([@armousa7](https://x.com/armousa7)), license not stated

# Launch video remake: recreate a product launch video you like and make it yours

<!-- cli:start -->
> Install from your terminal: `npx @subclip/community-skills install launch-video-remake`
<!-- cli:end -->

Found a product launch video or promo video you love? Give it to your agent in [Subclip](https://subclip.app) and get the same video for your product: the same cuts, moves and rhythm, with your logo, product shots, words, colours and voice line. It is motion graphics with Claude (or Codex, Cursor and the in-app agent), built as editable HyperFrames or Remotion layers on a Subclip timeline, and made for beginners: short questions, pictures at every step, no code or commands for you to touch.

```
reference video -> labelled frame sheets, cuts, holds, sound hits -> scene plan -> rebuild scene by scene -> side by side with the reference -> your logo, words, colours, product -> your voice line or music -> check -> export
```

No reference? It also makes a launch video from a short brief, planned in scenes.

## Use

> Use launch-video-remake: here is a launch video I like. Make it for my app, Orbit. Logo and screenshot attached, brand blue #153592.

> Remake this promo for my product but keep the music only for practice.

> Make a 20 second launch video for my feature from this brief.

The agent asks what the video is for, what should change and what to do with the sound. It studies the reference frame by frame, shows you an overview sheet and a scene plan, builds one scene at a time, shows you the original next to the remake, then swaps in your brand, voice and music and checks the result before you export.

## What it costs

Studying, contact sheets, code layers, local speech, an offline clone of your own voice and local exports cost no credits. Cloud speech and generated music are quoted first and wait for your yes.

## How it compares with similar skills here

- [reanimate](../reanimate/) rebuilds one animation as exactly as possible and proves it moves the same. Use it for a single widget or title; this skill remakes a whole launch or promo video and puts your brand in it.
- [product-launch-motion](../product-launch-motion/) designs an original launch film from code with its own art direction. Use it when you have no reference to remake.
- [video-breakdown-remake](../video-breakdown-remake/) explains how each shot of any video was made, including filmed and AI shots.

## What changed from the original

Motion Kit is a Claude Code kit that sets up Node.js and Remotion on your computer and drives its own scripts to study a reference, measure it, compare the build, mix sound and render. In this version:

- Nothing is installed. Studying the reference uses Subclip's labelled contact sheets, frame extraction and audio analysis.
- Scenes are editable HyperFrames layers by default, or Remotion layers when you ask for Remotion, on the Subclip timeline.
- The side-by-side check uses Subclip's timeline and item contact sheets.
- The voice line can be your recording, a free offline clone of your own voice, or Subclip cloud speech; music can be yours, licensed from Subclip's public library, or generated.
- Render and checks use Subclip's export, pacing, layout and audio analysis tools.
- Everything is written in our own words. No files, text or code from the kit are included.

## Files

- `SKILL.md`: the workflow the agent follows.
- `references/study-and-plan.md`: reading a reference frame by frame, the breakdown template and the plan.
- `references/build-and-match.md`: scene layers, timing from frame numbers, easing families, the compare loop.
- `references/make-it-yours-and-sound.md`: brand swap rules, replacing the voice line, music and mix.
- `references/overlap.md`: how this differs from nearby skills.

## Our test

Pending. The preview and cover will come from our own run of this skill in Subclip. The current cover is a designed title card.

## The format this copies

The kit's creator announced it in [this post on X](https://x.com/armousa7/status/2131542683378417984), which quotes [his launch video post](https://x.com/i/status/2131129663707898296) made with the kit. Links only; none of his videos are hosted here.

## Credits

Motion Kit by Abdulrahman Mousa, [@armousa7](https://x.com/armousa7). Get the original free from [his kit page](https://abdul-motion-kit.vercel.app/). The kit states no license; this skill is an independent adaptation with no files copied, see [LICENSE](LICENSE). Please confirm permission with the creator before relying on this skill.

Remotion has its own license terms: free for individuals and companies of up to 3 people, a company license above that ([remotion.dev/license](https://www.remotion.dev/license)).
