# The Astra Animation Playbook

A free workflow for turning animation references into original, code-generated videos with a coding agent.

By [@itsmarinasid](https://x.com/itsmarinasid). Version 1.0, December 2026.

## How it works

You give a coding agent a few reference clips and a subject. It studies the style, writes a specification, builds a short motion test entirely in code, improves it with you, renders the full video and, optionally, turns it into a reusable system. Every frame is drawn by code the agent writes, so you get editable source as well as a video.

There are three ways to run it, all with the same steps and approval checkpoints:

1. **Master prompt** (`MASTER_PROMPT.md`): one prompt for the whole workflow.
2. **Five-step workflow** (`universal-prompts/`): one prompt per step.
3. **Installable skill** (`skills/animation-builder/`): for Codex and Claude Code.

## Contents

```
START_HERE.md          one-minute overview
MASTER_PROMPT.md       the whole workflow in one prompt
QUICK_START.md         setup and tips
universal-prompts/     the same workflow as five step-by-step prompts
  01_analyze_references.md
  02_build_animation.md
  03_review_and_improve.md
  04_render_full_video.md
  05_reusable_engine.md
skills/animation-builder/SKILL.md   the same workflow as an agent skill
format-guides/3d_cutaway.md         tips for 3D cutaways
examples/under_the_street/          the original prompts behind the first demo
LICENSE
```

## What's tested and what isn't

| | Status |
| --- | --- |
| **Under the Street** (3D cutaway, 31 s) | Made end to end with an earlier version of this workflow. The prompts are in `examples/under_the_street/`. |
| **Universal prompts** | Rewritten from that workflow so they don't assume one format. Prompt 01 was run on a real clip, and prompts 02 and 03 on a short physics test. Prompts 04 and 05 haven't been run in this form yet. |
| **Master prompt** | Combines the five prompts, with the same checkpoints. Not run end to end yet. |
| **Format guide: 3D cutaway** | Based on the finished demo. |
| **Other formats** (2D stories, physics, pixel art, maps and more) | Suggested uses. Not tested yet. |

## Installing the skill (optional)

The skill is the same workflow, packaged so your agent can follow it when you ask for an animation. It uses the standard `SKILL.md` format: a short header with a name and description, then instructions. Run these commands from inside this folder.

**Codex** looks for skills in `.agents/skills/` inside your project (and its parent folders up to the repository root), and in `~/.agents/skills/` for all projects:

```bash
mkdir -p ~/.agents/skills && cp -R skills/animation-builder ~/.agents/skills/
```

Then type `$animation-builder` (or choose it from `/skills`) and describe your video. Codex picks up new skills automatically; restart it if the skill doesn't appear.

**Claude Code** looks for skills in `.claude/skills/` inside your project, and in `~/.claude/skills/` for all projects:

```bash
mkdir -p ~/.claude/skills && cp -R skills/animation-builder ~/.claude/skills/
```

Then type `/animation-builder` and describe your video. Start a new session if it doesn't appear.

To install it for one project only, copy the folder into that project's `.agents/skills/` (Codex) or `.claude/skills/` (Claude Code) instead.

Other agents: use `MASTER_PROMPT.md`, which works anywhere you can paste text.

## What's not included

- No renderer or animation engine. Your agent builds one for your project, using tools available on your computer.
- No reference videos and no footage from any video.
- No source code from the Under the Street demo. That code isn't released.

## Good to know

- You need a coding agent that can run commands and read files on the computer where your clips are.
- Rendering runs on your own computer. How long it takes depends on your hardware and the format.
- Respect the creators you study: use their videos for analysis only, and make your own characters, scenes, text and sound.
