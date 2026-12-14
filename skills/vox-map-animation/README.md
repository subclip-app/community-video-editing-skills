Adapted for Subclip from the free finn-vox-maps kit (https://finnardley.com/kits) by Finn Ardley (https://x.com/finnardley), Not stated

# Vox map animation for Subclip

<!-- cli:start -->
> Install from your terminal: `npx @subclip/community-skills install vox-map-animation`
<!-- cli:end -->

Map animation in the Vox and Johnny Harris style: one topic in, a 20 to 40 second documentary map explainer out. Real satellite imagery tilts in 3D with a soft depth of field, a printed-atlas paper map gets real hillshade and country fills on the spoken word, an archival photo sits beside words that pop in with the voice, thin white routes cross a grey map, and a giant number lands the ending. Every cut is a short HyperFrames layer in your Subclip project, built from openly licensed Sentinel-2 cloudless imagery (EOX, CC BY 4.0), NASA relief and Natural Earth borders, so it stays editable and renders the same in the cloud. No AI image or video model is needed.

## The format this copies

Vox's map explainers (for example the Vox Borders series on [youtube.com/@Vox](https://www.youtube.com/@Vox)) and Johnny Harris's documentary maps ([youtube.com/@johnnyharris](https://www.youtube.com/@johnnyharris)). Watch them there; we only link to them.

[Finn Ardley (@finnardley)](https://x.com/finnardley) turned the look into a free Claude kit, finn-vox-maps, and showed a 34 s Taiwan Strait demo in [this post](https://x.com/finnardley/status/2131019245681050075). The kit is offered at [finnardley.com/kits](https://finnardley.com/kits). This skill is our own rewrite of that kit for Subclip: the original rendered a Three.js page frame by frame with outside tools and an outside voice service; here each cut is a Subclip layer, the voice is Subclip speech and the timing comes from Subclip transcription.

## Use it

Tell your agent: "Use vox-map-animation to explain why the Strait of Hormuz matters", or "make a Vox style map animation about the Panama Canal drought, 30 seconds".

## What is inside

- `SKILL.md`: the workflow, rules and costs.
- `references/visual-grammar.md`: the five looks.
- `references/subclip-assembly.md`: the tool map, the layer contract and what we learned in our test.
- `references/topic-starters.md`: topics that suit the format.
- `kit/vox-map-kit.mjs`: writes tile grids from open sources, clipped country shapes, a sea overlay and exact pixel points (Node 18, no dependencies). Esri is listed only as an optional source you must license yourself.
- `kit/build-example.mjs` and `templates/`: the six layers of our Gibraltar film, ready to copy.

## Examples

Our test of this skill in Subclip: [The Strait of Gibraltar](examples/gibraltar-vox-map-reference.mp4), 25 s with a local voice and music, and its [one second contact sheet](examples/gibraltar-vox-map-contact-sheet.jpg). Six cuts: a tilted satellite view with a ring on the strait, a paper atlas zoom to the 14 km gap, ships moving through the strait, the ISS photo with boxed words, a grey map where the gap closes and the sea turns to salt, and "6 million years ago". Voice: local `jean`. Imagery: Sentinel-2 cloudless 2016 by EOX (CC BY 4.0, contains modified Copernicus Sentinel data 2016). Relief: ASTER GDEM via NASA GIBS. Borders: Natural Earth. Photo: NASA (public domain). Music: Journey of Discovery by ViraMiller (CC BY 4.0). No AI model; the 1080p cloud render cost 6 credits. [Silent hero](preview.mp4).

The creator's own demo, made with the original kit: [Taiwan Strait](examples/creator-taiwan-demo.mp4), by Finn Ardley, from his post.

---

Adapted for Subclip from the free finn-vox-maps kit by Finn Ardley (@finnardley, https://x.com/finnardley), shared in https://x.com/finnardley/status/2131019245681050075 and offered at https://finnardley.com/kits. No license is stated for the original; this skill is written in our own words and its code is new. The style it copies is by Vox and Johnny Harris.

<!-- examples:start -->

## Examples

<p align="center"><a href="examples/gibraltar-vox-map-reference.mp4"><img src="https://subclipweb.subclip.app/agent-skills/community-readme/vox-map-animation/gibraltar-vox-map-reference.gif?v=2" alt="Our example: the Strait of Gibraltar, 25 s, six looks on a local voice. Sentinel-2 cloudless (CC BY) and NASA relief. No AI model." width="480"></a><br><sub>Our example: the Strait of Gibraltar, 25 s, six looks on a local voice. Sentinel-2 cloudless (CC BY) and NASA relief. No AI model. <a href="examples/gibraltar-vox-map-reference.mp4">Play with sound</a></sub></p>

<p align="center"><img src="examples/gibraltar-vox-map-contact-sheet.jpg" alt="Our example at one frame a second: satellite tilt, paper atlas, ships, photo split, the gap closing, the climax. No AI model." width="720"><br><sub>Our example at one frame a second: satellite tilt, paper atlas, ships, photo split, the gap closing, the climax. No AI model.</sub></p>

<p align="center"><a href="examples/creator-taiwan-demo.mp4"><img src="https://subclipweb.subclip.app/agent-skills/community-readme/vox-map-animation/creator-taiwan-demo.gif?v=2" alt="The creator's demo made with the original kit: the Taiwan Strait chip chokepoint, 34 s, by Finn Ardley (@finnardley)." width="480"></a><br><sub>The creator's demo made with the original kit: the Taiwan Strait chip chokepoint, 34 s, by Finn Ardley (@finnardley). <a href="examples/creator-taiwan-demo.mp4">Play with sound</a></sub></p>

<p align="center"><sub>Our example: made in Subclip with this skill, local jean voice, Sentinel-2 cloudless 2016 by EOX (CC BY 4.0), ASTER relief via NASA GIBS, Natural Earth, NASA ISS photo, music by ViraMiller (CC BY 4.0). Last video: Finn Ardley (x.com/finnardley).</sub></p>

<!-- examples:end -->
