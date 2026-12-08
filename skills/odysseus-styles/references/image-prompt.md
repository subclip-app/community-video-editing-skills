# Picture prompt and negative prompt

How to turn one style entry into a full picture prompt for any subject. This is the Odysseus prompt recipe, written out as steps so you can build it by hand. Fill every line from the style entry, its group and section rules (top of the style file) and its recipe (`references/video-recipes.md`).

## The prompt, line by line

Keep the line labels. Leave out a line only when the entry has nothing for it.

```text
SUBJECT: <the subject, with the maker's real detail>. Show one clear moment of it: who or what, doing what, where, and at what time of day. The main subject is recognisable at thumbnail size.
STYLE: <style name>: <Look>. Filed under <section>, <group>. This is the rule every other line serves.
WHAT MAKES IT THIS STYLE: <What makes it this style>.
LAYOUT IDEA, adapted to the subject: <Layout idea, if the entry has one>.
KEY MOMENT: choose the single instant that suggests this, frozen: <Signature move>. Show what just happened and what is about to happen.
MEDIUM AND MARKS: <recipe: Image medium and marks>. Every mark looks made by this medium, including in the background.
SHAPES, FIGURES AND STAGING (where the style line says nothing else): <group rules: Staging>.
SHAPE LANGUAGE: <section rules: Shape language>.
LINE AND EDGES (as far as this style has them): <section rules: Line and edges>.
PALETTE: <entry Palette, if any>. <group rules: Palette>. <section rules: Colour>.
LIGHT AND TONE: <recipe: Image light>. One light logic for the whole picture, and a clear light, middle and dark.
VIEWPOINT: <section rules: Viewpoint>.
COMPOSITION: <recipe: Image composition>. <frame note>, <ratio>, artwork edge to edge, nothing important touching the border, one focal point with the strongest contrast.
DEPTH: foreground, subject and background are separated by scale, overlap and value, only as far as this style allows depth.
SURFACE: <recipe: Image surface>. <section rules: Material>.
LEVEL OF DETAIL: most at the focal point, half as much on the rest of the subject, least in the background. Small things are drawn by the same rules as large ones.
DETAILS THAT PROVE IT: <group rules: Details that prove it>.
BACKGROUND: only what explains the subject or the style, quieter than the subject, made in the same medium.
PEOPLE: invented people and characters only, with correct hands, joints and eyes as far as the style draws them.
TEXT IN THE PICTURE: none, unless the subject asks for an exact word. Do not write the style name.
MOOD: carried by light, spacing and gesture rather than by decoration; one clear feeling, readable without words.
KEEP TRUE: correct objects, tools, anatomy, physics and number of things for the subject; left and right, inside and outside, near and far all make sense.
FINISH: one finished piece with a single consistent style. Where a detail is uncertain, simplify it in the style instead of adding more.
CHECK BEFORE ACCEPTING: <recipe: Accept it only if, when it is about a still>. A stranger could name the style without being told.
```

Frame notes: 16:9 is "wide frame, read left to right". 9:16 is "tall frame, subject in the middle third, top and bottom kept calm". 1:1 is "square frame, subject centred or on one diagonal".

For history, architecture, fashion and film styles, add to PEOPLE: "Dress, objects and buildings fit one time and place, the one this style comes from unless the subject names another."

Leave out words about sound and time (music, seconds, loops, voice, transitions) in a still prompt. A still has no sound or time.

## The negative prompt

Negative = the style's own `Negative` line, then this shared list:

```text
mixed styles, generic AI illustration look, style applied as a filter or texture overlay, plastic skin, extra or fused fingers, broken anatomy, warped perspective, floating objects, muddy colour, noisy clutter, empty filler background, garbled text, watermark, signature, frame border, style name as text, real person, trademarked character or logo, copy of an existing artwork, extra limbs, missing limbs, crossed eyes, asymmetrical pupils, broken hands, object passing through object, wrong scale, inconsistent light direction, double horizon, duplicate subject, cropped subject, low resolution, blur, compression artefacts
```

Drop a shared item when the style's own look asks for that very thing (for example "floating objects" in a surreal style). The style's `Negative` line already includes its group, section and recipe keep-out lists.

If the image tool has a negative field, put the negative there. If not, end the prompt with "Do not include: " and the list. Video models often draw a word they read after "no", so in a motion prompt say what you want and keep the rest in the negative field when the model has one.

## Two styles in one picture

The first style gives the drawing, figures and layout. The second gives the colour, light and surface.

1. Build the full prompt for the first style.
2. Replace its PALETTE, LIGHT AND TONE and SURFACE lines with those of the second style.
3. Extend the STYLE line: "Combined with <second name>: <second look>. <second What makes it this style>. The first style owns the drawing, figures and layout. The second owns the colour, light and surface. One picture, not two halves."
4. Negative: the first style's list without its colour, shading, fill, palette, texture and grain items, plus "two separate pictures, split screen, style changing halfway across the frame".

More than two styles turns to mud. Say so if the creator asks for three.

## A set of pictures

For a series, a storyboard or one key still per shot, keep every line the same and change only SUBJECT and KEY MOMENT. Repeat the description of each character word for word in every prompt.

## Short prompt

When a tool wants short text, keep SUBJECT, STYLE, WHAT MAKES IT THIS STYLE, MEDIUM AND MARKS, PALETTE and COMPOSITION, in that order, as one paragraph.

## From the maker

A prompt without these is a well-dressed generic draft. Ask all three in one message before spending anything:

- The detail only they would put in: a real object, place, gesture or mistake they have seen. It goes in SUBJECT.
- The feeling or the joke in one line, in their own words.
- One picture they love for this, and one thing it must never look like.

Then make 3 or 4, let them pick one and say in one line what is wrong with it, change only that, and stop when they would post it.
