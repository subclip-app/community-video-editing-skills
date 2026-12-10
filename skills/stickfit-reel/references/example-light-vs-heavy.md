# Our test: "Light vs heavy." call by call

Run on 2026-12-10 with Blender 5.3 and the Blender MCP, the Subclip AI Editor over MCP, on an Apple M-series Mac. Total cost: 1 Subclip credit (one cloud render on the saver tier). No AI model.

## The study

Schoenfeld BJ, Peterson MD, Ogborn D, Contreras B, Sonmez GT. Effects of Low- vs. High-Load Resistance Training on Muscle Strength and Hypertrophy in Well-Trained Men. J Strength Cond Res. 2015;29(10):2954-63. doi:10.1519/JSC.0000000000000958, PMID 25853914.

We checked the abstract on PubMed before using any number: 18 trained men, 8 weeks, 3 sets of 7 exercises to failure 3 times a week, 25 to 35 reps (light) vs 8 to 12 reps (heavy). Quadriceps thickness +9.5% vs +9.3% (no significant difference: TIE), back squat 1RM +8.8% vs +19.6% (heavy significantly better: HEAVY WINS), bench press endurance at 50% 1RM +16.6% vs -1.2% (light better: LIGHT WINS).

## Plan

- 16 s, 30 fps, 1080x1920. Blue `#85D3FA` for light, orange `#F2742F` for heavy.
- Light: squat, depth 1, one small plate, tempo [0.26, 0, 0.26, 0.04]. Heavy: squat, depth 1, three fanned plates, tempo [1.0, 0.12, 0.88, 0.25].
- Headline "Light vs heavy." with "Which builds more muscle?" at 0.9 s, weeks from 2 s at 1 s each for 8 weeks, verdict "Same muscle." at 10.6 s, chips at 10.9, 11.8 and 12.8 s, source at 13.4 s, headline back at 15 s.

## Blender (Blender MCP)

1. `execute_blender_code`: version 5.3.0, empty default scene, numpy available.
2. Saved the stage code and plan in the scratch folder, ran it with `exec` and saved the .blend: 480 frames, 22 keyed objects, 38 objects, built in 1.6 s.
3. Viewport setup (camera view, Rendered, overlays off, full area). The first screenshot was black while shaders compiled; the second showed both figures in their cones.
4. Lowered the cone alpha (0.07 at the floor, 0.025 at the top) and the floor pools (alpha 0.035, radius 0.7 m) after the first look; the first values were brighter than the reference look.
5. Playback probe: 29.5 to 30 fps. The first probe did not play because the `temp_override` had no `screen`; with `screen` it played.

## Recording (Subclip recorder)

1. `recording_status`: idle. `list_app_windows`: the Blender window, on screen.
2. Scene fps set to 15 with Play Every Frame, stop-at-end timer registered.
3. `start_recording` with the window id, `clickEmphasis: "none"`, no camera or microphone. About 2 s later, playback started.
4. 480 frames played in 31.95 s (a steady 15 fps). `stop_recording` after the last frame held. Scene fps back to 30, .blend saved.
5. The take: 46.9 s, 2498x1534, motion from 6.49 s to 38.49 s.

## Subclip

1. `create_project` "Test-1210-stickfit-reel", vertical.
2. `import_recording_to_project` with `version: "raw"`.
3. `trim_media_item`: source 6.49 to 38.49 s, `playbackRate: 2`, timeline 0 to 16 s.
4. Framing: our first try with crops of about 0.34 left and right zoomed in four times (crops apply before cover scaling). Reset the crops; `sourceZoom: 1.05`, `focusY: 1`, cover, muted showed exactly the camera frame without the title bar.
5. `add_runtime_layer` HyperFrames, 1080x1920, full frame, 0 to 16 s. The first version was refused twice: `innerHTML` is not allowed, and a function argument named `parent` reads as host access. The version in `overlay-layer.md` passed.
6. `get_timeline_contact_sheet` at the headline, weeks 1, 4 and 8, the verdict, each line and the outro: everything in place, nothing on the figures.
7. `search_public_audio` "calm hip hop beat loop" on Freesound: "Hip Hop 05" by tyops, CC BY 4.0. Imported at volume 0.8, cut to 16 s with a 0.8 s fade out. Peak -1.8 dB in the export.
8. `set_project_duration` 16 s (the raw take had made the project 46.85 s long).
9. `export_video` to the cloud, saver tier, 1080p: 1 credit, about 4 minutes.

## What we would change next time

- Start playback only after checking `is_animation_playing`; poll `frame_current` rather than guessing the wait.
- The window capture adds compression softness to the thin outlines. A larger Blender window (or a 9:16 window) gives the camera frame more pixels.
- A tick on each week and a pop on each chip would make the reel feel closer to the reference account.
