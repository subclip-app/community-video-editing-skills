# The Astra Anatomy Playbook

A free workflow for making original 3D medical animations with a coding agent: researched from reliable medical sources, built on openly licensed anatomy and rendered entirely by code.

By [@itsmarinasid](https://x.com/itsmarinasid). Version 1.0, December 2026.

## How it works

You give a coding agent a topic, and optionally a few style references. It writes a medical brief with a sourced claim for every caption, finds openly licensed anatomical meshes and checks their licenses, builds a short motion test, reviews it with you for both looks and accuracy, then renders a clean master and a captioned version with credits. Every frame is drawn by code the agent writes, so you get editable source as well as a video.

There are three ways to run it, all with the same steps and approval checkpoints:

1. **Master prompt** (`MASTER_PROMPT.md`): one prompt for the whole workflow.
2. **Five-step workflow** (`universal-prompts/`): one prompt per step.
3. **Installable skill** (`skills/anatomy-animation-builder/`): for Codex and Claude Code.

## Contents

```
START_HERE.md                         one-minute overview
MASTER_PROMPT.md                      the whole workflow in one prompt
universal-prompts/                    the same workflow as five step-by-step prompts
  01_medical_brief.md
  02_anatomy_assets.md
  03_motion_test.md
  04_review_and_improve.md
  05_render_and_deliver.md
skills/anatomy-animation-builder/SKILL.md   the same workflow as an agent skill
guides/
  anatomy_assets_and_licensing.md     where anatomy can come from, and how to credit it
  medical_accuracy_and_visual_qa.md   sources, wording and what to check in every render
  rendering_and_reproduction.md       renderers, repeatable renders, encoding, web versions
examples/heart_panic_attack/
  original_prompt.md                  the prompt behind the demo film
  production_record.md                what was made, measured time and cost, review rounds
THIRD_PARTY_NOTICES.md                BodyParts3D license and credit
LICENSE                               MIT, for the original text in this download
```

## What's tested and what isn't

| | Status |
| --- | --- |
| **Your Heart During a Panic Attack** (30 s, 9:16) | Made end to end from the single prompt in `examples/heart_panic_attack/original_prompt.md`. Measured time and cost are in `production_record.md`. |
| **Universal prompts, master prompt and skill** | Written from that project so they work for other organs and topics. Not run end to end in this form yet. |
| **Other organs, systems and topics** | Not tested yet. |
| **BodyParts3D as the anatomy source** | Used in the demo film. No other anatomy source has been tested with this playbook. |

## Installing the skill (optional)

The skill is the same workflow, packaged so your agent can follow it when you ask for an anatomy animation. Run these commands from inside this folder.

**Codex** looks for skills in `.agents/skills/` inside your project, and in `~/.agents/skills/` for all projects:

```bash
mkdir -p ~/.agents/skills && if [ -e ~/.agents/skills/anatomy-animation-builder ]; then echo "Already installed: nothing was changed."; else cp -R skills/anatomy-animation-builder ~/.agents/skills/; fi
```

Then type `$anatomy-animation-builder` (or choose it from `/skills`) and describe your animation. Restart Codex if the skill doesn't appear.

**Claude Code** looks for skills in `.claude/skills/` inside your project, and in `~/.claude/skills/` for all projects:

```bash
mkdir -p ~/.claude/skills && if [ -e ~/.claude/skills/anatomy-animation-builder ]; then echo "Already installed: nothing was changed."; else cp -R skills/anatomy-animation-builder ~/.claude/skills/; fi
```

Then type `/anatomy-animation-builder` and describe your animation. Start a new session if it doesn't appear.

These commands never overwrite a skill that's already installed. To update it, remove or rename the old folder first.

To install it for one project only, copy the folder into that project's `.agents/skills/` (Codex) or `.claude/skills/` (Claude Code) instead. The skill refers to the guides in this folder; if you install only the skill, keep this folder too, or copy the guides into your project.

Other agents: use `MASTER_PROMPT.md`, which works anywhere you can paste text.

## What's not included

- No anatomy files. Your agent downloads them from the official source, after checking the license with you.
- No renderer. Your agent builds or chooses one for your computer.
- No source code from the demo film, and no reference videos or footage. See `guides/rendering_and_reproduction.md` for why the film's code isn't released.

## Licenses

- `LICENSE` (MIT) covers the original text in this download: prompts, skill, guides and examples.
- It doesn't cover third-party material. The demo film's anatomy comes from BodyParts3D under CC BY 4.0; see `THIRD_PARTY_NOTICES.md` for the required credit.
- Assets you download for your own videos keep their own licenses. Credit them as their licenses require.

## Medical disclaimer

This playbook and the demo film are for education. They aren't medical advice and can't diagnose anything. If you have new chest pain or think you may be having a medical emergency, call your local emergency number.
