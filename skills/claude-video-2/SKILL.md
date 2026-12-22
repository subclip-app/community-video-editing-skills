---
name: claude-video-2
description: Claude Video 2.0 by Jack Roberts: pick one of 21 looks, answer a few questions, approve the stills and get a studio-quality motion graphics video made with Claude Code. Use when someone wants a motion graphics video, an animated explainer or product video in a chosen style, made in code with Claude Code.
---

# Claude Video 2.0: motion graphics with Claude Code

Pick a style from a gallery of 21 looks, answer a few questions, approve the stills and Claude Code builds a studio-quality motion graphics video in code. Good for animated explainers, product videos and app UI motion. Bring the finished video into Subclip to add voice, music, captions and export.

## Pick a skill

- **Claude Video 2.0** ([claude-video/SKILL.md](claude-video/SKILL.md)): pick a look, answer a few questions, approve stills, get a motion graphics video.

Open the skill that fits the job and follow it exactly. Ask the creator for anything it needs before you spend credits.

## In Subclip

Read [SUBCLIP.md](SUBCLIP.md). Claude Video renders on the creator's computer with Node and FFmpeg, so it runs in a coding agent (Claude Code, Codex, Cursor), never silently: ask before installing or running anything. Bring the rendered video into Subclip with `import_external_media`, then add a voice with `generate_speech`, music with `generate_music`, captions with `transcribe_project`, check frames with `get_timeline_contact_sheet` and export with `export_video`. Inside Subclip with no command line, rebuild a scene as a HyperFrames layer with `add_runtime_layer` instead.

Original skill: [ItsssssJack/claude-video-2](https://github.com/ItsssssJack/claude-video-2) by Jack Roberts, MIT, copied unchanged with credit.
