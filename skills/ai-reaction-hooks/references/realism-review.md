# Realism review

The original kit asked an outside model whether each clip looked real or AI, without telling it. This skill does not send video to outside services. The review below runs inside Subclip and is the agent's own judgement. Say so to the creator: it is not a blind test.

## How

1. `get_media_context` with `includeContactSheet: true` for each hook file.
2. For each hook, `get_media_context` with `fileId` and `inspectAtSeconds` at up to six moments: the first frame, every hand pass across the face, the biggest head turn and the last frame.
3. `get_timeline_contact_sheet` across the finished video, then `view_current_frame` at the first frame, the cut to the demo and a caption frame.
4. Write what you saw with `describe_media` (one short line per hook: pass, or what failed).

## Checklist per hook

| Look at | Fails when |
|---|---|
| First frame | The reaction has not started yet, or she is smiling calmly |
| Teeth | Teeth merge into one band, change count, or glow |
| Hands over the face | Fingers melt into the cheek, the face shows through a hand, a finger count changes |
| Glasses and jewellery | Frames vanish when a hand passes, earrings switch sides, a nose stud moves |
| Hair edges | Hair outline shimmers or cuts off flat against the room |
| Marks | New moles, freckles or scars that the portrait does not have |
| Identity | The face drifts toward the person who filmed the clip, or changes between hooks of the same character |
| Skin | Plastic smoothness, no pores, a beauty-filter glow |
| Ending | A sudden smile, a freeze or extra frames after the reaction |
| Caption and AI tag | Text covers the mouth or eyes |

A hook that fails one row is trimmed past the problem or generated again within the approved retry budget.

## The human check

Ask the creator to show the export to five people who do not know how it was made and ask "real or AI?". If most say AI, change the hook, not the caption. Whatever the result, the AI label still goes on when posting.
