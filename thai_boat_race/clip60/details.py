# -*- coding: utf-8 -*-
# =============================================================================
# DETAILS : ชิ้นเล็กทั้งหมด (ตะปู น็อต เหล็กรัด ที่นั่ง พื้น ผ้า พวงมาลัย ไม้พาย)
# =============================================================================
import math
import random

import bpy
from mathutils import Matrix, Vector

from boat_assembly.boat import lin, rib_stations
from boat_assembly.config import CFG
from boat_assembly.geometry import (board_mesh, cylinder_mesh, finish_mesh, hull_gunwale_z,
                                    hull_half_beam, hull_keel_z, hull_section, hull_x, timber_mesh)
from boat_assembly.materials import NodeKit, ensure_material, finish_surface, wood_material
from boat_assembly.objects import ensure_collection, ensure_object
from .settings import CLIP

STAGE60 = "details"
SEAT_X = [-2.7225 + 0.99 * k for k in range(6)]      # อยู่ระหว่างกงพอดี
SEAT_Z = 0.33


def flat_material(name, color, rough=0.5, metal=0.0, glow=0.0):
    mat, k = ensure_material(name)
    mat.diffuse_color = (*color, 1)
    b = finish_surface(k, Base_Color=(*color, 1), Roughness=rough, Metallic=metal)
    if glow:
        b.inputs["Emission Color"].default_value = (*color, 1)
        b.inputs["Emission Strength"].default_value = glow
    return mat


def paint_material(kind, name, color, band=None):
    """ไม้ชนิดเดิม + สีทาที่วิ่งตามแกน X (node ชื่อ PaintX) ยังเห็นเสี้ยนใต้สี"""
    CFG.WOOD[name] = CFG.WOOD[kind]
    mat = wood_material(name)
    tree = mat.node_tree
    bsdf = next(n for n in tree.nodes if n.type == "BSDF_PRINCIPLED")
    wood = bsdf.inputs["Base Color"].links[0].from_socket
    k = NodeKit.__new__(NodeKit)
    k.t, k.x = tree, 90
    front = k.new("ShaderNodeValue")
    front.name = "PaintX"
    front.outputs[0].default_value = 1000.0
    pos = k.new("ShaderNodeSeparateXYZ", Vector=k.new("ShaderNodeNewGeometry").outputs["Position"])
    mask = k.remap(k.math("SUBTRACT", front.outputs[0], pos.outputs[0]), 0.0, 0.05)
    tint = (*color, 1)
    if band:        # แถบทองปลายโขน
        z = k.new("ShaderNodeSeparateXYZ", Vector=k.new("ShaderNodeTexCoord").outputs["Object"]).outputs[2]
        tint = k.mix(k.math("MULTIPLY", k.remap(z, .22, .225), k.remap(z, .36, .365, 1, 0)), color, band)
    soft = k.mix(0.12, tint if hasattr(tint, "node") else color, wood)
    col = k.mix(mask, wood, soft)
    k.link(col, bsdf.inputs["Base Color"])
    bsdf.inputs["Coat Weight"].default_value = 0.35
    return mat


def y_at(s, z):
    """ครึ่งความกว้างด้านในเรือที่ความสูง z"""
    lo, hi = 0.0, 1.0
    for _ in range(30):
        m = (lo + hi) / 2
        lo, hi = (m, hi) if hull_section(s, m)[1] < z else (lo, m)
    return hull_section(s, lo)[0]


def nail_mesh(name, r, h=0.006):
    me = cylinder_mesh(name, r, h, 10, 0.55)
    return me


def put(name, me, col, mat, loc, normal=None):
    ob = ensure_object(name, me, col, STAGE60, mat)
    ob.rotation_mode = "QUATERNION"
    ob.scale = (1, 1, 1)
    ob.location = Vector(loc) + Vector((0, 0, CFG.BOAT_Z))
    ob.rotation_quaternion = Vector(normal or (0, 0, 1)).to_track_quat("Z", "Y")
    return ob


