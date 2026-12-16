# Start here

**The Astra Anatomy Playbook** helps you make an original 3D medical animation with AI and code: an organ, a body system or a process inside the body. Your coding agent researches medical sources, uses openly licensed anatomy, renders every frame with code and checks with you at each step. No AI video generator is involved.

## You need

- A coding agent that can run commands on your computer, such as Codex or Claude Code
- A topic: the organ, system or process you want to show
- Optionally, 3–5 short videos in the style you want (videos you have permission to study)

## Set up

1. Make a new, empty project folder. If you have style references, put them in a `references` folder inside it.
2. Open your coding agent in the project folder.

## Then pick one of three ways

| Way | How |
| --- | --- |
| **Master prompt** (quickest) | Open `MASTER_PROMPT.md`, copy the prompt, fill in the blanks and send it. It stops at each checkpoint for your approval. |
| **Five-step workflow** (most control) | Use the prompts in `universal-prompts/` in order, 01 to 05. Each one stops and waits for you. |
| **Installable skill** | Install `skills/anatomy-animation-builder/` (see `README.md`), then ask your agent for an anatomy animation. |

All three follow the same five steps: medical brief, anatomy assets, motion test, review, final render.

## Also in this folder

| Folder | What it is |
| --- | --- |
| `guides/` | Anatomy sourcing and licensing, medical accuracy and visual QA, rendering and reproduction. |
| `examples/heart_panic_attack/` | The original prompt and the production record of the demo film. Don't reuse the prompt as it is: it's written for one video. |
| `THIRD_PARTY_NOTICES.md` | Licenses and the credit for the anatomy used in the demo film. |

This playbook is for educational animation. It isn't medical advice, and the videos you make shouldn't be presented as medical advice either.
