Original kit from [damkit.pages.dev](https://damkit.pages.dev/) by Dam ([@DamianoNotes](https://x.com/DamianoNotes)), license not stated

# Motion Design Studio

<!-- cli:start -->
> Install from your terminal: `npx @subclip/community-skills install motion-design-studio`
<!-- cli:end -->

Motion graphics for product launch videos, made in code: a 3D hero object, kinetic typography, one clear action (a click, a stamp) and precise contact sounds, timed to the frame. Dam's skill is one director's file for short product films, app launches, 3D brand reveals and interface demos, plus a working offline example: a 10 second, 60 fps product film with a procedural chrome 3D object, a checkout, a printed receipt and a stamp, rendered by Python in a wide and a tall layout, and a checker that audits the finished file.

This is Dam's original kit, copied unchanged. Read [SKILL.md](SKILL.md). The example runs on your own computer with no account, model or paid service.

## With Subclip

[SUBCLIP.md](SUBCLIP.md) (written by Subclip, not by Dam) shows how to run his renderer and then finish in the Subclip AI Editor, plus our test and how close it came to his demo.

## Where it comes from

- [Dam's post with his demo](https://x.com/DamianoNotes/status/2132060145362305428): "GPT-6.3 ONE-SHOTTED THIS IN JUST 3 MINUTES", a 10 s product spot like the one his example renders. Link only.
- [Shared by Maidaboi (@Maidaboii)](https://x.com/Maidaboii/status/2132892642849477072), who calls it a free kit that "someone dropped". That post's video and screenshot show a different style, cartoon pet care shorts from the YouTube channel [Blueprintoon](https://www.youtube.com/@Blueprintoon), with "10M+ views in just 7 days". This kit does not make that cartoon style; it makes product motion design.

## How it differs from nearby skills

- [product-launch-motion](../product-launch-motion/README.md) and [motionmaxxing](../motionmaxxing/README.md): launch films as Subclip motion layers, with large recipe and easing libraries and review gates. Motion Design Studio is one compact director's file plus a self-contained Python renderer (skia) that draws its own 3D chrome mesh, makes its own contact sounds and audits the export. It runs outside Subclip.
- [motion-design-principles](../motion-design-principles/README.md) and [motion-polish](../motion-polish/README.md): timing and polish rules for any motion. This kit applies the same kind of rules to one product story, with numbers (frames of compression, rebound and settle, curves, subframe blur).
- [huashu-motion](../huashu-motion/README.md), [mg-styles-15](../mg-styles-15/README.md), [motion-graphics-skills-pack](../motion-graphics-skills-pack/README.md) and [motion-reel-studio](../motion-reel-studio/README.md): directions, style menus and recipe packs for editable layers. This one is a single worked product film you change in code.

## Files

- `SKILL.md`: Dam's method: premise, beat table, timing and curves, techniques for the hardest shot, recomposing for wide and tall, sound, render checks.
- `scripts/render.py`, `scripts/sculpture.py`, `scripts/audit.py`, `example.json`, `requirements.txt`, `agents/openai.yaml`: his example renderer, 3D object, checker, config and agent card.
- `SUBCLIP.md`, `README.md`, `skill.yml`, `LICENSE`, `examples/`: ours.

<!-- examples:start -->

## Examples

<p align="center"><a href="examples/clipjar-wide-test.mp4"><img src="https://subclipweb.subclip.app/agent-skills/community-readme/motion-design-studio/clipjar-wide-test.gif?v=2" alt="Our run of his renderer with our own config: Clipjar, 10 s, 60 fps, 1920 x 1080, his contact sounds. No AI model." width="480"></a><br><sub>Our run of his renderer with our own config: Clipjar, 10 s, 60 fps, 1920 x 1080, his contact sounds. No AI model. <a href="examples/clipjar-wide-test.mp4">Play with sound</a></sub></p>

<p align="center"><a href="examples/clipjar-tall-test.mp4"><img src="https://subclipweb.subclip.app/agent-skills/community-readme/motion-design-studio/clipjar-tall-test.gif?v=2" alt="The same config in his tall layout, 1080 x 1920, same event times. No AI model." height="480"></a><br><sub>The same config in his tall layout, 1080 x 1920, same event times. No AI model. <a href="examples/clipjar-tall-test.mp4">Play with sound</a></sub></p>

<p align="center"><img src="examples/clipjar-wide-test-sheet.jpg" alt="Our wide test, one frame per second: card fan, checkout, click, receipt, stamp, logo. No AI model." width="720"><br><sub>Our wide test, one frame per second: card fan, checkout, click, receipt, stamp, logo. No AI model.</sub></p>

<p align="center"><sub>Our test runs of Motion Design Studio by Dam (@DamianoNotes) with our own config examples/clipjar.json. Renderer, 3D object and sounds by Dam.</sub></p>

<!-- examples:end -->

## Credits

Everything except this README, skill.yml, LICENSE, SUBCLIP.md, the examples/ folder and the cover and preview is by Dam ([@DamianoNotes](https://x.com/DamianoNotes)), from [his page](https://damkit.pages.dev/). The kit states no license; see [LICENSE](LICENSE). Shared on X by Maidaboi ([@Maidaboii](https://x.com/Maidaboii)).
