# -*- coding: utf-8 -*-
# =============================================================================
# 4) BOAT PARTS : สร้างชิ้นส่วนเรือแยก object จริงทุกชิ้น
#    แต่ละชิ้นเก็บ ลำดับ / ตำแหน่งเริ่ม / ตำแหน่งกระจาย / ตำแหน่งจริง / จังหวะ ไว้ใน
#    Custom Properties เพื่อให้ stage อื่นอ่านต่อได้โดยไม่ต้องสร้างใหม่
# =============================================================================
import json
import math
import random

import bpy
import numpy as np
from mathutils import Euler, Matrix, Quaternion, Vector

from .config import CFG, deg
from .geometry import (cylinder_mesh, finish_mesh, hull_gunwale_z, hull_half_beam, hull_keel_z,
                       hull_section, hull_x, timber_mesh)
from .materials import wood_material
from .objects import begin_stage, ensure_collection, ensure_object, prune_stage

SCARF_SLOPE = 1.6     # ความเฉียงรอยต่อปากฉลามระหว่างกระดูกงูกับทวน


def lin(a, b, n):
    return [a + (b - a) * i / (n - 1) for i in range(n)]


def rib_stations():
    n = CFG.RIB_COUNT
    return [-CFG.RIB_SPAN + 2 * CFG.RIB_SPAN * i / (n - 1) for i in range(n)]


def hero_rib_index():
    return CFG.RIB_COUNT // 2


def recenter(me, origin):
    """ย้าย origin ของชิ้นมาที่ตัวมันเอง เพื่อให้หมุนรอบตัวเองได้"""
    me.transform(Matrix.Translation(-Vector(origin)))
    return Vector(origin) + Vector((0, 0, CFG.BOAT_Z))


# ---------- รูปทรงแต่ละชนิด --------------------------------------------------------
def keel_mesh():
    """กระดูกงู มีร่องบากรับกงทุกตำแหน่ง"""
    hl, gap = CFG.BOAT_LENGTH / 2, CFG.RIB_W / 2 + 0.0015
    notch = [(s - gap / hl, s + gap / hl) for s in rib_stations()]
    ts = lin(-CFG.KEEL_END, CFG.KEEL_END, 90)
    ts = [t for t in ts if not any(a - .002 < t < b + .002 for a, b in notch)]
    eps = 0.0002
    for a, b in notch:
        ts += [a - eps, a, b, b + eps]
    ts.sort()
    inside = lambda t: any(a - eps / 2 <= t <= b + eps / 2 for a, b in notch)

    def warp(t, a, b):
        end = max(0.0, (abs(t) - (CFG.KEEL_END - 0.06)) / 0.06)
        shift = -math.copysign(1, t) * end * SCARF_SLOPE * (b + CFG.KEEL_H)
        s = t + shift / hl
        return (hull_x(s), a, hull_keel_z(s) + b)
    return timber_mesh("Keel", ts, lambda t: (-CFG.KEEL_HALF_W, CFG.KEEL_HALF_W, -CFG.KEEL_H,
                       -CFG.NOTCH if inside(t) else 0.0), warp, 0.005)


def stem_mesh(name, sign, tip):
    """ทวนหัว/ทวนท้าย เชิดต่อจากท้องเรือ แล้วเรียวเป็นปลายโขน"""
    hl = CFG.BOAT_LENGTH / 2
    he = CFG.HULL_END

    def size(t):
        smooth = lambda v: v * v * (3 - 2 * v)
        up = 0.20 * smooth(min(max((t - CFG.KEEL_END - 0.03) / 0.20, 0), 1))
        k = max(0.0, (t - he) / (tip - he))
        w = CFG.KEEL_HALF_W * (1 - 0.45 * k)
        low = -CFG.KEEL_H * (1 - 0.55 * k)
        return (-w, w, low, up * (1 - 0.78 * smooth(k)))

    def warp(t, a, b):
        # เริ่มเอียงหน้าตัดให้ตั้งฉากกับแนวโค้งเมื่อพ้นแผ่นไม้
        k = min(max((t - he) / (tip - he), 0), 1)
        slope = CFG.KEEL_RISE * CFG.KEEL_POW * t ** (CFG.KEEL_POW - 1) / hl
        ang = math.atan(slope) * k
        begin = max(0.0, 1 - (t - CFG.KEEL_END) / 0.06)
        shift = -begin * SCARF_SLOPE * (b + CFG.KEEL_H)
        s = t + (shift + 0.0008) / hl
        return (sign * (hull_x(s) - math.sin(ang) * b), a, hull_keel_z(s) + math.cos(ang) * b)
    return timber_mesh(name, lin(CFG.KEEL_END, tip, 40), size, warp, 0.006)


