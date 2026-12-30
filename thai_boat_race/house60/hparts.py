# -*- coding: utf-8 -*-
# =============================================================================
# HPARTS : ชิ้นส่วนบ้านทั้งหมด แยก object ทุกชิ้น + ตั้งเวลาเข้าที่ด้วย snap()
# =============================================================================
import math
import random

import bpy
from mathutils import Matrix, Vector

from boat_assembly.config import CFG
from boat_assembly.geometry import board_mesh, cylinder_mesh, finish_mesh
from boat_assembly.materials import NodeKit, ensure_material, finish_surface, simple_material, wood_material
from boat_assembly.objects import ensure_collection, ensure_object, set_interpolation
from clip60.details import ball, flat_material
from clip60.snap import key, snap, sound
from .hsettings import HOUSE

HSTAGE = "house"


def box(name, sx, sy, sz, c=.006):
    """กล่องลบมุม กึ่งกลาง x,y ฐานที่ z=0 (มีพิกัดลายไม้ในตัว)"""
    if sx >= sy:
        return board_mesh(name, sx, sy, sz, c, 0, 2)
    me = board_mesh(name, sy, sx, sz, c, 0, 2)
    me.transform(Matrix.Rotation(math.pi / 2, 4, "Z"))
    return me


def hput(name, me, col, mat, loc, rot=None):
    ob = ensure_object(name, me, col, HSTAGE, mat)
    ob.rotation_mode = "QUATERNION"
    ob.scale, ob.location = (1, 1, 1), loc
    ob.rotation_quaternion = rot or (1, 0, 0, 0)
    return ob


def concrete_material(name, color, rough=.9):
    """ปูน: ด่าง ฟองอากาศ รอยไม้แบบ"""
    mat, k = ensure_material(name)
    co = k.new("ShaderNodeNewGeometry").outputs["Position"]
    a, b = k.noise(co, 2.2, 4, .6), k.noise(co, 42, 2, .6)
    pit = k.new("ShaderNodeTexVoronoi", Vector=co, Scale=26.0).outputs["Distance"]
    v = k.math("MULTIPLY", k.remap(a, .3, .7, .78, 1.16), k.remap(b, .3, .7, .92, 1.06))
    v = k.math("MULTIPLY", v, k.remap(pit, .05, .13, .72, 1.0))
    hsv = k.new("ShaderNodeHueSaturation", Value=v, Color=(*color, 1))
    h = k.math("ADD", k.math("MULTIPLY", b, .5), k.remap(pit, .04, .14, 0, .6))
    bump = k.new("ShaderNodeBump", Strength=.35, Distance=.006, Height=h)
    finish_surface(k, Base_Color=hsv.outputs[0], Roughness=rough, Normal=bump.outputs[0])
    return mat


def brick_material():
    mat, k = ensure_material("Brick")
    rnd = k.new("ShaderNodeObjectInfo").outputs["Random"]
    co = k.new("ShaderNodeNewGeometry").outputs["Position"]
    n = k.noise(co, 30, 3, .65)
    col = k.mix(rnd, (.50, .155, .070), (.32, .085, .042))
    hsv = k.new("ShaderNodeHueSaturation", Value=k.math("MULTIPLY", k.remap(n, .3, .7, .8, 1.15), k.remap(rnd, 0, 1, .85, 1.15)), Color=col)
    b = k.new("ShaderNodeBump", Strength=.5, Distance=.006, Height=n)
    finish_surface(k, Base_Color=hsv.outputs[0], Roughness=.92, Normal=b.outputs[0])
    return mat


