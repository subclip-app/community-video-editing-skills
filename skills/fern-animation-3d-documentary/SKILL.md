---
name: fern-animation-3d-documentary
description: Make a dark Fern-style 3D documentary short (the look of the Fern YouTube channel) in Subclip, built in code with no AI video credits. Use when the creator asks for a fern animation, a Fern style video, a 3D documentary or heist explainer, a true crime, espionage or engineering story with a night aerial dive, glowing pill captions, a 3D cutaway of a building or machine, a torn-paper evidence board, a first-person walk, a node graph and a big number reveal. Writes a calm investigative script, voices it, measures word timings, builds each cut as an editable HyperFrames or Three.js layer timed to the narration, adds a Subclip globe route, a dark sound bed and captions, checks frames and exports.
---

# Fern animation 3D documentary (Subclip edition)

A 30 to 45 second documentary short in the dark, quiet look people know from the Fern channel: a night aerial dive onto the place, a glowing white pill with the hook, a lit 3D cutaway of the building or machine, a torn-paper evidence board, a first-person walk, a node graph of how it was done, a huge number on a navy blueprint, and a closing pill. Every cut is a code-built layer on the Subclip timeline, timed to the narrator's words. No AI video or image generation is needed, so a test costs only the cloud render.

```
TOPIC -> 1 Facts and script (approve) -> 2 Voice -> 3 Word timings -> 4 Cut plan -> 5 Layers -> 6 Sound -> 7 Captions -> 8 Review and export
```

Read first: `references/visual-grammar.md` (the nine cuts, colours, rules), `references/script-and-timing.md` (writing and timing), `references/layer-recipes.md` (how to build each cut in Subclip, with the starter layers in `assets/layers/`), `references/subclip-assembly.md` (voice, sound, captions, map, export).

Which skill is right? This one is for dark, code-built 3D investigations of one real event or machine. For an AI-generated narrated 3D myth short use `3d-myth-short`; for a cold open built from real documents use `case-file-doc`; for an AI-made long documentary use `documentary-case-file`; for a calm Blender cross-section what-if use `whatif-3d-studio`; for flat map explainers use `vox-explainer`; for 3D product and device scenes use `threejs-3d-scenes`.

## Rules for every film

- **Facts first.** One real event, place or machine. Every number, date and name on screen is checked against two sources before the script is approved. Say "about" or leave it out when sources disagree.
- **Narration is the clock.** Voice the script first, measure word times, then cut. Never guess a cut time.
- **One idea per cut, one reveal per spoken phrase.** A tag, slap, node or number lands on the frame its word is spoken.
- **Dark and quiet.** Near-black voids, low ambient light, one hard key light, small monospace tags, a faint "Abstract visualization" note top right on built scenes. No bright colours outside the accents in `references/visual-grammar.md`.
- **People.** Never a walking 3D human mesh: use first-person camera moves. Never invent a face: use a silhouette dossier card, or a real public-domain archival photo of the actual person or place, credited.
- **Archival photos** come only from public-domain or openly licensed sources (Wikimedia Commons files marked public domain or CC BY, with credit). Look at every photo before using it.
- **Maps.** Use Subclip's globe route (`map-explainer`) or a procedural code city. Do not scrape satellite tiles: the common free tile endpoints (for example Esri World Imagery) are licensed for use inside their own apps and do not allow exporting tiles for offline video.

## Step 1: Ask what is missing, in one message, then wait

1. **The topic**, or "give me ideas". With only a theme, pitch 5 one-line events with the twist each one ends on.
2. **Length.** Default 30 to 36 s (75 to 95 words). Longer films repeat cuts 2 to 6 in new chapters.
3. **Voice.** Default a calm British male documentary voice. Tests use local speech.
4. **Captions** on (default) or off.

## Step 2: Facts, script and cut plan, then approval

Deliver:

1. **Fact sheet**: date, place with decimal coordinates, the key numbers, the people (and whether a public-domain photo exists), each with two source links.
2. **Script**: 75 to 95 words, short flat sentences, concrete numbers, the twist in the last line. Rules in `references/script-and-timing.md`.
3. **Cut plan**: the nine cuts from `references/visual-grammar.md` with the line each one carries, the tags, the stat and the two pill phrases.
4. **Cost**: local speech and code layers are free; the cloud render costs a few credits (our 30 s test was charged 2 to 4 per render on the saver tier). Cloud narration costs credits; quote it with the live catalog.