def rib_mesh(name, s):
    """กง: โค้งรูปตัวยูชิ้นเดียว มีเดือยล่างนั่งลงในร่องกระดูกงู"""
    hw = CFG.KEEL_HALF_W
    n = 22
    ts = [-1 - i / n for i in range(n, -1, -1)] + [-0.96, -0.5, 0, 0.5, 0.96] + \
         [1 + i / n for i in range(n + 1)]

    def warp(t, a, b):
        x = hull_x(s) + a
        sl = 2 * x / CFG.BOAT_LENGTH            # ลบเหลี่ยมกงตามแนวเรือ ให้แนบแผ่นไม้ทั้งหน้า
        if abs(t) < 1:
            return (x, t * hw, hull_keel_z(sl) + b)
        u = abs(t) - 1
        y, z, ny, nz = hull_section(sl, u)
        z = min(z - nz * b, hull_gunwale_z(sl))      # ตัดหัวกงให้เรียบรับกราบ
        return (x, math.copysign(y - ny * b, t), z)

    def size(t):
        thick = CFG.RIB_H * (1 + 0.45 * max(0, 1 - max(abs(t) - 1, 0) * 3.2))
        return (-CFG.RIB_W / 2, CFG.RIB_W / 2,
                -CFG.NOTCH + 0.001 if abs(t) < 1 else 0.0, thick)
    return timber_mesh(name, ts, size, warp, 0.005)


def strake_mesh(name, side, u0, u1):
    """แผ่นไม้เปลือกเรือ: a = ตามความกว้าง, b = ความหนาออกด้านนอก"""
    mid = [hull_section(0, u0 + (u1 - u0) * i / 8)[:2] for i in range(9)]
    width = sum(math.dist(p, q) for p, q in zip(mid, mid[1:]))

    def warp(t, a, b):
        u = u0 + (u1 - u0) * (a / width + 0.5)
        y, z, ny, nz = hull_section(t, u)
        b = b + 0.0012                          # เผื่อช่องหายใจ 1.2 มม. กันผิวซ้อน
        return (hull_x(t), side * (y + ny * b), z + (nz * b if u < 0.985 or u1 < 1 else 0))
    def size(t):
        half = width / 2 * (1 - 0.06 * abs(t) ** 8)     # เรียวปลายเล็กน้อย กันขอบแผ่นข้างเคียงชนกัน
        return (-half, half, 0, CFG.PLANK_T)
    e = CFG.HULL_END - 0.004
    return timber_mesh(name, lin(-e, e, 70), size, warp, 0.003, sub_a=5)


def cap_mesh(name, side):
    """กราบเรือ: ไม้ครอบหัวกงตลอดลำ"""
    def warp(t, a, b):
        return (hull_x(t), side * (hull_half_beam(t) + a), hull_gunwale_z(t) + 0.001 + b)

    def size(t):
        k = min(1.0, (CFG.HULL_END - abs(t)) / 0.25)
        return (-0.066 * k + 0.004 * (1 - k), 0.030, 0.0, 0.030)
    e = CFG.HULL_END - 0.004
    return timber_mesh(name, lin(-e, e, 70), size, warp, 0.006)


def splinter_mesh(name, count, rng):
    """เสี้ยนจริงขนาดมิลลิเมตรตามขอบกระดูกงู ใช้เฉพาะใกล้กล้องมาโคร"""
    co, faces, grain = [], [], []
    for _ in range(count):
        x = rng.gauss(0.32, 0.30)
        side = rng.choice((-1, 1))
        on_top = rng.random() < 0.35
        y = rng.uniform(-.045, .045) if on_top else side * (CFG.KEEL_HALF_W - 0.0012)
        z = hull_keel_z(2 * x / CFG.BOAT_LENGTH) - (0.0004 if on_top else 0.0015)
        if any(abs(x - hull_x(s)) < CFG.RIB_W for s in rib_stations()):
            continue
        ln, w = rng.uniform(.004, .017), rng.uniform(.00015, .00045)
        tip = Vector((x + rng.choice((-1, 1)) * ln, y + side * rng.uniform(0, .0015),
                      z + rng.uniform(.0002, .0022)))
        i = len(co)
        co += [(x, y - w, z), (x, y + w, z), (x, y, z + w * 1.4), tuple(tip)]
        faces += [(i, i + 1, i + 3), (i + 1, i + 2, i + 3), (i + 2, i, i + 3)]
        grain += [(x, y, z)] * 3 + [(x + ln, y, z)]
    return finish_mesh(name, co, faces, grain, [0.8] * len(co), smooth=0)


