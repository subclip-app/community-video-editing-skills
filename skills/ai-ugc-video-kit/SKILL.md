---
name: ai-ugc-video-kit
description: Make AI UGC videos and AI UGC ads for free or on free credits with HEAT's (@Heatscales) free AI UGC kits, kept unchanged in kit/. An AI creator holds your product and talks to the phone camera in a vertical selfie video. Use when someone wants an AI UGC video, AI UGC ads, a UGC ad for a product, a free AI UGC video generator workflow, Veo 3.1 UGC clips made from a character sheet and a product sheet, a 24 second hook, product close-up and call to action ad with B-roll, niche prompts (beauty, fitness, home and kitchen gadgets, pets, tech, car, cleaning), hands-only product demos, UGC hooks or UGC scripts.
---

# AI UGC video kit

This skill is HEAT's three free AI UGC kits, kept unchanged in [kit/](kit/). Follow HEAT's steps and use his prompts word for word, filling in only the [brackets]. This page only tells you where to start; [SUBCLIP.md](SUBCLIP.md) tells you how to run the kit with Subclip tools.

## Start here

1. Ask what the product is, its niche, which verified features it has, and whether the creator wants a face on camera or hands only. Ask for a clear product photo on a plain background.
2. Pick the kit:
   - [kit/03-ai-ugc-kit-pick-your-niche.md](kit/03-ai-ugc-kit-pick-your-niche.md) by default: the 24 second format (three 8 second scenes: hook, product close-up, call to action, plus an optional silent B-roll clip) with ready prompts for 8 niches, the hands-only format, 30 hooks, realism fixes, quick fixes, a posting plan and the US rules.
   - [kit/02-free-ai-ugc-kit-flow-veo.md](kit/02-free-ai-ugc-kit-flow-veo.md) for the general version of that format: product sheet, character consistency sheet, the planning prompt, the per talking scene prompt and the B-roll prompt, plus the checklist. The same guide as a PDF: [kit/Free_AI_UGC_Guide_Complete.pdf](kit/Free_AI_UGC_Guide_Complete.pdf). Example sheets and framings: [kit/images/](kit/images/).
   - [kit/01-free-ai-ugc-kit-2.0.md](kit/01-free-ai-ugc-kit-2.0.md) for the fully free route: one creator image, a 20 second script, a separate voice, then motion and lip sync, word captions and product close-ups.
3. Before any image, run the planning prompt of the chosen kit with the product photo, and show the creator the scenes, spoken lines and prompts. Keep every claim to what the product listing states, as the kits require.
4. Make the images in this order: product sheet, character consistency sheet, one reference image per scene. Check each against the product before any video is made (the kit's quality check).
5. Make one clip per scene with the kit's scene prompts, review it, regenerate only a failed scene, then assemble, caption and export as the kit's edit step says. Label the video as AI-generated and never present the AI creator as a real customer.

## In Subclip

Read [SUBCLIP.md](SUBCLIP.md). In short: images with the creator's own Codex CLI first, otherwise `generate_ai_media` with a Gemini image model (Nano Banana); clips with Veo 3.1 from `list_ai_models` (Kling for talking people when Veo is missing or fails, never p-video), or one Muse Video 2 take with sound for a single 4 to 30 s selfie ad; voice with local speech for tests and `kling-lip-sync` for silent talking clips; assembly on a 9:16 timeline with the B-roll on an upper track and the default captions. Quote credits with `estimate_ai_generation` before every paid step.

## Keeping the same face (Sam's method)

Sam's ([@sammgrowth](https://x.com/sammgrowth)) examples in `examples/sam-*` add two habits the kits only touch on. Build the character sheet as six views of one person on one plain backdrop: full body front, side and back on the top row, face front, profile and three-quarter on the bottom row, in plain fitted clothes so the body and face are easy to match. Then reuse that one sheet as the reference for every starting image and every later video, so the same creator can post again and again. His videos are one talking selfie split into two clips (a hook or question, then the answer or reveal) made from two starting images with the same face and light, and the same voice in both. His full guide is at [sam-ugc-kit.pages.dev](https://sam-ugc-kit.pages.dev) (free after following him on X); it is linked, not copied.

## One take with sound (Muse Video 2)

When the creator wants one continuous selfie ad of up to 30 s with the voice and room sound made in the same take, recommend Meta's Muse Video 2 (`muse-video-2` in `list_ai_models`) instead of three 8 s scenes plus lip sync. Attach the character sheet first and the product photo second as `reference` sourceAssets, and name them in the prompt as @image_1 (the creator) and @image_2 (the product). It makes 720p only, 4 to 30 s, in 9:16 or other ratios, with sound always on. Write the prompt the way muku ([@mukuarchives](https://x.com/mukuarchives)) does in his examples (`examples/muku-*`), in six parts: who (the person from @image_1), where (a real, lived-in room), camera (handheld phone selfie, slight shake), action (what the hands do with @image_2), the spoken lines in quotes, and the sound (room tone, voice close to the mic, no music). His 30 s ads use no references at all; a character sheet keeps the same face across many ads. Our run with a six-view sheet and a serum bottle is `examples/subclip-muse-video-2-character-sheet-test.mp4`; SUBCLIP.md has its prompt.

## Our test

`examples/dewla-ugc-test.mp4`: our own 15 s run of the niche kit's beauty prompts with an original product (DEWLA dew drops) and an original presenter. SUBCLIP.md has the models, credits and how close it came to the creator videos.

Original kits: [Free AI UGC Kit 2.0](https://heatugckit2-0.pages.dev/), [Free AI UGC Kit](https://heatfreekit.pages.dev/) and [AI UGC kit: pick your niche](https://heatfreesauce1.pages.dev) by HEAT ([@Heatscales](https://x.com/Heatscales)), "© 2026 HEAT, FREE TO SHARE"
