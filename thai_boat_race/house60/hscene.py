# -*- coding: utf-8 -*-
# =============================================================================
# HSCENE : ทุ่งนา ท้องฟ้ากลางวัน->พลบค่ำ ครอบครัว 2D และมื้อเย็น
# =============================================================================
import math
import random

import bpy
import numpy as np
from mathutils import Euler, Vector, noise

from boat_assembly.config import CFG, deg
from boat_assembly.environment import palm_mesh
from boat_assembly.geometry import cylinder_mesh, finish_mesh
from boat_assembly.lighting import build_world, make_light
from boat_assembly.materials import simple_material, wood_material
from boat_assembly.objects import ensure_collection, ensure_object, set_interpolation
from clip60.crew import HAIRS, INK, SKINS, Paper, curve, draw_head, limb, oval, toon_material
from clip60.details import ball, flat_material
from clip60.race import smooth01
from clip60.snap import sound
from .hparts import HSTAGE, box, hput
from .hsettings import HOUSE, hshot


def build_land():
    col, rng = ensure_collection("Land"), random.Random(9)
    grass = simple_material("Lawn", (.085, .150, .032), .95, 1.4, .35, .6)
    field = simple_material("Paddy", (.17, .24, .045), .95, .5, .35, .4)
    leaf = simple_material("Foliage", (.050, .105, .024), .8, 7.0, .6, .9, .35)
    palm = simple_material("PalmLeaf", (.070, .130, .030), .55, 2.0, .4, .2, .3)
    trunk = simple_material("Trunk", (.16, .12, .085), .95, 5.0, .4, .6)
    hill = simple_material("Hill", (.13, .19, .20), 1.0, .05, .15, .0)
    quad = lambda nm, x, a, b: finish_mesh(nm, [(-x, a, 0), (x, a, 0), (x, b, 0), (-x, b, 0)], [(0, 1, 2, 3)], smooth=0)
    hput("Lawn", quad("Lawn", 13, -14, 11), col, grass, (0, 0, 0))
    hput("Field", quad("Field", 300, -90, 260), col, field, (0, 0, -.06))
    tufts = []
    for v in range(3):
        co, fa = [], []
        for _ in range(16):
            a, l, h = rng.uniform(0, 6.28), rng.uniform(.01, .07), rng.uniform(.05, .13)
            p, t = Vector((rng.uniform(-.09, .09), rng.uniform(-.09, .09), 0)), Vector((math.cos(a), math.sin(a), 0))
            i = len(co)
            co += [tuple(p - t * .006), tuple(p + t * .006), tuple(p + Vector((-t.y, t.x, 0)) * l + Vector((0, 0, h)))]
            fa.append((i, i + 1, i + 2))
        tufts.append(finish_mesh("Tuft_%d" % v, co, fa, smooth=0))
    n = 0
    while n < 520:
        x, y = rng.uniform(-6, 7), rng.uniform(-8.5, -1.7)
        if 1.1 < x < 2.0 or (abs(x) < 2.8 and y > -2.1):
            continue
        s = rng.uniform(.7, 1.5)
        ob = hput("Tuft_%03d" % n, tufts[n % 3], col, leaf, (x, y, 0))
        ob.scale = (s, s, s)
        n += 1
    blobs = []
    for v in range(3):
        co, fa, nu, nv = [], [], 40, 22
        for i in range(nv + 1):
            for j in range(nu):
                t, p = math.pi * i / nv, 2 * math.pi * j / nu
                d = Vector((math.sin(t) * math.cos(p), math.sin(t) * math.sin(p), math.cos(t)))
                r = 1 + .38 * noise.noise(d * 1.7 + Vector((v * 9, 0, 0))) + .2 * noise.noise(d * 5.5) + .1 * noise.noise(d * 15)
                co.append(tuple(Vector((d.x * 1.4, d.y, d.z)) * r))
        for i in range(nv):
            for j in range(nu):
                fa.append((i * nu + j, i * nu + (j + 1) % nu, (i + 1) * nu + (j + 1) % nu, (i + 1) * nu + j))
        blobs.append(finish_mesh("Blob_%d" % v, co, fa, smooth=180))
    spots = [(rng.uniform(-60, 60), rng.uniform(26, 40), rng.uniform(1.8, 4)) for _ in range(46)]
    spots += [(x + rng.uniform(-.5, .5), rng.uniform(8.0, 10.5), rng.uniform(.8, 1.7)) for x in range(-10, 11, 2)]
    spots += [(s * rng.uniform(7, 11), rng.uniform(-3, 7), rng.uniform(.7, 1.5)) for s in (-1, 1) for _ in range(5)]
    for i, (x, y, s) in enumerate(spots):
        ob = hput("Shrub_%02d" % i, blobs[i % 3], col, leaf, (x, y, s * .45))
        ob.scale = (s, s, s)
    hill_me = blobs[0].copy()       # แยก mesh เพราะวัสดุผูกกับ mesh
    hill_me.name = CFG.PREFIX + "HillMesh"
    pm = [palm_mesh("HPalm_%d" % i, rng) for i in range(3)]
    for me, nt in pm:
        me.materials.append(trunk)
        me.materials.append(palm)
        me.polygons.foreach_set("material_index", [0 if i < nt else 1 for i in range(len(me.polygons))])
    for i, (x, y) in enumerate([(-5.4, 6.2), (5.6, 7.2), (-8.5, 9.5), (9.5, 3.5)] + [(rng.uniform(-50, 50), rng.uniform(24, 36)) for _ in range(16)]):
        ob = hput("HPalm_%02d" % i, pm[i % 3][0], col, None, (x, y, 0))
        ob.rotation_mode = "XYZ"
        z = rng.uniform(0, 6)
        for f in range(1, HOUSE.LAST + 40, 40):
            ob.rotation_euler = (.016 * math.sin(f / 30 + i), .012 * math.cos(f / 38 + i), z)
            ob.keyframe_insert("rotation_euler", frame=f)
    for i in range(7):
        ob = hput("Hill_%d" % i, hill_me, col, hill, (-170 + i * 58, 210 + 14 * (i % 2), -8))
        ob.scale = (38, 14, 30 + 9 * (i % 3))


