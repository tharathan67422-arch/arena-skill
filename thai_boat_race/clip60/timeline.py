# -*- coding: utf-8 -*-
# =============================================================================
# TIMELINE : ชิ้นไหนเข้าที่เฟรมไหน (ลงจังหวะ 120 BPM : 1 บีต = 12 เฟรม)
# =============================================================================
import math
import random

import bpy
from mathutils import Vector

from boat_assembly.boat import boat_parts
from boat_assembly.config import CFG
from boat_assembly.geometry import finish_mesh
from boat_assembly.objects import ensure_collection, ensure_object, set_interpolation
from .details import flat_material
from .race import RACE, boat_pose
from .settings import CLIP, shot_range
from .snap import EVENTS, key, snap, sound


def fast_assembly(g):
    EVENTS.clear()
    rng = random.Random(CFG.SEED)
    small = CLIP.FLY_SMALL
    parts = {ob.name[len(CFG.PREFIX):]: (ob, sp) for ob, sp in boat_parts()}
    for ob, sp in parts.values():       # ตั้งท่าจบก่อน แล้ว snap จะคิดย้อนให้
        ob.animation_data_clear()
        ob.location, ob.rotation_mode, ob.rotation_quaternion = sp["final"], "QUATERNION", (1, 0, 0, 0)
    pick = lambda token: next(p[0] for n, p in parts.items() if token in n)

    # 1) ซุงตกลงขาหยั่ง เลื่อยผ่าเป็นแผ่น
    snap(g["log"], 5, "wood", 1.0, (0, 0, 1.0), (.3, .1, 0), 6, vanish=20)
    sound(8, "saw", .8)
    for i, ob in enumerate(g["slabs"]):
        F = ob.location.copy()
        key(ob, 1, F, scale=0.0)
        key(ob, 19, F, scale=0.0)
        key(ob, 20, F, scale=1.0)
        at = 23 + 3 * i
        d = Vector((rng.uniform(-.15, .15), (i - 2.5) * .10, (i - .3) * .085))
        key(ob, at - 2, F, ob.rotation_quaternion)
        key(ob, at + 1, F + d * 1.12)
        key(ob, at + 3, F + d)
        key(ob, 44, F + d, scale=1.0)
        key(ob, 45, scale=0.0)
        sound(at, "wood", .45)

    # 2) กระดูกงู ทวนหัว ทวนท้าย
    snap(pick("Keel"), 54, "wood", 1.0, (0, 0, 1.4), (.25, 0, .12))
    snap(pick("BowStem"), 66, "wood", .9, (1.5, 0, .5), (1.4, -.5, 0))
    snap(pick("SternStem"), 74, "wood", .9, (-1.5, 0, .5), (-1.4, .5, 0))
    for i, ob in enumerate(g["bolts"]):
        if i < 3:
            snap(ob, 86 + 6 * i, "metal", .6, (0, -.22, 0), fly=6, spin=2)
            sound(82 + 6 * i, "ratchet", .4)
        else:
            snap(ob, 86 + 6 * (i - 3), "metal", 0, (0, -.2, 0), fly=6, silent=True)
    # 3) กง 13 ตัว วิ่งจากท้ายไปหัว สลักตอกตามทันที
    for i in range(CFG.RIB_COUNT):
        at = 114 + 6 * i
        snap(pick("Rib_%02d" % (i + 1)), at, "wood", .7, (0, 0, .95), (0, 0, rng.choice((-1, 1)) * 1.5), 7)
        snap(pick("Peg_%02d" % (i + 1)), at + 3, "peg", .5, (0, 0, .35), fly=small)
    # 4) แผ่นไม้ 5 คู่ ดัดโอบกง
    for j, (n, _, _) in enumerate(CFG.STRAKES):
        for q, tag in enumerate("RL"):
            at = 210 + 18 * j + 6 * q + (3 if j > 1 else 0)
            sg = -1 if tag == "R" else 1
            ob = pick("%s_%s" % (n, tag))
            snap(ob, at, "wood", .85, (0, sg * 1.1, .1), (sg * -.7, 0, 0), 8,
                 bend=ob.data.shape_keys.key_blocks["Flat"])
            sound(at - 1, "bend", .5)
    # 5) ตะปูทองแดง 130 ตัว เม็ดละเฟรม
    for sg, i, j, ob, n in g["nails"]:
        at = 304 + 5 * i + j
        snap(ob, at, "nail", .35 if j % 2 == 0 else .22, Vector(n) * .16, fly=3, silent=sg > 0)
    # 6) พื้น ที่นั่ง สกรู
    for j, ob in enumerate(g["sole"]):
        snap(ob, 379 + 4 * j, "wood", .6, (0, 0, .8), (.6, 0, 0), 6)
    for i, ob in enumerate(g["seats"]):
        snap(ob, 402 + 6 * i, "wood", .7, (0, 0, .75), (0, 0, .9), 6)
    for i, ob in enumerate(g["brackets"]):
        snap(ob, 405 + 1.5 * i, "screw", .3, (0, 0, .15), fly=3, spin=1)
    # 7) กราบเรือ + ตะปู
    for q, tag in enumerate("RL"):
        ob = pick("Gunwale_" + tag)
        snap(ob, 450 + 9 * q, "wood", 1.0, (0, 0, .8), (.5, 0, 0), 8, bend=ob.data.shape_keys.key_blocks["Flat"])
    for sg, i, ob in g["capnails"]:
        snap(ob, 463 + 2 * i, "nail", .32, (0, 0, .16), fly=3, silent=sg > 0)
    # 8) เหล็กรัดหัวเรือ + ขันน็อต
    for i, ob in enumerate(g["bands"]):
        snap(ob, 498 + 9 * i, "metal", .9, (.45, 0, .45), (0, 0, 1.2), 6)
    for i, ob in enumerate(g["nuts"]):
        snap(ob, 523 + 3 * i, "metal", .5, (0, -.18, 0), fly=5, spin=2)
        sound(520 + 3 * i, "ratchet", .35)
    # 9) สี (ดู animate_paint)  10) ผ้าแพร พวงมาลัย
    sound(CLIP.PAINT[0], "spray", .7)
    for i, ob in enumerate(g["cloth"]):
        snap(ob, 615 + 9 * i, "cloth", .8, (.5, -.3, .4), (2.4, 0, 1.0), 6)
    snap(g["garland"][0], 642, "cloth", .9, (.5, 0, .6), (0, 0, 2.0), 7)
    sound(642, "bell", .8)
    # 11) ไม้พาย 12 เล่ม: ด้าม ใบ ปลอก หมุด
    for i, parts4 in enumerate(g["paddles"]):
        for q, (mt, ob) in enumerate(parts4):
            off = ((0, 0, .5), (0, .45, .1), (0, -.35, .1), (0, 0, .2))[q]
            snap(ob, 662 + 5 * i + 2 * q, "peg" if mt == "wood" else "nail", (.5, .55, .4, .4)[q], off,
                 (0, 0, .8 if q else 0), 4)
    sound(740, "drum", 1.0)
    sound(752, "drum", .8)
    sound(764, "bell", 1.0)
    # ช่วงใช้งาน
    for f in range(970, CLIP.GO, 5):
        sound(f, "drum", .35)
    sound(CLIP.GO, "whistle", 1.0)
    f = CLIP.GO // CLIP.STROKE * CLIP.STROKE
    while f < CLIP.CROSS + 16:
        if f >= CLIP.GO:
            sound(f + 1, "stroke", .7)
            sound(f + 2, "drum", .75)
            sound(f + 1 + CLIP.STROKE / 2, "drum", .4)
        f += CLIP.STROKE
    sound(CLIP.CROSS, "finish", 1.0)