def wall_material():
    """ปูนฉาบ -> สีครีม ไล่ขึ้นตามความสูง (node ชื่อ PaintZ)"""
    mat, k = ensure_material("WallSkin")
    pos = k.new("ShaderNodeNewGeometry").outputs["Position"]
    z = k.new("ShaderNodeSeparateXYZ", Vector=pos).outputs[2]
    front = k.new("ShaderNodeValue")
    front.name = "PaintZ"
    wob = k.math("MULTIPLY", k.math("SUBTRACT", k.noise(pos, 5.0, 2), .5), .22)
    mask = k.remap(k.math("SUBTRACT", k.math("ADD", front.outputs[0], wob), z), 0, .03)
    n, f = k.noise(pos, 3.0, 4, .6), k.noise(pos, 55, 2)
    cement = k.new("ShaderNodeHueSaturation", Value=k.remap(n, .3, .7, .75, 1.15), Color=(.33, .32, .30, 1)).outputs[0]
    dado = k.remap(z, .90, .905, 0, 1)
    paint = k.mix(dado, (.10, .34, .33), (.86, .72, .50))
    paint = k.mix(k.remap(n, .35, .7, .0, .12), paint, (.55, .46, .34))
    b = k.new("ShaderNodeBump", Strength=.18, Distance=.004, Height=f)
    finish_surface(k, Base_Color=k.mix(mask, cement, paint), Roughness=k.remap(mask, 0, 1, .92, .55), Normal=b.outputs[0])
    return mat


def glow_material(name, color, strength):
    """วัสดุที่เปิดไฟได้ (node ชื่อ Glow)"""
    mat, k = ensure_material(name)
    v = k.new("ShaderNodeValue")
    v.name = "Glow"
    b = finish_surface(k, Base_Color=(*color, 1), Roughness=.12)
    b.inputs["Emission Color"].default_value = (1.0, .62, .26, 1)
    k.link(v.outputs[0], b.inputs["Emission Strength"])
    t = mat.node_tree
    t.animation_data_clear()
    s = v.outputs[0]
    on = HOUSE.LIGHTS_ON
    for f, a in ((1, 0), (on - 1, 0), (on, strength), (on + 2, strength * .2), (on + 4, strength)):
        s.default_value = a
        s.keyframe_insert("default_value", frame=f)
    set_interpolation(t, "CONSTANT")
    return mat


def roof_z(y):
    H = HOUSE
    return H.TOP + .22 + H.SLOPE * (H.D / 2 - abs(y - H.D / 2))


def in_open(wall, a, z):
    """จุดนี้อยู่ในช่องประตู/หน้าต่างหรือไม่ (a = แกนตามกำแพง, z วัดจากพื้น)"""
    H = HOUSE
    if wall == "front":
        return (H.DOOR[0] < a < H.DOOR[1] and z < H.DOOR[2]) or (H.WIN[0] < a < H.WIN[1] and H.WIN[2] < z < H.WIN[3])
    return wall in ("right", "left") and H.SIDE_WIN[0] < a < H.SIDE_WIN[1] and H.SIDE_WIN[2] < z < H.SIDE_WIN[3]


