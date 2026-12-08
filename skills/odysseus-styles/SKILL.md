---
name: odysseus-styles
description: A library of 3,381 animation, motion and image styles (explainers, animation, film, painting, crafts, print, maps and data, photography, 3D, lighting, camera shots, editing, internet aesthetics, horror and storytelling), each with its look, signature move, negative prompt, video recipe and story structure, for making pictures, thumbnails and finished videos in Subclip. Use when the creator wants a picture, image prompt, thumbnail, animation, short, explainer or ad made in a named style, asks which styles fit an idea, wants one subject in several styles or two styles mixed, or wants a style turned into an editable Subclip video with HyperFrames layers, AI clips and native assembly.
---

# Odysseus styles (Subclip edition)

A style library and a way to use it. Every style tells you how it really looks and how it is made: its look, the move it is known for, what makes it this style, what to keep out, a video recipe (frame rate, moves, camera, cuts, type, sound, checks) and a story structure. Pictures come from the creator's Codex CLI or Subclip's models; videos are built in the Subclip editor as editable layers. No outside API keys, no scripts.

## Files

- `references/styles/index.md`: the 20 sections, their groups and which file holds them. Start here.
- `references/styles/<section>.md`: the styles. Each file opens with the section rules, then each group's rules, then the styles. Search a file for a word instead of reading it whole.
- `references/image-prompt.md`: how to build the full picture prompt and negative prompt for any subject, mix two styles and keep a set consistent.
- `references/video-recipes.md`: the 158 recipes styles point to.
- `references/story-structures.md`: the 129 story structures styles point to.
- `references/video-plan.md`: the arc, the action rules, the motion prompt, models and credits, and the Subclip assembly steps.
- `references/no-slop.md`: what makes a film look like every other AI video, and the check.

## 1. Ask first, all at once

Before picking a style for something new, ask in one message, numbered, each with a default the creator can accept with one word:

1. What it is about, and the one real detail only they know.
2. Who it is for, and what viewers should do after.
3. Where it goes and how long (default 30 seconds, 16:9).
4. Voice or no voice, and their own music if they have it (default: music and sound effects, no voice).
5. Their own material: fonts, colours, logo, reference pictures or films they love, past work.

Skip what they already said. Never ask a specialist's question (lens, key light, frame rate): that is your job. Say in one line which defaults you took.

## 2. Find the style

1. Open `references/styles/index.md` and pick the one to three sections that fit.
2. Search those files for the subject's material, era, mood or purpose, one search each (for example `grep -n -i "ink" references/styles/painting-and-illustration.md`). Short searches match better than sentences.
3. If the creator named no style, offer three that differ (for example one drawn, one handmade, one filmed), each with one line of why and its slug. Pick for them when they say "you choose".
4. Never claim a style the files do not list. If nothing matches every word, offer the nearest and say so.
5. If they name a real studio, show, game, brand or living artist, say that this library has no styles built on named third-party work, and offer the closest style by look (medium, era, palette, motion) instead. Never copy their characters, logos or scenes.

## 3. A picture

1. Read `references/image-prompt.md` and build the prompt from the style entry, its group and section rules and its recipe.
2. Put the creator's real detail in SUBJECT. Ask the three "From the maker" questions if you do not have them.
3. Generator: if the creator already chose one, use it. Otherwise ask once which route: the creator's own image tool (no Subclip credits), or Subclip's `generate_ai_media` after `list_ai_models` (a GPT image model when listed, since Odysseus makes its stills with one; otherwise the best match, named with the reason). Their own tool can be the Codex CLI when `codex login status` says it is logged in with ChatGPT (an API key login has no image tool), or another image tool they have, such as an image generation MCP server. Make one test picture first and check the file exists; if it fails, say so in one line and offer Subclip instead of retrying. Bring every outside file in with `import_external_media`.
4. Before Subclip credits: `estimate_ai_generation` and `get_ai_credit_status`, quote the model, count, settings and total, and wait for a yes unless the request already approved that exact scope.
5. For several styles or a set, make one first and the rest after the creator approves it.
6. Look at the result. If the style is weak, strengthen its MEDIUM AND MARKS line and try once more.

## 4. A video

Read `references/video-plan.md` and `references/no-slop.md` first.

1. **Media context first.** `get_project_outline`, `read_project_section` for the lanes you need, `list_editor_assets`, and `get_media_context` before using any of the creator's media. Use one explicit project id on every call.
2. **Plan.** Write the plan header from the style's recipe, the route for its way (`code`, `model`, `edit` or `blender`) and its story structure fitted to the arc for the length. Replace every beat with something true about the subject and check facts. Save it with `update_project_director_brief` and show the shot list before building unless the creator said to go ahead.
3. **Voice first.** When there is a voice, approve it (`get_voice_samples`, `set_approved_voice`), generate it, import it, and time every shot to it. Tests use `generate_local_speech`.
4. **Key frame first.** Finish one frame of the hardest shot (a HyperFrames layer, a key still, or a 3D layer), check it against the style's look and `references/no-slop.md`, and get the creator's yes before the rest.
5. **Build** shot by shot, one edit call at a time, following the action rules: anticipation, release on the strike word, overshoot, follow-through, settle; a Foley sound on every hit. Paid clips only after an approved quote, hardest shot first.
6. **Sound, captions, length.** Creator's music first, voice and music as separate items, captions in the style's own type, `set_project_duration` with no blank tail.
7. **Verify.** `get_timeline_contact_sheet`, then `view_current_frame` at the peaks. Run the pace check and the acceptance list in `references/video-plan.md`. Tell the creator what still needs a listen.
8. **Export** only when asked. Record decisions with `update_project_director_brief` and finish with `write_session_summary`.

## Reference

- [How bees make honey, Felting style](examples/felting-bees-honey-reference.mp4) (19 s, 16:9, with sound) and its [one frame per second sheet](examples/felting-bees-honey-reference-sheet.jpg): our own test of this skill. Stills by GPT Image 2.6 Sunburst through an image generation MCP server, motion by Seedance 2 and Wan 3, voice by local TTS. Music: "destiny pizzis 100bpm" by jim68000 on [Freesound](https://freesound.org/people/jim68000/sounds/25773/), CC BY 4.0.

## Rules that always apply

- **Invented people only.** Use invented people and characters in every picture and video, even when a style is close to a known look. No real person's likeness, no copied characters, logos or scenes.
- **Facts are real.** Every claim in a script has a source; every asset has a licence the creator may use. Never invent the creator's experiences, opinions or jokes: write `[YOU: the question]` and ask.
- **Ask before spending credits, never post.** Those two decisions stay with the creator.
- **Safe for every viewer.** No flashing faster than 3 times a second and no red flashing. Captions big enough and outlined.
- **Traditional and Indigenous styles** are references for a look, not the work of those communities. Do not present a result as such.
- **One edit at a time per project.** Generations may run together within the approved budget; timeline writes may not.
- **Never claim a check you did not run.** A saved state or a successful tool call is not visual proof.

Adapted for Subclip from [shihaanhussain/odysseus](https://github.com/shihaanhussain/odysseus) by Shihaan Hussain Irshad, MIT (code) and CC BY 4.0 (text, prompts, data and pictures, credit "Odysseus")
