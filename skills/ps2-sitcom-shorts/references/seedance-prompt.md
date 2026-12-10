# Seedance clip prompt

One prompt per clip, in six blocks. Seedance reads structured briefs well; keep the block names in capitals.

## Settings in Subclip

| Field | Value |
| --- | --- |
| `kind` | `video` |
| `modelId` | `seedance-2.5` (or the Seedance version `list_ai_models` offers) |
| `aspectRatio` | `9:16` |
| `resolution` | `720p` (480p is cheaper and fine for drafts) |
| `durationSeconds` | 4 to 15 (under 4 s the model refuses the job, whatever the catalog says) |
| `generateAudio` | `true` (the model speaks the dialogue) |
| `sourceAssets` | character sheets first, the empty set last, each with `role: "reference"` |

Subclip tags attached images in order as `@image_1`, `@image_2`, `@image_3`. Write those tags in the prompt; Subclip turns them into the model's own reference names. Do not add a `start_frame` to a job that has references: Seedance accepts one or the other.

Quote every clip with `estimate_ai_generation` using these exact settings. Seedance is the expensive step of this skill.

## Template

```
[DURATION]-second vertical scene, [N] shots with clean cuts. Looks like a PlayStation 2 era game cutscene: low-poly characters, soft low resolution textures, [light]. Keep faces, outfits and style exactly as in the references.

CHARACTERS
- [NAME] is @image_1. Same face, hair and clothes as the reference: [short outfit recap]. [Personality in one line]. Voice: [pitch, accent, pace].
- [NAME] is @image_2. Same pattern as above.
- (Silent extra) [NAME] is @image_3 and does not speak in this scene.
Everyone stays consistent in every shot.

SETTING
The [place] from @image_[last], [time of day]. [The joke prop and where it is]. Background detail: [one small moving thing].

SHOTS
[0-2s] [Close-up / two-shot / wide]: [NAME] [action] and says: "[line]"
[2-4s] [next shot, same pattern]
[final seconds] [punchline line, then the silent reaction]. Hold, no fade.

AUDIO
[Two or three room sounds], kept low under the voices. Every line is spoken on camera by the named character with visible lip movement, no narrator. Clean lip-sync. English dialogue, American accents.

AVOID
No subtitles, captions or on-screen text, no readable writing on screens or signs, no logos, no music, no lines other than the ones above.
```

Ending note: the kit's clips often end in a fade to black. Asking for "Hold, no fade" reduces it; when it still happens, trim it in the editor (see `subclip-finish.md`).

## Worked example (our test episode, one clip)

References: `@image_1` PRIYA sheet, `@image_2` OTIS sheet, `@image_3` the empty fourth floor living room with a hot tub.

```
8-second vertical scene, 4 shots with clean cuts. Looks like a PlayStation 2 era game cutscene: low-poly characters, soft low resolution textures, flat warm afternoon light. Keep faces, outfits and style exactly as in the references.

CHARACTERS
- PRIYA is @image_1. Same face, hair and clothes as the reference: teal zip hoodie, black bob with bangs. Sharp and fed up. Voice: clear, quick, rising.
- OTIS is @image_2. Same face, hair and clothes as the reference: mustard cardigan, bald, grey moustache, square glasses. Unbothered. Voice: low, slow, flat.
Everyone stays consistent in every shot.

SETTING
The small apartment living room from @image_3, afternoon. A big bubbling hot tub fills the middle of the room. Background detail: steam drifting up from the water.

SHOTS
[0-2s] Close-up: PRIYA points at the hot tub and says: "A hot tub? On floor four?!"
[2-4s] Medium: OTIS sits on the edge of the tub, calm, and says: "Noted. Floor four has a view."
[4-6s] Close-up: PRIYA, arms wide, says: "The floor will cave in!"
[6-8s] Two-shot: OTIS says: "Noted. Then it's a pool." PRIYA stares at him in silence. Hold, no fade.

AUDIO
Bubbling water, a quiet room tone, a distant car outside, kept low under the voices. Every line is spoken on camera by the named character with visible lip movement, no narrator. Clean lip-sync. English dialogue, American accents.

AVOID
No subtitles, captions or on-screen text, no readable writing on screens or signs, no logos, no music, no lines other than the ones above.
```

## When a take breaks

| Problem | Fix |
| --- | --- |
| Face drifts from the sheet | Repeat the outfit recap in that shot line; keep the sheet as `@image_1` for the main speaker |
| Wrong person says a line | Put the speaker's name and "says" right before the quote, one line per shot |
| Modern, smooth render | Push "low-poly" and "soft low resolution textures" into the first sentence and the AVOID block ("no realistic skin, no modern lighting") |
| Subtitles baked in | Keep the AVOID line; trim or retake, never cover baked text with captions |
| Silent extra talks | Say "does not speak in this scene" in CHARACTERS and give her an action, not a line |
