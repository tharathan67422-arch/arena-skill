# -*- coding: utf-8 -*-
# =============================================================================
# 12) EXPORT : ภาพนิ่งตรวจงาน, เรนเดอร์รายช็อต, บันทึก .blend
#    เรียกเองจาก Python Console เมื่อต้องการ (ไม่ทำงานอัตโนมัติ)
# =============================================================================
import os

import bpy

from .config import CFG

REVIEW_FRAMES = (12, 80, 122, 160, 218, 240, 278, 312, 360)


def render_stills(scene, folder, frames=REVIEW_FRAMES):
    """เรนเดอร์ภาพนิ่งจุดสำคัญ เพื่อส่งให้ตรวจก่อนเรนเดอร์เต็ม"""
    old = scene.render.filepath
    for f in frames:
        scene.frame_set(f)
        scene.render.filepath = os.path.join(folder, "review_%04d.png" % f)
        bpy.ops.render.render(write_still=True, scene=scene.name)
    scene.render.filepath = old


def render_range(scene, first, last):
    """เรนเดอร์ image sequence เฉพาะช่วงเฟรม"""
    scene.frame_start, scene.frame_end = first, last
    bpy.ops.render.render(animation=True, scene=scene.name)
    scene.frame_start, scene.frame_end = CFG.FRAME_START, CFG.FRAME_END


def render_shot(scene, name):
    """เช่น render_shot(scene, "S03_MacroJoint")"""
    first, last = next((a, b) for n, a, b in CFG.SHOTS if n == name)
    render_range(scene, first, last)


def save_blend(path):
    bpy.ops.wm.save_as_mainfile(filepath=path)
