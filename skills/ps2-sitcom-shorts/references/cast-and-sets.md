# Cast and sets

The cast is the show. Build it once, keep the sheets, and reuse them in every clip.

## Roles

| Role | Job in every episode | Voice direction |
| --- | --- | --- |
| The enabler | Starts each line with the same short opener, then backs the worst idea in the room as if it were obvious | Low, slow, completely flat |
| The hype friend | Arrives with energy, loves the bad idea, gets emotional about it | Loud, fast, cracks with feeling |
| The voice of reason | Names the obvious problem, gets nowhere, ends in silence | Clear, quick, rising when annoyed |

The opener is a one or two word habit that makes the enabler recognisable with the sound off: "Noted.", "Correct.", "Big if true.". Pick one per show and never change it. It goes in the captions too.

## Sample cast (ours, for testing)

| Name | Role | Look | Voice |
| --- | --- | --- | --- |
| OTIS | The enabler, opener "Noted." | Mustard cardigan over a white shirt, brown corduroy trousers, bald head, thick grey moustache, square tortoiseshell glasses | Low, slow, flat |
| TEDDY | The hype friend | Orange puffer vest over a navy hoodie, grey joggers, bleached blond buzz cut, small silver earring | Loud, breathless |
| PRIYA | The voice of reason | Teal zip hoodie, black jeans, white sneakers, black bob with straight bangs, small gold studs | Crisp, fast when annoyed |

Two differences readable at phone size each: Otis is bald plus mustard, Teddy is blond plus orange, Priya has bangs plus teal.

## Character sheet prompt (4:3)

Fill the brackets. Keep the first sentence word for word across the whole cast so the style matches.

```
An original character model from a PlayStation 2 era game cutscene, around 2003: few polygons with hard visible facets, soft low resolution textures, simple baked lighting, slightly stiff proportions.
[NAME] is [one line about their role in the show].
Adult [man / woman], about [age range], [build], [skin tone], [hair], [facial hair or makeup], [eye colour].
Clothes: [top], [bottom], [shoes], [accessories]. Expression: [expression].
Layout: a turnaround on a plain white background with a full body front view, side view and back view, and a large chest-up portrait on the right.
The same person and outfit in all four views. No text, labels, logos or brand marks.
```

Notes:
- "Adult" and an age range are not optional. They prevent most false content blocks on video models later.
- If the first result looks like a modern 3D render, stress "few polygons with hard visible facets" and "soft low resolution textures" and run it again.
- Generate the enabler first, then attach his sheet as a style reference for the other two so all three share one engine look.

## Empty set prompt (16:9)

```
A location from a PlayStation 2 era game cutscene, around 2003: few polygons with hard visible facets, soft low resolution textures, simple baked lighting.
[Type of place] in [city or region] at [time of day], [light and sky].
Left to right: [three to six objects, including the prop the joke needs].
Mood: [mood]. Nobody in the scene. No text, no letters on any sign or screen, no logos.
```

Rules for sets:
- Empty, always. People in the set fight the character references.
- The prop the joke needs is in the set and large enough to read at phone size.
- Screens are dark or show a plain glow. Signs are blank shapes.
- One set per clip. A second location means a second clip.

## In Subclip

- Codex CLI first for these stills when the creator has it; import with `import_external_media` (`addToTimeline: false`).
- Otherwise `generate_ai_media`, `kind: "image"`, `modelId: "nano-banana-2.1"` (the Nano Banana in the catalog), `aspectRatio: "4:3"` for sheets or `"16:9"` for sets, and earlier sheets in `sourceAssets` with `role: "reference"` for style matching. Quote with `estimate_ai_generation` first.
- Save one line per sheet with `describe_media` and list the IDs in the director brief.
