# Start here

**Cinematic 3D Cutaways — Cruise Ship** helps you make an original cinematic cutaway film with AI and code: a large object or place seen from outside, a section that opens like an architect's model, a camera journey through the spaces inside, and the section closing again. Your coding agent studies your references, builds the subject and its interiors, renders every frame with code and checks with you at each step. No AI video generator is involved.

## You need

- A coding agent that can run commands on your computer, such as Codex or Claude Code
- A subject for your film, such as a ship, a skyscraper, an airliner or a stadium, and the spaces you'd like to see inside
- Optionally, 3–5 short videos in the style you want (videos you have permission to study) and 3D models you're allowed to use, with their source and license. The agent can build everything with code.

## Set up

1. Make a new, empty project folder. Put any style references in a `references` folder and any models in an `assets` folder inside it.
2. Open your coding agent in the project folder.

## Then pick one of three ways

| Way | How |
| --- | --- |
| **Master prompt** (quickest) | Open `MASTER_PROMPT.md`, copy the prompt, fill in the blanks and send it. It stops at each checkpoint for your approval. |
| **Five-step workflow** (most control) | Use the prompts in `universal-prompts/` in order, 01 to 05. Each one stops and waits for you. |
| **Installable skill** | Install `skills/cutaway-animation-builder/` (see `README.md`), then ask your agent for a cutaway animation. |

All three follow the same steps and stop at the same checkpoints. `QUICK_START.md` has a few more tips. The workflow runs on any computer your agent can render on.

## Also in this folder

| Folder | What it is |
| --- | --- |
| `format-guides/` | Creative and technical notes for cinematic cutaway films. |
| `examples/whats-inside-a-cruise-ship/` | The production prompt and the complete source of the demo film. Its renderer needs a Mac with a Metal GPU. |
