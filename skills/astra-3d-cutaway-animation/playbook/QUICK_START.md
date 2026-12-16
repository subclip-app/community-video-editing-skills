# Quick start

## 1. Pick a format
Choose one kind of animation you want to make, for example 3D cutaways, 2D stories, physics simulations, pixel art or animated maps. Stick to one format per project.

## 2. Collect 3–5 reference clips
Short clips (under a minute) in that format. Use clips you have permission to study: your own, openly licensed ones, or ones the creator allows. They're only used for analysis. Your video will be original.

## 3. Set up a project folder

```
my-animation/
  references/      put your clips here
```

Open your coding agent (Codex, Claude Code or similar) **inside `my-animation`**, on a computer where it can run commands. The agent finds the clips by their path, `./references`. You don't need to upload or attach them. If your agent runs in the cloud, upload the folder to its workspace first.

You don't need a renderer installed in advance. Prompt 02 checks what your computer has and suggests what to install. Having ffmpeg installed helps, because agents use it to read and write video.

## 4. Run the workflow

The quickest way is `MASTER_PROMPT.md`: one prompt that runs every step and stops at each checkpoint. If you'd rather run one step per prompt, use the five prompts in `universal-prompts/`:

| Prompt | What you get | Then |
| --- | --- | --- |
| 01 Analyze | `analysis/STYLE_SPEC.md`, a description of the style and a plan for your video | Read it and correct anything wrong |
| 02 Build | A 5–10 second motion test with source code | Watch it on your phone |
| 03 Review | An improved motion test | Repeat until you like it |
| 04 Render | The full video | Publish it |
| 05 Reusable system (optional) | A system for making more videos in the same format | Use it for the next video |

Replace the text in `[BRACKETS]` before sending a prompt. Prompts 03–05 can go in the same chat or a new one. They read the files from the earlier steps.

## Tips

- Judge the motion test on a phone screen. That's where your viewers will see it.
- Tell the agent specifically what you don't like ("the camera is too fast at 0:03"), not just "make it better".
- If the same problem comes back twice, ask the agent to change approach rather than patch it again.
- Don't publish anything that copies the references' characters, logos, music or signature scenes.
