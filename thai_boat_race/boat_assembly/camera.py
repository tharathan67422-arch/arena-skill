# -*- coding: utf-8 -*-
# =============================================================================
# 9) CAMERA GENERATOR : 1 กล้องต่อ 1 คัต ผูกกับ timeline marker
#    แต่ละช็อตเป็นฟังก์ชัน f(เฟรม) -> dict(pos, aim, focus, lens, fstop, up)
#    แก้ช็อตเดียว: แก้ฟังก์ชันนั้นแล้วรันด้วย STAGES = ("camera",)
# =============================================================================
import math

import bpy
from mathutils import Matrix, Vector

from .animation import ease, part_pose
from .boat import boat_parts, hero_rib_index, rib_stations
from .config import CFG
from .geometry import hull_gunwale_z, hull_keel_z, hull_x
from .objects import begin_stage, ensure_collection, ensure_object, prune_stage


def find_part(token):
    return next(sp for ob, sp in boat_parts() if token in ob.name)


def smooth_part_pos(spec, f, width=9):
    """ตำแหน่งชิ้นไม้แบบหน่วงนุ่ม ให้กล้องตามแบบคนถือ ไม่ล็อกแข็ง"""
    acc, tot = Vector(), 0.0
    for d in range(-width, width + 1, 3):
        w = math.exp(-(d / width) ** 2)
        acc += part_pose(spec, f + d)[0] * w
        tot += w
    return acc / tot


def shot_s01(f, a, b):
    """Macro ลายไม้บนกระดูกงู -> ถอยกล้องต่อเนื่องจนเห็นทุกชิ้นลอยแยก"""
    keel = part_pose(find_part("Keel"), f)[0]       # เกาะกระดูกงูตลอดช่วงต้น
    spot = keel + Vector((0.16 + 0.0011 * min(f, 70), -0.012, 0.0))
    k = ease((f - CFG.MACRO_HOLD) / (b - CFG.MACRO_HOLD + 4), 1.3, 1.9)
    d0, d1 = 0.23, 7.7
    d = d0 * (d1 / d0) ** k                      # ถอยแบบ exponential: ขนาดภาพเปลี่ยนสม่ำเสมอ
    v0, v1 = Vector((-.62, -.60, .50)).normalized(), Vector((.07, -.93, .23)).normalized()
    v = v0.lerp(v1, min(1, k * 1.15)).normalized()
    aim = spot.lerp(Vector((0.15, 0.15, 1.25)), min(1, k ** 2.2))
    lens = 60 + (23 - 60) * k ** 1.2
    pos = aim + v * d
    return dict(pos=pos, aim=aim, focus=(spot - pos).length, lens=lens, fstop=9 + (4 - 9) * k)


def shot_s02(f, a, b):
    """Tracking ตามทวนหัวที่หมุนแล้วเลื่อนเข้าปากฉลาม"""
    p = smooth_part_pos(find_part("BowStem"), f)
    k = ease((f - a) / (b - a), 1.0, 1.4)
    pos = p + Vector((1.75, -3.35, .55)).lerp(Vector((.30, -3.0, .50)), k)
    aim = p.lerp(Vector((hull_x(.80), 0, CFG.BOAT_Z + hull_keel_z(.80))), .45 * k) + Vector((-.15, 0, .16))
    return dict(pos=pos, aim=aim, focus=(p - pos).length, lens=32 + 5 * k, fstop=2.8)


def shot_s03(f, a, b):
    """Macro รอยต่อ: กงลงร่องบากพอดี แล้วสลักไม้ถูกตอกตาม"""
    s = rib_stations()[hero_rib_index()]
    j = Vector((hull_x(s), 0, CFG.BOAT_Z + hull_keel_z(s) + .012))
    k = ease((f - a) / (b - a), 1.0, 1.0)
    pos = j + Vector((-.44, -.50, .25)).lerp(Vector((-.31, -.42, .22)), k)
    return dict(pos=pos, aim=j + Vector((0, 0, .035 - .02 * k)), focus=(j - pos).length - .03,
                lens=50, fstop=7.0)


def shot_s04(f, a, b):
    """Top-down: แผ่นไม้สองข้างเลื่อนเข้าโอบกงพร้อมกัน"""
    k = ease((f - a) / (b - a), .8, 1.0)
    x = -.75 + 1.5 * k
    pos = Vector((x, -.1, 5.05 - .25 * k))
    return dict(pos=pos, aim=Vector((x, -.02, .9)), focus=4.1, lens=22, fstop=5.6,
                up=Vector((.035 - .07 * k, 1, 0)))


def shot_s05(f, a, b):
    """Final Reveal: ต่ำใกล้หัวเรือแล้วยกกล้องถอยจนเห็นทั้งลำ ก่อนค้างนิ่ง"""
    k = ease((f - a) / (b - a - 8), 1.0, 1.9)
    pos = Vector((6.35, -1.75, .85)).lerp(Vector((6.45, -3.95, 1.55)), k)
    aim = Vector((3.4, 0, 1.25)).lerp(Vector((1.62, 0, 1.24)), k)
    return dict(pos=pos, aim=aim, focus=(Vector((3.9 - 1.6 * k, 0, 1.2)) - pos).length,
                lens=30 - 5 * k, fstop=3.2 + 1.2 * k)


SHOT_FUNCS = {"S01_MacroPullout": shot_s01, "S02_TrackBow": shot_s02, "S03_MacroJoint": shot_s03,
              "S04_TopDown": shot_s04, "S05_FinalReveal": shot_s05}


def look_matrix(pos, aim, up):
    z = (pos - aim).normalized()
    x = up.cross(z).normalized()
    return Matrix((x, z.cross(x), z)).transposed()


def bake_camera(name, a, b, col):
    full = CFG.PREFIX + "Cam_" + name
    data = bpy.data.cameras.get(full) or bpy.data.cameras.new(full)
    data.animation_data_clear()
    ob = ensure_object("Cam_" + name, data, col, "camera")
    ob.rotation_mode = "QUATERNION"
    data.sensor_width, data.clip_start, data.clip_end = 36.0, 0.01, 600.0
    data.dof.use_dof = True
    data.dof.aperture_blades = 7
    prev = None
    for f in range(a, b + 1):
        r = SHOT_FUNCS[name](f, a, b)
        q = look_matrix(r["pos"], r["aim"], r.get("up", Vector((0, 0, 1)))).to_quaternion()
        if prev and prev.dot(q) < 0:
            q.negate()
        prev = q.copy()
        ob.location, ob.rotation_quaternion = r["pos"], q
        data.lens, data.dof.focus_distance, data.dof.aperture_fstop = r["lens"], r["focus"], r["fstop"]
        for idb, path in ((ob, "location"), (ob, "rotation_quaternion"), (data, "lens"),
                          (data, "dof.focus_distance"), (data, "dof.aperture_fstop")):
            idb.keyframe_insert(path, frame=f)
    return ob


def build_cameras(scene):
    begin_stage()
    col = ensure_collection("Cameras")
    names = {s[0] for s in CFG.SHOTS}
    for m in [m for m in scene.timeline_markers if m.name in names]:
        scene.timeline_markers.remove(m)
    for name, a, b in CFG.SHOTS:
        ob = bake_camera(name, a, b, col)
        scene.timeline_markers.new(name, frame=a).camera = ob
        if a == CFG.FRAME_START:
            scene.camera = ob
    prune_stage("camera")
