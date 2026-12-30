# -*- coding: utf-8 -*-
# =============================================================================
# RTX : ตั้งค่าเรนเดอร์ 1080x1920 ด้วยการ์ดจอ (ใช้กับโน้ตบุ๊กผู้ใช้)
# =============================================================================
import os

import bpy


def enable_gpu():
    """เปิดการ์ดจอใน Preferences: OptiX > CUDA > HIP คืนชื่อการ์ด หรือ None ถ้าไม่พบ"""
    addon = bpy.context.preferences.addons.get("cycles")
    if not addon:
        return None
    prefs = addon.preferences
    for kind in ("OPTIX", "CUDA", "HIP"):
        try:
            prefs.compute_device_type = kind
            prefs.refresh_devices()
        except (TypeError, AttributeError):
            continue
        cards = [d for d in prefs.devices if d.type == kind]
        if cards:
            for d in prefs.devices:
                d.use = d.type == kind
            return "%s (%s)" % (cards[0].name, kind)
    return None


def setup_rtx(scene, clip):
    folder = os.path.join(os.path.expanduser("~"), "ThaiClips", clip)
    os.makedirs(folder, exist_ok=True)
    gpu, r, c = enable_gpu(), scene.render, scene.cycles
    r.engine = "CYCLES"
    c.device = "GPU" if gpu else "CPU"
    c.samples, c.adaptive_threshold = 32, .04
    c.use_denoising = True
    if gpu:
        for name in ("OPTIX", "OPENIMAGEDENOISE"):
            try:
                c.denoiser = name
                break
            except TypeError:
                continue
    r.resolution_x, r.resolution_y, r.resolution_percentage = 1080, 1920, 100
    scene.view_settings.exposure = CFG.EXPOSURE
    match_engine_look(scene)
    r.image_settings.file_format = "PNG"
    r.filepath = os.path.join(folder, "frame_")
    r.use_overwrite, r.use_placeholder = False, False
    text = ["การ์ดจอ: " + (gpu or "ไม่พบ จะใช้ CPU ซึ่งช้ามาก"), "ภาพจะอยู่ที่: " + folder, "F12 = ลองภาพเดียว   Ctrl+F12 = เรนเดอร์ทั้งคลิป"]
    print("\n".join(text))
    if not bpy.app.background:
        def draw(self, context):
            for t in text:
                self.layout.label(text=t)
        bpy.context.window_manager.popup_menu(draw, title="พร้อมแล้ว", icon="CHECKMARK")
        bpy.context.window.scene = scene
