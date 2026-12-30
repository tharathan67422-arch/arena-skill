# -*- coding: utf-8 -*-
# =============================================================================
# 6) ENVIRONMENT GENERATOR : โรงไม้ริมแม่น้ำไทย
#    Foreground = เสา/ขี้กบ, Midground = กองไม้/ขาหยั่ง, Background = น้ำ/ฝั่ง/มะพร้าว
#    ของซ้ำใช้ mesh ร่วมกัน (instance) เพื่อประหยัด RAM
# =============================================================================
import math
import random

from mathutils import Euler, Vector, noise

from .boat import boat_parts
from .config import CFG, deg
from .geometry import board_mesh, cylinder_mesh, finish_mesh, hull_keel_z
from .materials import (dust_material, haze_material, simple_material, water_material,
                        wood_material)
from .objects import begin_stage, ensure_collection, ensure_object, prune_stage, set_interpolation

STAGE = "environment"


def place(name, me, col, mat, loc, rot=(0, 0, 0), scale=(1, 1, 1)):
    ob = ensure_object(name, me, col, STAGE, mat)
    ob.location, ob.rotation_euler, ob.scale = loc, rot, scale
    return ob


def beam(name, col, mat, p, q, w, h, rng):
    """ไม้โครงสร้างจากจุด p ไป q"""
    p, q = Vector(p), Vector(q)
    d = q - p
    ob = place(name, board_mesh(name, d.length, w, h, 0.008, 0.004, 6, rng), col, mat, (p + q) / 2)
    ob.rotation_euler = d.to_track_quat("X", "Z").to_euler()
    return ob


def build_floor(rng):
    col, mat = ensure_collection("Floor"), wood_material("Floor")
    x0, (y0, y1) = CFG.SHED_X + 0.3, CFG.SHED_Y
    width, n = 0.215, 0
    meshes = [board_mesh("FloorBoard_%d" % i, 5.0, width - 0.006, 0.05, 0.005, 0.0015, 6, rng)
              for i in range(3)]
    y = y0 - 0.3
    while y < y1 + 0.35:
        x = -x0 - rng.uniform(0, 3.5)
        while x < x0:
            place("Floor_%03d" % n, meshes[n % 3], col, mat,
                  (x + 2.5, y, -0.05 + rng.uniform(-.003, .002)), (0, 0, rng.uniform(-.0006, .0006)))
            x += 5.006
            n += 1
        y += width


def build_shed(rng):
    col, mat = ensure_collection("Shed"), wood_material("Struct")
    X, (y0, y1), E, R = CFG.SHED_X, CFG.SHED_Y, CFG.EAVE_Z, CFG.RIDGE_Z
    ym = (y0 + y1) / 2
    xs = [-X, -X / 2, 0, X / 2, X]
    for i, x in enumerate(xs):
        for y in (y0, y1):
            if x == 0 and y == y0:      # ช่องขนไม้เข้าออก: เว้นเสากลางให้กล้องมองได้โล่ง
                continue
            beam("Post_%d_%s" % (i, "R" if y < 0 else "L"), col, mat, (x, y, -1.8), (x, y, E), .17, .17, rng)
        for y in (y0, y1):
            beam("Rafter_%d_%s" % (i, "R" if y < 0 else "L"), col, mat,
                 (x, y * 1.08, E - 0.13), (x, ym, R), .09, .14, rng)
        # กลางโรงเว้นขื่อไว้ เพื่อให้ช็อต Top-down มองลงมาได้โล่ง
        if i in (0, 4):
            beam("Tie_%d" % i, col, mat, (x, y0, E - .2), (x, y1, E - .2), .10, .16, rng)
    for s, y in (("R", y0), ("L", y1)):
        beam("Plate_" + s, col, mat, (-X - .3, y, E), (X + .3, y, E), .12, .15, rng)
    # ราวกันตกฝั่งแม่น้ำ: ช่วยทอดเงาเป็นริ้วบนพื้น
    for i, z in enumerate((0.45, 0.85)):
        beam("Rail_%d" % i, col, mat, (-X, y1, z), (X, y1, z), .05, .09, rng)
    # ผนังไม้ระแนงด้านท้ายโรง มีช่องให้แสงลอด
    slat = [board_mesh("Slat_%d" % i, 3.1, 0.17, 0.025, .003, .002, 4, rng) for i in range(2)]
    n = 0
    y = y0 + 0.1
    while y < y1:
        place("Wall_%02d" % n, slat[n % 2], col, mat, (-X - .05, y, 1.55 + rng.uniform(-.06, .02)),
              (0, deg(90), 0))
        y += 0.205
        n += 1
    # หลังคา: แผ่นจากมุงซ้อน
    thatch = simple_material("Thatch", (0.115, 0.078, 0.045), 0.95, 22.0, 0.55, 0.9)
    rows, half = 9, X + 0.6
    for s, ye in (("R", y0 * 1.18), ("L", y1 * 1.10)):
        for i in range(rows):
            f0, f1 = i / rows, (i + 1.25) / rows
            a = (ye + (ym - ye) * f0, E - 0.02 + (R - E + .15) * f0)
            b = (ye + (ym - ye) * min(f1, 1), E + 0.07 + (R - E + .15) * min(f1, 1))
            me = finish_mesh("Roof_%s_%d" % (s, i),
                             [(-half, a[0], a[1]), (half, a[0], a[1]), (half, b[0], b[1]), (-half, b[0], b[1])],
                             [(0, 1, 2, 3)], smooth=0)
            place("Roof_%s_%d" % (s, i), me, col, thatch, (0, 0, 0))