def animate_paint():
    a, b = CLIP.PAINT
    for name in ("PaintRed", "PaintGold"):
        tree = bpy.data.materials[CFG.PREFIX + "Wood_" + name].node_tree
        tree.animation_data_clear()
        sock = tree.nodes["PaintX"].outputs[0]
        for f, v in ((1, -9.0), (a - 1, -9.0), (a, -5.2), (b, 5.4), (b + 1, 500.0)):
            sock.default_value = v
            sock.keyframe_insert("default_value", frame=f)
        set_interpolation(tree, "LINEAR")


def build_confetti():
    """กระดาษสีโปรยตอนชนะ: mesh เดียวต่อสี"""
    col = ensure_collection("Race")
    a = shot_range("Win")[0]
    tones = ((.85, .05, .05), (.95, .65, .05), (.95, .95, .90), (.05, .45, .20))
    for c, tone in enumerate(tones):
        rng = random.Random(c)
        co, fa = [], []
        for _ in range(110):
            p = Vector((rng.uniform(-6, 9), rng.uniform(-4, 5), rng.uniform(0, 6)))
            u = Vector((rng.gauss(0, 1), rng.gauss(0, 1), rng.gauss(0, 1))).normalized()
            v = u.cross(Vector((rng.gauss(0, 1), 1, rng.gauss(0, 1)))).normalized()
            i = len(co)
            co += [tuple(p + u * x * .034 + v * y * .020) for x, y in ((-1, -1), (1, -1), (1, 1), (-1, 1))]
            fa.append((i, i + 1, i + 2, i + 3))
        ob = ensure_object("Confetti_%d" % c, finish_mesh("Confetti_%d" % c, co, fa, smooth=0), col, RACE,
                           flat_material("Confetti_%d" % c, tone, .7, 0, .25))
        ob.scale = (0, 0, 0)
        ob.keyframe_insert("scale", frame=1)
        ob.keyframe_insert("scale", frame=a - 1)
        ob.scale = (1, 1, 1)
        ob.keyframe_insert("scale", frame=a)
        for f in range(a, CLIP.LAST + 1, 4):
            t = (f - a) / 24
            x = boat_pose(f)[0].x
            ob.location = (x + .35 * math.sin(t * 1.7 + c), CLIP.LANE_Y - .6, 1.6 - .95 * t)
            ob.keyframe_insert("location", frame=f)
