Adapted for Subclip from https://dsrx.vercel.app/r/stickfit-reel-skill by Deser (@Deserclaude), Not stated

# StickFit reel for Subclip

<!-- cli:start -->
> Install from your terminal: `npx @subclip/community-skills install stickfit-reel`
<!-- cli:end -->

An exercise animation in the viral gym "A vs B" format: two faceless stick figure mannequins under spotlights do the same lift two ways (light vs heavy, full vs half squat, fast vs slow curls), a two-tone headline asks which is better, "Week 1 of 8" ticks up while result bars grow, and the verdict lands with TIE / X WINS chips and the real study it came from. A 16 second vertical workout animation for a fitness content creator or a gym app, made for $0 with no AI model.

Your agent builds the stage in Blender through the Blender MCP (a Blender animation keyed from the creator's pose library and IK), plays it in the viewport and records the playback with the Subclip recorder, then finishes it in Subclip: one HyperFrames layer for every word, bar and chip, a music bed and the export. No frame is rendered in Blender.

The kit is by Deser, shared for free ([post on X](https://x.com/Deserclaude/status/2130767099593138369), [kit page](https://dsrx.vercel.app/r/stickfit-reel-skill)). This version rewrites the method in our own words and swaps the kit's headless render, image compositing and audio scripts for the Blender MCP, the Subclip recorder and Subclip layers.

## The format this copies

The format comes from the gym app account @appforthegym (IRON, [appforthegym.com](https://appforthegym.com)) on TikTok: [tiktok.com/@appforthegym](https://www.tiktok.com/@appforthegym). Examples of its reels: [half reps vs full reps, 4.9M views](https://www.tiktok.com/@appforthegym/video/7707477159782255902), [same curls, different focus, 2.8M](https://www.tiktok.com/@appforthegym/video/7708046940147043615), [seated vs lying leg curls, 2M](https://www.tiktok.com/@appforthegym/video/7708514050405092639), [fast vs slow curls, 1.6M](https://www.tiktok.com/@appforthegym/video/7712648544401853709). Credit to them for the format; watch them on TikTok, never re-upload them.

## What you get

- `SKILL.md`: the workflow from a real study to the export, with the Blender MCP for the figures and the Subclip recorder and editor for the rest.
- `references/format-and-pacing.md`: the format beat by beat, the plan fields, the layout numbers and the titles that worked.
- `references/exercise-library.md`: the real-study rule, how to show each kind of difference in motion, and the eight moves in the creator's rig.
- `references/blender-build.md`: our stage code for the Blender MCP, the viewport setup, the playback probe and the recording timer, with measured numbers.
- `references/overlay-layer.md`: the HyperFrames layer that draws the headline, the week counter, the bars, the chips, the verdict and the source.
- `references/example-light-vs-heavy.md`: our test, call by call.

## What you need

- Blender 4.2 or newer with a Blender MCP connected.
- The creator's free kit from his page (this skill runs only its `scripts/rig.py`, the pose library and IK, inside Blender).
- The Subclip AI Editor with its MCP.

## Our test

"Light vs heavy." in 16 s, with the numbers of Schoenfeld et al. (2015), 18 trained men over 8 weeks: muscle +9.5% vs +9.3% (tie), squat strength +8.8% vs +19.6% (heavy wins), endurance +16.6% vs -1.2% (light wins). Built in Blender 5.3 through the Blender MCP, recorded from the viewport at half speed, sped up 2x in Subclip, words and bars in one HyperFrames layer, music "Hip Hop 05" by tyops (CC BY 4.0, Freesound). One cloud render credit.

- [examples/stickfit-light-vs-heavy-test.mp4](examples/stickfit-light-vs-heavy-test.mp4)
- [examples/stickfit-light-vs-heavy-contact-sheet.jpg](examples/stickfit-light-vs-heavy-contact-sheet.jpg)

## Related skills

`blender-explainer-shots` (the same viewport capture route for explainer shots), `blender-procedural-shot` (rendered Blender shots), `stickman-video-director` (narrated stick figure films).

<!-- examples:start -->

## Examples

<p align="center"><a href="examples/stickfit-light-vs-heavy-test.mp4"><img src="https://subclipweb.subclip.app/agent-skills/community-readme/stickfit-reel/stickfit-light-vs-heavy-test.gif?v=2" alt="Our example: Light vs heavy, 16 s, Schoenfeld 2015 numbers. Blender via MCP, viewport recorded, HyperFrames overlay. No AI model." height="480"></a><br><sub>Our example: Light vs heavy, 16 s, Schoenfeld 2015 numbers. Blender via MCP, viewport recorded, HyperFrames overlay. No AI model. <a href="examples/stickfit-light-vs-heavy-test.mp4">Play with sound</a></sub></p>

<p align="center"><img src="examples/stickfit-light-vs-heavy-contact-sheet.jpg" alt="Our example: one frame per second, from the headline through weeks 1 to 8 to the verdict, chips and source. No AI model." width="720"><br><sub>Our example: one frame per second, from the headline through weeks 1 to 8 to the verdict, chips and source. No AI model.</sub></p>

<p align="center"><sub>Our own test of this skill: Blender 5.3 driven through the Blender MCP with the kit's rig, recorded with the Subclip recorder, words and bars in one HyperFrames layer, edited by Claude Opus 5.5 over MCP. Music: Hip Hop 05 by tyops (CC BY 4.0, Freesound). 1 cloud render credit.</sub></p>

<!-- examples:end -->

## License

The kit states no license (its Inter font is under the SIL Open Font License). Everything here is written in our own words, with our own code and our own test; see [LICENSE](LICENSE). Permission from the creator still has to be confirmed.
