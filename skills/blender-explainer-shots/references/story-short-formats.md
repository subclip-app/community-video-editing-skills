# Blender story Short formats

A single shot is one recipe. A story Short is 30 to 90 seconds of narrated, captioned video built from many shots. These are our own summaries of the six formats in the fuckscales kit, adapted to this skill's route: every shot is built in Blender, played in the viewport and recorded with the Subclip recorder, then voice, captions, music and cuts happen in Subclip.

## The shared pipeline

1. **Ask once:** the story in one line (or offer three pitches, each the creator's own story, never a remake of someone's video), the length, the voice (free local voice with `generate_local_speech`, or a Subclip cloud voice after `get_voice_samples` and `set_approved_voice`, quoted first), and music (`search_public_audio` for CC0 or credited tracks, `generate_music` when quoted and approved, or none).
2. **Script and beat sheet first.** One line of script is one visual. Give every beat its seconds. Show both and build nothing until the creator agrees. Write numbers twice where they are spoken: the caption form ("11:58 PM") and the spoken form for the voice ("eleven fifty-eight P M").
3. **Voice first.** Generate the narration, import it with `import_generated_audio_to_timeline`, and treat its length as the clock. Transcribe it locally with `transcribe_project` (purpose captions) to get word times.
4. **Shot list from the word times.** Each shot gets a start and end from the words it covers. Cut when the idea changes. Keep each format's cut lengths.
5. **Build in one .blend.** Each set is a collection; each character is a collection you duplicate. One camera per shot, with timeline markers bound to cameras so the whole story plays in one pass. Something moves in every frame: a camera push of 5 to 15 percent per shot, an idle bob, a blink.
6. **Record.** Play the whole story once in the viewport at the rate it can hold (see viewport-capture.md) and record it, or record shot by shot when the scene is too heavy. Import raw, trim, set the playback rate so each shot lands on its words.
7. **Finish in Subclip.** Captions styled per format with `update_caption_style`, music ducked under the voice with `duck_audio_under_speech`, loudness with `normalize_audio_loudness`, titles as text overlays or title templates.
8. **Watch the whole thing** with `get_timeline_contact_sheet` at half-second steps before calling it done: props sinking into floors, the camera inside a head, a frame where nothing moves, captions over faces, spelling, a cut in the middle of a word.
9. **Deliver:** export when the creator asks, and suggest a title that hides the ending.

Vertical Shorts are 1080x1920, composed for vertical, never a crop of a landscape shot.

## F1: Block town story

- **Look:** a town of plain blocky parts in saturated flat colours, like a recording of a block-building game, but entirely original: no game logos, faces or assets. Characters are made of bevelled boxes (head, torso, four limbs); faces are flat black shapes just in front of the head, with expressions swapped by keyframed visibility. Flat two-tone grass, a sky gradient, a warm sun. Standard view transform, no motion blur, no depth of field.
- **Voice:** a kid narrating in the first person, fast, saying sound words out loud.
- **Captions:** one word at a time, bold rounded sans, white with a thick dark outline, key nouns in red, centred a bit below the middle, no full stops.
- **Shape (30 to 60 s, a cut every 1 to 2 s):** the town's strange rule in one line over someone already paying for it, two or three quick examples, the narrator's role, the incident in fast shots, escalation, a reveal around two thirds in with one slow move, a beat of silence, the twist, a last line that loops to the first.
- **Night variant:** dark blue sky, warm windows and street lamps doing the lighting, one very tall thin figure of your own design as the threat, a deep serious third-person narrator.

## F2: Voxel drama

- **Look:** a world of one-metre cubes with tiny pixel textures you make in code (a few colours per material, nearest-neighbour sampling), all original. Blocky characters with your own skins; each character owns one colour used for their border, props and key caption words. Flat white box clouds, Standard view transform.
- **Voice:** pure dialogue, a different voice per character (Subclip local voices offer several), no narrator.
- **Captions:** one word at a time, uppercase, heavy sans, key words in the speaker's colour.
- **Shape (25 to 60 s):** the mean character is already in danger and calls for help, a helper arrives and hints at what he did, a flashback in a sepia grade shows the mean act and its payoff, back to now, repeat with more helpers, a last-second twist, end on a question for the viewer.
- **Split screen option:** the talking avatar in the top part, the action below. Record the two cameras separately and stack them as two media items in Subclip.

## F3: 2.5D cartoon story

- **Look:** flat 2D cartoon people (round heads, dot eyes, dark outline) acting inside a lit 3D toon world, with one camera that travels between places instead of cutting. Toon shading in EEVEE (Shader to RGB into a stepped colour ramp, darkest step never black), outlines from an inverted shell with a dark material. Characters are flat cut-outs parented to an empty rig, turned to face the camera with a locked track. Every corner dressed with props.
- **Voice:** one warm, conversational storyteller.
- **Captions:** one or two words at a time, bold rounded sans, lower third.
- **Story:** true and little known. Someone does something that looks foolish, someone mocks them, the reveal shows who was smart.
- **Camera:** push in on the word that matters; travel instead of cutting; never pass through a wall or a head.
- See also the community skills `stickman-whatif-studio` and `story-video-studio`, which make this kind of Short without Blender.

## F4: Documentary cutaway explainer

- **Look:** 6 to 12 shots from the recipe library (x-rays, labelled objects, maps, charts, title cards) sharing one palette and one finish, cut together over a narration. 16:9 for YouTube, or each shot recomposed for 9:16.
- **Voice:** calm, sure documentary narrator.
- **Captions:** none burned in for 16:9; for Shorts, two or three words at a time, clean sans, lower third.
- **Shape (45 to 90 s):** a cold-open hero shot with the hook question, three to five "what is inside, how does it work" shots each answering one small question, the surprising fact, back to the hero shot now understood, the end line.
- **Build tip:** each shot in its own collection with its own camera in one .blend, so materials and light match. Record each shot as its own take; cut them on the voice in Subclip.

## F5: Map story

- **Look:** a vintage paper map for wide views (muted pastel land, pale sea, dashed borders, serif labels), terrain for close-ups, a red marker line that draws on and wobbles slightly every few frames, physical paper tags with tape, a highlighter swipe, a rubber stamp.
- **Voice:** curious, fast documentary.
- **Captions:** none word by word; the facts live on the paper tags.
- **Shape (30 to 45 s, one continuous camera):** tight on the place with the hook, pull out to the map as tags land, the route or border draws, the surprising consequence, push back in to the start, which now means something new.
- **Data:** coastlines and borders from data the creator supplies or public-domain sources; check every fact before writing it.
- When a flat or globe map without Blender is enough, Subclip's own route tools (`plan_globe_route`, `create_route_map_geometry`) are faster.

## F6: Stickman survival series

- **Look:** real low-poly 3D sets lit by one warm practical, one cold fill and one strong accent (a door gap, a screen, a siren); a flat stickman with a thick outline, dot eyes and one mark (a scar, a cap, a colour) so callbacks read, built from curves with round caps on an empty rig.
- **Overlay:** a monospace day counter and clock, chunky 1 to 3 word captions with accent key words, a tilted rule sticker. In this workflow these are Subclip text overlays over the recorded shots.
- **Voice:** second person, tense.
- **Shape (60 to 90 s, a new shot every 1.5 to 3 s):** an "Imagine you" opening with a time stamp in the first 3 s, three or four rules each paid off on screen, the threat grows (shown more than told, with point-of-view shots through a door, window or phone), a twist that makes one rule impossible, a two-choice ending where both look bad, then a call to follow for the next day. Rotate settings between episodes.
