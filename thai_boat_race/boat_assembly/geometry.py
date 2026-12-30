# -*- coding: utf-8 -*-
# =============================================================================
# 3) GEOMETRY GENERATOR : สมการรูปทรงเรือ + ตัวสร้างชิ้นไม้
#    แนวคิด: ไม้ทุกชิ้นคือ "ท่อนไม้ตรง" ในพิกัดเสี้ยน (ยาว, กว้าง, หนา)
#    แล้วค่อย warp ไปเป็นรูปจริง ลายไม้จึงวิ่งตามความโค้งและหน้าตัดถูกต้อง
# =============================================================================
import math

import bmesh
import bpy
import numpy as np

from .config import CFG


# ---------- สมการตัวเรือ (s = -1 ท้าย ... +1 หัว, u = 0 กระดูกงู ... 1 กราบ) -----
def hull_x(s):
    return s * CFG.BOAT_LENGTH / 2


def hull_keel_z(s):
    return CFG.KEEL_RISE * abs(s) ** CFG.KEEL_POW


def hull_gunwale_z(s):
    return CFG.BOAT_DEPTH + CFG.SHEER_RISE * abs(s) ** 3


def hull_half_beam(s):
    k = min(abs(s) / CFG.HULL_END, 1.0)
    return CFG.KEEL_HALF_W + (CFG.BOAT_BEAM / 2 - CFG.KEEL_HALF_W) * (1 - k ** 2.6)


def hull_section(s, u):
    """จุด (y, z) และเวกเตอร์ตั้งฉากชี้ออกของผิวด้านในแผ่นไม้"""
    amax = math.radians(74)
    a = u * amax
    b, z0, z1 = hull_half_beam(s) - CFG.KEEL_HALF_W, hull_keel_z(s), hull_gunwale_z(s)
    ky, kz = b / math.sin(amax), (z1 - z0) / (1 - math.cos(amax))
    y = CFG.KEEL_HALF_W + 0.001 + ky * math.sin(a)
    z = z0 + kz * (1 - math.cos(a))
    ty, tz = ky * math.cos(a), kz * math.sin(a)
    n = math.hypot(ty, tz) or 1.0
    # ช่วงปลายเรือที่แคบมาก แผ่นไม้แนบด้านข้างของทวน
    if b < 1e-4:
        return y, z, 1.0, 0.0
    return y, z, tz / n, -ty / n


# ---------- ตัวสร้างชิ้นไม้ ------------------------------------------------------
def rounded_rect(a0, a1, b0, b1, c, sub_a=1):
    """หน้าตัดสี่เหลี่ยมมุมมน คืน [(a, b, เป็นมุม?)] เรียงทวนเข็ม"""
    c = min(c, (a1 - a0) * 0.45, (b1 - b0) * 0.45)
    pts, arcs = [], ((a1 - c, b0 + c, -90), (a1 - c, b1 - c, 0),
                     (a0 + c, b1 - c, 90), (a0 + c, b0 + c, 180))
    for i, (ca, cb, start) in enumerate(arcs):
        for k in range(3):
            t = math.radians(start + 45 * k)
            pts.append((ca + c * math.cos(t), cb + c * math.sin(t), 1.0))
        if i in (1, 3) and sub_a > 1:      # แบ่งด้านกว้างให้โค้งตามกงได้
            lo, hi = a0 + c, a1 - c
            for k in range(1, sub_a):
                f = k / sub_a
                aa = hi + (lo - hi) * f if i == 1 else lo + (hi - lo) * f
                pts.append((aa, b1 if i == 1 else b0, 0.0))
    return pts


