Adapted for Subclip from [NiazMorshed2007/reanimate](https://github.com/NiazMorshed2007/reanimate) by Niaz Morshed, MIT

# reanimate

<!-- cli:start -->
> Install from your terminal: `npx @subclip/community-skills install reanimate`
<!-- cli:end -->

Recreate an animation you like and prove the copy moves the same. Hand the agent a video, a screen recording, a gif, a Lottie file or a recording of a live website. It reads the reference frame by frame, writes a motion spec with numbers, rebuilds it as an editable HyperFrames layer in your Subclip project (Remotion if you ask), then puts the reference and the rebuild side by side and compares them at the same instants until timing, easing and order match. Copy animation from a video without guessing: every round shows what is still off.

The original is a popular Claude Code skill for cloning web motion (about 3.6k GitHub stars). This version keeps its method and runs as an agent skill in Claude Code, Codex, Cursor or the Subclip in-app agent, with Subclip's own frame tools doing the looking.

## What it adds

Subclip already had motion craft skills that design motion. This one measures motion someone else designed:

- three fidelity levels: moves the same (default), looks the same (only for designs you may copy), or recreate and add your own on top
- a spec table: one row per element and property, with start, duration, easing and stagger read off the frames
- side-by-side proof: reference left, rebuild right, same start, same size, checked with timeline and item contact sheets every 40 ms
- a stop rule: at most five rounds, and every remaining difference reported with a number and a reason

## How it works in Subclip

1. Bring the reference in: attach it, give a path or public link, or record a website with the Subclip recorder (raw version, no click zooms).
2. The agent reads it with `get_media_context`, `get_media_contact_sheet` at 25 fps with a crop, and `extract_video_frames`.
3. It writes the motion spec into the project brief.
4. It builds a seekable HyperFrames layer: one paused GSAP timeline, one tween per spec row.
5. It places the reference and the rebuild side by side and compares them with `get_timeline_contact_sheet`, `get_item_contact_sheet` and `view_frame`, fixing one cause per round.
6. It removes the reference from the edit, reports the last round and any residual, and exports only when you ask.

Code layers, frame reading and contact sheets cost 0 credits. No AI generation is needed.

## Reference

[Our test](examples/reanimate-test-side-by-side.mp4): 3.5 s of a title sequence from our own motionmaxxing preview (left) rebuilt as a HyperFrames layer (right), checked one frame apart in four rounds until every move landed within one frame. [One frame per second](examples/reanimate-test-contact-sheet.jpg), and the spec and rounds in [references/worked-example.md](references/worked-example.md). The [silent preview](preview.mp4) is the hero. Edited by Claude Opus 5.5 driving Subclip over MCP, no AI generation model.

## Related skills

[motion-polish](../motion-polish/), [motion-design-principles](../motion-design-principles/), [figma-to-motion](../figma-to-motion/), [transitions-dev](../transitions-dev/), [motionmaxxing](../motionmaxxing/), [hyperframes-motion-layers](../hyperframes-motion-layers/) and [remotion-motion-layers](../remotion-motion-layers/).

## Folder

- `SKILL.md`: the Subclip workflow.
- `references/`: bringing the reference in and the spec, building the layer, the side-by-side check, and our worked example.
- `upstream/reanimate/`: the original SKILL.md, its references and its pure analysis scripts (`frames.ts`, `compare.ts`, `easing.ts`, `lib.ts`), kept for reading. Subclip never runs them. The original's recorder and install script are left out.
- `LICENSE`: MIT, unchanged.

## Credit

reanimate is by Niaz Morshed ([@niazmorshed_](https://x.com/niazmorshed_) on X, [reanimate.niazmorshed.dev](https://reanimate.niazmorshed.dev), [GitHub](https://github.com/NiazMorshed2007/reanimate)). We found it through [@woodxbt's X article "Fable 5.2 Motion Studio: More Films, Less Usage"](https://x.com/woodxbt/status/2130694007047032835), which lists it in its toolbox.

The original's examples recreate parts of public websites as a study of the technique. Fonts, images and code from another site still belong to their owners: recreate the motion, and use your own words, colours and assets unless you have the right to copy them.

<!-- examples:start -->

## Examples

<p align="center"><a href="examples/reanimate-test-side-by-side.mp4"><img src="https://subclipweb.subclip.app/agent-skills/community-readme/reanimate/reanimate-test-side-by-side.gif?v=2" alt="Our example: 3.5 s of a title sequence (left) rebuilt as a HyperFrames layer (right) in four checked rounds. No AI model." width="480"></a><br><sub>Our example: 3.5 s of a title sequence (left) rebuilt as a HyperFrames layer (right) in four checked rounds. No AI model. <a href="examples/reanimate-test-side-by-side.mp4">Play with sound</a></sub></p>

<p align="center"><img src="examples/reanimate-test-contact-sheet.jpg" alt="Our example: one frame per second of the test film, reference and rebuild side by side, then the title cards. No AI model." width="720"><br><sub>Our example: one frame per second of the test film, reference and rebuild side by side, then the title cards. No AI model.</sub></p>

<p align="center"><a href="examples/reanimate-demo-ask.mp4"><img src="https://subclipweb.subclip.app/agent-skills/community-readme/reanimate/reanimate-demo-ask.gif?v=2" alt="Original author's demo: say what to recreate and where, from a site, a gif or a clip. Made in code, no AI model." width="480"></a><br><sub>Original author's demo: say what to recreate and where, from a site, a gif or a clip. Made in code, no AI model. <a href="examples/reanimate-demo-ask.mp4">Play with sound</a></sub></p>

<p align="center"><a href="examples/reanimate-demo-record-spec-build.mp4"><img src="https://subclipweb.subclip.app/agent-skills/community-readme/reanimate/reanimate-demo-record-spec-build.gif?v=2" alt="Original author's demo: record the reference, write the motion spec, build the copy. Made in code, no AI model." width="480"></a><br><sub>Original author's demo: record the reference, write the motion spec, build the copy. Made in code, no AI model. <a href="examples/reanimate-demo-record-spec-build.mp4">Play with sound</a></sub></p>

<p align="center"><a href="examples/reanimate-demo-verify-repeat.mp4"><img src="https://subclipweb.subclip.app/agent-skills/community-readme/reanimate/reanimate-demo-verify-repeat.gif?v=2" alt="Original author's demo: verify and repeat until 12.8 percent of pixels differing drops to 0.14. No AI model." width="480"></a><br><sub>Original author's demo: verify and repeat until 12.8 percent of pixels differing drops to 0.14. No AI model. <a href="examples/reanimate-demo-verify-repeat.mp4">Play with sound</a></sub></p>

<p align="center"><sub>Our examples were made with this adaptation in Subclip for 1 cloud render and no AI model, edited by Claude Opus 5.5 over MCP; the reference is our own motionmaxxing preview. The demo clips are by Niaz Morshed from github.com/NiazMorshed2007/reanimate (MIT), trimmed to under 10 s, sound removed.</sub></p>

<!-- examples:end -->
