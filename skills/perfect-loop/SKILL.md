---
name: perfect-loop
description: Make a 7-second vertical looping Short (1080x1920, 30 fps) whose last frame flows straight into its first, so it replays forever. One cute character does one action that undoes itself, drawn entirely in code as a pure draw(t) on a canvas inside a Subclip HyperFrames layer, with a pop, a tick and a whoosh, and a seam check before hand-over. Use for a perfect loop, a seamless loop Short, an infinite loop animation, or /perfect-loop.
---

# Perfect loop

You make ONE 7-second loop: a character does one thing that undoes itself, and the last frame flows into the first, so viewers watch it 3 or 4 times before they notice it restarted. The picture is drawn on a canvas by your own code in one HyperFrames layer; Subclip renders, mixes and exports it.

The creator's prompt, which still works as the trigger:

```text
make me a perfect loop
```

Add a one-line story ("a toaster pops toast that flips and lands back in the slot") or say "you pick".

## When to use it

- A looping Short for Shorts, Reels or TikTok: one character, one place, one action, no words.
- Not for: real footage, a talking head, text-led explainers, or anything that needs more than 7 seconds of story.

Read first: [references/rules.md](references/rules.md) (story shape, look, loop-safe animation tools, what the creator's tests taught) and [references/subclip-loop-layer.md](references/subclip-loop-layer.md) (the layer shell, sound, export and seam check in Subclip). The original skill text is in [references/original-skill.md](references/original-skill.md). Worked examples: the creator's blob, cactus and snail, and our toaster test, in [references/examples/](references/examples/).

## Hard rules

1. **Pure draw(t).** One canvas, one global `draw(t)` with t from 0 to 7. It depends on t only: no `Math.random` (use the seeded `hash`), no timers, no state carried between calls. Every moving value comes back to its start value at t = 7, so draw(0) and draw(7) are the same picture.
2. **The story undoes itself.** One character, one place, one action, and it ends in the exact pose, position and colours it starts in.
3. **Frame 1 is already moving.** Never a still first frame: idle motion on whole-cycle sines, or an event on a wrapped clock.
4. **Everything is drawn.** No footage, photos, stock art, AI images or video. No text or logos on screen. Sound is either synthesized by the creator or short effects from Subclip's catalog (see Sound).
5. **The seam check must pass** before you hand anything over.

## Workflow

1. **Read the skills.** `read_subclip_skill` for `subclip-video-editor` and `subclip-hyperframes-layer` (and its `references/authoring-contract.md`).
2. **The story.** If the creator gave one, use it. If not, offer three in one line each and take the first unless they choose. Shape (rules.md section 1): it is already moving at 0.0, something happens, the big moment at about 3.5 s, a natural reset that finishes exactly at 7.0 s.
3. **Write the beats** in a small `loop.json` next to your work (see [the toaster test](references/examples/toaster-subclip-test/loop.json)): timed beat lines, sound cues (`pop` on the big moment, `tick` when something lands, `whoosh` on the reset, all ended by 6.75 s), and a cover time.
4. **Project.** `create_project` (`canvasPreset: "vertical"`, `durationSeconds: 7`). Pass its `projectId` on every later call, one edit call at a time.
5. **Draw it.** Write the layer from the shell in [subclip-loop-layer.md](references/subclip-loop-layer.md): a 1080x1920 canvas, the helpers from the creator's template (`track`, `wrapEv`, `kick`, `hash`, `win`, HSL colour blending), your `state(p)` and `draw(t)`, and a paused GSAP timeline whose `onUpdate` calls `draw`. The character is BIG: about half the frame width or more, in the middle third (a `ZOOM` about the floor point is the easy way). Keep the action inside x 80 to 1000 and y 300 to 1500.
6. **Add it.** `validate_runtime_layer_source`, then `add_runtime_layer` (kind `hyperframes`, `startTime: 0`, `duration: 7`, full frame: `x: 50, y: 50, width: 100, height: 100`, `intrinsicWidth: 1080`, `intrinsicHeight: 1920`, `fitMode: "cover"`).
7. **Look like a viewer.** `get_timeline_contact_sheet` with `times` across the loop: 0, 0.033, a moment in the build-up, the big moment and just after it, the landing, the reset, 6.933 and 6.967. Is the character big and readable, does the story read without words, is the face visible at the big moment, is anything covered or cut off? Fix with `update_runtime_layer` (or `read_layer_source` and `edit_layer_source`) and look again.
8. **The seam, by eye.** On the same sheet, 6.967 must be the start pose one small step before 0, and 6.933 to 6.967 to 0 to 0.033 must read as one motion. If 6.967 differs from 0 by more than an ordinary step, find the value that does not come back (a track whose last key differs from its first, a sine with a fractional number of cycles in 7 s, an event that ends late) and fix it.
9. **Sound.** `search_public_audio` (`source: "sfx"`) for `pop`, `click` and `whoosh`, then `import_public_asset_to_timeline` with `audioType: "sfx"` at the cue times. Catalog files can start with a little silence: check and move them earlier with `update_audio_item` so each hit lands on its frame. Keep the first and last 0.2 s silent; fade or trim the whoosh so it ends by 6.75 s. Or import the creator's own synthesized WAV with `import_external_media`.
10. **Export.** `get_export_configuration`, `list_render_queue`, one `export_video` (MP4, 1080p), then `get_export_status` until done.
11. **Seam check on the file.** Run the optional creator-run helper `python references/kit/seam_check_mp4.py <export.mp4>` (numpy, Pillow, ffmpeg). It applies the original's rule (the last-to-first step at most twice the median step, or 1.5x the steps beside it) and writes `report.md` and `joins.png`; open `joins.png`. On FAIL, fix the drawing, export again and check again. If the helper cannot run, report the by-eye result from step 8 and say the numeric check was not run.
12. **Hand over:** the story in one line, the seam numbers, the export path, and offer one more loop with a different story. Record the story, beats and seam result with `update_project_director_brief` and `write_session_summary`.

## When things break

- The layer shows nothing or an old picture: a JavaScript error in `draw`, or a missing `window.__timelines['loop']`. Run `validate_runtime_layer_source` and re-check the shell.
- A pose jumps at the seam: something uses `Math.random`, `Date` or remembers state, or a track's last key does not equal its first, or a sine has a fractional number of cycles in 7 s.
- The seam numbers pass but the join looks like a stop: the motion comes back to the right place with the wrong speed. Ease the reset so its speed at 7.0 matches the speed at 0.0, or keep something moving through the seam on a wrapped clock.
- A sound lands late: the catalog file starts with silence; move the item earlier.

## Cost

- Free route (default): the HyperFrames layer, catalog sound effects or the creator's own WAV, a local export. 0 Subclip credits.
- No paid generation is needed. Never generate images or video for the character: the method draws it in code.
- Time: our 7 s test took about 12 minutes from the empty project to the final file on a very busy Mac (two drawing rounds, one sound fix, two exports of about 3 minutes each), plus the time to write the drawing code.

## Verification

- The contact sheet across the loop was looked at, including 0, 0.033, 6.933 and 6.967 together.
- The seam check passed on the exported MP4 (or the by-eye check, stated as such), and `joins.png` reads as one motion.
- Sound: hits land on their frames, the first and last 0.2 s are silent.
- No text or logos on screen, the character is big and its face is visible at the big moment.
- Never claim a check you did not run.

## Reference

Our example, made by following this skill in Subclip on 2026-12-08: [our-frog-fly-loop.mp4](examples/our-frog-fly-loop.mp4). A frog on a lily pad watches a buzzing fly, snaps it with its tongue at 2.85 s, puffs up proud at 3.5 s (sparkle ring, happy eyes, blush), hiccups the fly back out at 4.8 s with a little hop, and the fly buzzes back round to where it started. The 7 s loop is placed three times (21 s, 1080x1920) so the join can be seen twice; the [contact sheet](examples/our-frog-fly-loop-contact-sheet.jpg) shows one frame per second.

- Picture: one HyperFrames canvas layer with a pure draw(t), the same source placed at 0, 7 and 14 s. Scene zoomed 1.2x about the lily pad after the first contact sheet.
- Sound: a click on the catch, a pop on the puff and a whoosh on the hiccup from Subclip's sound catalog, the click and pop moved earlier for the silence at the start of the files.
- Seam check on one 7 s loop: 1.671 against a median step of 0.870 (steps beside it 0.863 and 1.433): PASS.
- 0 credits, no AI model, no voice.

## Test run

"Toaster Flip", made by following this skill in Subclip on 2026-12-08: a sleepy coral toaster heats up and shivers, pops its toast into a full flip at 3.5 s (sparkle ring, wide eyes), catches it back in the slot, blushes, and slides its lever down again. One HyperFrames layer (about 10 KB of canvas code), three catalog sound effects, 1080x1920, 7.0 s, 210 frames.

- Frames checked: two contact sheets (11 and 13 tiles) and the seam strip. Round 1 showed the toaster too small and the toast hidden in the slot at rest; round 2 zoomed the scene 1.3x about the floor and raised the toast so its crust peeks out.
- Seam: 0.780 against a median step of 1.269 (steps beside it 1.447 and 0.513): PASS on the first export. The last frame and frame 0 show the same sleepy pose.
- Sound: the first export had the pop 0.18 s and the tick 0.12 s late (silence at the start of the catalog files); moved earlier and exported again.
- 0 credits, no paid generation, no voice.

What the test changed in this skill: the layer shell and full-frame settings in subclip-loop-layer.md, the 0 / 0.033 / 6.933 / 6.967 seam sheet, the note on catalog sounds starting late, the zoom tip for a big character, and the note that effects-only loops master to about -17 LUFS, not -14.

## Credits

Perfect Loop by Theo, [@theoardley](https://x.com/theoardley): [creator page](https://theoardley.orderly-oak.workers.dev/r/perfect-loop/) and [post on X](https://x.com/theoardley/status/2118348027593121817). MIT licence, kept in [LICENSE](LICENSE). The rules, the original skill text, the blob, cactus and snail examples and the seam rule are the creator's.

Adapted for Subclip from https://theoardley.orderly-oak.workers.dev/r/perfect-loop/ by theoardley, MIT
