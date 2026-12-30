# -*- coding: utf-8 -*-
# =============================================================================
# SNAP ENGINE : ระบบประกอบแบบ "ปั๊บ" ใช้กับของอะไรก็ได้ (เรือ บ้าน รถ)
#    snap(object, เฟรมที่เข้าที่, วัสดุ, ทิศที่พุ่งมา) แล้วระบบจด event เสียงให้เอง
#    วัสดุ: "wood" "metal" "concrete" "cloth" "glass"
# =============================================================================
import json
import math

from mathutils import Euler, Quaternion, Vector

from .settings import CLIP

EVENTS = []         # (เฟรม, ชนิดเสียง, น้ำหนัก 0-1)


def sound(frame, kind, weight=0.5):
    EVENTS.append((round(float(frame), 2), kind, round(float(weight), 3)))


def save_events(path):
    with open(path, "w", encoding="utf-8") as fh:
        json.dump(sorted(EVENTS), fh)


def key(ob, frame, loc=None, rot=None, scale=None):
    if loc is not None:
        ob.location = loc
        ob.keyframe_insert("location", frame=frame)
    if rot is not None:
        ob.rotation_quaternion = rot
        ob.keyframe_insert("rotation_quaternion", frame=frame)
    if scale is not None:
        ob.scale = (scale,) * 3
        ob.keyframe_insert("scale", frame=frame)


def snap(ob, land, material, weight=0.5, off=(0, 0, 1), turn=(0, 0, 0), fly=None,
         bend=None, spin=0.0, vanish=None, silent=False):
    """พุ่งจาก off เข้าตำแหน่งปัจจุบัน แล้วสะท้อนสั้นๆ 5 เฟรม
    bend = shape key ที่ดัดตามตอนกระแทก, spin = จำนวนรอบขันน็อต, vanish = เฟรมที่หายไป"""
    fly = fly or CLIP.FLY
    ob.animation_data_clear()
    ob.rotation_mode = "QUATERNION"
    F, off = ob.location.copy(), Vector(off)
    qF = ob.rotation_quaternion.copy()
    qA = Euler(turn).to_quaternion() @ qF
    axis = off.normalized() if off.length else Vector((0, 0, 1))
    key(ob, land - fly - 1, scale=0.0)
    for i in range(fly + 1):
        t = i / fly
        k = t ** 2.1                                # เร่งเข้าหา แล้วกระแทกหยุดทันที
        q = qA.slerp(qF, min(1, t * 1.25) ** 1.4)
        if spin:
            q = Quaternion(axis, spin * 2 * math.pi * (1 - t)) @ q
        key(ob, land - fly + i, F + off * (1 - k), q, min(1.0, 0.35 + t * 2.2))
    for i, a in enumerate((1.0, -0.45, 0.2, 0.0)):  # เด้งสั้น
        key(ob, land + 1 + i, F + axis * CLIP.SHAKE * a * min(1, weight * 1.6))
    if bend is not None:
        bend.id_data.animation_data_clear()
        for f, v in ((land - fly, 1.0), (land - 2, 1.0), (land + 1, .35), (land + 3, -.06), (land + 5, 0.0)):
            bend.value = max(v, 0)
            bend.keyframe_insert("value", frame=f)
    if vanish:
        key(ob, vanish - 1, scale=1.0)
        key(ob, vanish, scale=0.0)
    if not silent:
        sound(land, material, weight)
