# The five looks

A Vox map explainer changes look on every cut. Use each look at least once in a 25 to 40 s film, and never the same look twice in a row.

## 1. Tilted satellite with a shallow depth of field

- Sentinel-2 cloudless tiles (kit source `s2cloudless-2016`) on a flat plane tilted 30 to 46 degrees toward the horizon (CSS `perspective` on the camera, `rotateX` on the plane).
- Blur the top and bottom bands slightly (`backdrop-filter: blur(5px to 6px)` with a fading mask) so the middle band is sharp, like a miniature. Never put text under the blur.
- The camera moves slowly the whole cut: a push in and a small pan toward the subject. It never stops.
- A flat dark sea (kit `sea`, `#0a2033` at 0.7 to 0.8) over the water hides the seams in open imagery and gives the deep Vox sea. Grade the tiles slightly down (`saturate(.92) brightness(.94)`).
- Pins stand upright: they live inside the plane at the place's pixel, counter-rotate by the tilt and counter-scale by the zoom, so they never drift off their place.
- Pins: a short dark label, a white stem and a small dot with a warm glow. One pin per idea; two or three at most.
- A warm ring or a thin warm line marks the subject (the gap, the border).

## 2. Printed-atlas paper map

- Pale blue sea (`#d9e3eb`), ivory land (`#f2efe7`), thin warm grey borders.
- Muted fills that fade in on the word: terracotta `#c96c4c`, sage `#91ad61`, cobalt `#4d67ba`.
- Real relief: ASTER GDEM greyscale shaded relief from NASA GIBS (kit source `aster-relief`), brightened (`brightness(1.3) contrast(1.6)`) and multiplied at about 0.55 opacity, clipped to the land shapes. This is what makes it look printed, not flat.
- Labels: bold condensed capitals, white on a black strip, tilted 3 to 4 degrees.
- Measurements: a thin black line between two verified points, with an amber label beside it, never on top of the gap.
- For size comparisons, scale the comparison shape by the cosine of the latitudes so areas stay honest.

## 3. Archival photo split

- Background: the satellite map, greyed and washed (crimson `rgba(145,42,36,0.82)` or charcoal).
- Left: a real public domain or CC photo in a 6 px ivory frame, slow push in from 1.02 to 1.11, a small caption strip with the source.
- Right: the sentence builds word by word on the word times. Key words and numbers sit in ivory boxes with crimson text.

## 4. Monochrome relief with a thin glowing route

- Satellite tiles in grey (`grayscale(.92) contrast(1.28) brightness(.74)`), slight tilt.
- A serif italic header at the top.
- Routes: a 2.4 to 2.8 px white core with a soft 8 to 10 px glow, drawn on as the voice says it. Never thick, never blurry.
- Pins pop on the exact word for each place.
- A change of state reads well here: a red bar closing a gap, a sea turning to salt white, a line fading.

## 5. Climax typography

- The tilted satellite again, washed crimson (multiply), slow push, a dashed ring around the subject.
- One giant line (200 px or more, heaviest weight, white) with a smaller line under it.
- One or two boxed tags with the source or the consequence.
- Hold it to the end of the voice plus about one second.

## Type and colour

- A sans with a heavy weight (we load Inter 700 and 900 from jsDelivr) and a serif italic for headers (Source Serif 4). Load fonts by URL; do not rely on system fonts in a cloud render.
- Do not put CSS `filter` on any element that contains text. Filters go on tile images only.

## Timing

- 150 to 160 words a minute, short pauses between clauses.
- Cut on the first word of a sentence. Labels arrive with their word, leave before the next cut.
- Every cut has motion from its first frame to its last.