def day_mix(f):
    """0 = กลางวัน, 1 = พลบค่ำ"""
    return smooth01((f - HOUSE.DUSK[0]) / (HOUSE.DUSK[1] - HOUSE.DUSK[0]))


def build_light(scene):
    """แดดเลื่อนต่ำลงและเปลี่ยนสีจริงในช็อต Sunset แบบ time-lapse"""
    col = ensure_collection("Lighting")
    build_world(scene)
    k = lambda a, b, t: tuple(p + (q - p) * t for p, q in zip(a, b))
    ob, sun = make_light("Key_Sun", "SUN", col, CFG.SUN_STRENGTH, CFG.SUN_COLOR, (0, 0, 10), (0, 0, 0))
    _, fill = make_light("Fill", "AREA", col, 120, (.72, .84, 1.0), (-6, -9, 6), (0, 0, 1.5))
    fill.size = 6
    ob.rotation_mode = "XYZ"
    sun.angle = deg(1.2)
    tree = scene.world.node_tree
    tree.animation_data_clear()
    sun.animation_data_clear()
    fill.animation_data_clear()
    bg = next(n for n in tree.nodes if n.type == "BACKGROUND")
    ramp = next(n for n in tree.nodes if n.type == "VALTORGB").color_ramp.elements
    cloud = next(n for n in tree.nodes if n.type == "MIX")
    day = [tuple(e.color) for e in ramp]
    dusk = [(1.0, .34, .10, 1), (.42, .20, .30, 1), (.035, .055, .16, 1)]
    for f in [1] + list(range(HOUSE.DUSK[0], HOUSE.DUSK[1] + 1, 3)) + [HOUSE.LAST]:
        t = day_mix(f)
        az, el = deg(CFG.SUN_AZIMUTH - 28 * t), deg(CFG.SUN_ELEVATION - 33 * t)
        v = Vector((math.cos(az) * math.cos(el), math.sin(az) * math.cos(el), math.sin(el)))
        ob.rotation_euler = (-v).to_track_quat("-Z", "Y").to_euler()
        ob.keyframe_insert("rotation_euler", frame=f)
        sun.energy = CFG.SUN_STRENGTH * max(0, 1 - t * 1.05) ** 1.1
        sun.color = k(CFG.SUN_COLOR, (1.0, .30, .08), t)
        fill.energy = 120 * (1 - .82 * t)
        sun.keyframe_insert("energy", frame=f)
        sun.keyframe_insert("color", frame=f)
        fill.keyframe_insert("energy", frame=f)
        bg.inputs["Strength"].default_value = CFG.SKY_STRENGTH * (1 - .45 * t)
        bg.inputs["Strength"].keyframe_insert("default_value", frame=f)
        cloud.inputs[7].default_value = (*k((1.0, .9, .78), (.95, .30, .16), t), 1)
        cloud.inputs[7].keyframe_insert("default_value", frame=f)
        for e, a, b in zip(ramp, day, dusk):
            e.color = k(a, b, t)
            e.keyframe_insert("color", frame=f)


