Adapted for Subclip from the finn-fern-3d kit (https://finnardley.com/kits) by Finn (https://x.com/finnardley), Not stated

# Fern animation 3D documentary for Subclip

<!-- cli:start -->
> Install from your terminal: `npx @subclip/community-skills install fern-animation-3d-documentary`
<!-- cli:end -->

Make a dark 3D documentary short in the Fern animation style: a night aerial dive onto the place, a glowing white pill with the hook, a lit 3D cutaway of the room or machine, a torn-paper evidence board, a first-person walk, a node graph of how it was done, a huge number on a navy blueprint and a closing pill. Every cut is a code-built HyperFrames or Three.js layer on Subclip's timeline, timed to the narrator's words, so a short costs no AI video credits and stays fully editable.

Finn (@finnardley) shared this as a free kit that rebuilds the look of the Fern YouTube channel ([fern on YouTube](https://www.youtube.com/@fern-tv), linked only) in pure code. This skill keeps the kit's idea, a fixed grammar of cuts built in code and timed to measured narration, and rewrites it for Subclip: native voice and captions, layers instead of a browser render script, a Subclip globe route instead of downloaded satellite tiles, and Subclip sound search instead of a synthesizer script.

## Use it

Tell your agent: "Use fern-animation-3d-documentary to make a 35 s documentary on <event>", or "give me 5 Fern style heist ideas".

The agent:

1. Asks only what is missing: topic, length, voice, captions.
2. Sends a fact sheet with two sources per fact, a 75 to 95 word script, the cut plan and the cost (a cloud render only, unless you pick a cloud voice).
3. Voices the script, transcribes it to get word times and writes a cue table.
4. Builds each cut as one layer from the starter files, with tags, slaps, nodes and the number landing on their words, adds a dark drone, cues and captions, checks the frames and exports when you ask.

## Which skill?

- Dark code-built 3D investigations of one real event: this skill.
- AI-generated narrated 3D myth shorts: [3d-myth-short](../3d-myth-short/).
- Investigative cold opens from real documents: [case-file-doc](../case-file-doc/).
- AI-made long documentaries: [documentary-case-file](../documentary-case-file/).
- Calm Blender cross-section what-ifs: [whatif-3d-studio](../whatif-3d-studio/).
- 3D product and device scenes: [threejs-3d-scenes](../threejs-3d-scenes/).

## What you get

- `SKILL.md`: the workflow from topic to export, with the approval step.
- `references/visual-grammar.md`: the nine cuts, palette, type and rules.
- `references/script-and-timing.md`: how to write the script and turn word times into a cue table.
- `references/layer-recipes.md`: how to build each cut in Subclip and the rules the layer validator enforces.
- `references/subclip-assembly.md`: voice, sound, captions, archival photos and export.
- `assets/layers/`: the seven layers from our test, ready to copy.

## What changed for Subclip

The kit renders one big HTML page frame by frame with a headless browser and a video encoder, downloads satellite tiles and photos with Python, and synthesizes its music with a script. Here each cut is its own editable layer added with `add_runtime_layer`, the voice comes from `generate_speech` or `generate_local_speech`, timing from `transcribe_project`, the map from `plan_globe_route` and the `map-explainer` template, sound from `search_public_audio` or `generate_music`, captions from the default preset, and the render from `export_video`. The satellite tile step was dropped because the tile service's terms do not allow exporting tiles for offline video.

## Finished reference

[The Mona Lisa theft, 1911](examples/mona-lisa-theft-reference.mp4): our 30 s test, made with this skill in Subclip, with a local voice, local captions, two public-domain photos from Wikimedia Commons, a CC0 drone and Subclip SFX. No AI model was used. [Watch the silent hero](preview.mp4). The kit's creator posts his work on [X](https://x.com/finnardley).

<!-- examples:start -->

## Examples

<p align="center"><a href="examples/mona-lisa-theft-reference.mp4"><img src="https://subclipweb.subclip.app/agent-skills/community-readme/fern-animation-3d-documentary/mona-lisa-theft-reference.gif?v=2" alt="Our example: the 1911 Mona Lisa theft, 30 s with sound. Nine code-built cuts, local voice and captions. No AI model." width="480"></a><br><sub>Our example: the 1911 Mona Lisa theft, 30 s with sound. Nine code-built cuts, local voice and captions. No AI model. <a href="examples/mona-lisa-theft-reference.mp4">Play with sound</a></sub></p>

<p align="center"><img src="examples/mona-lisa-theft-sheet.jpg" alt="Our example, one frame a second: aerial dive, pill, cutaway, evidence board, corridor walk, node graph, 28 MONTHS, globe, closing pill." width="720"><br><sub>Our example, one frame a second: aerial dive, pill, cutaway, evidence board, corridor walk, node graph, 28 MONTHS, globe, closing pill.</sub></p>

<p align="center"><sub>Made in Subclip with this skill: HyperFrames and Three.js layers, the map-explainer globe, a local TTS voice, local captions, public-domain Wikimedia Commons photos, a CC0 drone by pryanic and paper slaps by nahmandub (Freesound), Subclip SFX. 2 credits for the final cloud render (saver, 720p).</sub></p>

<!-- examples:end -->
