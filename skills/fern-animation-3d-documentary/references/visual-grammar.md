# Visual grammar

The Fern channel look, described in our own words, as nine cuts for a 30 to 36 s short. Percentages are of the running time; in practice every cut starts on the first word of its line. For longer films, repeat cuts 3 to 6 per chapter and keep the pills and the stat for the big turns.

## Palette and type

| Use | Value |
| --- | --- |
| Void background | `#07080b`, node graph void `#0a0c0f`, evidence board felt `#08090b` |
| Blueprint stat | radial gradient `#081c3e` to `#020814`, grid lines cyan at 8% |
| Target and success accent | emerald `#34d399` |
| Layer accents in 3D | red `#f43f5e` (sweeps, lasers), cyan `#38bdf8` (glass, rings), amber `#facc15` (hardware), blue `#4f6ef7` (the subject card) |
| Paper and tape | torn paper `#ece9e1`, masking tape `#d9e368` with dark text |
| Tags and labels | monospace, bold, wide letter spacing, dark chip with a thin coloured border |
| Big numbers | heavy sans serif, tabular figures |

Every built scene gets a small "Abstract visualization" note top right at about half opacity, plus a soft dark vignette.

## The nine cuts

1. **Night aerial dive (0 to 8%).** Camera dives from high and tilted onto the target. City blocks, a dark river, sodium street lights, the target outlined in emerald, a pulsing reticle and a monospace place name with coordinates. Build it as a procedural code city (no satellite tiles). Line: the place and the date.
2. **Hook pill (8 to 18%).** Pitch-black void. One rounded white-bordered pill with a soft glow, monospace text, turning gently in 3D. Three to five words from the hook line.
3. **3D cutaway (18 to 30%).** A lit diorama of the room, vault, machine or building, cut open. Low ambient light, one hard overhead key, soft shadows. Three or four layers switch on as their words are spoken, each with a world-locked tag: hardware glows, glass or a field appears, a light cone sweeps, rings pulse across the floor.
4. **Evidence board (30 to 48%).** Felt board. Two or three archival photos in torn-paper frames slap in on their words, each with a strip of lime tape carrying a short caption. A person is a silhouette dossier card (red name bar, height-chart lines, "CASE FILE" stamp) unless a public-domain photo of the real person is used.
5. **First-person walk (48 to 56%).** Through the subject's eyes, 46 degree field of view, stride-matched head bob, a flashlight from the right hand sweeping the walls, one tag on the place we leave and one on where we are going.
6. **Node graph (56 to 76%).** Dark void. The subject card on the left in blue, thin white lines drawing out to three or four nodes, each a simple outline icon, a label and an emerald status pill, landing on its spoken step.
7. **Blueprint stat (76 to 85%).** Navy blueprint, corner brackets with emerald vertex dots, a short heading, a huge number that counts up and lands as the narrator finishes saying it, and one subline.
8. **Globe route (85 to 93%, optional).** Subclip's `map-explainer` globe on a dark background with an emerald route from where it happened to where it ended.
9. **Closing pill (93 to 100%).** The hook pill again with the twist, held until the end.

## Do and avoid

- Do keep every label inside the frame with a 5% margin; long tags get shorter, not smaller than 20 px.
- Do keep scenes mostly dark; the light should come from inside the scene.
- Avoid stock mugshots, AI faces, walking 3D people, bright gradients, emoji, logos and on-screen text the narrator does not support.
- Avoid hard-edged light cones: use a soft falloff shader or additive gradient.
- Avoid reusing the same photo or the same cut twice in a short.