def build_piles(rng):
    """กองไม้ดิบ 2 กอง: เป็นแท่นวางชิ้นส่วนเรือตอนเริ่ม + กองท่อนซุง"""
    col, raw = ensure_collection("WoodPiles"), wood_material("Raw")
    boards = [board_mesh("RawBoard_%d" % i, 8.7, 0.21, 0.05, .005, .004, 12, rng) for i in range(4)]
    stick = board_mesh("Sticker", 1.75, 0.06, 0.045, .004, .001, 3, rng)
    n = 0
    for side in (-1, 1):
        for layer in range(4):
            z = layer * 0.095
            for x in (-3.4, -1.1, 1.2, 3.5):
                place("Sticker_%d_%d_%d" % (side, layer, int(x * 10)), stick, col, raw,
                      (x + rng.uniform(-.05, .05), side * CFG.PILE_Y, z), (0, 0, deg(90)))
            if layer == 3:
                z = 0.375 - 0.05
            for j in range(8):
                place("RawBoard_%03d" % n, boards[n % 4], col, raw,
                      (rng.uniform(-.16, .16), side * CFG.PILE_Y + (j - 3.5) * 0.216,
                       (z + 0.045) if layer < 3 else 0.325),
                      (0, 0, rng.uniform(-.0008, .0008)))
                n += 1
    # แท่นรองกองกง
    for i, (ex, dy) in enumerate(((-1, -.35), (-1, .35), (1, -.35), (1, .35))):
        place("RibSleeper_%d" % i, board_mesh("RibSleeper_%d" % i, 1.0, .08, .05, .004, 0, 3, rng), col, raw,
              (ex * 4.98, -2.75 + dy, 0))
    bark = simple_material("Bark", (0.105, 0.066, 0.042), 0.95, 14.0, 0.55, 1.0, 0.25)
    logs = [cylinder_mesh("Log_%d" % i, 0.17, 3.0, 18, 0.88, 0.05, rng, 6) for i in range(2)]
    n = 0
    for row in range(3):
        for j in range(4 - row):
            place("Log_%02d" % n, logs[n % 2], col, bark,
                  (-6.75 + (j + row * .5) * 0.35, 2.75, 0.17 + row * 0.30),
                  (deg(90), 0, rng.uniform(-.03, .03)))
            n += 1


def build_trestles(rng):
    """ขาหยั่งรองกระดูกงู: หัวไม้สัมผัสท้องกระดูกงูพอดี"""
    col, mat = ensure_collection("Trestles"), wood_material("Raw")
    for i, x in enumerate((-2.55, -0.85, 0.85, 2.55)):
        top = CFG.BOAT_Z + hull_keel_z(2 * (abs(x) - .046) / CFG.BOAT_LENGTH) - CFG.KEEL_H - 0.002
        # คานบนสั้น เพื่อให้แผ่นท้องเลื่อนเข้ามาได้โดยไม่ชน
        beam("Trestle_%d_Head" % i, col, mat, (x, -.42, top - .10), (x, .42, top - .10), .09, .10, rng)
        for a, sy in enumerate((-1, 1)):
            for b, sx in enumerate((-1, 1)):
                beam("Trestle_%d_Leg%d%d" % (i, a, b), col, mat,
                     (x + sx * .17, sy * .46, 0.0), (x + sx * .045, sy * .30, top - .07), .05, .05, rng)
        beam("Trestle_%d_Brace" % i, col, mat, (x + .115, -.40, top * .38), (x + .115, .40, top * .38),
             .03, .06, rng)


