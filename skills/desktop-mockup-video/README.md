Adapted for Subclip from https://github.com/kelano86/desktop-kit by kelano86, MIT

# Desktop mockup video for Subclip

<!-- cli:start -->
> Install from your terminal: `npx @subclip/community-skills install desktop-mockup-video`
<!-- cli:end -->

Make a desktop mockup video without a screen recording. A Mac desktop is rebuilt in code: Google Chrome loads a real capture of your page, Claude Code types your prompt and streams its reply, windows open out of their Dock icons, the pointer moves like a hand and the camera pushes into any detail. It is an app demo video, SaaS demo video or product demo animation you can retime frame by frame, in 16:9 and 9:16, and in Subclip it is one editable Remotion layer on your timeline.

## The format this copies

The kit is [desktop-kit](https://github.com/kelano86/desktop-kit) by [kelano86](https://github.com/kelano86) on GitHub (MIT, copyright FreshStack), published as a Claude Code skill in December 2026: "Show apps being used in your videos without ever screen recording." Its demo still is in our examples, credited. We found no post about it on X or other social sites yet, so there is no author video to link.

## Use it

Tell your agent: "Use desktop-mockup-video: I open Chrome, type my site, it loads, then I ask Claude Code to add a pricing section. About 15 seconds, 16:9 and 9:16."

The agent:

1. Writes the beats back as a short list with times and waits for your yes. Prompts, replies and page content come from your real work.
2. Captures your page (Subclip's website inspector, or the kit's capture script on your own computer for a tall scrolling page) and imports it and any stills into the project library.
3. Writes the scene from the worked example: window rects, one timing block, pointer keys, one camera list per format.
4. Joins the core, the two or three apps the scene uses and the scene into one Remotion layer, validates it and adds it full frame.
5. Checks frames at every beat in both formats, adds a soft music bed if you want one and exports when you ask.

No AI generation and no credits.

## What you get

- `SKILL.md`: the workflow, the craft rules (absolute frames, the pointer arrives before the click, windows open from their Dock icons, one camera move per beat, 9:16 follows the detail, small tilts, no blur) and the checks.
- `kit/`: the kit as plain TSX parts that join into one layer source: `00-core.tsx`, `app-chrome.tsx`, `app-claudecode.tsx`, `app-finder.tsx`, `app-notion.tsx`, `app-claudechat.tsx`, `app-blender.tsx`, `app-resolve.tsx` and the worked `scene-subclip-demo.tsx`. `desktop-kit-demo-layer.tsx` is the joined source of our test.
- `references/parts.md`: every part and app with its props, how many apps fit in one layer, and what changed from the original.
- `scripts/capture.mjs`: the original kit's optional page capture, which drives only your own installed Chrome.

## What changed for Subclip

The original is a Remotion project you install with npm and render with the Remotion CLI. Here the same components run inside a Subclip Remotion layer: one source file, fonts from Remotion's Google Fonts loader, your pictures from the project library, styles the exporter can draw (no inset shadows, blur or blend modes; perspective as a transform), a light `cloud` wallpaper, stills instead of clips, and Subclip's frame checks and export instead of the CLI. Our test found two limits, written into the skill: one layer holds the core plus two or three apps, and 9:16 frames stay flat because perspective tilts rendered blank in portrait.

## Which skill?

- A rebuilt desktop with real windows, typing and a pointer: this skill.
- Polishing a real screen recording (zooms, cursor, backgrounds): [screen-recording-polish](../screen-recording-polish/).
- A product video from a website URL with titles and device shots: [website-to-video](../website-to-video/).
- Templated product demo shots and device frames: [remotion-motion-layers](../remotion-motion-layers/).

## Finished reference

[Chrome opens subclip.app, then Claude Code adds captions](examples/desktop-mockup-subclip-16x9.mp4): our 16 s test, made in Subclip with this skill. Chrome opens from the Dock, types subclip.app, the real captured page loads with its headline marked, scrolls, then Claude Code takes "add captions to my video with Subclip" and streams the tool calls. The [9:16 version](examples/desktop-mockup-subclip-9x16.mp4) is the same layer with the portrait key list. One Remotion layer per format, a CC0 bed, 0 credits. [Watch the silent preview](preview.mp4).

<!-- examples:start -->

## Examples

<p align="center"><a href="examples/desktop-mockup-subclip-16x9.mp4"><img src="https://subclipweb.subclip.app/agent-skills/community-readme/desktop-mockup-video/desktop-mockup-subclip-16x9.gif?v=2" alt="Our 16:9 test: Chrome opens subclip.app from the Dock, then Claude Code adds captions with Subclip. 16 s, one Remotion layer, no AI model." width="480"></a><br><sub>Our 16:9 test: Chrome opens subclip.app from the Dock, then Claude Code adds captions with Subclip. 16 s, one Remotion layer, no AI model. <a href="examples/desktop-mockup-subclip-16x9.mp4">Play with sound</a></sub></p>

<p align="center"><a href="examples/desktop-mockup-subclip-9x16.mp4"><img src="https://subclipweb.subclip.app/agent-skills/community-readme/desktop-mockup-video/desktop-mockup-subclip-9x16.gif?v=2" alt="The same scene in 9:16: narrower windows and a 600-unit crop that follows the typing. One Remotion layer, no AI model." height="480"></a><br><sub>The same scene in 9:16: narrower windows and a 600-unit crop that follows the typing. One Remotion layer, no AI model. <a href="examples/desktop-mockup-subclip-9x16.mp4">Play with sound</a></sub></p>

<p align="center"><img src="examples/desktop-mockup-subclip-contact-sheet.jpg" alt="The 16:9 test at one frame a second: Dock, omnibox, captured page, highlight, Terminal prompt, tool rows, pull-out. No AI model." width="720"><br><sub>The 16:9 test at one frame a second: Dock, omnibox, captured page, highlight, Terminal prompt, tool rows, pull-out. No AI model.</sub></p>

<p align="center"><img src="examples/original-kit-demo.jpg" alt="From the original kit by kelano86 (MIT): Chrome, Claude Code, a DaVinci Resolve timeline and the whole rebuilt desktop." width="720"><br><sub>From the original kit by kelano86 (MIT): Chrome, Claude Code, a DaVinci Resolve timeline and the whole rebuilt desktop.</sub></p>

<p align="center"><sub>Made in Subclip with this skill: the kit in one Remotion layer per format, a real capture of subclip.app, Chill Background Music by Seth_Makes_Sounds (CC0, Freesound). 0 credits. Last still: kelano86, MIT.</sub></p>

<!-- examples:end -->

## License

MIT, see [LICENSE](LICENSE) (the original's, unchanged). The original kit's Inter and Cascadia Mono font files (SIL OFL) are not included; the layer loads Inter and JetBrains Mono through Remotion's Google Fonts loader. Remotion has its own license; in Subclip the layer runs in Subclip's pinned Remotion runtime. Not affiliated with Apple, Google, Notion, Anthropic, the Blender Foundation or Blackmagic Design. App names are their owners' trademarks, and the kit ships none of their logos.