Wait for approval unless the creator says "do it all". Save it with `update_project_director_brief`.

## Step 3: Project and voice

1. `create_project` (`canvasPreset: "landscape"`) or reuse the creator's. Pass the same `projectId` on every project call.
2. Voice: `get_voice_samples` unless a voice is approved, then `generate_speech` with a calm British male voice from `list_ai_voices` (the kit named ElevenLabs Bryn or George; they are not in Subclip's catalog, so pick the closest, for example an `elevenlabs-v3` British narrator). For tests use `generate_local_speech` (voice `jean` worked well).
3. `import_generated_audio_to_timeline` (local) or `import_speech_to_timeline` (cloud) at `startTime` 0.3, `audioType: "voiceover"`.

## Step 4: Word timings

`transcribe_project` (local) on the narration item. Read the word times (`read_project_section` lane `captions`, or the project words). Write the cut plan as a table of project times: each cut starts on the first word of its line, each reveal on its keyword. Fix misheard words with `update_caption_words`.

## Step 5: Build the cuts

Follow `references/layer-recipes.md`. One full-frame layer per cut (`width: 100`, `height: 100`, `intrinsicWidth: 1920`, `intrinsicHeight: 1080`), built from the starter files in `assets/layers/`, with the text, coordinates and reveal times passed as HyperFrames `variables`. The globe route uses `plan_globe_route` and the `map-explainer` template. Add one layer at a time and look at it with `view_frame` before the next.

## Step 6: Sound

Dark drone bed under the voice and short cues on the cuts: whoosh into each cut, paper slaps on the evidence board, soft clicks on node steps, a low hit on the stat. Find them with `search_public_audio` (CC0 first; credit CC BY) or make a bed with `generate_music`. Keep the voice on top: music about 18 dB under it, `duck_audio_under_speech` if needed, peaks under -1 dB. Details in `references/subclip-assembly.md`.

## Step 7: Captions

Start from the preset `transcribe_project` applies, then check word spacing with `view_frame` on a few pages: if words run together (our test with the default Spotlight preset did), switch with `update_caption_style` `houseStyle: "dark"`, a white subtitle on a near-black card that fits the documentary look. Keep them low (`positionY` about 86 to 89) so they clear tags and cards. Captions off is fine for this format if the creator prefers.

## Step 8: Review and export

- `get_timeline_contact_sheet` across the film, then `view_frame` at every cut, every reveal and the stat landing.
- Pass only when: no text runs off frame or overlaps another label; every reveal lands on its word; the stat finishes as the narrator says the number; no black frames; no cone or light shows a hard edge; archival photos are on topic and credited.
- Tell the creator which moments need a listen.
- Export when asked: `export_video` (cloud or local, as the creator chooses), then `get_export_status`. HyperFrames and Three.js layers are heavy; the cloud render is the comfortable route.
- `write_session_summary` with sources, credits and anything to re-take.

## Reference

Our test in Subclip: [The Mona Lisa theft, 1911](examples/mona-lisa-theft-reference.mp4), 30 s with sound. A night dive onto the Louvre, the "most famous painting" pill, a gallery cutaway with four iron hooks, a glass case and a guard's red sweep, an evidence board with two public-domain photos and a silhouette dossier, a first-person walk out of the storage closet, a node graph of the escape, "28 MONTHS" on a navy blueprint, a globe route from Paris to Florence and the closing pill. Local voice, local captions, a CC0 drone and Subclip SFX. No AI model; the cloud render was the only cost. [Silent hero](preview.mp4).

---

Adapted for Subclip from the finn-fern-3d kit by Finn (@finnardley, https://x.com/finnardley, https://finnardley.com/kits). No license is stated for the original kit. This skill is written in our own words with our own layer code; no text, code or media from the kit is copied. The format it recreates is the Fern YouTube channel (https://www.youtube.com/@fern-tv), linked only.
