# -*- coding: utf-8 -*-
# =============================================================================
# 10) RENDER CONFIGURATION : Preview (Eevee) / Final (Cycles)
# =============================================================================
import bpy

from .config import CFG, is_preview


def pick_engine():
    want = CFG.ENGINE.upper()
    if want == "AUTO":
        want = "EEVEE" if is_preview() else "CYCLES"
    return want


def set_engine(scene, want):
    if want == "CYCLES":
        scene.render.engine = "CYCLES"
        return
    # ชื่อ Eevee: 4.2-4.5 = BLENDER_EEVEE_NEXT, 5.x = BLENDER_EEVEE
    for ident in ("BLENDER_EEVEE_NEXT", "BLENDER_EEVEE"):
        try:
            scene.render.engine = ident
            return
        except TypeError:
            continue


def set_if(owner, **values):
    """ตั้งค่าเฉพาะ property ที่มีจริงใน Blender เวอร์ชันนั้น"""
    for key, val in values.items():
        if hasattr(owner, key):
            setattr(owner, key, val)


def match_engine_look(scene):
    """ชดเชยความต่างของ Eevee กับ Cycles (แสงฟ้า / หมอก / exposure)"""
    ee = pick_engine() == "EEVEE"
    if scene.world:
        for nd in scene.world.node_tree.nodes:
            if nd.type == "BACKGROUND":
                nd.inputs["Strength"].default_value = CFG.SKY_STRENGTH * (CFG.EEVEE_SKY if ee else 1)
    haze = bpy.data.materials.get(CFG.PREFIX + "Haze")
    if haze:
        for nd in haze.node_tree.nodes:
            if nd.type == "VOLUME_SCATTER":
                nd.inputs["Density"].default_value = CFG.HAZE_DENSITY * (CFG.EEVEE_HAZE if ee else 1)
    if ee:
        scene.view_settings.exposure = CFG.EXPOSURE + CFG.EEVEE_EXPOSURE


def configure_render(scene):
    w, h, pct, samples = CFG.QUALITY["PREVIEW" if is_preview() else "FINAL"]
    r = scene.render
    r.resolution_x, r.resolution_y, r.resolution_percentage = w, h, pct
    r.fps, r.fps_base = CFG.FPS, 1.0
    scene.frame_start, scene.frame_end = CFG.FRAME_START, CFG.FRAME_END
    set_engine(scene, pick_engine())
    set_if(scene.eevee, taa_render_samples=samples if is_preview() else 96, taa_samples=8,
           use_raytracing=True, use_shadows=True, shadow_ray_count=1, shadow_step_count=6,
           volumetric_tile_size="8" if is_preview() else "4", volumetric_samples=48,
           volumetric_end=40.0, use_volumetric_shadows=True, volumetric_shadow_samples=12)
    set_if(scene.cycles, samples=samples, use_adaptive_sampling=True,
           adaptive_threshold=0.05 if is_preview() else 0.015, use_denoising=True,
           max_bounces=4 if is_preview() else 8, diffuse_bounces=2 if is_preview() else 4,
           glossy_bounces=2, volume_bounces=0, use_light_tree=False, transparent_max_bounces=4,
           sample_clamp_indirect=4.0, caustics_reflective=False, caustics_refractive=False)
    r.use_motion_blur = not is_preview()        # Final เท่านั้น ประหยัดเวลา preview
    r.motion_blur_shutter = 0.4
    r.use_persistent_data = True
    v = scene.view_settings
    v.view_transform = "AgX"
    try:
        v.look = "AgX - Medium High Contrast"
    except TypeError:
        pass
    v.exposure = CFG.EXPOSURE
    match_engine_look(scene)
    # Image Sequence: หยุดกลางคันแล้วเรนเดอร์ต่อได้
    r.image_settings.file_format = "PNG"
    r.filepath = CFG.OUTPUT_DIR + ("preview" if is_preview() else "final") + "/frame_"
    r.use_overwrite, r.use_placeholder = False, True
