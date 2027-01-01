# Iteration log

How the instructions were corrected. Each shot was built in Subclip on our own footage (a 9:16 crop of the camera box from our "iOS vs Web Apps" tutorial), rendered, and compared frame by frame with the same moment of the original reel. A correction is listed when the first build did not match or did not survive export.

## Round 1: build every shot from a first written description

| Shot | Problem found when comparing | Correction now in the instructions |
| --- | --- | --- |
| 01 Orbit | Base range started while the source camera box was resizing; frame edge visible | Pick ranges where the camera box is stable |
| 01 Orbit | Gold serif line at 118 px ran past the frame | 100 px, about 17 characters per line |
| 02 Couch wall | Full-size cutout on a close-up hid almost every tile | Cutout at 0.8 scale, bottom-anchored, base hidden, tiles on their own backdrop |
| 03 UI world | Caption wrapped to two lines and sat on the chin; tag wrapped | 68 px nowrap at 1700 px; tag nowrap |
| 04 Frame break | Cutout grew from the centre, so a second mic hung below the card | Keyframe y so the cutout's bottom stays on the card's bottom |
| 04 Frame break | Cutout hidden behind the card (same placement) | Cutout `above-text` |
| 06 Phone mockup | Phone covered an eye; a bigger zoom left a strip at the edge | Base scale 1.3, positionX -0.15; note that a tight close-up has no clean space |
| 08 Headline wall | Cards hidden by the full-size head | Smaller bottom-anchored cutout on a plain wall backdrop |
| 12 Green screen | Cloud matte job failed | Run mattes one at a time, retry once |
| 14 Doodle boil | Cloud matte job failed | Same |

Shots 05, 07, 09, 10, 11, 15, 16 and 17 matched their reference frames on the first build.

## Round 2: export and compare the file, not the preview

| Shot | Problem in the exported file | Correction |
| --- | --- | --- |
| 13 Paper cut | White rectangle instead of the cutout (outline effect on a keyed clip) | No outline effect on cutouts |
| 14 Doodle boil | White frame: SVG pattern fill in an HTML graphic and a darkened base were lost | HyperFrames layer with plain hatch lines and its own backdrop |

## Round 3: the showcase frame

| Problem | Correction |
| --- | --- |
| The card covered the speaker's mouth on a close-up | Card moved down to 1140 px |
| The effects reel clip was invisible under the wrapper whatever its lane | Clip set to `above-motion`; counter pill moved inside the effects reel |

## Round 6: fixing the known gaps

| Gap | Fix now in the instructions |
| --- | --- |
| No sticker outline (paper cut, doodle boil) | White silhouette copy of the cutout behind it; outline effect still exports white even with correct parameters |
| Vertigo ghost | Base cropped to a person-free corner and zoomed as a clean plate |
| Phone mockup over the hair | Phone moved over the right shoulder, base untouched |

The showcase was also rebuilt full frame with a numbered label and the original voice timing (see `showcase-frame.md`).

## Round 5: a fresh agent follows the files

A separate agent with no access to our projects built shots 04, 07 and 09 from these files alone (0.38 credits, one cutout). All three matched their reference frames. It found a one-frame pop after the zoom-through cut in the export, and 16 places where a value was missing or two files disagreed. Fixes: cutout placement rule made explicit (above-motion, frame break above-text); shot files win over the official skill's HyperFrames-only advice; base values must match the first keyframe; keyframe units stated; checklist sizes, colours, typing method and word choice written out; zoom-through overlay start, text sizes, streak values and caption type written out; the reservation amount stated; reference frame labels corrected.

## Round 4: end-to-end render

The effects reel was placed in the showcase frame with our footage and exported as one 20.7 s video. A fresh agent following these files alone, with no access to our projects, has not been run yet; do that before calling the instructions final. Remaining differences from the original: no sticker outline on paper cut and doodle boil, a soft ghost behind the vertigo cutout (the original had a clean background plate), and less room around the head because our source is a tight camera box.
