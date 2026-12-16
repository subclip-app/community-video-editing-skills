# Guide: anatomy assets and licensing

Real organs are hard to model convincingly from scratch. The example film used meshes from an open anatomical atlas for the heart and vessels, and built only what the atlas didn't have. Use this guide with prompt 02.

## Where anatomy can come from

| Option | When to use it |
| --- | --- |
| **An openly licensed atlas** | Real organs, vessels, bones and airways. Gives correct shapes and positions. The example film used BodyParts3D (CC BY 4.0). |
| **Built in code** | Things an atlas doesn't have or can't animate: cells, valve leaflets in close-up, a simplified envelope, a microscopic insert. Say in the credits that you built it. |
| **Your own scans or models** | Only if you made them or have written permission. |

**BodyParts3D** is the only source tested with this playbook. It covers the whole body as separate parts named after the Foundational Model of Anatomy. Other sources exist, but check each one yourself: licenses vary and some forbid commercial use or changes.

What the example film used:

- **Official download page:** https://dbarchive.biosciencedbc.jp/en/bodyparts3d/download.html
- **Archive:** `isa_BP3D_4.0_obj_99.zip` (IS-A tree, version 4.0, OBJ meshes, about 136 MB), from https://dbarchive.biosciencedbc.jp/data/bodyparts3d/LATEST/isa_BP3D_4.0_obj_99.zip
- **Part index:** `isa_element_parts.txt`, from https://dbarchive.biosciencedbc.jp/data/bodyparts3d/LATEST/isa_element_parts.txt
- **License page:** https://dbarchive.biosciencedbc.jp/en/bodyparts3d/lic.html (CC BY 4.0 when checked on 15 December 2026)

## Before you download anything

1. **Open the official license page** for the exact dataset and version, on the day you download it. Don't rely on a summary, a mirror or a header comment inside the files: BodyParts3D's own notice says some old file headers still show a license that no longer applies.
2. **Check what the license allows:** changing the files, redistributing them, using them in a public or commercial video, and any share-alike or non-commercial terms.
3. **Copy the required attribution exactly,** in the form the licensor gives.
4. **Download from the official site only.** No mirrors, asset stores of unknown origin, or models ripped from games and apps.

## Record everything in `analysis/ASSETS.md`

- Source page, license page and license version, and the date you checked them.
- The archive file name and its SHA-256 checksum.
- The exact parts used (for BodyParts3D, the file IDs and names), and anything used only as a construction guide.
- Every change: cleaning, joining, subdividing, reshaping, smoothing, recolouring, animating.
- What you built in code yourself.

## Preparing atlas meshes

Problems the example film actually ran into, and what fixed them:

- **Separate parts leave seams.** Weld matching vertices where vessels meet (the aorta had a visible seam).
- **Vessel and airway trees stop abruptly** at the atlas's level of detail. Trim loose ends out of view, or let them fade into tissue.
- **Low-polygon parts look faceted up close.** Subdivide with a smoothing scheme (the example used Loop subdivision) while keeping open boundaries in place.
- **Atlas coordinates aren't your scene's coordinates.** Convert units and axes once, in one place.
- **Some structures don't exist as meshes** (for example lungs as a single soft envelope). Reconstruct them and say so in the credits.

Render plain stills of the selected parts from several angles before adding any materials. Wrong or missing parts are much easier to spot without lighting effects.

## Publishing

- Put the attribution with every post. CC BY 4.0 (Section 3(a)(2)) lets you give the required information in any reasonable way for the medium, including a link to a page that contains it. On a social post, that can be the short credit plus a link to a public credits page listing the source, the license link and your changes. The page must stay public: no sign-in, paywall or unlock step. Writing it into the video file's metadata is good practice, but social platforms often remove metadata.
- State that the meshes were modified, and how.
- Don't say the anatomy was made from scratch if you used atlas meshes.
- Keep the licensor's credit separate from your own license. An MIT or other license on your code doesn't apply to someone else's assets.
