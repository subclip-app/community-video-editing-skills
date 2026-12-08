"""Render the procedural sky (world only) as a 4096x2048 equirectangular panorama, AgX Punchy, PNG.
Usage: Blender -b work.blend -P sky_pano.py"""
import bpy, os, math, time, json
HERE = os.path.dirname(os.path.abspath(__file__))
t0 = time.time()
prefs = bpy.context.preferences.addons["cycles"].preferences
prefs.compute_device_type = "METAL"
prefs.get_devices()
for d in prefs.devices:
    d.use = True
sc = bpy.context.scene
for o in sc.objects:
    o.hide_render = True
cd = bpy.data.cameras.new("Pano")
cd.type = "PANO"
try:
    cd.panorama_type = "EQUIRECTANGULAR"
except AttributeError:
    cd.cycles.panorama_type = "EQUIRECTANGULAR"
cam = bpy.data.objects.new("Pano", cd)
sc.collection.objects.link(cam)
cam.location = (0, 0, 2)
cam.rotation_euler = (math.pi / 2, 0, 0)  # looking along +Y at the image centre
sc.camera = cam
sc.render.resolution_x, sc.render.resolution_y, sc.render.resolution_percentage = 4096, 2048, 100
sc.cycles.device = "GPU"
sc.cycles.samples = 32
sc.render.use_motion_blur = False
sc.render.image_settings.file_format = "PNG"
sc.render.image_settings.color_depth = "8"
sc.render.filepath = os.path.join(HERE, "sky_panorama_4096x2048.png")
bpy.ops.render.render(write_still=True)
json.dump({"sky_panorama_sec": round(time.time() - t0, 1)}, open(os.path.join(HERE, "timing_sky.json"), "w"))
print("SKY_DONE", round(time.time() - t0, 1), flush=True)
