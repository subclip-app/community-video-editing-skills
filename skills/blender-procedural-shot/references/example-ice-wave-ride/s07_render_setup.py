"""Stage 7: render setup. Spec values are 1920x1080 / 48 samples; this run renders at 50 % and a lower
sample count, set by the env vars RES_PCT and SAMPLES at build time."""
import os
import bpy


def build():
    sc = bpy.context.scene
    r = sc.render
    r.engine = "CYCLES"
    r.resolution_x, r.resolution_y = 1920, 1080
    r.resolution_percentage = int(os.environ.get("RES_PCT", "50"))
    r.fps = 24
    sc.frame_start, sc.frame_end = 1, 720
    cy = sc.cycles
    cy.device = "GPU"
    cy.samples = int(os.environ.get("SAMPLES", "20"))
    cy.use_adaptive_sampling = True
    cy.adaptive_threshold = 0.03
    cy.use_denoising = True
    cy.denoiser = "OPENIMAGEDENOISE"
    try:
        cy.denoising_use_gpu = True
    except AttributeError:
        pass
    cy.max_bounces = 10
    cy.diffuse_bounces = 2
    cy.glossy_bounces = 3
    cy.transmission_bounces = 8
    cy.transparent_max_bounces = 8
    cy.volume_bounces = 0
    cy.caustics_reflective = False
    cy.caustics_refractive = False
    cy.sample_clamp_indirect = 6.0
    cy.blur_glossy = 1.0
    r.use_motion_blur = True
    r.motion_blur_shutter = 0.5          # 180-degree shutter
    r.use_persistent_data = True
    sc.view_settings.view_transform = "AgX"
    for name in ("AgX - Punchy", "Punchy"):
        try:
            sc.view_settings.look = name
            break
        except TypeError:
            continue
    sc.view_settings.exposure = 0.3
    r.image_settings.file_format = "PNG"
    r.image_settings.color_depth = "8"
    r.filepath = "//frames/f_"
    return {"look": sc.view_settings.look, "samples": cy.samples, "res": (r.resolution_x * r.resolution_percentage // 100,
                                                                           r.resolution_y * r.resolution_percentage // 100)}
