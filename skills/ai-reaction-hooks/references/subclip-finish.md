# Finishing on the Subclip timeline

The original kit finished the ad with a local script. Here every step is a native, editable Subclip edit. Run them one call at a time with the same `projectId`, and re-read the project (`read_project_section`) after each coherent edit.

| Kit step | Subclip edit |
|---|---|
| Vertical 1080 by 1920, 30 fps | `set_canvas_properties` with preset `vertical` |
| Trim each hook to its length (models often add a few frames or a smile at the end) | `trim_media_item` with `sourceEndTime`; 2 to 3 s, never past 4 s |
| Phone grade: a touch less saturation, a touch more contrast, film grain, light sharpening | `add_media_effect` on each hook: `saturation` (`amount` 0.88), `contrast` (`amount` 1.08), `noise` (`amount` 0.06). Each effect takes one `amount`; `list_element_catalog` does not show it. Sharpening is not needed. |
| Sound under each hook (owned sound, the filmed clip's room tone, or silence) | `update_media_item` with `muted: true` on generated clips, then an owned sound via `import_external_media`, a short track from `search_public_audio`, or nothing. Adjust with `update_audio_item`. |
| App demo as a still (a phone screenshot of the app) | `import_external_media` with `durationSeconds` 4 to 5, then two `add_media_keyframe` calls: `scale` 1 at the cut and about 1.12 at the end with easing `ease-in-out-sine` for a slow push-in |
| Join hooks, then the demo with a hard cut | `place_source_ranges` for a gapless sequence, or import the demo and set `startTime` to the end of the last hook. No transition. |
| Caption in white with a black outline, on through the demo or only over the hooks | `add_text_overlay` (`look: "plain"`, white, bold), then `update_text_item` with `strokeWidth` and `strokeColor: "#000000"`. Set its `startTime` and `duration` to cover the hooks only when the demo has its own text there. |
| Small "AI" tag over the hooks | `add_text_overlay` with the default card look, text "AI", small `fontSize`, top corner, timed to the hooks |
| Second encode at about 4 Mbps so it looks re-uploaded | Not needed. Export with `get_export_configuration` and `export_video`; the platform recompresses anyway. |

## Placement

- Before placing text, look at `get_timeline_contact_sheet`. The caption sits in the lower middle (y about 62%), clear of the face and the hands. Keep 5% from every edge and leave the right side and the bottom free for platform buttons.
- Long lines: keep each line short (about 30 characters). Break lines yourself with a new line rather than letting the box run wide.
- The AI tag must not cover the face.

## Length

- `set_project_duration` to the demo's end. No blank tail.
- One hook plus demo: about 8 to 10 s. Compilation: about 15 to 20 s.

## Check after each step

`view_current_frame` at the first frame (must already be mid-reaction), the cut to the demo (must be a clean hard cut), and one frame with the caption on the demo. Saved state is not visual proof.
