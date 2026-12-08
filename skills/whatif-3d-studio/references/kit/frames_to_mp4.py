"""frames_to_mp4.py: STORY/frames/*.jpg -> STORY/render.mp4 (silent H.264), inside Blender, no other tools.

Added for the Subclip adaptation (the same helper as in the stickman-whatif-studio adaptation, with a frames folder
option). The original kit's sound.py and finish.py mixed the voice, the music and the sound effects and burned in the
captions with ffmpeg; here Subclip does the voice, captions, sound and final export, so this only turns the rendered
frames into one silent clip that import_external_media can bring into the project.

    BLENDER -b --factory-startup --python kit/frames_to_mp4.py -- STORY                      frames/ -> render.mp4
    BLENDER -b --factory-startup --python kit/frames_to_mp4.py -- STORY preview_frames       the half-size preview"""
import glob, os, sys
import bpy

argv = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
if not argv:
    sys.exit(__doc__)
story = os.path.abspath(argv[0])
folder = argv[1] if len(argv) > 1 else "frames"
out = os.path.join(story, "render.mp4" if folder == "frames" else f"render_{folder}.mp4")
frames = sorted(glob.glob(os.path.join(story, folder, "*.jpg")))
if not frames:
    sys.exit("no frames in " + os.path.join(story, folder))
img = bpy.data.images.load(frames[0]); w, h = img.size
sc = bpy.context.scene
sc.render.fps = 30
sc.render.resolution_x, sc.render.resolution_y, sc.render.resolution_percentage = w + w % 2, h + h % 2, 100
ed = sc.sequence_editor_create()
coll = ed.strips if hasattr(ed, "strips") else ed.sequences   # Blender 4.4+ calls them strips
strip = coll.new_image("frames", frames[0], 1, 1)
for f in frames[1:]:
    strip.elements.append(os.path.basename(f))
sc.frame_start, sc.frame_end = 1, len(frames)
r = sc.render
if hasattr(r.image_settings, "media_type"): r.image_settings.media_type = "VIDEO"   # Blender 5
r.image_settings.file_format = "FFMPEG"
r.ffmpeg.format = "MPEG4"
r.ffmpeg.codec = "H264"
r.ffmpeg.constant_rate_factor = "HIGH"
r.ffmpeg.audio_codec = "NONE"
r.filepath = out
r.use_file_extension = False
bpy.ops.render.render(animation=True)
print(f"MP4 DONE: {len(frames)} frames, {w}x{h}, {len(frames) / 30:.2f} s -> {out}")
sys.stdout.flush()
os._exit(0)
