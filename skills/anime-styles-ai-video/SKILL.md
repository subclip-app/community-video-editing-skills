---
name: anime-styles-ai-video
description: Eight anime styles for AI video by Andy Han, each with a full shot-by-shot prompt and a short style prompt: 90s retro cel, shoujo, dark sakuga, hatched pose opera, hand-drawn anime film, dry ink print, chibi and duotone opening. Use when someone wants an AI anime video that does not look like generic AI anime, a specific anime art style, retro 90s anime, a shoujo romance scene, a sakuga fight, a Ghibli-like warm film look, chibi comedy, or an anime opening sequence.
---

# Anime styles for AI video

Andy Han's free guide "AI Anime Styles, the 8 full prompts", copied unchanged: its text in [andyhan/](andyhan/) and the original PDF in [examples/andyhan/](examples/andyhan/AI-Anime-Styles-Prompts.pdf).

## The one rule

Describe how it is drawn, not just what happens: line, shadow, color and movement. "Anime style" on its own tells the model almost nothing. Each prompt has a LOOK section that does this, plus SOUND, REFERENCES, CHARACTERS, EDITING (exact shot count and times), SHOTS and TALK.

## Pick a style

| Style | Feel | Genre, color, fps, length |
|---|---|---|
| 1. 90s Retro Cel | the worn VHS look | Fight, Nostalgia, 12 fps, 16 s |
| 2. Shoujo | big eyes, bigger feelings | Romance, Spring Bloom, 12 fps, 13 s |
| 3. Dark Sakuga | speed, shadow and rim light | Fight, Thunderstorm, 24 fps, 16 s |
| 4. Hatched Pose Opera | every frame is a pose | Fight, Mystery, 12 fps, 16 s |
| 5. Hand-Drawn Anime Film | the warm feature-film look | Family, High Summer, 24 fps, 13 s |
| 6. Dry Ink Print | brush, paper, impact | Fight, Rage, 12 fps, 16 s |
| 7. Chibi | tiny body, huge reaction | Family, Joy, 12 fps, 11 s |
| 8. Duotone Opening | cut like an opening sequence | Fight, Rage, 24 fps, 16 s |

The full prompts and the short style prompts are in [andyhan/AI-Anime-Styles-Prompts.txt](andyhan/AI-Anime-Styles-Prompts.txt).

## Run it

1. Make or upload the creator's character. It becomes `@image1` in the prompt.
2. Paste the whole prompt for the chosen style and swap in the character's name and outfit in REFERENCES and CHARACTERS.
3. Keep the shot times: they set the pace. For a shorter clip, remove whole shots and update the times.
4. For an original story, keep the LOOK section and rewrite the rest. The short style prompt also works on its own.
5. Results vary from take to take. Generate a few takes and keep the best.

## Reference

Our own test, made in Subclip: [examples/test-chibi-seedance.mp4](examples/test-chibi-seedance.mp4), the Chibi style on a new story (a tiny baker catches a giant loaf that bursts out of her oven). His Chibi LOOK section is kept word for word; the rest is rewritten for 5 s and 2 shots, with the Anime Studio settings (Family, Joy, 12 fps) in the first line. One text to video shot with Seedance 2.6 Flash, 16:9, 720p with audio, no character image. The full prompt is in [examples/test-chibi-prompt.txt](examples/test-chibi-prompt.txt).

## In Subclip

Read [SUBCLIP.md](SUBCLIP.md).

Original guide: "AI Anime Styles" by Andy Han ([@andyhan.ai](https://www.instagram.com/andyhan.ai/)), from his post https://www.instagram.com/p/DhND1kpkWpT/. License not stated, copied unchanged with credit.