def build_house():
    H, rng = HOUSE, random.Random(5)
    W, D, F, T = H.W, H.D, H.FLOOR, H.TOP
    root = ensure_collection("House")
    col = {k: ensure_collection("H_" + k, root) for k in ("Steel", "Concrete", "Brick", "Openings", "Roof", "Skin", "Porch", "Garden")}
    con = concrete_material("Concrete", (.42, .41, .385))
    steel = flat_material("Rebar", (.30, .17, .11), .5, .85)
    gal = flat_material("Galvanised", (.55, .57, .60), .35, 1.0)
    wood, dark = wood_material("Plank"), wood_material("Rib")
    white = flat_material("WhiteFrame", (.82, .81, .77), .4)

    # 1) เหล็กเส้น 6 ต้น: เส้นยืน 4 + ปลอก 4
    bar, n = cylinder_mesh("Bar", .013, T - .05, 8), 0
    co, fa = [], []
    for k in range(4):
        a, b = [(-.075, -.075), (.075, -.075), (.075, .075), (-.075, .075)][k], [(.075, -.075), (.075, .075), (-.075, .075), (-.075, -.075)][k]
        i = len(co)
        dx, dy = (0, .008) if k % 2 == 0 else (.008, 0)
        co += [(p[0] + s * dx, p[1] + s * dy, z) for p in (a, b) for s in (-1, 1) for z in (-.008, .008)]
        fa += [(i, i + 1, i + 5, i + 4), (i + 2, i + 3, i + 7, i + 6), (i, i + 2, i + 6, i + 4), (i + 1, i + 3, i + 7, i + 5)]
    stir = finish_mesh("Stirrup", co, fa, smooth=0)
    posts = [(-W, 0), (0, 0), (W, 0), (-W, D), (0, D), (W, D)]
    for q, (x, y) in enumerate(posts):
        t0 = 5 + 10 * q
        for i, (dx, dy) in enumerate(((-.07, -.07), (.07, -.07), (.07, .07), (-.07, .07))):
            ob = hput("Bar_%d_%d" % (q, i), bar, col["Steel"], steel, (x + dx, y + dy, .02))
            snap(ob, t0 + i, "metal", .55, (0, 0, 1.5), (.25, .1, 0), 4, silent=i % 2 == 1)
        for i in range(5):
            ob = hput("Stirrup_%d_%d" % (q, i), stir, col["Steel"], steel, (x, y, .35 + i * .52))
            snap(ob, t0 + 4 + i, "nail", .4, (0, 0, .8), (0, 0, 1.5), 4, silent=i % 2 == 1)
    # 2) พื้นปูน 12 แผ่น
    for i in range(4):
        for j in range(3):
            sx, sy = (2 * W + .3) / 4, (D + .3) / 3
            ob = hput("Slab_%d%d" % (i, j), box("Slab_%d%d" % (i, j), sx - .004, sy - .004, F, .008), col["Concrete"], con,
                      (-W - .15 + sx * (i + .5), -.15 + sy * (j + .5), 0))
            snap(ob, 79 + 4 * (j * 4 + i), "concrete", .9, (0, 0, 1.1), (.15, .1, 0), 6)
    # 3) เสา 4) คาน
    pole = box("Column", .20, .20, T - F, .008)
    for q, (x, y) in enumerate(posts):
        ob = hput("Column_%d" % q, pole, col["Concrete"], con, (x, y, F))
        snap(ob, 140 + 7 * q, "concrete", 1.0, (0, 0, 1.6), (0, 0, .5), 7)
    beams = [(0, 0, 2 * W + .2, .2), (0, D, 2 * W + .2, .2), (-W, D / 2, .2, D - .2), (W, D / 2, .2, D - .2), (0, D / 2, .2, D - .2)]
    for i, (x, y, sx, sy) in enumerate(beams):
        ob = hput("Beam_%d" % i, box("Beam_%d" % i, sx, sy, .20, .008), col["Concrete"], con, (x, y, T))
        snap(ob, 194 + 7 * i, "concrete", 1.0, (0, 0, 1.0), (.2, .2, 0), 7)
    # 5) อิฐ: วางสลับแนว เว้นช่องประตูหน้าต่าง
    mat = brick_material()
    bl, bw, bh = H.BRICK
    shapes = {(r, d): box("Brick_%s_%d" % (r, d), *((bl * d / 2 - .008, bw) if r == "x" else (bw, bl * d / 2 - .008)), bh - .008, .006)
              for r in "xy" for d in (1, 2)}
    walls = (("front", "x", 0, -W + .1, W - .1), ("right", "y", W, .1, D - .1), ("back", "x", D, -W + .1, W - .1), ("left", "y", -W, .1, D - .1))
    order = []
    for wall, ax, fixed, a0, a1 in walls:
        rows = 16 + (9 if ax == "y" else 0)
        for r in range(rows):
            z = r * bh + (.20 if r >= 16 else 0)
            a = a0 - (bl / 2 if r % 2 else 0)
            while a < a1 - .02:
                cells = [(a, 2)] if not any(in_open(wall, a + bl * f, z + bh / 2) for f in (.1, .4, .6, .9)) and a >= a0 - .01 and a + bl <= a1 + .06 else [(a, 1), (a + bl / 2, 1)]
                for s, d in cells:
                    mid = s + bl * d / 4
                    ok = a0 - .01 <= s and s + bl * d / 2 <= a1 + .10 and not in_open(wall, mid, z + bh / 2)
                    if r >= 16:
                        ok = ok and F + z + bh < roof_z(mid + (bl * d / 4 if mid > D / 2 else -bl * d / 4)) - .10
                    if ok:
                        order.append((wall, ax, fixed, mid, z, d, r))
                a += bl
    groups = {"front": [], "side": []}
    for o in order:
        groups["front" if o[0] in ("front", "right") else "side"].append(o)
    for g, (f0, f1) in (("front", (236, 322)), ("side", (336, 378))):
        lst = sorted(groups[g], key=lambda o: (o[6] + rng.uniform(0, 1.2), o[0], o[3]))
        last = -9
        for i, (wall, ax, fixed, mid, z, d, r) in enumerate(lst):
            at = f0 + (f1 - f0) * i / len(lst)
            p = (mid, fixed, F + z) if ax == "x" else (fixed, mid, F + z)
            ob = hput("Bk_%s_%04d" % (g, i), shapes[(ax, d)], col["Brick"], mat, p)
            out = {"front": (0, -.5, .5), "right": (.5, 0, .5), "back": (0, .5, .5), "left": (-.5, 0, .5)}[wall]
            quiet = at - last < 1.45
            snap(ob, round(at), "brick", .35 + .25 * rng.random(), out, (rng.uniform(-.8, .8), 0, rng.uniform(-.8, .8)), 4, silent=quiet)
            if not quiet:
                last = at
    n_brick = len(order)
    # 6) วงกบ บานเกล็ด กระจก ประตู
    glass = glow_material("WindowGlass", (.10, .16, .18), 1.5)
    door_m = dark
    t = 391
    wins = [("Front", "x", H.WIN, 0.0, -1), ("Right", "y", H.SIDE_WIN, W, 1), ("Left", "y", H.SIDE_WIN, -W, -1)]
    for nm, ax, (a0, a1, z0, z1), fixed, sg in wins:
        ln, ht, mid, zm = a1 - a0, z1 - z0, (a0 + a1) / 2, F + z0
        P = (lambda a, z, o=0.0, fixed=fixed, sg=sg, ax=ax: (a, fixed + sg * o, z) if ax == "x" else (fixed + sg * o, a, z))
        B = (lambda n, s, h, th=.16, ax=ax: box(n, s, th, h) if ax == "x" else box(n, th, s, h))
        out = (0, -.6, .1) if ax == "x" else (.6 * sg, 0, .1)
        for i, (s, h, a, z) in enumerate(((ln, .06, mid, zm), (ln, .06, mid, zm + ht - .06), (.06, ht - .12, a0 + .03, zm + .06), (.06, ht - .12, a1 - .03, zm + .06), (.045, ht - .12, mid, zm + .06))):
            ob = hput("Win%s_F%d" % (nm, i), B("Win%s_F%d" % (nm, i), s, h), col["Openings"], white, P(a, z, .02))
            snap(ob, t, "wood", .5, out, (0, 0, .4), 5, silent=nm == "Left")
            t += 2 if nm != "Left" else 0
        for i in (0, 1):
            ob = hput("Win%s_G%d" % (nm, i), B("Win%s_G%d" % (nm, i), ln / 2 - .08, ht - .12, .012), col["Openings"], glass, P(mid + (i - .5) * (ln / 2 - .02), zm + .06))
            snap(ob, t + 1, "glass", .7, out, (0, 0, .3), 5, silent=nm == "Left")
            t += 4 if nm != "Left" else 0
        sill = hput("Win%s_Sill" % nm, B("Win%s_Sill" % nm, ln + .16, .05, .30), col["Openings"], con, P(mid, zm - .05, .05))
        snap(sill, t, "concrete", .5, out, fly=5, silent=nm == "Left")
        t += 3 if nm != "Left" else 0
    d0, d1, dh = H.DOOR
    for i, (s, h, x, z) in enumerate(((.06, dh, d0 + .03, F), (.06, dh, d1 - .03, F), (d1 - d0, .06, (d0 + d1) / 2, F + dh - .06))):
        ob = hput("DoorFrame_%d" % i, box("DoorFrame_%d" % i, s, .18, h), col["Openings"], white, (x, -.01, z))
        snap(ob, 428 + 2 * i, "wood", .6, (0, -.6, .2), fly=5)
    me = board_mesh("Door", dh - .08, d1 - d0 - .13, .045, .006, 0, 4)
    me.transform(Matrix.Translation(((d1 - d0 - .13) / 2, 0, (dh - .08) / 2)) @ Matrix.Rotation(-math.pi / 2, 4, "Y") @ Matrix.Rotation(math.pi / 2, 4, "X"))
    door = hput("Door", me, col["Openings"], door_m, (d0 + .065, -.01, F + .01))
    snap(door, 436, "wood", 1.0, (0, -.8, 0), (0, 0, -.8), 6)
    co, fa = [], []
    ball(co, fa, (0, 0, 0), .035, 6, 10)
    knob = hput("DoorKnob", finish_mesh("DoorKnob", co, fa, smooth=180), col["Openings"], gal, (d1 - .17, -.07, F + 1.0))
    snap(knob, 441, "nail", .6, (0, -.3, 0), fly=4)
    # ประตูเปิดตอนย้ายเข้า
    a = hshot_move()
    for f, r in ((a + 4, 0), (a + 11, -1.9), (a + 13, -1.75), (a + 15, -1.8)):
        door.rotation_quaternion = Matrix.Rotation(-r if r else 0, 4, "Z").to_quaternion().inverted()
        door.keyframe_insert("rotation_quaternion", frame=f)
    knob.scale = (1, 1, 1)
    knob.keyframe_insert("scale", frame=a + 3)
    knob.scale = (0, 0, 0)
    knob.keyframe_insert("scale", frame=a + 4)
    sound(a + 5, "door", .8)
    # 7) โครงหลังคาเหล็ก + แป
    yr, ye = D / 2, -H.EAVE_Y
    L = math.hypot(yr - ye, H.SLOPE * (yr - ye))
    ang = math.atan(H.SLOPE)
    raf = box("RafterSteel", .05, L, .09, .004)
    tie = box("TieSteel", .05, D + .2, .06, .004)
    king = box("KingPost", .05, .05, H.SLOPE * D / 2 - .05, .004)
    xs = [-W - .25, -W * .5, 0, W * .5, W + .25]
    for i, x in enumerate(xs):
        t = 451 + 6 * i
        if 0 < i < 4:
            snap(hput("Tie_%d" % i, tie, col["Roof"], gal, (x, D / 2, T + .20)), t, "metal", .7, (0, 0, .9), (0, 0, .4), 5)
            snap(hput("King_%d" % i, king, col["Roof"], gal, (x, D / 2, T + .24)), t + 1, "metal", .5, (0, 0, .7), fly=4, silent=True)
        for s in (-1, 1):
            y = D / 2 + s * (yr - ye) / 2
            q = Matrix.Rotation(-s * ang, 4, "X").to_quaternion()
            ob = hput("Raf_%d_%d" % (i, s), raf, col["Roof"], gal, (x, y, roof_z(y) - .02), q)
            snap(ob, t + 2 + (s > 0) * 2, "metal", .75, (0, -.2 * s, .9), (0, 0, .5), 5)
    pur = box("Purlin", 2 * W + 1.0, .05, .04, .003)
    for i in range(7):
        for s in (-1, 1):
            f = (i + .4) / 7
            y = D / 2 + s * (yr - ye) * (1 - f)
            ob = hput("Purlin_%d_%d" % (i, s), pur, col["Roof"], gal, (0, y, roof_z(y) + .075), Matrix.Rotation(-s * ang, 4, "X").to_quaternion())
            snap(ob, 482 + 2 * i + (s > 0), "metal", .45, (0, 0, .6), fly=4)
    # 8) กระเบื้องหลังคา
    tile_m = simple_material("RoofTile", (.40, .085, .045), .48, 9.0, .22, .15, .20)
    co, fa, nu = [], [], 9
    for e, y in ((0, -.20), (1, .20)):
        for k in range(nu):
            u = k / (nu - 1)
            z = .028 * math.sin(u * 2 * math.pi) + (.012 if e == 0 else 0)
            co += [((u - .5) * .372, y, z), ((u - .5) * .372, y, z - .012)]
    for k in range(nu - 1):
        a0, b0 = 2 * k, 2 * nu + 2 * k
        fa += [(a0, a0 + 2, b0 + 2, b0), (a0 + 1, b0 + 1, b0 + 3, a0 + 3), (a0, a0 + 1, a0 + 3, a0 + 2), (b0, b0 + 2, b0 + 3, b0 + 1)]
    tile = finish_mesh("Tile", co, fa, smooth=50)
    nx, ny = 17, 9
    tiles = []
    for s in (-1, 1):
        for j in range(ny):
            for i in range(nx):
                f = (j + .5) / ny
                y = D / 2 + s * (yr - ye + .02) * (1 - f)
                tiles.append((s, j, i, (-W - .5 + (2 * W + 1.0) * (i + .5) / nx, y, roof_z(y) + .15 + .004 * (j % 2))))
    tiles.sort(key=lambda q: (q[1] * nx + (q[2] if q[1] % 2 == 0 else nx - q[2]) + (3 if q[0] > 0 else 0)))
    last = -9
    for i, (s, j, k, p) in enumerate(tiles):
        at = 511 + 86 * i / len(tiles)
        q = Matrix.Rotation(-s * ang, 4, "X") @ (Matrix.Rotation(math.pi, 4, "Z") if s > 0 else Matrix.Identity(4))
        ob = hput("Tile_%03d" % i, tile, col["Roof"], tile_m, p, q.to_quaternion())
        quiet = at - last < 1.45
        snap(ob, round(at), "tile", .35 + .2 * rng.random(), (0, s * .15, .55), (rng.uniform(-.6, .6), 0, rng.uniform(-.6, .6)), 4, silent=quiet)
        if not quiet:
            last = at
    cap = cylinder_mesh("RidgeCap", .11, .56, 14, .92)
    cap.transform(Matrix.Translation((-.27, 0, 0)) @ Matrix.Rotation(math.pi / 2, 4, "Y"))
    for i in range(11):
        ob = hput("Ridge_%02d" % i, cap, col["Roof"], tile_m, (-W - .26 + i * .552, D / 2, roof_z(D / 2) + .13))
        snap(ob, 598 + i, "tile", .6, (0, 0, .5), fly=4)
    # 9) ฉาบปูน: แผ่นผิวรอบช่องเปิด
    skin, panels = wall_material(), []
    off = bw / 2 + .055
    for wall, a0, a1, op in (("front", -W - .12, W + .12, (H.WIN, (d0, d1, 0, dh))), ("right", -.12, D + .12, (H.SIDE_WIN,)),
                             ("left", -.12, D + .12, (H.SIDE_WIN,)), ("back", -W - .12, W + .12, ())):
        cuts = sorted({a0, a1, *[c for o in op for c in o[:2]]})
        for c0, c1 in zip(cuts, cuts[1:]):
            hole = next((o for o in op if o[0] <= (c0 + c1) / 2 <= o[1]), None)
            spans = [(0, T + .2 - F)] if hole is None else [q for q in ((0, hole[2]), (hole[3], T + .2 - F)) if q[1] - q[0] > .02]
            panels += [(wall, c0, c1, z0, z1) for z0, z1 in spans]
    for i, (wall, c0, c1, z0, z1) in enumerate(panels):
        s, m, h = c1 - c0, (c0 + c1) / 2, z1 - z0
        front = wall in ("front", "back")
        me = box("Skin_%02d" % i, s, .03, h, .001) if front else box("Skin_%02d" % i, .03, s, h, .001)
        p = {"front": (m, -off, F + z0), "back": (m, D + off, F + z0), "right": (W + off, m, F + z0), "left": (-W - off, m, F + z0)}[wall]
        d = {"front": (0, -.7, 0), "back": (0, .7, 0), "right": (.7, 0, 0), "left": (-.7, 0, 0)}[wall]
        snap(hput("Skin_%02d" % i, me, col["Skin"], skin, p), 619 + 2.5 * i, "plaster", .7, d, fly=5)
    for s, x in ((1, W + off), (-1, -W - off)):
        y0, y1, zt = -.12, D + .12, T + .2
        zr = roof_z(D / 2) - .03
        me = finish_mesh("Gable_%d" % s, [(0, y0, 0), (0, y1, 0), (0, D / 2, zr - zt)], [(0, 1, 2)], smooth=0)
        snap(hput("Gable_%d" % s, me, col["Skin"], skin, (x, 0, zt)), 654, "plaster", .8, (s * .7, 0, 0), fly=5, silent=s < 0)
    tr = skin.node_tree
    tr.animation_data_clear()
    pz = tr.nodes["PaintZ"].outputs[0]
    for f, v in ((1, -1), (666, .1), (698, 4.7), (699, 50)):
        pz.default_value = v
        pz.keyframe_insert("default_value", frame=f)
    set_interpolation(tr, "LINEAR")
    sound(666, "spray", .8)
    # 10) เฉลียงไม้ บันได ราว
    P = col["Porch"]
    pk = board_mesh("DeckPlank", 5.0, .142, .035, .004, .001, 8, rng)
    for i in range(5):
        for s in (-1, 1):
            snap(hput("DeckLeg_%d_%d" % (i, s), box("DeckLeg", .09, .09, F - .035), P, dark, (-2.3 + i * 1.15, -.85 + s * .62, 0)), 714 + i, "wood", .5, (0, 0, .5), fly=4, silent=s < 0)
    for i in range(10):
        snap(hput("Deck_%d" % i, pk, P, wood, (0, -.23 - i * .147, F - .035)), 720 + 2 * i, "wood", .65, (0, -.3, .7), (.4, 0, 0), 5)
    for i in range(3):
        snap(hput("Step_%d" % i, box("Step_%d" % i, 1.3, .27, .05 + .0 * i), P, wood, (1.55, -1.84 - .25 * i, .20 - .075 * i)), 741 + 3 * i, "wood", .7, (0, -.6, .3), fly=5)
    k = 0
    for x in [-2.45 + .163 * i for i in range(21)]:
        snap(hput("Balus_%02d" % k, box("Baluster", .04, .04, .72), P, white, (x, -1.62, F)), 742 + .8 * k, "peg", .4, (0, 0, .5), fly=3, silent=k % 2 == 1)
        k += 1
    snap(hput("HandRail", box("HandRail", 3.4, .085, .05), P, dark, (-.81, -1.62, F + .72)), 763, "wood", .9, (0, -.2, .7), fly=5)
    build_garden(col["Garden"], rng, wood, dark, white, con)
    return n_brick, len(tiles)


