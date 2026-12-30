# -*- coding: utf-8 -*-
# =============================================================================
# 8) ANIMATION GENERATOR : ระบบ Assembly Progress 0.0 - 1.0
#    ทุกชิ้นถูกขับด้วย driver จาก property เดียว: BAP_AssemblyController["assembly_progress"]
#    เส้นโค้งการเคลื่อนที่อยู่ใน F-Curve ของ driver จึงไม่ต้องใช้ Python ตอนเล่น
#    และเลื่อนค่า 0-1 ด้วยมือเพื่อดูสถานะประกอบใดก็ได้
# =============================================================================
import math

import numpy as np
from mathutils import Quaternion, Vector

from .boat import boat_parts
from .config import CFG
from .objects import begin_stage, ensure_collection, ensure_object, prune_stage, set_interpolation

_EASE = {}


def ease(t, a=None, b=None):
    """เร่งสั้น ชะลอยาว ความเร็วเป็นศูนย์ทั้งต้นและปลาย (Beta CDF)"""
    a = CFG.EASE_IN if a is None else a
    b = CFG.EASE_OUT if b is None else b
    if (a, b) not in _EASE:
        x = np.linspace(0, 1, 513)
        c = np.concatenate([[0], np.cumsum(((x[1:] + x[:-1]) / 2) ** a * (1 - (x[1:] + x[:-1]) / 2) ** b)])
        _EASE[(a, b)] = (x, c / c[-1])
    x, c = _EASE[(a, b)]
    return float(np.interp(min(max(t, 0), 1), x, c))


def frame_to_progress(f):
    return (f - CFG.ASSEMBLY_START) / (CFG.ASSEMBLY_END - CFG.ASSEMBLY_START)


def part_pose(spec, f):
    """ท่าของชิ้นไม้ ณ เฟรม f -> (location, quaternion, flat 0-1)"""
    lift, go, dock = spec["times"]
    R, E, A, F = (Vector(v) for v in (spec["rest"][0], spec["exploded"][0], spec["approach"], spec["final"]))
    qR, qE = Quaternion(spec["rest"][1]), Quaternion(spec["exploded"][1])
    if qR.dot(qE) < 0:
        qE.negate()
    qF = Quaternion()
    if qE.dot(qF) < 0:
        qF.negate()
    # ช่วงที่ 1: ลอยแยกออกจากกอง
    dur = min(80.0, max(go - lift, 26.0))
    k = ease((f - lift) / dur, 1.0, 1.3)
    loc, rot = R.lerp(E, k), qR.slerp(qE, ease((f - lift - 4) / dur, 1.6, 1.8))
    # ลอยนิ่งๆ แบบมีลมหายใจ (จางหายก่อนเข้าที่)
    env = k * (1 - ease((f - go) / max(dock - go, 1) * 1.6, 1.2, 1.2))
    ph = spec["order"] * 1.7
    loc = loc + Vector((0, 0.014 * math.sin(f / 19 + ph), 0.022 * math.sin(f / 15 + ph))) * env
    # ช่วงที่ 2: หมุนจัดทิศ แล้วเลื่อนตรงเข้าที่ (Bezier ที่ปลายเส้นขนานแนวประกอบ)
    if f > go:
        t = (f - go) / (dock - go)
        if spec["ease"] == "TAP":
            # สลัก: จ่อปากรู แล้วตอก 4 จังหวะ
            steps = ((.52, .30), (.68, .16), (.84, .06), (1.01, 0))
            m = ease(t / .42, 1.5, 1.8)
            near = F + (A - F) * .42
            loc = loc.lerp(near, m)
            depth = .42
            for at, rem in steps:
                if t > at - .035:
                    depth = rem + (depth - rem) * (1 - min(1, (t - at + .035) / .035)) if t < at else rem
            if t >= .42:
                loc = F + (A - F) * (0 if t >= 1 else depth)
            rot = rot.slerp(qF, ease(t / .40, 1.4, 1.6))
        else:
            s = ease(t)
            b0, b1, b2, b3 = (1 - s) ** 3, 3 * s * (1 - s) ** 2, 3 * s * s * (1 - s), s ** 3
            P1 = E.lerp(A, .35) + Vector((0, 0, .10))
            loc = loc * b0 + P1 * b1 + A * b2 + F * b3
            rot = rot.slerp(qF, ease(t / .66, 1.5, 1.7))     # หมุนเสร็จก่อนถึง 1/3 ของเวลา
    # การดัดไม้: เริ่มโอบเมื่อใกล้แตะกง และสนิทพร้อมจังหวะสุดท้าย
    flat = 0.0
    if spec["flat"]:
        flat = 1.0 - ease((f - (dock - .55 * (dock - go))) / (.55 * (dock - go)), 1.3, 1.5)
    return loc, rot, flat


