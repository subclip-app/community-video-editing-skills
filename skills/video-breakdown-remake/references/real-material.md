# Real material versus references

Modified file (Apache-2.0 section 4b): translated from Chinese and adapted for Subclip from `skills/rea-video/references/materials.md` in JuneYaooo/rea-video at commit e8aa322. Changes: detector details replaced by what to look for on Subclip contact sheets.

## Definitions

**Real material** is pixels brought in from the real world, not generated or rendered by the maker: live footage, real photos, website or app screenshots, screen recordings, video clips playing inside a layout, pasted logos and product photos. For a remake the creator must supply the original files. Never write these as "generate with AI".

**References** are products, logos and people that appear inside AI video, avatar or 3D pictures. The model or renderer drew those pixels. They are not real material; list them under "references to prepare" and feed them to the model as reference images. A product used as a prop in live action is also a reference.

## How to tag

- **Whole frame:**
  - live action: live footage;
  - screen capture: screen recording, or a screenshot when it does not move;
  - still or still pan whose source is a photo or screenshot: real photo or screenshot;
  - still of unknown source: "image (real or AI, to confirm)", not counted as real material.
- **Embedded** (only inside rendered pictures: code render, screen capture, 3D, flat cards):
  - a photo-textured area outside the caption band: photo or image, "real or AI, to confirm" (a template can hold an AI image too);
  - a light panel with many small texts in one frame: UI screenshot, real material;
  - an area that moves while its surroundings stand still: an embedded clip or screen recording.

## Known misses (look for them yourself)

- Dark, translucent photos used as a mood background in a dark template. Look at the background of dark templates.
- Dark-theme web screenshots: look for a browser window or app frame.
- Small logos or product shots laid over live or AI pictures.

## Stock shots and film clips

City aerials, timelapses, landscapes, business people and hand close-ups that have nothing to do with the subject are often bought stock. Write "likely stock" and list them apart from the author's own footage: the remake finds similar stock (`search_public_media`), it does not ask the creator for the original.

Film and TV clips (`film_footage`) come from the rights holder. Write "find the matching licensed clip; commercial use needs a licence". Never list them as the creator's own material.

## How to list them

One line each: shot number, time, material type, where in the frame, what it shows, and "for the remake, you supply: ...".