def person_mesh(name, v, shirt, pants, pose, skirt=False):
    """คนยืน 2D: pose = wave | box | stand"""
    p, skin, hair = Paper(), SKINS[v % 4], HAIRS[v % 4]
    if skirt:
        p.add(limb([(-.05, .30), (-.05, .05)], (.045, .04)), skin).add(limb([(.07, .30), (.08, .05)], (.045, .04)), skin)
        p.add(curve([(-.15, .86), (.15, .86), (.20, .50), (.19, .22), (-.17, .22), (-.18, .50)], 4), pants)
        p.add(limb([(-.17, .27), (.0, .25), (.19, .27)], (.02, .02, .02)), (.90, .62, .12), 0)
    else:
        for dx in (-.075, .075):
            p.add(limb([(dx * .8, .82), (dx, .42), (dx * 1.1, .05)], (.085, .068, .055)), pants)
    for dx in (-.07, .085):
        p.add(oval(dx + .03, .03, .08, .034), (.10, .06, .045))
    if pose != "wave":
        p.add(limb([(-.14, 1.22), (-.21, 1.02), (-.10, .92)], (.045, .038, .03)), skin)
    else:
        p.add(limb([(-.14, 1.22), (-.24, 1.02), (-.23, .84)], (.045, .038, .03)), skin)
    p.add(curve([(-.15, .80), (.15, .80), (.165, 1.05), (.18, 1.24), (.07, 1.32), (-.07, 1.32), (-.18, 1.24), (-.16, 1.05)], 4), shirt)
    if skirt:
        p.add(curve([(-.12, 1.28), (-.13, 1.52), (-.08, 1.60), (-.06, 1.30)], 4), hair)
    draw_head(p, 0.0, 1.47, skin, hair, hair, pose == "wave", v)
    if pose == "wave":
        p.add(limb([(.14, 1.22), (.31, 1.36), (.35, 1.62)], (.045, .036, .030)), skin)
        p.add(oval(.355, 1.67, .044, .050), skin, .005)
    elif pose == "box":
        q = lambda pts: [np.array(a) for a in pts]
        p.add(q([(-.20, .84), (.30, .84), (.30, 1.16), (-.20, 1.16)]), (.60, .38, .19))
        p.add(q([(.02, .84), (.09, .84), (.09, 1.16), (.02, 1.16)]), (.80, .66, .42), 0)
        p.add(limb([(.15, 1.22), (.33, 1.06), (.27, .90)], (.045, .038, .03)), skin)
        p.add(oval(.25, .88, .038, .034), skin, .005)
    else:
        p.add(limb([(.14, 1.22), (.23, 1.02), (.20, .84)], (.045, .038, .03)), skin)
    return p.mesh(name)


