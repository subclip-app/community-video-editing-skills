# Run the AI filmmaking skills in Subclip

Written by Subclip, not by Debayo. His skills in [debayo/](debayo/) are unchanged.

## Make the shots in Subclip

These skills write prompts and plans. Subclip runs the models they name, so the agent can generate, check and cut the film without other accounts or API keys.

1. **Pick the model the skill names.** Call `list_ai_models` and use the same model through Subclip (Seedance 2.5, Kling 4.5 Preview, Kling 4, HappyWan, Veo 3.1, Nano Banana and GPT Image). If one is missing, use the closest model and say which.
2. **Quote first.** Call `estimate_ai_generation` with the exact model, duration, resolution and references, tell the creator the total and wait for a yes. Draft at a low resolution before the final take when the model offers one.
3. **Generate.** `generate_ai_media` with the skill's prompt and the project's reference images. Keep the operation ID, check it with `get_ai_operation`, and never resubmit a job that is only slow.
4. **Bring it in.** `import_ai_operation_to_timeline`, then trim and order the takes with `trim_media_item` and `update_media_item`.
5. **Sound.** Voices with `generate_speech`, music with `generate_music`, sound effects from `search_public_audio`. Keep each on its own audio item.
6. **Check.** `get_timeline_contact_sheet` across the cut and `view_frame` at every new shot. Compare faces, wardrobe, props and screen direction against the locks the skill wrote.
7. **Export** with `export_video` when the creator asks.

Slop Check ships a small Python script (`debayo/slop-check/scripts/contact_sheet.py`) that makes a contact sheet. In Subclip use `get_timeline_contact_sheet` or `extract_video_frames` instead; the agent never runs the script without the creator's yes.