def build_props(rng):
    """โต๊ะช่าง ค้อนไม้ สิ่ว และขี้กบม้วนบนพื้น"""
    col, raw, peg = ensure_collection("Props"), wood_material("Raw"), wood_material("Peg")
    steel = simple_material("Steel", (0.30, 0.31, 0.32), 0.32, 30.0, 0.2, 0.1)
    steel.node_tree.nodes[-2].inputs["Metallic"].default_value = 1.0
    bx, by = 5.9, 2.55
    for i in range(3):
        beam("Bench_Top_%d" % i, col, raw, (bx - .85, by - .22 + i * .22, .80),
             (bx + .85, by - .22 + i * .22, .80), .21, .055, rng)
    for i, (sx, sy) in enumerate(((-1, -1), (1, -1), (-1, 1), (1, 1))):
        beam("Bench_Leg_%d" % i, col, raw, (bx + sx * .72, by + sy * .24, 0), (bx + sx * .72, by + sy * .24, .80),
             .08, .08, rng)
    place("Mallet_Head", board_mesh("Mallet_Head", .17, .09, .10, .01, 0, 3, rng), col, peg,
          (bx - .3, by - .05, .856), (0, 0, .5))
    place("Mallet_Handle", cylinder_mesh("Mallet_Handle", .015, .30, 10), col, raw,
          (bx - .26, by - .12, .906), (deg(90), 0, .5))
    place("Chisel_Blade", board_mesh("Chisel_Blade", .16, .024, .005, .001, 0, 2), col, steel,
          (bx + .25, by - .12, .858), (0, 0, -.4))
    place("Chisel_Handle", cylinder_mesh("Chisel_Handle", .015, .12, 10, .8), col, peg,
          (bx + .32, by - .15, .872), (deg(90), 0, deg(90) - .4))
    # ขี้กบ: ริบบิ้นม้วน 4 แบบ ใช้ซ้ำ
    curls = []
    for v in range(4):
        co, fa, gr = [], [], []
        turns, r0, w = rng.uniform(1.1, 2.2), rng.uniform(.012, .024), rng.uniform(.014, .030)
        for i in range(26):
            f = i / 25
            a, r = f * turns * 6.283, r0 * (1 + 0.9 * f)
            for e in (0, 1):
                co.append((r * math.cos(a), e * w + f * w * .7, r * math.sin(a) + r0 * 1.7))
                gr.append((a * r, e * w, 0.0))
        fa = [(2 * i, 2 * i + 1, 2 * i + 3, 2 * i + 2) for i in range(25)]
        curls.append(finish_mesh("Shaving_%d" % v, co, fa, gr, [0.0] * len(co), 60))
    for i in range(CFG.SHAVINGS):
        s = rng.uniform(.6, 1.5)
        place("Shaving_%03d" % i, curls[i % 4], col, peg,
              (rng.gauss(0, 2.4), rng.gauss(0, 0.75), 0.001), (0, 0, rng.uniform(0, 6.28)), (s, s, s))


def palm_mesh(name, rng):
    """มะพร้าว low-poly: ลำต้นโค้ง + ทางใบห้อย"""
    co, fa = [], []
    H, lean = rng.uniform(7, 10), rng.uniform(.6, 1.8)
    for i in range(7):
        f = i / 6
        r = 0.20 * (1 - .5 * f)
        for j in range(6):
            a = j * math.pi / 3
            co.append((lean * f * f + r * math.cos(a), r * math.sin(a), H * f))
    for i in range(6):
        for j in range(6):
            fa.append((i * 6 + j, i * 6 + (j + 1) % 6, (i + 1) * 6 + (j + 1) % 6, (i + 1) * 6 + j))
    nt = len(fa)
    for fr in range(15):
        az, el, L = fr * 2.4 + rng.uniform(-.2, .2), rng.uniform(.0, 1.0), rng.uniform(2.4, 3.4)
        d, side = Vector((math.cos(az), math.sin(az), 0)), Vector((-math.sin(az), math.cos(az), 0))
        base = len(co)
        for i in range(8):
            f = i / 7
            c = Vector((lean, 0, H)) + d * L * f * (1 - .15 * f) + Vector((0, 0, L * (el * f - 1.15 * f * f)))
            w = 0.42 * math.sin(math.pi * min(1, .12 + f * .88)) + .02
            co += [tuple(c + side * w - Vector((0, 0, w * .7))), tuple(c), tuple(c - side * w - Vector((0, 0, w * .7)))]
        for i in range(7):
            for j in (0, 1):
                fa.append((base + i * 3 + j, base + i * 3 + j + 1, base + i * 3 + j + 4, base + i * 3 + j + 3))
    return finish_mesh(name, co, fa, smooth=0), nt


