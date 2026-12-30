# -*- coding: utf-8 -*-
# =============================================================================
# MAIN60 : สร้างคลิป 60 วินาที
# =============================================================================
import bpy

from boat_assembly.boat import boat_parts, build_boat
from boat_assembly.config import CFG
from boat_assembly.environment import build_environment
from boat_assembly.lighting import build_lighting
from boat_assembly.objects import begin_stage, ensure_scene, prune_stage, _TOUCHED
from boat_assembly.render import configure_render
from .cams import build_clip_cameras
from .details import STAGE60, build_details, paint_material
from .race import RACE, build_race
from .settings import CLIP
from .timeline import animate_paint, build_confetti, fast_assembly


def apply_paint():
    """กราบบนและทวน = แดงทอง ส่วนเปลือกที่เหลือโชว์เนื้อไม้"""
    red = paint_material("Plank", "PaintRed", (.55, .020, .018))
    gold = paint_material("Keel", "PaintGold", (.80, .42, .045))
    stem = red
    for ob, sp in boat_parts():
        n = ob.name
        if "Sheer" in n or "Stem" in n:
            ob.data.materials[0] = stem
        elif "Gunwale" in n or "SideLow" in n:
            ob.data.materials[0] = gold


def build_clip():
    scene = ensure_scene()
    build_boat()
    build_environment()
    build_lighting(scene)
    begin_stage()
    groups = build_details()
    prune_stage(STAGE60)
    apply_paint()
    fast_assembly(groups)
    animate_paint()
    begin_stage()
    build_race()
    build_confetti()
    # คู่แข่งบางชิ้นสร้างเอง ไม่ผ่าน ensure_object จึงบอกระบบไว้ไม่ให้ถูกลบ
    _TOUCHED.update(o.name for o in bpy.data.objects if o.name.startswith(CFG.PREFIX + "Rival_"))
    prune_stage(RACE)
    build_clip_cameras(scene)
    for me in [m for m in bpy.data.meshes if m.users == 0 and m.name.startswith(CFG.PREFIX)]:
        bpy.data.meshes.remove(me)
    configure_render(scene)
    scene.frame_end = CLIP.LAST
    if CLIP.FORMAT == "VERTICAL":
        scene.render.resolution_x, scene.render.resolution_y = 1080, 1920
    scene.render.use_motion_blur = False
    if scene.frame_current < 1:
        scene.frame_set(1)
    bpy.context.view_layer.update()
    return scene