def sitter_mesh(name, v, shirt, pants, female=False):
    """คนนั่งขัดสมาธิกินข้าว"""
    p, skin, hair = Paper(), SKINS[v % 4], HAIRS[v % 4]
    p.add(curve([(-.34, .02), (.0, -.01), (.36, .02), (.33, .13), (.12, .20), (-.12, .20), (-.32, .13)], 4), pants)
    p.add(oval(.20, .04, .09, .035), skin, .005)
    p.add(curve([(-.14, .10), (.14, .10), (.155, .36), (.17, .54), (.07, .62), (-.07, .62), (-.17, .54), (-.15, .36)], 4), shirt)
    if female:
        p.add(curve([(-.12, .58), (-.13, .82), (-.08, .90), (-.06, .60)], 4), hair)
    draw_head(p, 0.0, .77, skin, hair, hair, v % 2 == 0, v)
    p.add(limb([(-.14, .52), (-.22, .34), (-.06, .27)], (.045, .036, .028)), skin)
    p.add(limb([(.14, .52), (.26, .37), (.16, .50 if v % 2 else .30)], (.045, .036, .028)), skin)
    p.add(curve([(.06, .30), (.24, .30), (.20, .22), (.10, .22)], 3), (.92, .92, .95), .004)
    return p.mesh(name)


def pop_person(ob, land, home, leave=None, hop=0.0):
    ob.rotation_mode = "XYZ"
    home = Vector(home)
    s0 = ob.get("size", 1.0)
    for f, dz, s in ((land - 6, .8, 0), (land - 5, .7, .7), (land - 2, .2, 1), (land, 0, 1), (land + 1, 0, .95), (land + 3, 0, 1)):
        ob.location, ob.scale = home + Vector((0, 0, dz)), (s0 * s, s0 * s, s0 * s)
        ob.keyframe_insert("location", frame=f)
        ob.keyframe_insert("scale", frame=f)
    if leave:
        ob.keyframe_insert("scale", frame=leave - 1)
        ob.scale = (0, 0, 0)
        ob.keyframe_insert("scale", frame=leave)
    sound(land, "seat", .7)


