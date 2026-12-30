# -*- coding: utf-8 -*-
# =============================================================================
# 2) OBJECT GENERATOR : สร้าง/ใช้ซ้ำ object, collection, scene อย่างปลอดภัย
#    แตะเฉพาะสิ่งที่มี tag ของโปรเจกต์นี้ ไม่ลบงานอื่นของผู้ใช้
# =============================================================================
import bpy

from .config import CFG

TAG = "bap01_stage"
_TOUCHED = set()


def ensure_scene():
    """ใช้ scene แยกของตัวเอง ไม่ยุ่งกับ scene ที่ผู้ใช้เปิดอยู่"""
    sc = bpy.data.scenes.get(CFG.SCENE) or bpy.data.scenes.new(CFG.SCENE)
    if bpy.context.window:
        bpy.context.window.scene = sc
    return sc


def ensure_collection(name, parent=None):
    full = CFG.PREFIX + name
    col = bpy.data.collections.get(full) or bpy.data.collections.new(full)
    owner = parent or bpy.data.scenes[CFG.SCENE].collection
    if col.name not in owner.children:
        owner.children.link(col)
    return col


def ensure_object(name, data, col, stage, material=None):
    """ถ้ามี object ชื่อนี้แล้วให้เปลี่ยนเฉพาะ data แทนการสร้างซ้ำ"""
    full = CFG.PREFIX + name
    ob = bpy.data.objects.get(full)
    if ob is not None and (ob.data is None) != (data is None):
        bpy.data.objects.remove(ob)
        ob = None
    if ob is None:
        ob = bpy.data.objects.new(full, data)
    else:
        old = ob.data
        ob.animation_data_clear()
        if old is not data:
            ob.data = data
            free_data(old)
    if ob.name not in col.objects:
        col.objects.link(ob)
    ob[TAG] = stage
    _TOUCHED.add(ob.name)
    if material and hasattr(data, "materials"):
        if len(data.materials) == 0:
            data.materials.append(material)
        else:
            data.materials[0] = material
    return ob


def free_data(data):
    if data is not None and data.users == 0:
        bpy.data.batch_remove([data])


def begin_stage():
    _TOUCHED.clear()


def prune_stage(stage):
    """ลบของเก่าที่ stage นี้ไม่ได้สร้างแล้ว (เช่น ลดจำนวนกง)"""
    for ob in [o for o in bpy.data.objects
               if o.get(TAG) == stage and o.name not in _TOUCHED]:
        data = ob.data
        bpy.data.objects.remove(ob)
        free_data(data)


def action_fcurves(id_data):
    """อ่าน F-Curve ให้ได้ทั้ง Blender 4.x และ 5.x (slotted action)"""
    ad = id_data.animation_data
    if not ad or not ad.action:
        return []
    act = ad.action
    if hasattr(act, "fcurves"):
        return list(act.fcurves)
    return [fc for ly in act.layers for st in ly.strips
            for bag in st.channelbags for fc in bag.fcurves]


def set_interpolation(id_data, mode):
    for fc in action_fcurves(id_data):
        for kp in fc.keyframe_points:
            kp.interpolation = mode