def build_details():
    """คืน dict ของชิ้นส่วนที่จัดกลุ่มไว้ให้ timeline เรียกใช้"""
    rng = random.Random(CFG.SEED + 60)
    col = ensure_collection("Details", ensure_collection("Boat"))
    brass = flat_material("Copper", (1.0, 0.58, 0.24), 0.30, 1.0, .10)
    iron = flat_material("Iron", (0.33, 0.33, 0.35), 0.36, 1.0)
    seat, plank = wood_material("Raw"), wood_material("Plank")
    g = {k: [] for k in ("nails", "capnails", "bolts", "sole", "seats", "brackets", "bands", "nuts",
                         "cloth", "garland", "paddles")}
    head = nail_mesh("NailHead", 0.021, .010)
    # ตะปูทองแดง: ทุกแผ่น x ทุกกง
    for si, sg in enumerate((-1, 1)):
        for i, s in enumerate(rib_stations()):
            for j, (_, u0, u1) in enumerate(CFG.STRAKES):
                y, z, ny, nz = hull_section(s, (u0 + u1) / 2)
                t = CFG.PLANK_T + 0.0005
                ob = put("Nail_%d_%02d_%d" % (si, i, j), head, col, brass,
                         (hull_x(s), sg * (y + ny * t), z + nz * t), (0, sg * ny, nz))
                g["nails"].append((sg, i, j, ob, (0, sg * ny, nz)))
            g["capnails"].append((sg, i, put("CapNail_%d_%02d" % (si, i), head, col, brass,
                                 (hull_x(s), sg * (hull_half_beam(s) - .018), hull_gunwale_z(s) + .031))))
    # น็อตเหล็กที่ปากฉลาม
    bolt = cylinder_mesh("BoltHead", 0.017, 0.013, 6)
    for e, sg in enumerate((1, -1)):
        for i in range(3):
            s = CFG.KEEL_END - 0.040 + 0.017 * i
            g["bolts"].append(put("Bolt_%d_%d" % (e, i), bolt, col, iron,
                              (sg * hull_x(s), -CFG.KEEL_HALF_W, hull_keel_z(s) - .035 - .022 * i), (0, -1, 0)))
    # พื้นใน 5 แผ่น
    for j in range(5):
        w, z = 0.118, 0.145
        x1 = min(3.15, 3.15 - 0.42 * abs(j - 2))

        def warp(t, a, b, j=j):
            zz = max(z, hull_keel_z(2 * t / CFG.BOAT_LENGTH) + .085)
            return (t, (j - 2) * (w + .006) + a, zz + b)
        me = timber_mesh("Sole_%d" % j, lin(-x1, x1, 24), lambda t, w=w: (-w / 2, w / 2, 0, .018), warp, .003)
        g["sole"].append(put("Sole_%d" % j, me, col, plank, (0, 0, 0)))
    # ที่นั่ง + ฉากเหล็ก + สกรู
    screw = nail_mesh("Screw", 0.010)
    for i, x in enumerate(SEAT_X):
        s = 2 * x / CFG.BOAT_LENGTH
        half = min(y_at(s - .02, SEAT_Z), y_at(s + .02, SEAT_Z)) - .012
        me = board_mesh("Seat_%d" % i, 2 * half, .20, .026, .004, 0, 6)
        me.transform(Matrix.Rotation(math.pi / 2, 4, "Z"))
        g["seats"].append(put("Seat_%d" % i, me, col, seat, (x, 0, SEAT_Z)))
        for sg in (-1, 1):
            for d in (-.055, .055):
                g["brackets"].append(put("SeatScrew_%d_%d_%d" % (i, sg, d > 0), screw, col, iron,
                                     (x + d, sg * (half - .045), SEAT_Z + .026)))
    # เหล็กรัดหัวเรือ 3 เส้น + น็อต
    hl = CFG.BOAT_LENGTH / 2
    for i, s in enumerate((0.965, 0.995, 1.025)):
        slope = CFG.KEEL_RISE * CFG.KEEL_POW * s ** (CFG.KEEL_POW - 1) / hl
        a = math.atan(slope) * min(max((s - CFG.HULL_END) / (CFG.TIP_BOW - CFG.HULL_END), 0), 1)
        kk = (s - CFG.HULL_END) / (CFG.TIP_BOW - CFG.HULL_END)
        w = CFG.KEEL_HALF_W * (1 - .45 * kk) + .004
        lo, hi = -CFG.KEEL_H * (1 - .55 * kk) - .004, .20 * (1 - .78 * kk * kk * (3 - 2 * kk)) + .004
        co, fa = [], []
        for dx in (-.013, .013):
            for t in (0, .005):
                co += [(dx, y, z) for y, z in ((-w - t, lo - t), (w + t, lo - t), (w + t, hi + t), (-w - t, hi + t))]
        for q in range(4):
            r = (q + 1) % 4
            fa += [(4 + q, 4 + r, 12 + r, 12 + q), (q, 4 + q, 12 + q, 8 + q), (8 + q, 12 + q, 12 + r, 8 + r),
                   (r, q, 8 + q, 8 + r)][:3] + [(q, r, 4 + r, 4 + q)]
        me = finish_mesh("Band_%d" % i, co, fa, smooth=0)
        c = Vector((hull_x(s), 0, hull_keel_z(s)))
        ob = put("Band_%d" % i, me, col, iron, c)
        ob.rotation_quaternion = Matrix.Rotation(-a, 4, "Y").to_quaternion()
        g["bands"].append(ob)
        for m, zz in enumerate((lo * .45, hi * .5)):
            p = c + Vector((-math.sin(a) * zz, -w - .005, math.cos(a) * zz))
            g["nuts"].append(put("Nut_%d_%d" % (i, m), bolt, col, iron, p, (0, -1, 0)))
    # ผ้าแพรสามสี + ชายผ้า + พวงมาลัย
    cloths = (("ClothRed", (.75, .03, .05)), ("ClothYellow", (.95, .60, .03)), ("ClothGreen", (.03, .42, .14)))
    for i, (nm, c) in enumerate(cloths):
        s = 1.040 + .011 * i
        mat = flat_material(nm, c, .75)
        co, fa, nu, nv = [], [], 28, 8
        for a in range(nu):
            for b in range(nv):
                t, p = 2 * math.pi * a / nu, 2 * math.pi * b / nv
                r = .010 + .0035 * math.sin(5 * t + i)
                co.append((math.cos(p) * r * 1.7, (.045 + r * math.sin(p)) * math.cos(t), (.074 + r * math.sin(p)) * math.sin(t)))
                fa.append((a * nv + b, a * nv + (b + 1) % nv, ((a + 1) % nu) * nv + (b + 1) % nv, ((a + 1) % nu) * nv + b))
        n0 = len(co)
        for r in range(9):          # ชายผ้าทิ้งตัว
            f = r / 8
            for q in range(4):
                co.append((-.02 - .05 * f + .022 * math.sin(6 * f + i), -.055 - .012 * math.sin(q * 2 + 5 * f), -.03 - .42 * f) if q == 0 else
                          (-.02 - .05 * f + .022 * math.sin(6 * f + i) + .024 * q, -.055 - .012 * math.sin(q * 2 + 5 * f), -.03 - .42 * f))
        for r in range(8):
            for q in range(3):
                b = n0 + r * 4 + q
                fa.append((b, b + 1, b + 5, b + 4))
        ob = put("Cloth_%d" % i, finish_mesh("Cloth_%d" % i, co, fa, smooth=180), col, mat,
                 (hull_x(s) - .03, 0, hull_keel_z(s) + .01))
        ob.rotation_quaternion = Matrix.Rotation(-.72, 4, "Y").to_quaternion()
        g["cloth"].append(ob)
    co, fa = [], []
    for a in range(26):
        t = 2 * math.pi * a / 26
        c = Vector((.02 * math.cos(t), .085 * math.cos(t), .15 * math.sin(t)))
        ball(co, fa, c, .017, 5, 8)
    flower = flat_material("Marigold", (.95, .42, .02), .8)
    ob = put("Garland", finish_mesh("Garland", co, fa, smooth=180), col, flower, (hull_x(1.012), 0, hull_keel_z(1.012) + .0))
    ob.rotation_quaternion = Matrix.Rotation(-.62, 4, "Y").to_quaternion()
    g["garland"].append(ob)
    # ไม้พาย 12 เล่ม: ด้าม + ใบ + ปลอกจับ + หมุด วางเรียงบนกองไม้
    shaft = cylinder_mesh("PaddleShaft", .014, .92, 10)
    blade = board_mesh("PaddleBlade", .44, .15, .014, .005, 0, 6)
    grip = board_mesh("PaddleGrip", .035, .11, .030, .008, 0, 3)
    red = flat_material("PaddlePaint", (.62, .035, .03), .35)
    pcol = ensure_collection("PaddlesOnPile")
    for i in range(12):
        x, y = -1.65 + .30 * i, -CFG.PILE_Y
        z = .392 - CFG.BOAT_Z
        parts = []
        a = put("Pad%02d_Shaft" % i, shaft, pcol, seat, (x, y + .62, z), (0, -1, 0))
        parts.append(("wood", a))
        for nm, me, yy, mat, mt in (("Blade", blade, y - .48, red, "wood"), ("Grip", grip, y + .63, plank, "wood")):
            b = put("Pad%02d_%s" % (i, nm), me, pcol, mat, (x, yy, z - .006))
            b.rotation_quaternion = Matrix.Rotation(math.pi / 2, 4, "Z").to_quaternion()
            parts.append((mt, b))
        parts.append(("metal", put("Pad%02d_Pin" % i, screw, pcol, brass, (x, y - .27, z + .013))))
        g["paddles"].append(parts)
    # ซุงและแผ่นไม้ในฉากเปิด
    bark = bpy.data.materials[CFG.PREFIX + "Bark"]
    log = cylinder_mesh("OpenLog", .20, 2.6, 28, .95, .03, rng, 8)
    ob = put("OpenLog", log, pcol, bark, (-1.3, 0, .085), (1, 0, 0))
    g["log"] = ob
    g["slabs"] = []
    for i in range(6):
        me = board_mesh("Slab_%d" % i, 2.6, .30 - .035 * abs(i - 2.5), .045, .004, .002, 8, rng)
        g["slabs"].append(put("Slab_%d" % i, me, pcol, seat, (0, 0, -.115 + .062 * i)))
    return g


def ball(co, fa, c, r, nv, nu):
    b = len(co)
    for i in range(nv + 1):
        for j in range(nu):
            t, p = math.pi * i / nv, 2 * math.pi * j / nu
            co.append((c[0] + r * math.sin(t) * math.cos(p), c[1] + r * math.sin(t) * math.sin(p), c[2] + r * math.cos(t)))
    for i in range(nv):
        for j in range(nu):
            fa.append((b + i * nu + j, b + i * nu + (j + 1) % nu, b + (i + 1) * nu + (j + 1) % nu, b + (i + 1) * nu + j))