def add_progress_driver(target, path, index, ctrl, xs, ys):
    """driver ที่ใช้คีย์เฟรมของตัวเองเป็นตารางแปลง progress -> ค่า"""
    fc = target.driver_add(path, index) if index >= 0 else target.driver_add(path)
    for m in list(fc.modifiers):
        fc.modifiers.remove(m)
    d = fc.driver
    d.type = "AVERAGE"
    var = d.variables.new()
    var.name = "p"
    var.targets[0].id = ctrl
    var.targets[0].data_path = '["assembly_progress"]'
    kps = fc.keyframe_points
    while len(kps):
        kps.remove(kps[0], fast=True)
    kps.add(len(xs))
    kps.foreach_set("co", np.column_stack([xs, ys]).astype(np.float32).ravel())
    for kp in kps:
        kp.interpolation = "LINEAR"
    fc.extrapolation = "CONSTANT"
    fc.update()


def build_controller():
    ctrl = ensure_object("AssemblyController", None, ensure_collection("Rig"), "animation")
    ctrl.empty_display_type, ctrl.empty_display_size = "CIRCLE", 0.6
    ctrl["assembly_progress"] = 0.0
    ctrl.id_properties_ui("assembly_progress").update(min=0.0, max=1.0, soft_min=0.0, soft_max=1.0,
                                                      description="0 = ยังไม่ประกอบ, 1 = เสร็จ")
    for f, v in ((CFG.ASSEMBLY_START, 0.0), (CFG.ASSEMBLY_END, 1.0)):
        ctrl["assembly_progress"] = v
        ctrl.keyframe_insert('["assembly_progress"]', frame=f)
    set_interpolation(ctrl, "LINEAR")
    return ctrl


def build_animation():
    begin_stage()
    ctrl = build_controller()
    for ob, spec in boat_parts():
        ob.animation_data_clear()
        if ob.data.shape_keys:
            ob.data.shape_keys.animation_data_clear()
        lo = max(CFG.ASSEMBLY_START, math.floor(spec["times"][0]) - 1)
        hi = min(CFG.ASSEMBLY_END, math.ceil(spec["times"][2]) + 1)
        # สุ่มจุดทุกครึ่งเฟรม: motion blur ลื่นและค่าตรงกับ part_pose
        frames = [lo + i * .5 for i in range(int((hi - lo) * 2) + 1)]
        xs = [frame_to_progress(f) for f in frames]
        poses = [part_pose(spec, f) for f in frames]
        ob.rotation_mode = "QUATERNION"
        for i in range(3):
            add_progress_driver(ob, "location", i, ctrl, xs, [p[0][i] for p in poses])
        for i in range(4):
            add_progress_driver(ob, "rotation_quaternion", i, ctrl, xs, [p[1][i] for p in poses])
        if spec["flat"]:
            add_progress_driver(ob.data.shape_keys.key_blocks["Flat"], "value", -1, ctrl, xs,
                                [p[2] for p in poses])
    prune_stage("animation")