def build_river(rng):
    col = ensure_collection("Background")
    grass = simple_material("Foliage", (0.045, 0.080, 0.020), 0.75, 9.0, 0.75, 1.0, 0.35)
    leaf = simple_material("PalmLeaf", (0.060, 0.100, 0.028), 0.55, 2.0, 0.4, 0.2, 0.3)
    mud = simple_material("Mud", (0.115, 0.082, 0.050), 0.95, 1.2, 0.4, 0.8)
    trunk = simple_material("Trunk", (0.13, 0.10, 0.075), 0.95, 5.0, 0.4, 0.6)
    house = simple_material("FarHouse", (0.16, 0.115, 0.085), 0.9, 2.0, 0.4, 0.3)
    tin = simple_material("FarRoof", (0.22, 0.12, 0.085), 0.6, 3.0, 0.3, 0.2)
    quad = lambda nm, x, ya, yb, za, zb: finish_mesh(
        nm, [(-x, ya, za), (x, ya, za), (x, yb, zb), (-x, yb, zb)], [(0, 1, 2, 3)], smooth=0)
    place("Water", quad("Water", 160, 4.2, 48, 0, 0), col, water_material(), (0, 0, CFG.WATER_Z))
    place("FarBank", quad("FarBank", 160, 46, 58, 0, 2.2), col, grass, (0, 0, CFG.WATER_Z - .25))
    place("FarLand", quad("FarLand", 260, 57, 260, 0, 0), col, grass, (0, 0, .55))
    place("NearLand", quad("NearLand", 60, -40, 5.4, 0, -1.4), col, mud, (0, 0, -.75))
    # พุ่มไม้ฝั่งตรงข้ามและหลังโรง
    blob = []
    for v in range(3):
        co, fa, nu, nv = [], [], 40, 22
        for i in range(nv + 1):
            for j in range(nu):
                t, p = math.pi * i / nv, 2 * math.pi * j / nu
                d = Vector((math.sin(t) * math.cos(p), math.sin(t) * math.sin(p), math.cos(t)))
                r = 1 + .38 * noise.noise(d * 1.7 + Vector((v * 9, 0, 0))) + .20 * noise.noise(d * 5.5) \
                    + .10 * noise.noise(d * 15)
                co.append((r * math.sin(t) * math.cos(p) * 1.5, r * math.sin(t) * math.sin(p), r * math.cos(t)))
        for i in range(nv):
            for j in range(nu):
                fa.append((i * nu + j, i * nu + (j + 1) % nu, (i + 1) * nu + (j + 1) % nu, (i + 1) * nu + j))
        blob.append(finish_mesh("Bush_%d" % v, co, fa, smooth=180))
    for i in range(70):
        s = rng.uniform(1.6, 4.2)
        place("Bush_%02d" % i, blob[i % 3], col, grass,
              (-92 + i * 2.7 + rng.uniform(-1, 1), rng.uniform(56, 66), .6 + s * .4), (0, 0, rng.uniform(0, 6)), (s, s, s))
    for i in range(16):
        s = rng.uniform(.8, 1.7)
        place("NearBush_%02d" % i, blob[i % 3], col, grass,
              (rng.uniform(-18, 18), rng.uniform(-14, -8.5), -.6 + s * .3), (0, 0, rng.uniform(0, 6)), (s, s, s))
    palms = [palm_mesh("Palm_%d" % i, rng) for i in range(3)]
    for me, nt in palms:
        me.materials.append(trunk)
        me.materials.append(leaf)
        me.polygons.foreach_set("material_index", [0 if i < nt else 1 for i in range(len(me.polygons))])
    spots = [(-62 + i * 7.4 + rng.uniform(-2.5, 2.5), rng.uniform(55, 62), .4) for i in range(18)]
    spots += [(-13.5, 5.6, -1.3), (12.8, 7.0, -1.6)]
    for i, p in enumerate(spots):
        ob = place("Palm_%02d" % i, palms[i % 3][0], col, None, p, (0, 0, rng.uniform(0, 6.28)))
        sway(ob, rng)
    # บ้านยกใต้ถุนฝั่งตรงข้าม 2 หลัง (เห็นเป็นเงาไกลๆ)
    for h, (x, y) in enumerate(((-17, 53), (21, 54))):
        for j, (dx, dy) in enumerate(((-2.4, -1.5), (2.4, -1.5), (-2.4, 1.5), (2.4, 1.5))):
            place("House%d_Leg%d" % (h, j), cylinder_mesh("House%d_Leg%d" % (h, j), .14, 3.4, 6), col, house, (x + dx, y + dy, -1.4))
        place("House%d_Body" % h, board_mesh("House%d_Body" % h, 5.6, 3.8, 2.3, .02), col, house, (x, y, 2.0))
        r = [(-3.4, -2.7, 0), (3.4, -2.7, 0), (3.4, 0, 2.2), (-3.4, 0, 2.2), (-3.4, 2.7, 0), (3.4, 2.7, 0)]
        place("House%d_Roof" % h, finish_mesh("House%d_Roof" % h, r, [(0, 1, 2, 3), (3, 2, 5, 4), (0, 3, 4), (1, 5, 2)], smooth=0),
              col, tin, (x, y, 4.2))


