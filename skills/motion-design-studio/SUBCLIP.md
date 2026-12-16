# Run Motion Design Studio with Subclip

Written by Subclip, not by Dam. His SKILL.md, scripts and example are unchanged in this folder. This page explains how we ran his kit and how to finish the film in the Subclip AI Editor.

His working example renders offline with Python, skia-python, numpy and a video encoder on your computer. So the drawing runs in a coding agent that can run commands (Claude Code, Codex, Cursor). Subclip is where you put the result next to other footage, add titles or a voice, check frames and export. A coding agent connected to the Subclip AI Editor MCP can do both in one session.

## Steps

1. **Direct first.** Follow his [SKILL.md](SKILL.md): one line premise, one tracked object, a beat table with landing frames and sound cues, then the hardest two seconds first.
2. **Render with his example.** In a writable copy of this folder: install `requirements.txt`, copy `example.json` to your own project file, change the copy and the accent colour, then run `scripts/render.py` with `--layout wide` and `--layout tall`, and check both with `scripts/audit.py`, exactly as his SKILL.md lists. For a new product, change the scene code too; he notes that a colour and copy swap alone rarely explains a different product.
3. **Into Subclip.** `create_project` (landscape or portrait to match), then `import_external_media` with the MP4 (no credits). His contact sounds come in with the video.
4. **Finish.** Add a voice with `generate_local_speech` or a CTA with `add_text_overlay` if the brief needs one. Keep his quiet gaps: duck any music under his impacts with `update_audio_item`.
5. **Check.** `get_timeline_contact_sheet`, then `view_frame` on the hook, the click, the stamp and the end card, the frames he names in his render checklist.
6. **Export.** `export_video`, local or cloud.

Inside Subclip with no command line, his direction (beat table, curves, timing in frames, sound on contacts) also works for an agent building HyperFrames or Remotion layers with `add_runtime_layer`. We did not test that route.

## Our test

- [examples/clipjar-wide-test.mp4](examples/clipjar-wide-test.mp4) and [examples/clipjar-tall-test.mp4](examples/clipjar-tall-test.mp4): his renderer run with our own config [examples/clipjar.json](examples/clipjar.json) (a made-up brand, "Clipjar", blue accent, new copy). 10 s each, 60 fps, 1920 x 1080 and 1080 x 1920, with his contact sounds. Each rendered in about 9 s on a Mac. No AI model, no credits.
- `scripts/audit.py` passed on the wide file: 600 frames, 10.0 s, Rec.709 tags, 48 kHz stereo AAC, about -21.6 LUFS, peak -2.5 dBFS, no isolated frame spikes.

How close it came to his demo: the structure is the same frame for frame (card fan with a chrome knot, cards dock into a checkout, pointer press, circle wipe, receipt prints, stamp with particles, accent planes, logo lockup), because it is his own renderer. Only the copy, colour and seed are ours. His posted demo is a version for a real storefront brand with its own logo and a chrome coin; the kit ships a fictional brand instead, so ours shows a neutral starburst mark and no coin.

The hero video on the skill page was edited in Subclip from these renders and rendered in the Subclip cloud (saver tier, 1 credit).
