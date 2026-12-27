# Make a speech motion edit in Subclip

Written by Subclip, not by Siddhant Agrawal. His guide in [siddhantt/](siddhantt/) is unchanged. His four prompts ask for a folder, a preview page and a render; in Subclip each step is a native tool, so the edit stays editable.

## Step 1: the speech

1. Import the speech: `import_external_media` with the file the creator may use (their own recording, or an official US government video). Read `get_media_context` first.
2. `transcribe_project` with `purpose: "reference"` on that exact item for word times. Suggest three whole-sentence versions of 25 to 35 seconds as his prompt 1 asks, and wait for a pick.
3. Cut it with `propose_script_cleanup` and `apply_script_cleanup`, or `cut_script_words`, keeping whole sentences in order and natural breaths. Never join two sentences. Keep the last word whole.
4. For a test with no real speech, use `generate_local_speech` and say so on screen. Never clone a real person's voice.

## Step 2: the shot list

Write it as text first, one row per shot as his prompt 2 says. Find photos with `search_public_media` or `get_asset_options` and keep every link and licence in a credits note. Show three options per shot and wait for an OK.

## Step 3: the build

- **Cut-outs.** Put each photo on the timeline with `import_public_asset_to_timeline` and run `remove_media_background` (local and free for images). Then delete the timeline item and use the cut-out file in the layer. For an object with parts, cut each part from its own crop, or clip one cut-out into parts in CSS.
- **The speaker.** Video background removal is cloud processing and costs credits: quote it first. It returns a green-screen video with a colour key effect. Keep the face clear of every word and shape.
- **The shots.** One HyperFrames layer per shot or per two shots (`add_runtime_layer`), with the picture as a pure function of time. Grade photos to black and white with CSS on the image only, add the single red thing, the red circle wipe and the type: small light set-up words, the key word bold and twice the size, each on its word time.
- **Never put a CSS `filter` on text or on a box that holds text**; it can drop the text from exports. Filters on images are fine.
- **End card.** Who said it, when, where, and "shortened", as native text or in the last layer.
- **Check.** `get_timeline_contact_sheet` on every shot and every transition. Fix text that touches the edge, covers a face or is hard to read, and rough cut-out edges.

## Step 4: sound and render

1. One sound per visible action: `search_public_audio` for click, snap, pencil, paper, drop and deep hit, placed on the exact frame.
2. Music under the voice: a licensed or free track, or `generate_music` after a quote. `duck_audio_under_speech`, then `normalize_audio_loudness` towards -14 LUFS with the peak under -1 dB.
3. Check: `transcribe_project` on the mix in reference mode. Every sentence must come back right, including the last word.
4. `export_video` at 1080x1920 when the creator says render. Watch the last three seconds twice.
