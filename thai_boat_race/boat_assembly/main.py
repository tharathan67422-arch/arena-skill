# -*- coding: utf-8 -*-
# =============================================================================
# 13) MAIN : เรียกแต่ละ stage ตาม CFG.STAGES
# =============================================================================
import bpy

from .animation import build_animation
from .boat import boat_parts, build_boat
from .camera import build_cameras
from .config import CFG
from .environment import build_environment
from .lighting import build_lighting
from .objects import ensure_scene
from .render import configure_render
from .validation import validate


def build(stages=None):
    stages = tuple(stages or CFG.STAGES)
    scene = ensure_scene()
    if "boat" not in stages and not boat_parts():
        raise RuntimeError("ยังไม่มีชิ้นส่วนเรือในไฟล์นี้ ให้รันครบทุก STAGES ก่อนหนึ่งครั้ง")
    if "boat" in stages:
        build_boat()
    if "environment" in stages:
        build_environment()
    if "lighting" in stages:
        build_lighting(scene)
    if "animation" in stages or "boat" in stages:   # สร้างเรือใหม่ต้องผูก driver ใหม่เสมอ
        build_animation()
    if "camera" in stages:
        build_cameras(scene)
    if "render" in stages:
        configure_render(scene)
    if scene.frame_current < CFG.FRAME_START:
        scene.frame_set(CFG.FRAME_START)
    bpy.context.view_layer.update()
    return scene