def hshot_move():
    from .hsettings import hshot
    return hshot("MoveIn")[0]


def build_garden(col, rng, wood, dark, white, con):
    """รั้ว ทางเดิน กระถาง โอ่ง โคมไฟ"""
    pic = [(-.05, 0), (.05, 0), (.05, .72), (0, .80), (-.05, .72)]
    co = [(x, y, z) for y in (-.012, .012) for x, z in pic]
    fa = [(0, 1, 2, 3, 4), (9, 8, 7, 6, 5)] + [(i, (i + 1) % 5 + 5 - 0, (i + 1) % 5) for i in range(0)] + [(i, i + 5, (i + 1) % 5 + 5, (i + 1) % 5) for i in range(5)]
    picket = finish_mesh("Picket", co, fa, smooth=0)
    xs = [-3.6 + .165 * i for i in range(45) if not .85 < -3.6 + .165 * i < 2.25]
    for i, x in enumerate(xs):
        snap(hput("Picket_%02d" % i, picket, col, white, (x, -4.3, .05)), 774 + .75 * i, "peg", .45, (0, 0, .7), (0, 0, .6), 4, silent=i % 2 == 1)
    for i, (x, s) in enumerate(((-1.42, 4.5), (3.0, 1.5))):
        for z in (.25, .58):
            snap(hput("FRail_%d_%d" % (i, z > .5), box("FRail_%d" % i, s, .03, .06), col, white, (x, -4.275, z)), 774 + i * 26, "wood", .6, (0, .4, .4), fly=4, silent=z > .5)
    stone = concrete_material("Stone", (.36, .35, .33))
    for i in range(5):
        me = cylinder_mesh("PathStone_%d" % i, rng.uniform(.27, .33), .06, 11, .94, .07, rng)
        snap(hput("PathStone_%d" % i, me, col, stone, (1.55 + .10 * (-1) ** i, -4.35 + i * .47, .0)), 806 + 3 * i, "concrete", .55, (0, 0, .7), fly=4)
    # กระถาง + พุ่มดอกไม้
    clay, leaf = flat_material("Clay", (.46, .17, .075), .8), simple_material("PotLeaf", (.07, .20, .035), .6, 8, .4, .3, .3)
    cols = [flat_material("Flower_%d" % i, c, .7) for i, c in enumerate(((.85, .08, .20), (.95, .60, .05), (.90, .85, .85)))]
    pot = cylinder_mesh("Pot", .13, .24, 18, 1.35)
    for i, x in enumerate((-2.7, -2.0, -1.3, -.6, 3.0)):
        y = -1.95
        snap(hput("Pot_%d" % i, pot, col, clay, (x, y, 0)), 820 + 3 * i, "concrete", .4, (0, 0, .6), fly=4)
        co, fa, fc, ff = [], [], [], []
        for _ in range(46):
            a, r, z = rng.uniform(0, 6.28), rng.uniform(.02, .20), rng.uniform(.22, .56)
            c, d = Vector((r * math.cos(a), r * math.sin(a), z)), Vector((rng.gauss(0, 1), rng.gauss(0, 1), rng.gauss(.4, .6))).normalized()
            e = d.cross(Vector((.3, .2, 1))).normalized() * .035
            b = len(co)
            co += [tuple(c - d * .06), tuple(c + e), tuple(c + d * .09), tuple(c - e)]
            fa.append((b, b + 1, b + 2, b + 3))
        for _ in range(9):
            a, r = rng.uniform(0, 6.28), rng.uniform(.05, .19)
            ball(fc, ff, (r * math.cos(a), r * math.sin(a), rng.uniform(.42, .60)), .034, 4, 7)
        snap(hput("Bushlet_%d" % i, finish_mesh("Bushlet_%d" % i, co, fa, smooth=0), col, leaf, (x, y, 0)), 822 + 3 * i, "cloth", .5, (0, 0, .5), fly=4)
        snap(hput("Blooms_%d" % i, finish_mesh("Blooms_%d" % i, fc, ff, smooth=180), col, cols[i % 3], (x, y, 0)), 823 + 3 * i, "peg", .2, (0, 0, .4), fly=4)
    # โอ่งมังกร
    prof = ((.0, .0), (.20, .0), (.31, .14), (.38, .36), (.36, .58), (.27, .74), (.25, .78), (.29, .82), (.27, .84), (.22, .80), (.0, .74))
    co, fa, m = [], [], 22
    for r, z in prof:
        co += [(r * math.cos(6.2832 * k / m), r * math.sin(6.2832 * k / m), z) for k in range(m)]
    for i in range(len(prof) - 1):
        fa += [(i * m + k, i * m + (k + 1) % m, (i + 1) * m + (k + 1) % m, (i + 1) * m + k) for k in range(m)]
    snap(hput("WaterJar", finish_mesh("WaterJar", co, fa, smooth=180), col, simple_material("JarGlaze", (.24, .085, .03), .22, 7, .5, .1), (3.15, -.75, 0)), 838, "concrete", 1.0, (0, 0, .9), fly=6)
    # โคมไฟหน้าบ้าน
    co, fa = [], []
    ball(co, fa, (0, 0, 0), .075, 8, 14)
    lamp = hput("PorchLamp", finish_mesh("PorchLamp", co, fa, smooth=180), col, glow_material("LampGlow", (.85, .80, .66), 6.0), (.55, -.19, 2.35))
    snap(lamp, 842, "glass", .8, (0, -.4, 0), fly=4)
    snap(hput("LampArm", box("LampArm", .03, .14, .03), col, dark, (.55, -.16, 2.43)), 841, "metal", .5, (0, -.4, 0), fly=4)
    data = bpy.data.lights.get(CFG.PREFIX + "PorchLight") or bpy.data.lights.new(CFG.PREFIX + "PorchLight", "POINT")
    data.color, data.shadow_soft_size = (1.0, .66, .34), .09
    data.animation_data_clear()
    for f, e in ((1, 0), (HOUSE.LIGHTS_ON - 1, 0), (HOUSE.LIGHTS_ON, 42), (HOUSE.LIGHTS_ON + 2, 7), (HOUSE.LIGHTS_ON + 4, 42)):
        data.energy = e
        data.keyframe_insert("energy", frame=f)
    set_interpolation(data, "CONSTANT")
    ob = ensure_object("PorchLight", data, col, HSTAGE)
    ob.location = (.55, -.75, 2.30)
    sound(HOUSE.LIGHTS_ON, "switch", 1.0)
