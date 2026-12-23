# Make the anime styles in Subclip

Written by Subclip, not by Andy Han. His guide in [andyhan/](andyhan/) is unchanged.

His prompts were written for Higgsfield Anime Studio, which sets genre, color palette and frame rate with menu options. In Subclip, put those into the prompt instead.

1. **Pick a model.** Call `list_ai_models` and choose a video model that takes a reference image and runs the style's length (11 to 16 s), such as the newest Seedance. Say which model you used.
2. **Carry over the Anime Studio settings.** Add one line at the top of the prompt: "Anime, [genre], [color palette name and colors], [frame rate] fps look". For 12 fps styles, ask for limited animation on twos.
3. **Quote first.** `estimate_ai_generation` for the length and resolution, tell the creator the total and wait for a yes. Draft at a lower resolution first when the model offers one.
4. **Character.** Use the creator's own character image as the reference, or make one with an image model in the same style (the short style prompt plus the CHARACTERS line).
5. **Generate.** `generate_ai_media` with the full prompt and the reference. Check it with `get_ai_operation` and never resubmit a job that is only slow.
6. **Check the cut.** `import_ai_operation_to_timeline`, then `get_timeline_contact_sheet`. The shot count and the times in EDITING should match. If the look drifts to generic anime, strengthen the LOOK section, not the story.
7. **Carousel like his.** On a 4:5 canvas, show the clip in a card with the style name, a one line hook and the short style prompt, one style per slide. Export with `export_video` when the creator asks.
