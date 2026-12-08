"""Bake every chunk of prepped.blend (Cycles GPU). Writes bake/<name>.exr (linear) and bake/<name>_disp.png
(AgX Punchy display-referred, exactly the render's view transform). Skips chunks already baked.
Usage: Blender -b prepped.blend -P bake.py -- [--only A,B] [--samples N]"""
import bpy, sys, os, json, time
HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "bake")
os.makedirs(OUT, exist_ok=True)
argv = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
only = set(argv[argv.index("--only") + 1].split(",")) if "--only" in argv else None
samples = int(argv[argv.index("--samples") + 1]) if "--samples" in argv else 128
force = "--force" in argv

prefs = bpy.context.preferences.addons["cycles"].preferences
prefs.compute_device_type = "METAL"
prefs.get_devices()
for d in prefs.devices:
    d.use = True
sc = bpy.context.scene
sc.render.engine = "CYCLES"
sc.cycles.device = "GPU"
sc.cycles.samples = samples
sc.cycles.use_denoising = False
sc.render.use_motion_blur = False
bk = sc.render.bake
bk.margin = 8
bk.margin_type = "EXTEND"
bk.use_clear = True
bk.target = "IMAGE_TEXTURES"
sc.render.image_settings.file_format = "PNG"
sc.render.image_settings.color_depth = "8"
sc.render.image_settings.color_mode = "RGB"

chunks = json.load(open(os.path.join(HERE, "chunks.json")))
cam = bpy.data.objects["FPV"]
sc.camera = cam
dynamic = [o for o in sc.objects if any(c.name in ("Bike", "Rider") for c in o.users_collection)]
for o in dynamic:
    o.hide_render = True
for o in bpy.data.collections["Baked"].objects:
    if o.name.startswith("SEA_"):
        o.visible_shadow = False
scenery = [o for o in bpy.data.collections["Baked"].objects if o.name not in ("SkyDome", "SeaDisc")]
timing_path = os.path.join(HERE, "timing_bake.json")
timing = json.load(open(timing_path)) if os.path.exists(timing_path) else {}

for ch in chunks:
    name = ch["name"]
    if only and name not in only:
        continue
    exr = os.path.join(OUT, name + ".exr")
    if os.path.exists(exr) and not force:
        continue
    ob = bpy.data.objects[name]
    img = bpy.data.images["BK_" + name]
    sc.frame_set(ch["frame"])
    btype = "COMBINED"
    restore = []
    if ch["group"] == "SKY":
        btype = "EMIT"
        ob.hide_render = False
        restore.append((ob, True))
        bk.view_from = "ABOVE_SURFACE"
    elif ch["group"] == "SEADISC":
        ob.hide_render = False
        restore.append((ob, True))
        p = cam.matrix_world.translation
        ob.location.x, ob.location.y = p.x, p.y
        for o in scenery:
            if not o.hide_render:
                o.hide_render = True
                restore.append((o, False))
        bk.view_from = "ACTIVE_CAMERA"
    else:
        bk.view_from = "ACTIVE_CAMERA"
    bpy.ops.object.select_all(action="DESELECT")
    ob.select_set(True)
    bpy.context.view_layer.objects.active = ob
    t0 = time.time()
    bpy.ops.object.bake(type=btype, margin=8, use_clear=True)
    dt = round(time.time() - t0, 1)
    img.filepath_raw = exr
    img.file_format = "OPEN_EXR"
    img.save()
    img.save_render(os.path.join(OUT, name + "_disp.png"), scene=sc)
    for o, v in restore:
        o.hide_render = v
    timing[name] = {"sec": dt, "res": ch["res"], "samples": samples, "faces": ch["faces"], "frame": ch["frame"]}
    json.dump(timing, open(timing_path, "w"), indent=1)
    print("BAKED", name, dt, "s", flush=True)
print("BAKE_DONE", flush=True)
