Adapted for Subclip from [Orkas-AI/Orkas-VideoStudio](https://github.com/Orkas-AI/Orkas-VideoStudio/tree/main/packages/skills/composition-design-review) by Orkas-AI, MIT.

# Composition design review

<!-- cli:start -->
> Install from your terminal: `npx @subclip/community-skills install composition-design-review`
<!-- cli:end -->

A last design check for a finished edit, before anyone sees it. Your agent reads the whole timeline in one contact sheet, opens the opening frame and every risky frame at full size, and returns one list: blockers, fixes and polish, each with a time, what it saw and the smallest repair. Then it repairs the blockers in one pass and looks again.

It adds the checks Subclip's own review does not make by itself:

- **Opening frame as a cover.** Frame 0 must show the promise, one main subject and two real signals of the topic. A blurred title entrance fails.
- **Repetition.** The same layout, card or transition three or more times in a row.
- **Forced all caps.** Titles and captions go back to natural casing unless the creator or a brand asked for caps.
- **Slideshow instead of motion.** Flagged when motion graphics were promised.
- **Reference images.** The face, product or layout a reference was meant to keep is still there.
- **No unseen frame passes.** Risky frames are opened at full size, never assumed clean.

Use it after `subclip-self-critique` for product demos, promos, launch videos, motion graphics and skill heroes.

## Our test in Subclip

We ran it on a 15 s skill hero. Subclip's segment review rated the hook strong, because motion and text start at 0 s. This review opened frame 0 at full size: a blurred fragment of one letter, no promise, no subject. A blocker. The same title intro opened six of eight community hero videos we checked.

- [Frame 0 at full size](examples/test-frame-zero-full-size.jpg)
- [First frame of eight hero videos](examples/test-first-frames-of-8-heroes.jpg)
- [Contact sheet of the reviewed hero](examples/test-review-contact-sheet.jpg)

The original skill is part of Orkas VideoStudio and works on its own preview snapshots. This version uses Subclip's contact sheets, frame views and review records instead. The original MIT license is kept in [LICENSE](LICENSE).

Adapted for Subclip from [Orkas-AI/Orkas-VideoStudio](https://github.com/Orkas-AI/Orkas-VideoStudio/tree/main/packages/skills/composition-design-review) by Orkas-AI, MIT.

<!-- examples:start -->

## Examples

<p align="center"><img src="examples/test-frame-zero-full-size.jpg" alt="Our test: frame 0 of a 15 s skill hero at full size, a blurred letter fragment. A blocker the segment scores missed. No AI model." width="720"><br><sub>Our test: frame 0 of a 15 s skill hero at full size, a blurred letter fragment. A blocker the segment scores missed. No AI model.</sub></p>

<p align="center"><img src="examples/test-first-frames-of-8-heroes.jpg" alt="Our test: the first frame of eight community hero videos. Six open on an unreadable title fragment. No AI model." width="720"><br><sub>Our test: the first frame of eight community hero videos. Six open on an unreadable title fragment. No AI model.</sub></p>

<p align="center"><img src="examples/test-review-contact-sheet.jpg" alt="Our test: the contact sheet of the reviewed hero, title then three code-drawn styles in one card layout. No AI model." width="720"><br><sub>Our test: the contact sheet of the reviewed hero, title then three code-drawn styles in one card layout. No AI model.</sub></p>

<p align="center"><sub>Test outputs made with this skill in Subclip on our own community hero videos: contact sheets and frame views from the Subclip editor, no image, video or audio model.</sub></p>

<!-- examples:end -->