def build_family():
    """พ่อ แม่ ลูก ยาย : ขนของเข้า โบกมือ แล้วกินข้าวเย็นที่เฉลียง"""
    col, toon = ensure_collection("Family"), toon_material()
    F = HOUSE.FLOOR
    who = (("Dad", 1, (.10, .22, .55), (.07, .08, .13), 1.04, False), ("Mum", 2, (.85, .24, .34), (.20, .09, .28), .98, True),
           ("Kid", 0, (.95, .60, .06), (.12, .32, .55), .66, False), ("Gran", 3, (.55, .74, .62), (.36, .10, .12), .92, True))
    a, b = hshot("MoveIn")
    for i, (nm, v, sh, pa, s, fem) in enumerate(who):
        # ช็อตขนของ: เดินจากประตูรั้วไปที่บันได
        ob = ensure_object(nm + "_Box", person_mesh(nm + "_Box", v, sh, pa, "box", fem), col, HSTAGE, toon)
        ob["size"] = s
        x0, y0, land = 1.62 - .10 * (i % 2), -4.0 + .10 * i, a + 16 + 7 * i
        pop_person(ob, land, (x0, y0, .06))
        go = land + 6
        for f in range(go, b + 2, 2):
            t = min(1, (f - go) / 46)
            y = y0 + (3.75 - .1 * i) * t
            z = .06 + (F - .06) * smooth01((y + 2.45) / .75)
            ob.location = (x0, y, z + .035 * abs(math.sin((f - go) / 2.6)) * (t < 1))
            ob.rotation_euler = (0, .05 * math.sin((f - go) / 2.6) * (t < 1), .25)
            k = s * (1 if t < 1 else 0)
            ob.scale = (k, k, k)
            for path in ("location", "rotation_euler", "scale"):
                ob.keyframe_insert(path, frame=f)
        for f in range(go, go + 46, 8):
            sound(f, "step", .4)
        # โบกมือหน้าบ้าน
        w = ensure_object(nm + "_Wave", person_mesh(nm + "_Wave", v, sh, pa, "wave", fem), col, HSTAGE, toon)
        w["size"] = s
        c0, c1 = hshot("Wave")
        home = Vector((-.95 + .62 * i, -1.25, F))
        pop_person(w, c0 + 8 + 6 * i, home, hshot("Dinner")[0])
        for f in range(c0 + 14 + 6 * i, hshot("Dinner")[0] - 1, 3):
            w.location = home + Vector((0, 0, .05 * abs(math.sin(f / 4.0 + i))))
            w.rotation_euler = (0, .05 * math.sin(f / 5.0 + i), .18)
            w.keyframe_insert("location", frame=f)
            w.keyframe_insert("rotation_euler", frame=f)
        # มื้อเย็น
        d = ensure_object(nm + "_Sit", sitter_mesh(nm + "_Sit", v, sh, pa, fem), col, HSTAGE, toon)
        k = {"Kid": .74}.get(nm, .96)
        e0 = hshot("Dinner")[0]
        hx, hy = ((-1.55, -.62), (-.95, -.50), (-.30, -.52), (.28, -.66))[i]
        d.rotation_mode = "XYZ"
        for f, s1 in ((1, 0), (e0 - 1, 0), (e0, k)):
            d.scale = (s1, s1, s1)
            d.keyframe_insert("scale", frame=f)
        for f in range(e0, HOUSE.LAST + 1, 4):
            d.location = (hx, hy, F + .02)
            d.rotation_euler = (0, .035 * math.sin(f / 9.0 + i * 1.6), .10)
            d.keyframe_insert("location", frame=f)
            d.keyframe_insert("rotation_euler", frame=f)
        for o in (ob, w, d):
            set_interpolation(o, "LINEAR")
    # เสื่อและกับข้าว
    mat = hput("Mat", box("Mat", 2.4, .95, .012, .002), col, simple_material("MatWeave", (.62, .30, .16), .9, 40, .5, .3), (-.63, -.92, F))
    things = [mat]
    dishes = ((-1.25, (.75, .10, .04)), (-.95, (.12, .36, .07)), (-.62, (.86, .82, .72)), (-.30, (.80, .42, .06)), (.0, (.36, .16, .06)))
    porcelain = flat_material("Porcelain", (.86, .86, .88), .2)
    bowl = cylinder_mesh("Bowl", .055, .05, 18, 1.7)
    for i, (x, c) in enumerate(dishes):
        y = -.98 + .10 * (i % 2)
        things.append(hput("Bowl_%d" % i, bowl, col, porcelain, (x, y, F + .013)))
        co, fa = [], []
        rr = random.Random(i)
        for _ in range(16):
            u = rr.uniform(0, 6.28)
            q = rr.uniform(0, .055)
            ball(co, fa, (q * math.cos(u), q * math.sin(u), rr.uniform(0, .025)), .017, 4, 7)
        things.append(hput("Food_%d" % i, finish_mesh("Food_%d" % i, co, fa, smooth=180), col, flat_material("Food_%d" % i, c, .45), (x, y, F + .052)))
    for ob in things:
        for f, s in ((1, 0), (hshot("Dinner")[0] - 1, 0), (hshot("Dinner")[0], 1)):
            ob.scale = (s, s, s)
            ob.keyframe_insert("scale", frame=f)
        set_interpolation(ob, "CONSTANT")
    for f in range(hshot("Dinner")[0] + 14, hshot("Night")[0], 23):
        sound(f, "dish", .4)


def build_fireflies():
    col, rng = ensure_collection("Atmosphere"), random.Random(2)
    glow = flat_material("Firefly", (.75, 1.0, .25), .5, 0, 26.0)
    for layer in range(4):
        co, fa = [], []
        for _ in range(16):
            ball(co, fa, (rng.uniform(-4.5, 5), rng.uniform(-6.5, -1.9), rng.uniform(.3, 2.6)), .011, 3, 5)
        ob = hput("Fireflies_%d" % layer, finish_mesh("Fireflies_%d" % layer, co, fa, smooth=180), col, glow, (0, 0, 0))
        ob.scale = (0, 0, 0)
        ob.keyframe_insert("scale", frame=1)
        ob.keyframe_insert("scale", frame=1149)
        for f in range(1150, HOUSE.LAST + 1, 6):
            on = 1 if math.sin(f / 11 + layer * 1.7) > -.35 else 0
            ob.scale = (on, on, on)
            ob.keyframe_insert("scale", frame=f)
            ob.location = (.25 * math.sin(f / 40 + layer), .2 * math.cos(f / 33 + layer), .15 * math.sin(f / 24 + layer * 2))
            ob.keyframe_insert("location", frame=f)
