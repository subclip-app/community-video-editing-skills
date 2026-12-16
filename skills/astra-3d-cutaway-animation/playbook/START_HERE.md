# Start here

**The Astra Animation Playbook** helps you make an original animation with AI and code, in the style of videos you like. No AI video generator is involved.

## You need

- A coding agent that can run commands on your computer, such as Codex or Claude Code
- 3–5 short videos in the style you want, saved in a folder (videos you have permission to study)
- An idea for your own video

## Set up

1. Make a new, empty project folder with a `references` folder inside it, and put your videos there.
2. Open your coding agent in the project folder.

## Then pick one of three ways

| Way | How |
| --- | --- |
| **Master prompt** (quickest) | Open `MASTER_PROMPT.md`, copy the prompt, fill in the blanks and send it. It stops at each checkpoint for your approval. |
| **Five-step workflow** (most control) | Use the prompts in `universal-prompts/` in order, 01 to 04, and 05 if you want a reusable system. Each one stops and waits for you. |
| **Installable skill** | Install `skills/animation-builder/` (see `README.md`), then ask your agent for an animation. |

All three follow the same steps and stop at the same checkpoints. `QUICK_START.md` has a few more tips.

## Also in this folder

| Folder | What it is |
| --- | --- |
| `format-guides/` | Extra tips for specific formats. Only 3D cutaways so far. |
| `examples/under_the_street/` | The two original prompts behind the first demo, for reference. Don't reuse them as they are: they're written for one specific video. |