# ---------- รวมเป็นรายการชิ้นส่วน -----------------------------------------------------
def make_part(col, kind, name, me, origin, order, times, material, rest, exploded,
              dock_dir, standoff, flat_axis=None, ease="SOFT"):
    final = recenter(me, origin)
    ob = ensure_object(name, me, col, "boat", material)
    if flat_axis is not None:
        add_flat_key(ob, flat_axis)
    ob.rotation_mode = "QUATERNION"
    ob.location, ob.rotation_quaternion, ob.scale = final, (1, 0, 0, 0), (1, 1, 1)
    spec = dict(kind=kind, order=order, times=[float(t) for t in times], ease=ease,
                final=list(final), rest=[list(rest[0]), list(rest[1])],
                exploded=[list(exploded[0]), list(exploded[1])],
                approach=list(final + Vector(dock_dir).normalized() * standoff),
                flat=flat_axis is not None)
    ob["bap_spec"] = json.dumps(spec)
    ob["assembly_order"] = order            # ให้มองเห็นใน UI ได้ทันที
    return ob


def add_flat_key(ob, side):
    """Shape Key 'Flat' = แผ่นไม้ตอนยังไม่ดัด (ใช้พิกัดเสี้ยนตรงๆ)"""
    me = ob.data
    g = np.empty(len(me.vertices) * 3, dtype=np.float32)
    me.attributes["grain"].data.foreach_get("vector", g)
    g = g.reshape(-1, 3)
    ob.shape_key_add(name="Basis", from_mix=False)
    key = ob.shape_key_add(name="Flat", from_mix=False)
    # ความเอียงของหน้าตัดกลางลำ เพื่อให้แผ่นตรงสัมผัสกงกลางลำพอดีตอนเริ่มดัด
    y0, z0 = side[1]
    ay, az = side[2]
    by, bz = side[3]
    sg = side[0]
    flat = np.stack([g[:, 0], sg * (y0 + ay * g[:, 1] + by * g[:, 2]),
                     z0 + az * g[:, 1] + bz * g[:, 2]], axis=1)
    key.data.foreach_set("co", flat.astype(np.float32).ravel())


def section_frame(u0, u1):
    """แกนความกว้างและความหนาของแผ่นไม้ที่กลางลำ (origin อยู่กลางแผ่น)"""
    y0, z0 = hull_section(0, u0)[:2]
    y1, z1 = hull_section(0, u1)[:2]
    L = math.hypot(y1 - y0, z1 - z0)
    ay, az = (y1 - y0) / L, (z1 - z0) / L
    return (ay, az), (az, -ay)