def sway(ob, rng):
    """ลมอ่อน: ต้นไม้เอนช้าๆ ด้วยคีย์ไม่กี่ตัว"""
    base = ob.rotation_euler.copy()
    amp, ph = rng.uniform(.010, .022), rng.uniform(0, 6)
    for f in range(CFG.FRAME_START - 20, CFG.FRAME_END + 41, 40):
        ob.rotation_euler = Euler((amp * math.sin(f / 32 + ph), amp * .7 * math.cos(f / 41 + ph), base.z))
        ob.keyframe_insert("rotation_euler", frame=f)


def build_dust(rng):
    """ฝุ่น 3 ชั้น = 3 mesh เล็ก ลอยสวนกันช้าๆ แทน particle system"""
    col, mat = ensure_collection("Atmosphere"), dust_material()
    per = CFG.DUST_COUNT // 3
    for layer in range(3):
        co, fa = [], []
        for _ in range(per):
            c = Vector((rng.uniform(-6.5, 6.5), rng.uniform(-3.6, 3.6), rng.uniform(.15, 3.2)))
            r = rng.uniform(.0014, .0034)
            i = len(co)
            co += [tuple(c + Vector(v) * r) for v in ((1, 1, 1), (1, -1, -1), (-1, 1, -1), (-1, -1, 1))]
            fa += [(i, i + 1, i + 2), (i, i + 3, i + 1), (i, i + 2, i + 3), (i + 1, i + 3, i + 2)]
        ob = place("Dust_%d" % layer, finish_mesh("Dust_%d" % layer, co, fa, smooth=0), col, mat, (0, 0, 0))
        d = Vector((rng.uniform(-.5, .5), rng.uniform(-.35, .35), rng.uniform(-.30, .12)))
        for f, m in ((CFG.FRAME_START, -.5), (CFG.FRAME_END, .5)):
            ob.location = d * m
            ob.rotation_euler = (0.03 * m, 0.02 * m, (.10 - .10 * layer) * m)
            ob.keyframe_insert("location", frame=f)
            ob.keyframe_insert("rotation_euler", frame=f)
        set_interpolation(ob, "LINEAR")
        ob.visible_shadow = False
    if CFG.HAZE_DENSITY > 0:
        ob = place("Haze", board_mesh("Haze", 15.5, 10.5, 6.4, .01), col, haze_material(), (0, -.4, -.02))
        ob.display_type = "WIRE"
        ob.visible_shadow = False


def animate_water():
    import bpy
    tree = bpy.data.materials[CFG.PREFIX + "Water"].node_tree
    tree.animation_data_clear()
    for name, speed in (("WaveBig", .018), ("WaveSmall", .030)):
        sock = tree.nodes[name].inputs["W"]
        for f in (CFG.FRAME_START, CFG.FRAME_END):
            sock.default_value = f * speed
            sock.keyframe_insert("default_value", frame=f)
    set_interpolation(tree, "LINEAR")


def build_environment():
    begin_stage()
    # ใช้ rng คนละตัวต่อหมวด: แก้หมวดหนึ่งแล้วหมวดอื่นหน้าตาไม่เปลี่ยน
    for i, fn in enumerate((build_floor, build_shed, build_piles, build_trestles, build_props,
                            build_river, build_dust)):
        fn(random.Random(CFG.SEED * 100 + i))
    animate_water()
    prune_stage(STAGE)
