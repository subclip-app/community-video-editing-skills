# Getting started

New here? This page gets you from zero to your first video made with a community skill, and then to your first contribution. It takes about five minutes to read.

## 1. What a skill is

A skill is a folder of plain text instructions that teaches an AI agent one way of making video: a Vox style explainer, a stickman story, a 3D product shot, captions with a certain look. The agent reads the skill and then builds the video on an editable [Subclip](https://www.subclip.app) timeline, so you can still change any part of it afterwards.

Every skill folder in [skills/](skills) has the same files:

| File | What it is for |
|---|---|
| `SKILL.md` | The instructions the agent follows. Start reading here. |
| `README.md` | A short page for people: what the skill makes, with examples. |
| `skill.yml` | Listing details: name, category, tags, license, credits. |
| `LICENSE` | The license of this skill. It can differ from the repo license. |
| `cover.svg`, `preview.mp4` | The card and looping preview you see in the directory. |
| `references/`, `assets/` | Optional extra notes, examples and files the skill uses. |

## 2. Pick a skill

Browse the previews in the [README](README.md#skill-directory) or, with search and ratings, on [subclip.app](https://www.subclip.app/agent-skills/community). Open a skill's folder and skim its `README.md` and `SKILL.md` before you install it. Nothing is hidden.

Good first picks:

- [vox-explainer](skills/vox-explainer) for a short explainer with motion graphics.
- [stickman-video-director](skills/stickman-video-director) for a simple animated story.
- [code-motion-styles](skills/code-motion-styles) for ready made motion styles you can reuse.

## 3. Install it

Choose whichever fits how you work.

**In the Subclip app.** Open **Skills**, then **Browse Community**, and install the skill. Your agent reviews the files first, and nothing is executed.

**From the terminal, for Claude Code, Codex or Cursor.**

```sh
npx @subclip/community-skills install vox-explainer                 # Claude Code
npx @subclip/community-skills install vox-explainer --agent codex   # or cursor, or all
npx @subclip/community-skills list                                  # see every skill
```

Files are checked against their sha256 before they are written. You need Node.js 22 or newer.

**From a link.** Paste a skill page or a skill folder from this repo into **Skills**, then **Add skill** in Subclip.

## 4. Make your first video

Ask your agent for the video in plain words, and name the skill if you want to be sure it uses it:

> Use the vox-explainer skill to make a 45 second explainer about why the sky is blue.

The agent follows the skill on the Subclip timeline. It tells you the credits before any paid step, such as generating images or voice, so you stay in control.

## 5. Share what you made, or ask a question

- Questions, ideas and showcases go in [Discussions](https://github.com/subclip-app/community-video-editing-skills/discussions).
- Found a bug in a skill? [Open an issue](https://github.com/subclip-app/community-video-editing-skills/issues) and name the skill.

## 6. Contribute a skill

You can write a new skill for Subclip or convert an existing skill you like (with credit to its author). The full guide is in [CONTRIBUTING.md](CONTRIBUTING.md), and [AGENTS.md](AGENTS.md) is written so your own agent can do most of the work. In short:

1. Fork this repo and add `skills/<your-skill>/` with the files from the table above.
2. Run the checks with Node.js 22 (no install needed):

   ```sh
   npm run build && npm run check && npm run scan && npm test
   ```

3. Open a pull request. Not ready for a pull request? [Propose the skill in an issue](https://github.com/subclip-app/community-video-editing-skills/issues/new?template=submit-skill.yml) first.

Every merged skill is listed here and on subclip.app with credit to you.
