# Cinematic 3D Cutaways — Cruise Ship

A free workflow for making original cinematic cutaway films with a coding agent: a large object or place seen from outside, an architectural section that opens, a camera journey through the spaces inside, and the section closing again, rendered entirely by code.

By Marina (@itsmarinasid). Version 1.0, December 2026.

## How it works

You give a coding agent a subject, the spaces you'd like to see inside and optionally a few style references. It studies the references, proposes concepts and a shot sequence, builds the exterior, the interiors and the environment on one coherent level grid, choreographs the section and the camera journey, reviews the actual frames with you, then renders, verifies and documents the film. Every frame is drawn by code the agent writes, so you get editable source and an editable scene as well as a video.

There are three ways to run it, all with the same steps and approval checkpoints:

1. **Master prompt** (`MASTER_PROMPT.md`): one prompt for the whole workflow.
2. **Five-step workflow** (`universal-prompts/`): one prompt per step.
3. **Installable skill** (`skills/cutaway-animation-builder/`): for Codex and Claude Code.

## Contents

```
START_HERE.md                         one-minute overview
QUICK_START.md                        setup and tips for each step
MASTER_PROMPT.md                      the whole workflow in one prompt
universal-prompts/                    the same workflow as five step-by-step prompts
  01_analyze_references.md
  02_build_scene.md
  03_cutaway_sequence.md
  04_review_and_improve.md
  05_render_full_video.md
skills/cutaway-animation-builder/SKILL.md     the same workflow as an agent skill
format-guides/architectural_cutaway.md        creative and technical notes
examples/whats-inside-a-cruise-ship/
  original_prompt.md                  the prompt behind the demo film
  poster.jpg                          the film's opening frame
  source/                             the film's complete source and editable model
CREDITS.md                            sources and inspiration
LICENSE                               MIT
```

## The demo film

**What's Inside a Cruise Ship?**: 24 seconds, 1080 × 1920 at 30 fps, H.264 with stereo AAC. Made with GPT-6.3 Astra in Codex from one prompt, in 14 min 43 s of measured production time, with $0 in video-generation credits. The picture is rendered with Metal from an Objective-C++ program that builds the whole ship procedurally, the sound is synthesized by a small C++ program, and FFmpeg encodes it. Details are in `examples/whats-inside-a-cruise-ship/source/README.md`.

The ship and its layout are fictional. The sliding facade is an architectural visualization convention, and the water, foam and reflections are shader effects.

The editable model, `source/scene/Voyage.glb`, is static: the geometry in ten groups (the sliding shell, the fixed exterior, the sun deck, five interior zones and two lifts) with simplified materials. The animation, the camera, the lighting, the procedural materials, the ocean and the sound exist only in the source code.

## What's tested and what isn't

| | Status |
| --- | --- |
| **What's Inside a Cruise Ship?** | Made end to end from the prompt in `examples/whats-inside-a-cruise-ship/original_prompt.md`. |
| **Rebuilding the demo from `source/`** | Tested on an Apple silicon Mac from the extracted download. The documented commands took 4 min 40 s and reproduced the film, the soundtrack and the editable model byte for byte. Needs a Mac with a Metal GPU; not tested on other Macs. |
| **Universal prompts, master prompt and skill** | Written from that project so they work for other subjects and computers. Not run end to end in this form yet. |
| **Other subjects, and Windows or Linux** | Not tested yet. The renderer would need to be rebuilt for them. |

## Installing the skill (optional)

The skill is the same workflow, packaged so your agent can follow it when you ask for a cutaway animation. Run these commands from inside this folder.

**Codex** looks for skills in `.agents/skills/` inside your project, and in `~/.agents/skills/` for all projects:

```bash
mkdir -p ~/.agents/skills && if [ -e ~/.agents/skills/cutaway-animation-builder ]; then echo "Already installed: nothing was changed."; else cp -R skills/cutaway-animation-builder ~/.agents/skills/; fi
```

Then type `$cutaway-animation-builder` (or choose it from `/skills`) and describe your animation. Restart Codex if the skill doesn't appear.

**Claude Code** looks for skills in `.claude/skills/` inside your project, and in `~/.claude/skills/` for all projects:

```bash
mkdir -p ~/.claude/skills && if [ -e ~/.claude/skills/cutaway-animation-builder ]; then echo "Already installed: nothing was changed."; else cp -R skills/cutaway-animation-builder ~/.claude/skills/; fi
```

Then type `/cutaway-animation-builder` and describe your animation. Start a new session if it doesn't appear.

These commands never overwrite a skill that's already installed. To update it, remove or rename the old folder first.

To install it for one project only, copy the folder into that project's `.agents/skills/` (Codex) or `.claude/skills/` (Claude Code) instead.

Other agents: use `MASTER_PROMPT.md`, which works anywhere you can paste text.

## What's not included

- No reference videos. The format inspiration is credited in `CREDITS.md`.
- No rendered films. `bash movie.sh` in `examples/whats-inside-a-cruise-ship/source` rebuilds the film on a Mac with Metal.
