# Run it inside Subclip, without Node

Written by Subclip, not by Deser. Deser's own instructions are in [SKILL.md](SKILL.md) and are unchanged. This page explains how we ran his engine inside the Subclip AI Editor, where an agent cannot run Node, Chrome or FFmpeg, and what to expect.

His drawing code already runs in a browser canvas, and Subclip renders HyperFrames layers in its own bundled browser. So the same `anatomy.js` and `film.js` can run inside one Subclip layer. Subclip takes over the parts that need Node: the voice, the word timing, the sound and the final encode.

Our test: [shoulders-subclip-route.mp4](examples/shoulders-subclip-route.mp4), the `examples/shoulders.json` episode, 24 s, cloud render 6 credits. Compare it with his Node renderer on a Mac: [shoulders-node-render.mp4](examples/shoulders-node-render.mp4).

## What goes where

| His Node renderer | Inside Subclip |
| --- | --- |
| `say` or `espeak-ng` voice | `generate_local_speech` (free, offline), or cloud `generate_speech` |
| Word times from the voice | `transcribe_project` in local mode, then map the words to the plan |
| Chrome draws each frame | One HyperFrames layer with `anatomy.js` and `film.js` unchanged |
| Plan resolution in `render.mjs` | The Node-free part of `render.mjs`, pasted into the same layer |
| Music and sound effects made in code | `search_public_audio` music bed and whooshes on the cuts |
| FFmpeg encode | `export_video`, local or cloud |

## Steps

1. **Plan.** Write the episode JSON as his SKILL.md describes, or use `examples/shoulders.json`. Keep the format rules from his SKILL.md.
2. **Project.** `create_project` with `canvasPreset: "landscape"`.
3. **Voice.** Join the plan's `say` lines (use `tts` where a beat has it) and remove the `+`, `-` and `^` markers. Call `generate_local_speech` with that text (our test used the voice `marius`), then `import_generated_audio_to_timeline` at `startTime: 0.1` with `audioType: "voiceover"`.
4. **Word times.** `transcribe_project` with `mode: "local"` on that audio item and wait with `get_transcription_status`. Read the caption words (start and end per word).
5. **Map words to the plan.** The engine needs exactly one `[start, end]` pair per plan word, in plan order. Walk both lists together. When the transcript splits or merges a word, or mishears one, fix it by hand: merge two transcript words into one pair, or split one pair. In our test Whisper heard "Bring it all three" for "Train all three", so "Bring" and "it" became one pair for "Train". Check that the counts match before going on.
6. **Build the layer.** Start from [subclip/layer-shell.html](subclip/layer-shell.html). Paste `scripts/anatomy.js` and `scripts/film.js` unchanged into the first two script blocks. Into the third block paste [subclip/adapter.js](subclip/adapter.js) part A, then the plan code from `scripts/render.mjs` (from `const KEYS = {` to `const words = beats.flatMap(...)`), then adapter part B, then the rest of the plan code (from `for (const b of beats) b.start` to the `console.log` line, with `const end = Math.min(...)` changed to `const end = duration;`), then adapter part C. Set `data-duration` to the last word end plus 0.6 s.
7. **Add it.** `add_runtime_layer` with `kind: "hyperframes"`, `startTime: 0`, that duration, `x: 50, y: 50, width: 100, height: 100`, and two `variables`: `plan` (the episode JSON as a string) and `words` (the pairs as a string). Add one layer per episode, not one per shot.
8. **Captions.** The engine draws its own word by word Impact captions with the gold and red words. Turn the native Subclip captions off with `update_caption_style` and `renderCaptions: false`, so they do not show twice.
9. **Sound.** `search_public_audio` for a suspense or dark cinematic loop (CC0 or CC BY, credit it), import it at about volume 0.16, trim it to the episode and fade out the last second. Put a short whoosh from the `sfx` catalog about 0.1 s before each shot cut, and a riser into the last shot.
10. **Check.** `get_timeline_contact_sheet` every second. Look for the scan light, the labels, the poses and the captions. A black frame means the layer did not load: read the layer source again and validate it with `validate_runtime_layer_source`.
11. **Export.** `export_video`. Our test used the cloud (saver tier, 1080p).

## Known limits

- **Word mapping is by hand.** Transcription does not always match the plan word for word, and the engine needs an exact one-to-one list. Check every misheard or split word.
- **Large layer.** The layer source is about 46 KB and has to be sent whole. Small edits later can use `read_layer_source` and `edit_layer_source`.
- **Slow cloud render.** The canvas layer is heavy to prerender: our 24 s test took about 10 minutes on the saver tier and stayed near 2% for most of that before it finished. Do not start a second export while it runs.
- **Quieter mix.** Our Subclip export came out at about -22 LUFS against about -15 for his Node render. Raise the voice or run `normalize_audio_loudness` before exporting.
- **Simpler sound.** His Node version makes its own pops and ticks on every label and mark. In Subclip we only placed whooshes and a riser by hand.
- **Fonts.** The engine asks for Impact, then the font name `AtlasDisplay`. The shell loads Bebas Neue under that name from a public font CDN, because his bundled font file cannot be read from inside the layer.

## Credit

The engine, plan format and format rules are by Deser ([@Deserclaude](https://x.com/Deserclaude)), from [dsrx.vercel.app/r/anime-anatomy-skill](https://dsrx.vercel.app/r/anime-anatomy-skill). This page and the files in `subclip/` are by Subclip.