def build_boat():
    begin_stage()
    rng = random.Random(CFG.SEED)
    root = ensure_collection("Boat")
    cols = {k: ensure_collection("Boat_" + k, root) for k in
            ("Backbone", "Ribs", "Planks", "Gunwales", "Pegs")}
    mats = {k: wood_material(k) for k in ("Keel", "Rib", "Plank", "Peg")}
    jit = lambda: rng.uniform(-CFG.JITTER, CFG.JITTER)
    up, qi = Vector((0, 0, 1)), Quaternion()
    pile_top = 0.375
    bz = CFG.BOAT_Z

    # --- กระดูกงู: วางบนสุดของกองไม้ฝั่ง -Y เป็นชิ้นแรกที่กล้องเห็น
    keel_rest = Vector((0, -CFG.PILE_Y + 0.40, pile_top + CFG.KEEL_H + 0.004))
    keel = make_part(cols["Backbone"], "Keel", "Part_01_Keel", keel_mesh(), (0, 0, 0), 1,
                     CFG.T_KEEL, mats["Keel"], (keel_rest, qi),
                     ((0, -CFG.PILE_Y + 0.55, bz + 0.55), Euler((deg(16), deg(-1.5), 0)).to_quaternion()),
                     up, 0.30)
    sp = ensure_object("Part_01_Keel_Splinters", splinter_mesh("Splinters", 150, rng),
                       cols["Backbone"], "boat", mats["Peg"])
    sp.parent = keel
    sp.matrix_parent_inverse.identity()

    # --- ทวนหัว / ทวนท้าย
    lay = Quaternion((1, 0, 0), math.pi / 2)
    for nm, sg, tip, tt, order in (("BowStem", 1, CFG.TIP_BOW, CFG.T_BOW, 2),
                                   ("SternStem", -1, CFG.TIP_STERN, CFG.T_STERN, 3)):
        mid = 0.90
        org = (sg * hull_x(mid), 0, hull_keel_z(mid))
        fin = Vector(org) + Vector((0, 0, bz))
        rest = Vector((sg * 2.9, CFG.PILE_Y - 0.62, pile_top + CFG.KEEL_HALF_W + 0.004))
        ex = fin + Vector((sg * 0.75, -0.9 if sg > 0 else 0.4, 0.75))
        qx = Euler((deg(sg * 70), deg(-22 * sg), deg(38))).to_quaternion()
        make_part(cols["Backbone"], "Stem", "Part_%02d_%s" % (order, nm), stem_mesh(nm, sg, tip),
                  org, order, tt, mats["Keel"], (rest, lay), (ex, qx), (sg, 0, 0.12), 0.42)

    # --- กง: ลำดับเข้าประกอบจากกลางลำออกหัว-ท้าย สลับข้าง
    stations = rib_stations()
    hero = hero_rib_index()
    rank = sorted(range(len(stations)), key=lambda i: (abs(i - hero), i))
    qstack = Quaternion((0, 1, 0), math.pi / 2)
    # กงตัวพระเอกถูกย้ายไปช่องเวลาที่ตรงกับช็อตมาโคร
    first, step = CFG.T_RIB_DOCK
    slots = [first + step * k for k in range(len(stations))]
    hero_slot = min(range(len(slots)), key=lambda k: abs(slots[k] - CFG.HERO_RIB_DOCK))
    seq = [i for i in rank if i != hero]
    seq.insert(hero_slot, hero)
    for k, i in enumerate(seq):
        s = stations[i]
        org = (hull_x(s), 0, hull_keel_z(s) + 0.2)
        fin = Vector(org) + Vector((0, 0, bz))
        dock = CFG.HERO_RIB_DOCK if i == hero else slots[k] + jit()
        lift = CFG.T_RIB_LIFT[0] + CFG.T_RIB_LIFT[1] * k
        # กองกงแยกสองฝั่ง (ท้าย/หัว) ให้ระยะลอยสั้นและไม่เร็วเกินไป
        end = 1 if s > 0 else -1
        level = sum(1 for m in seq[k + 1:] if (stations[m] > 0) == (s > 0))
        rest = Vector((end * 4.98 + rng.uniform(-.012, .012), -2.75 + rng.uniform(-.012, .012),
                       0.053 + CFG.RIB_W / 2 + level * (CFG.RIB_W + 0.002)))
        ex = fin + Vector((0, rng.uniform(-.12, .12), 1.05 + 0.22 * (i % 2) + rng.uniform(0, .1)))
        qx = Euler((deg(rng.uniform(-10, 10)), deg(rng.uniform(-14, 14)),
                    deg(rng.choice((-1, 1)) * rng.uniform(38, 72)))).to_quaternion()
        order = 4 + k
        make_part(cols["Ribs"], "Rib", "Part_%02d_Rib_%02d" % (order, i + 1),
                  rib_mesh("Rib_%02d" % (i + 1), s), org, order,
                  (lift, dock - CFG.RIB_TRAVEL, dock), mats["Rib"], (rest, qstack), (ex, qx),
                  up, 0.34)
        # สลักไม้ (ลูกประสัก) ตอกตามหลังกงแต่ละตัว
        zt = hull_keel_z(s) + CFG.RIB_H * 1.45 + 0.007
        peg = cylinder_mesh("Peg_%02d" % (i + 1), 0.0095, 0.085, 14, 1.12)
        porg = (hull_x(s), 0, 0)
        peg.transform(Matrix.Translation((hull_x(s), 0, zt - 0.085)))
        pf = Vector((hull_x(s), 0, zt - 0.04 + bz))
        make_part(cols["Pegs"], "Peg", "Peg_%02d" % (i + 1), peg, (porg[0], 0, zt - 0.04), order,
                  (lift + 14, dock + CFG.PEG_DELAY - CFG.PEG_TRAVEL, dock + CFG.PEG_DELAY),
                  mats["Peg"], (Vector((-1.2 + 0.06 * i, CFG.PILE_Y - 0.12, pile_top + 0.012)), lay),
                  (pf + Vector((0, 0, 0.62)), Euler((deg(50), 0, deg(rng.uniform(0, 180)))).to_quaternion()),
                  up, 0.16, ease="TAP")

    # --- แผ่นไม้เปลือกและกราบ: ลอยมาแบบแผ่นตรง แล้วดัดโอบกง
    order = 4 + len(seq)
    for sg, tag in ((-1, "R"), (1, "L")):
        off = 0.27
        rows = [(n, u0, u1, CFG.T_STRAKES[j]) for j, (n, u0, u1) in enumerate(CFG.STRAKES)]
        for j, (n, u0, u1, tt) in enumerate(rows):
            um = (u0 + u1) / 2
            y, z = hull_section(0, um)[:2]
            org = (0, sg * y, z)
            wid, thk = section_frame(u0, u1)
            w = math.dist(hull_section(0, u0)[:2], hull_section(0, u1)[:2])
            q = lay_flat(sg, wid)
            # ฝั่ง -Y มีกระดูกงูวางด้านในอยู่แล้ว แผ่นจึงเรียงถัดออกไป
            cy = sg * (CFG.PILE_Y - (0.40 if sg < 0 else -0.10) + (off + w / 2 - 0.14) * 1)
            rest = Vector((rng.uniform(-.1, .1), cy, pile_top + CFG.PLANK_T + 0.005))
            off += w + 0.025
            ex = rest + Vector((0, sg * (0.10 + 0.12 * j), 0.40 + 0.26 * j))
            qx = Quaternion((1, 0, 0), deg(sg * (10 + 9 * j))) @ q
            t = [tt[0] + jit(), tt[1] + jit() + (3 if sg > 0 else 0), tt[2] + (3 if sg > 0 else 0)]
            make_part(cols["Planks"], "Plank", "Part_%02d_%s_%s" % (order + 2 * j + (sg > 0), n, tag),
                      strake_mesh("%s_%s" % (n, tag), sg, u0, u1), org, order + 2 * j + (sg > 0), t,
                      mats["Plank"], (rest, q), (ex, qx), (0, sg, 0.02 if j else -0.05), 0.42,
                      flat_axis=(sg, (0.0, 0.0), wid, thk))
        b = CFG.BOAT_BEAM / 2
        corg = (0, sg * b, CFG.BOAT_DEPTH + 0.015)
        cy = sg * (CFG.PILE_Y - (0.40 if sg < 0 else -0.10) + off - 0.06)
        crest = Vector((0, cy, pile_top + 0.019))
        t = [CFG.T_CAP[0], CFG.T_CAP[1], CFG.T_CAP[2] + (4 if sg > 0 else 0)]
        make_part(cols["Gunwales"], "Cap", "Part_%02d_Gunwale_%s" % (order + 6 + (sg > 0), tag),
                  cap_mesh("Gunwale_" + tag, sg), corg, order + 6 + (sg > 0), t, mats["Keel"],
                  (crest, qi), (crest + Vector((0, sg * 0.25, 1.25)),
                                Quaternion((1, 0, 0), deg(-sg * 24))),
                  (0, 0.25 * sg, 1), 0.40, flat_axis=(sg, (0.0, -0.015), (1, 0), (0, 1)))
    prune_stage("boat")
    return boat_parts()


def lay_flat(sg, wid):
    """หมุนแผ่นที่กลางลำให้นอนราบบนกอง"""
    ang = math.atan2(wid[1], wid[0])
    return Quaternion((1, 0, 0), -sg * ang)


def boat_parts():
    """อ่านชิ้นส่วนที่มีอยู่ในไฟล์ (ใช้ได้แม้ไม่ได้สร้างใหม่)"""
    out = [(ob, json.loads(ob["bap_spec"])) for ob in bpy.data.objects if "bap_spec" in ob]
    return sorted(out, key=lambda p: (p[1]["order"], p[0].name))