def timber_mesh(name, ts, size, warp, chamfer=0.005, sub_a=1):
    """สร้างไม้หนึ่งชิ้น
    ts   : ค่าพารามิเตอร์ตามยาว
    size : f(t) -> (a0, a1, b0, b1) หน้าตัด
    warp : f(t, a, b) -> (x, y, z)
    คืน mesh พร้อม attribute 'grain' (พิกัดเสี้ยน เมตร) และ 'edge' (ขอบสึก)
    """
    mids = []
    for t in ts:
        a0, a1, b0, b1 = size(t)
        mids.append(np.array(warp(t, (a0 + a1) / 2, 0.0)))
    arc = [0.0]
    for p, q in zip(mids, mids[1:]):
        arc.append(arc[-1] + float(np.linalg.norm(q - p)))
    half = arc[-1] / 2
    co, grain, edge = [], [], []
    last = len(ts) - 1
    n = 0
    rings = [(0, chamfer)] + [(i, 0.0) for i in range(len(ts))] + [(last, chamfer)]
    for r, (i, inset) in enumerate(rings):
        t, (a0, a1, b0, b1) = ts[i], size(ts[i])
        # วงรองสุดท้ายถอยเข้ามาเล็กน้อยเพื่อลบมุมที่หัวไม้
        if inset == 0.0 and i in (0, last) and len(ts) > 1:
            j = 1 if i == 0 else last - 1
            seg = abs(arc[j] - arc[i]) or 1.0
            t = t + (ts[j] - t) * min(chamfer / seg, 0.4)
        ring = rounded_rect(a0 + inset, a1 - inset, b0 + inset, b1 - inset, chamfer, sub_a)
        n = len(ring)
        for a, b, e in ring:
            co.append(warp(t, a, b))
            grain.append((arc[i] - half, a, b))
            edge.append(1.0 if (e or r in (0, 1, len(rings) - 1, len(rings) - 2)) else 0.0)
    faces = []
    for r in range(len(rings) - 1):
        for k in range(n):
            k2 = (k + 1) % n
            faces.append((r * n + k, r * n + k2, (r + 1) * n + k2, (r + 1) * n + k))
    faces.append(tuple(reversed(range(n))))
    faces.append(tuple((len(rings) - 1) * n + k for k in range(n)))
    return finish_mesh(name, co, faces, grain, edge)


def finish_mesh(name, co, faces, grain=None, edge=None, smooth=40):
    me = bpy.data.meshes.new(CFG.PREFIX + name)
    me.from_pydata([tuple(map(float, p)) for p in co], [], faces)
    bm = bmesh.new()
    bm.from_mesh(me)
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    bm.to_mesh(me)
    bm.free()
    if grain is not None:
        at = me.attributes.new("grain", "FLOAT_VECTOR", "POINT")
        at.data.foreach_set("vector", np.asarray(grain, dtype=np.float32).ravel())
        at = me.attributes.new("edge", "FLOAT", "POINT")
        at.data.foreach_set("value", np.asarray(edge, dtype=np.float32))
    if smooth:
        me.polygons.foreach_set("use_smooth", [True] * len(me.polygons))
        me.set_sharp_from_angle(angle=math.radians(smooth))
    me.update()
    return me


def board_mesh(name, length, width, thick, chamfer=0.004, bow=0.0, segs=8, rng=None):
    """ไม้กระดานตรงสำหรับพื้น/กองไม้/เสา ยาวตามแกน X วางบน z=0"""
    ph = rng.random() * 6.28 if rng else 0.0

    def warp(t, a, b):
        wob = bow * math.sin(t * 5.1 + ph)
        return (t * length, a + wob, b + bow * 0.4 * math.cos(t * 7.3 + ph) * (b > thick * .5))
    ts = [-0.5 + i / segs for i in range(segs + 1)]
    return timber_mesh(name, ts, lambda t: (-width / 2, width / 2, 0.0, thick), warp, chamfer)


def cylinder_mesh(name, radius, length, sides=12, taper=1.0, rough=0.0, rng=None, segs=1):
    """ท่อนกลมยาวตามแกน Z เริ่มที่ z=0 พร้อมพิกัดเสี้ยน"""
    co, grain, edge, faces = [], [], [], []
    for i in range(segs + 1):
        f = i / segs
        r = radius * (1 + (taper - 1) * f)
        for k in range(sides):
            a = 2 * math.pi * k / sides
            rr = r * (1 + (rng.uniform(-rough, rough) if rng else 0))
            co.append((rr * math.cos(a), rr * math.sin(a), f * length))
            grain.append((f * length, rr * math.cos(a), rr * math.sin(a)))
            edge.append(0.0)
    for i in range(segs):
        for k in range(sides):
            k2 = (k + 1) % sides
            faces.append((i * sides + k, i * sides + k2, (i + 1) * sides + k2, (i + 1) * sides + k))
    faces.append(tuple(reversed(range(sides))))
    faces.append(tuple(segs * sides + k for k in range(sides)))
    return finish_mesh(name, co, faces, grain, edge, smooth=50)
