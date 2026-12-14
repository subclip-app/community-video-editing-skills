Adapted for Subclip from [shihaanhussain/odysseus](https://github.com/shihaanhussain/odysseus) by Shihaan Hussain Irshad, CC BY 4.0 (text, prompts, data and pictures) and MIT (code)

# Odysseus styles (Subclip edition)

<!-- cli:start -->
> Install from your terminal: `npx @subclip/community-skills install odysseus-styles`
<!-- cli:end -->

A style library for AI agents working in [Subclip](https://subclip.app). Pick any of 3,381 animation, motion and image styles by name, material, era or mood, then make a picture or a finished video in it. Every style comes with its look, the move it is known for, what makes it this style, its own negative prompt, a video recipe and a story structure.

[Watch the silent preview](preview.mp4): our Felting film about how bees make honey, cut with a few of the style pictures from the Odysseus gallery.

**Reference:** [How bees make honey, Felting style](examples/felting-bees-honey-reference.mp4) (19 s, with sound) is our own test of this skill, made in Subclip. Stills by GPT Image 2.6 Sunburst, motion by Seedance 2 and Wan 3, voice by local TTS. Music: "destiny pizzis 100bpm" by jim68000 on [Freesound](https://freesound.org/people/jim68000/sounds/25773/), CC BY 4.0.

## What it does

- **Find a style.** 20 sections (explainers, animation, film and documentary, painting, world art, architecture, fashion, crafts, print, data and maps, photography, 3D, light and effects, internet aesthetics, horror, storytelling, camera shots, lighting, editing, thumbnails), searchable by word.
- **Make a picture.** A full picture prompt and negative prompt for any subject, two styles mixed, or a consistent set. Images come from the creator's own image tool first (Codex CLI signed in with ChatGPT, or an image generation MCP server), or from Subclip's models after a credit quote.
- **Make a video.** The style's recipe (frame rate, moves, camera, cuts, type, sound, checks) and story structure become a shot plan with a hook, loops and a payoff, built in the Subclip editor as HyperFrames layers, AI clips, 3D layers and native media, with voice, music and captions.

## Files

- `SKILL.md`: the workflow.
- `references/styles/`: the style library, one file per section, with `index.md`.
- `references/image-prompt.md`, `references/video-plan.md`, `references/video-recipes.md`, `references/story-structures.md`, `references/no-slop.md`.
- `LICENSE` (MIT, code), `LICENSE-CONTENT.md` (CC BY 4.0, content) and `CREDITS.md`: the original licence and notice files, unchanged.

## Licence

Odysseus has two licences. Its code (`tools/`, the docs scripts and `plugin/skills/odysseus/scripts/`) is MIT. Its text, prompts, data (`styles.json`, `plans.json`) and pictures are CC BY 4.0: you may share and adapt them, including commercially, if you credit "Odysseus" with a link to the repository and say what you changed. Neither licence covers names, trademarks, characters or likenesses that belong to others.

This adaptation is listed as CC BY 4.0 because almost all of it is Odysseus content: the style entries, the recipe and story tables, the guide text and the example pictures. The picture prompt and video plan steps are rewritten as text from the MIT-licensed `plan.js`, so the MIT `LICENSE` is kept too. Credit: "Odysseus" ([github.com/shihaanhussain/odysseus](https://github.com/shihaanhussain/odysseus)).

## What we changed

- **Removed 1,507 of the 4,888 styles** that are built on named third-party work: 995 styles marked "inspired" by named channels, creators, studios, games, films and artists; 241 meme styles built on named characters, real animals and real photos; 51 "Directed like" styles named after film directors; and 220 more named after studios, franchises, games, brands, creepypasta and online horror works, or living and recently living people. The removed list is by rule, not by quality. The `reference` field that named artists and creators was dropped from every kept style.
- **Restructured the data.** `styles.json` (4 MB) and `plans.json` are split into one Markdown file per section, with each style's look, signature move, recipe and story ids and its own negative prompt (computed with the upstream rules, minus the shared list given once). The short gallery preview prompts were replaced by the full picture prompt recipe in `references/image-prompt.md`.
- **Replaced the scripts.** Odysseus runs Node scripts for search, prompts, plans, rendering, sound, ffmpeg, Blender and its project brain. This edition has no scripts: search is a file search, prompts and plans are written steps, and films are built with Subclip editor tools.
- **Replaced outside generation.** Pictures use the creator's own image tool first (Codex CLI or an image MCP server) or Subclip's `generate_ai_media`; video uses the models Odysseus names (Seedance 2, Wan 3, Kling, Veo) when Subclip's catalog offers them, always after a quote.
- **Left out** the 21-stage production road, the channel and results loop, the sub-agents in `plugin/agents/` (they only drive the upstream scripts), the guides other than "No slop", the gallery site and the example projects.
- Edited text for plain English with no em dashes or middle dots.

<!-- examples:start -->

## Examples

<p align="center"><a href="examples/felting-bees-honey-reference.mp4"><img src="https://subclipweb.subclip.app/agent-skills/community-readme/odysseus-styles/felting-bees-honey-reference.gif?v=2" alt="Our example: how bees make honey in Felting, 19 s. Stills: GPT Image 2.6 Sunburst. Video: Seedance 2 and Wan 3. Voice: local TTS." width="480"></a><br><sub>Our example: how bees make honey in Felting, 19 s. Stills: GPT Image 2.6 Sunburst. Video: Seedance 2 and Wan 3. Voice: local TTS. <a href="examples/felting-bees-honey-reference.mp4">Play with sound</a></sub></p>

<p align="center"><img src="examples/felting-bees-honey-reference-sheet.jpg" alt="Our example, one frame per second: jar, blossom, comb, fanning wings, wax caps. GPT Image 2.6 Sunburst, Seedance 2, Wan 3, local TTS." width="720"><br><sub>Our example, one frame per second: jar, blossom, comb, fanning wings, wax caps. GPT Image 2.6 Sunburst, Seedance 2, Wan 3, local TTS.</sub></p>

<p align="center"><img src="examples/01-warli.jpg" alt="Warli (History and world art)" width="720"><br><sub>Warli (History and world art)</sub></p>

<p align="center"><img src="examples/02-azulejo.jpg" alt="Azulejo (Traditional crafts)" width="720"><br><sub>Azulejo (Traditional crafts)</sub></p>

<p align="center"><img src="examples/03-papel-picado.jpg" alt="Papel picado (Traditional crafts)" width="720"><br><sub>Papel picado (Traditional crafts)</sub></p>

<p align="center"><img src="examples/04-stained-glass.jpg" alt="Stained Glass (Print and graphic design)" width="720"><br><sub>Stained Glass (Print and graphic design)</sub></p>

<p align="center"><img src="examples/05-cyanotype.jpg" alt="Cyanotype (Explainer looks)" width="720"><br><sub>Cyanotype (Explainer looks)</sub></p>

<p align="center"><img src="examples/06-madhubani.jpg" alt="Madhubani (History and world art)" width="720"><br><sub>Madhubani (History and world art)</sub></p>

<p align="center"><img src="examples/07-mola.jpg" alt="Mola (Traditional crafts)" width="720"><br><sub>Mola (Traditional crafts)</sub></p>

<p align="center"><img src="examples/08-paper-cut.jpg" alt="Paper-cut (History and world art)" width="720"><br><sub>Paper-cut (History and world art)</sub></p>

<p align="center"><img src="examples/09-sashiko.jpg" alt="Sashiko (Traditional crafts)" width="720"><br><sub>Sashiko (Traditional crafts)</sub></p>

<p align="center"><img src="examples/10-felting.jpg" alt="Felting (Traditional crafts)" width="720"><br><sub>Felting (Traditional crafts)</sub></p>

<p align="center"><img src="examples/11-kintsugi.jpg" alt="Kintsugi (History and world art)" width="720"><br><sub>Kintsugi (History and world art)</sub></p>

<p align="center"><img src="examples/12-ukiyo-e-woodblock.jpg" alt="Ukiyo-e Woodblock (Painting and illustration)" width="720"><br><sub>Ukiyo-e Woodblock (Painting and illustration)</sub></p>

<p align="center"><img src="examples/13-cross-stitch.jpg" alt="Cross-stitch (Explainer looks)" width="720"><br><sub>Cross-stitch (Explainer looks)</sub></p>

<p align="center"><img src="examples/14-botanical-illustration.jpg" alt="Botanical illustration (History and world art)" width="720"><br><sub>Botanical illustration (History and world art)</sub></p>

<p align="center"><img src="examples/15-claymorphism.jpg" alt="Claymorphism (3D and miniature)" width="720"><br><sub>Claymorphism (3D and miniature)</sub></p>

<p align="center"><img src="examples/16-isometric-illustration.jpg" alt="Isometric Illustration (3D and miniature)" width="720"><br><sub>Isometric Illustration (3D and miniature)</sub></p>

<p align="center"><sub>Our Felting film was made in Subclip; music: destiny pizzis 100bpm by jim68000 on Freesound (CC BY 4.0), hit sound CC0. Style pictures from Odysseus (github.com/shihaanhussain/odysseus) by Shihaan Hussain Irshad, CC BY 4.0. AI-generated by the Odysseus project. Unchanged.</sub></p>

<!-- examples:end -->

## Credits

Original skill, styles, prompts, recipes and pictures by Shihaan Hussain Irshad and the Odysseus contributors. See `CREDITS.md` for the upstream notices, including that the pictures are AI-generated and that traditional and Indigenous styles are AI illustrations for reference, not the work of those communities.
