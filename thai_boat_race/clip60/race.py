# -*- coding: utf-8 -*-
# =============================================================================
# RACE : ปล่อยเรือลงน้ำ ฝีพายขึ้นเรือ ออกตัว แข่ง เข้าเส้นชัย
# =============================================================================
import math
import random

import bpy
import numpy as np
from mathutils import Euler, Matrix, Vector

from boat_assembly.boat import boat_parts
from boat_assembly.config import CFG
from boat_assembly.geometry import cylinder_mesh, finish_mesh, hull_half_beam
from boat_assembly.materials import ensure_material, wood_material
from boat_assembly.objects import ensure_collection, ensure_object, set_interpolation
from .crew import arm_mesh, fan_mesh, rower_mesh, toon_material
from .details import SEAT_X, SEAT_Z, ball, flat_material, paint_material
from .settings import CLIP, shot_range
from .snap import sound

RACE = "race"
FLOAT_Z = CFG.WATER_Z - CLIP.DRAFT - CFG.BOAT_Z      # ความสูง root ตอนลอยน้ำ


def smooth01(t):
    t = min(max(t, 0.0), 1.0)
    return t * t * (3 - 2 * t)


# ---------- ตำแหน่งเรือเป็นฟังก์ชันของเฟรม (กล้องใช้ชุดเดียวกัน) -------------------
def race_x(f, rival=False):
    """ระยะทางของเรือ: ออกตัว เร่ง แล้วคู่แข่งนำก่อนถูกแซง"""
    end = CLIP.LINE_X - CFG.BOAT_LENGTH * .54
    D, T, ramp = end - CLIP.START_X, CLIP.CROSS - CLIP.GO, 70.0
    v = D / (T - ramp / 2)
    t = max(f - CLIP.GO, 0.0)
    x = v * t * t / (2 * ramp) if t < ramp else v * (t - ramp / 2)
    over = f - CLIP.CROSS
    if over > 0:                # ผ่านเส้นแล้วปล่อยไหลช้าลง
        x = D + v * 60 * (1 - math.exp(-over / 60))
    if t > 0:                   # กระชากตามจังหวะพาย
        x += .055 * math.sin(2 * math.pi * f / CLIP.STROKE) * min(1, t / 30)
    if rival:
        lead = 2.6 * smooth01((f - CLIP.GO) / 90) - 5.4 * smooth01((f - 1130) / 150)
        x += lead
    return CLIP.START_X + x


def boat_pose(f):
    """root ของเรือเรา -> (location, euler)"""
    a, b = CLIP.LAUNCH
    if f < shot_range("Launch")[0]:
        return Vector((0, 0, 0)), Euler((0, 0, 0))
    if f < shot_range("Crew")[0]:       # ไถลลงน้ำ หัวเรือชี้ออกแม่น้ำ (+Y)
        t = (f - a) / (b - a)
        k = max(t, 0) ** 1.6 if t < 1 else 1 + .16 * (1 - math.exp(-(t - 1) * 2.2))
        y = .5 + 13.0 * k
        dip = math.sin(min(max((t - .55) / .45, 0), 1) * math.pi) * .10
        z = max(FLOAT_Z, -.62 - .125 * y) if t < 1 else FLOAT_Z
        z = z * (1 - smooth01((t - .5) / .5)) + FLOAT_Z * smooth01((t - .5) / .5) - dip
        if t > 1:
            z += .10 * math.exp(-(t - 1) * 4) * math.sin((t - 1) * 14)
        pitch = .105 * (1 - smooth01((t - .55) / .45))
        return Vector((12.0, y, z)), Euler((0, pitch, math.pi / 2))
    bob = .016 * math.sin(f / 7.0)
    surge = .012 * math.sin(2 * math.pi * f / CLIP.STROKE + 1) if f > CLIP.GO else 0
    return Vector((race_x(f), CLIP.LANE_Y, FLOAT_Z + bob)), Euler((.012 * math.sin(f / 9), -.006 + surge, 0))


def rival_pose(f):
    bob = .016 * math.sin(f / 7.0 + 2)
    return Vector((race_x(f, True), CLIP.RIVAL_Y, FLOAT_Z + bob)), Euler((.012 * math.sin(f / 8 + 1), .012 * math.sin(2 * math.pi * f / CLIP.STROKE), 0))


def key_root(ob, fn, first):
    ob.rotation_mode = "XYZ"
    for f in range(first, CLIP.LAST + 1):
        ob.location, ob.rotation_euler = fn(f)
        ob.keyframe_insert("location", frame=f)
        ob.keyframe_insert("rotation_euler", frame=f)


# ---------- ฝีพาย ----------------------------------------------------------------
def stroke_angle(f, phase=0.0):
    """มุมแขน: เอื้อมหน้า จ้วง ลากหลัง ยกกลับ คืน (มุม, ยก)"""
    c = ((f + phase) % CLIP.STROKE) / CLIP.STROKE
    if c < .5:
        return .42 - .92 * smooth01(c / .5), 0.0
    k = smooth01((c - .5) / .5)
    return -.50 + .92 * k, .16 * math.sin(math.pi * k)


def crew_yaw(f):
    """แผ่น 2D เอียงเข้าหากล้องบางช็อต ให้ใบหน้าไม่แบน"""
    tall = (("Front", 1.15), ("Start", 1.2), ("Win", 1.15), ("Crew", 1.2), ("Finish", 1.2), ("Stroke", .55))
    wide = (("Front", .60), ("Start", .52), ("Win", .50), ("Crew", .22))
    for name, yaw in (tall if CLIP.FORMAT == "VERTICAL" else wide):
        a, b = shot_range(name)
        if a <= f <= b:
            return yaw
    return 0.0


def build_crew(tag, root, shirt, band, first_in, col, toon):
    bodies = [rower_mesh("Rower_%s_%d" % (tag, v), shirt, band, v) for v in range(4)]
    arms = [arm_mesh("Arm_%s_%d" % (tag, v), shirt, v) for v in range(4)]
    drops = splash_mesh("PaddleSplash_" + tag, 26, 3)
    foam = flat_material("Spray", (.80, .86, .88), .25, 0, .25)
    n = 0
    for i, x in enumerate(SEAT_X):
        for sg in (1, -1):
            v = (i * 2 + (sg > 0) + i // 2) % 4
            b = hull_half_beam(2 * x / CFG.BOAT_LENGTH)
            hip = Vector((x - .02, sg * (b - .19), CFG.BOAT_Z + SEAT_Z + .06))
            ob = ensure_object("Crew_%s_%02d" % (tag, n), bodies[v], col, RACE, toon)
            ob.parent, ob.rotation_mode = root, "XYZ"
            arm = ensure_object("CrewArm_%s_%02d" % (tag, n), arms[v], col, RACE, toon)
            arm.parent, arm.rotation_mode = ob, "YXZ"
            sp = ensure_object("CrewSplash_%s_%02d" % (tag, n), drops, col, RACE, foam)
            sp.parent = root
            land = first_in + 3 * n
            # โผล่ลงที่นั่งแบบปั๊บ
            for f, dz, s in ((land - 6, .9, 0), (land - 5, .75, .7), (land - 2, .2, 1), (land, 0, 1), (land + 1, -.03, 1), (land + 3, 0, 1)):
                flip = -1 if sg < 0 and crew_yaw(land) > 1 else 1
                ob.location, ob.scale = hip + Vector((0, 0, dz)), (s * flip, s, s)
                ob.keyframe_insert("location", frame=f)
                ob.keyframe_insert("scale", frame=f)
            if tag == "Us":
                sound(land, "seat", .6)
            win = CLIP.CROSS + 26 + (n * 5) % 11
            tilt = -sg * .60       # กางพายพ้นกราบเรือ
            for f in range(land - 6, CLIP.LAST + 1):
                on = smooth01((f - CLIP.GO + 4) / 6)
                ang, lift = stroke_angle(f, .5 * (n % 3))
                ang, lift = ang * on + .30 * (1 - on), lift * on + .10 * (1 - on)
                lean = -.16 * ang * on + .05
                roll = tilt
                if tag == "Us" and f > win:
                    k = smooth01((f - win) / 8)
                    ang = ang * (1 - k) + (2.45 + .16 * math.sin((f + n * 7) / 3.2)) * k
                    lean, lift, roll = lean * (1 - k) - .06 * k, lift * (1 - k) + .05 * abs(math.sin((f + n * 3) / 4)) * k, tilt * (1 - k)
                elif f > win:
                    ang, lift, lean = .30, .10, .22 * smooth01((f - win) / 20)
                yaw = crew_yaw(f)
                front = yaw > 1.0       # มุมหน้าเรือ: กลับด้านแถวใกล้ ให้พายยื่นออกนอกลำทั้งสองข้าง
                ob.rotation_euler = (0, lean * (-1 if front and sg < 0 else 1), yaw)
                ob.keyframe_insert("rotation_euler", frame=f)
                if f > land + 3 or f < land - 6:
                    ob.scale = (-1 if front and sg < 0 else 1, 1, 1)
                    ob.keyframe_insert("scale", frame=f)
                if front:
                    roll *= .25
                arm.location = (.0, -.012 if sg < 0 else .012, .415 + lift)
                arm.rotation_euler = (roll, -ang, 0)
                arm.keyframe_insert("location", frame=f)
                arm.keyframe_insert("rotation_euler", frame=f)
            # น้ำกระเซ็นตอนใบพายจ้วง (scale = วิถีโค้งของหยดน้ำ)
            sp.location = (x + .62, sg * (b + .20), CFG.BOAT_Z + CLIP.DRAFT)
            f0 = int(CLIP.GO // CLIP.STROKE * CLIP.STROKE)
            sp.scale = (0, 0, 0)
            sp.keyframe_insert("scale", frame=1)
            for f in range(f0, CLIP.CROSS + 20, CLIP.STROKE):
                for d in range(0, 10):
                    t = d / 9
                    sp.scale = (.25 + .75 * t, .25 + .75 * t, max(.02, 4 * t * (1 - t))) if d < 9 else (0, 0, 0)
                    sp.keyframe_insert("scale", frame=f + 1 + d - .5 * (n % 3))
            n += 1


def splash_mesh(name, count, seed, spread=.42, up=.36, r=.013):
    rng, co, fa = random.Random(seed), [], []
    for _ in range(count):
        a, s = rng.uniform(0, 6.283), rng.uniform(.15, 1)
        ball(co, fa, (s * spread * math.cos(a), s * spread * math.sin(a), rng.uniform(.1, 1) * up), r * rng.uniform(.5, 1.3), 3, 5)
    return finish_mesh(name, co, fa, smooth=180)


def foam_material():
    mat, k = ensure_material("Foam")
    pos = k.new("ShaderNodeNewGeometry").outputs["Position"]
    m = k.new("ShaderNodeMapping", Vector=pos, Scale=(1.4, 3.2, 1.0)).outputs[0]
    n = k.noise(m, 2.6, 4.0, .65)
    fade = k.new("ShaderNodeAttribute", {"attribute_name": "fade"}).outputs["Fac"]
    a = k.remap(k.math("ADD", n, k.math("MULTIPLY", fade, .42)), .72, .92, 0, .85, True)
    d = k.new("ShaderNodeBsdfDiffuse", Color=(.82, .86, .84, 1))
    t = k.new("ShaderNodeBsdfTransparent")
    x = k.new("ShaderNodeMixShader", Fac=a)
    k.link(t.outputs[0], x.inputs[1])
    k.link(d.outputs[0], x.inputs[2])
    k.link(x.outputs[0], k.new("ShaderNodeOutputMaterial").inputs[0])
    return mat


def wake_mesh(name):
    """ฟองน้ำแนบกราบเรือและลากเป็นตัว V ท้ายลำ"""
    co, fa, fade = [], [], []
    for sg in (-1, 1):
        base, n = len(co), 34
        for i in range(n):
            x = 4.1 - i * .36
            s = min(max(2 * x / CFG.BOAT_LENGTH, -1), 1)
            inner = max(hull_half_beam(s) - .10, 0) if x > -3.9 else .02 + .02 * (-3.9 - x)
            outer = max(hull_half_beam(s), .05) + .10 + .115 * (4.1 - x)
            for q in range(4):
                co.append((x, sg * (inner + (outer - inner) * q / 3), 0))
                fade.append((1 - i / n) ** .7 * (1, .55, .75, 0)[q])
        for i in range(n - 1):
            for q in range(3):
                a = base + i * 4 + q
                fa.append((a, a + 1, a + 5, a + 4))
    me = finish_mesh(name, co, fa, smooth=0)
    at = me.attributes.new("fade", "FLOAT", "POINT")
    at.data.foreach_set("value", np.asarray(fade, np.float32))
    return me


def build_race():
    col = ensure_collection("Race")
    boat_col = ensure_collection("Boat")
    toon = toon_material()
    root = ensure_object("BoatRoot", None, col, RACE)
    key_root(root, boat_pose, shot_range("Launch")[0] - 1)
    members = [o for o in boat_col.all_objects if o.name.startswith(CFG.PREFIX)]
    for o in members:
        if o.parent is None:
            o.parent = root
    # คู่แข่ง: ใช้ mesh เดียวกัน ทาสีน้ำเงิน
    rroot = ensure_object("RivalRoot", None, col, RACE)
    key_root(rroot, rival_pose, shot_range("Crew")[0])
    blue = paint_material("Plank", "RivalBlue", (.03, .12, .48))
    white = paint_material("Plank", "RivalWhite", (.72, .72, .66))
    for ob, sp in boat_parts():
        if sp["kind"] == "Peg":
            continue
        d = bpy.data.objects.get(CFG.PREFIX + "Rival_" + ob.name[len(CFG.PREFIX):]) or \
            bpy.data.objects.new(CFG.PREFIX + "Rival_" + ob.name[len(CFG.PREFIX):], ob.data)
        if d.name not in col.objects:
            col.objects.link(d)
        d["bap01_stage"] = RACE
        d.data = ob.data                # รันซ้ำต้องชี้ mesh ชุดใหม่เสมอ
        d.parent, d.location = rroot, sp["final"]
        d.material_slots[0].link = "OBJECT"
        d.material_slots[0].material = white if ("Sheer" in ob.name or "Gunwale" in ob.name) else blue
    for i, _ in enumerate(SEAT_X):
        src = bpy.data.objects[CFG.PREFIX + "Seat_%d" % i]
        d = ensure_object("RivalSeat_%d" % i, src.data, col, RACE)
        d.parent, d.rotation_mode, d.location = rroot, "XYZ", src.get("home", src.location)
    for i in range(5):
        src = bpy.data.objects[CFG.PREFIX + "Sole_%d" % i]
        d = ensure_object("RivalSole_%d" % i, src.data, col, RACE)
        d.parent, d.location = rroot, (0, 0, CFG.BOAT_Z)
    # คู่แข่งซ่อนไว้จนถึงช็อตออกตัว
    show = shot_range("Start")[0]
    rroot.scale = (0, 0, 0)
    rroot.keyframe_insert("scale", frame=1)
    rroot.keyframe_insert("scale", frame=show - 1)
    rroot.scale = (1, 1, 1)
    rroot.keyframe_insert("scale", frame=show)
    build_crew("Us", root, (.78, .045, .04), (.98, .92, .80), CLIP.CREW_IN, col, toon)
    build_crew("Rv", rroot, (.04, .17, .62), (.95, .80, .10), CLIP.CREW_IN, col, toon)
    # ฟองน้ำ
    foam, wm = foam_material(), wake_mesh("Wake")
    for tag, fn in (("Us", boat_pose), ("Rv", rival_pose)):
        w = ensure_object("Wake_" + tag, wm, col, RACE, foam)
        w.scale = (0, 0, 0)
        w.keyframe_insert("scale", frame=1)
        for f in range(CLIP.GO, CLIP.LAST + 1):
            p = fn(f)[0]
            w.location = (p.x, p.y, CFG.WATER_Z + .012 + (.004 if tag == "Rv" else 0))
            s = smooth01((f - CLIP.GO) / 45) * (1 - .75 * smooth01((f - CLIP.CROSS - 30) / 80))
            w.scale = (.4 + .6 * s, s, 1) if s > 0 else (0, 0, 0)
            w.keyframe_insert("location", frame=f)
            w.keyframe_insert("scale", frame=f)
        w.visible_shadow = False
    build_launch(col)
    before = set(col.objects)
    build_finish(col, toon)
    # สนามแข่งซ่อนไว้จนพ้นฉากโรงไม้ ไม่ให้เฉลยก่อนเวลา
    fin = ensure_object("FinishRoot", None, col, RACE)
    for f, s in ((1, 0), (shot_range("Crew")[0] - 1, 0), (shot_range("Crew")[0], 1)):
        fin.scale = (s, s, s)
        fin.keyframe_insert("scale", frame=f)
    set_interpolation(fin, "CONSTANT")
    for o in col.objects:
        if o not in before and o is not fin and o.parent is None:
            o.parent = fin
    extend_banks(col)


def extend_banks(col):
    """ต่อฝั่งแม่น้ำให้ยาวพอสำหรับสนามแข่ง (ใช้ mesh พุ่มไม้และมะพร้าวเดิมซ้ำ)"""
    P = CFG.PREFIX
    for n in ("Water", "FarBank", "FarLand"):
        bpy.data.objects[P + n].scale.x = 3.0
    rng = random.Random(77)
    leaf = bpy.data.materials[P + "Foliage"]
    spots = [(-95 - i * 3.6, rng.uniform(55, 65), 1.7, rng.uniform(2.2, 4.6)) for i in range(52)]
    spots += [(rng.uniform(-75, 45), rng.uniform(-22, -13), .1, rng.uniform(1.6, 3.4)) for _ in range(40)]
    spots += [(rng.uniform(24, 44), rng.uniform(-24, 3), .0, rng.uniform(1.6, 3.6)) for _ in range(26)]
    for i, (x, y, z, s) in enumerate(spots):
        ob = ensure_object("ExtraBush_%03d" % i, bpy.data.meshes[P + "Bush_%d" % (i % 3)], col, RACE, leaf)
        ob.location, ob.rotation_euler, ob.scale = (x, y, z), (0, 0, rng.uniform(0, 6)), (s, s, s)
    for i in range(20):
        ob = ensure_object("ExtraPalm_%02d" % i, bpy.data.meshes[P + "Palm_%d" % (i % 3)], col, RACE)
        ob.location = (-68 - i * 9 + rng.uniform(-3, 3), rng.uniform(54, 62), .4) if i < 14 else (20 + (i - 14) * 4.5, rng.uniform(-16, -3), -.6)
        ob.rotation_euler = (0, 0, rng.uniform(0, 6))


def build_launch(col):
    """ทางลาดท่อนซุง + น้ำแตกกระจายตอนหัวเรือปักน้ำ"""
    raw = wood_material("Raw")
    roller = cylinder_mesh("Roller", .085, 1.5, 12)
    incline = lambda y: -.112 * y - .02         # แนวท้องเรือตอนไถล
    rail = cylinder_mesh("SlipRail", .075, 15.1, 10)
    leg = cylinder_mesh("SlipLeg", .06, 2.6, 8)
    for i, dx in enumerate((-.55, .55)):
        ob = ensure_object("SlipRail_%d" % i, rail, col, RACE, raw)
        ob.location = (12 + dx, -6.5, incline(-6.5) - .245)
        ob.rotation_euler = (-math.pi / 2 - math.atan(.112), 0, 0)
        for j in range(8):
            y = -6.0 + j * 2.0
            ob = ensure_object("SlipLeg_%d_%d" % (i, j), leg, col, RACE, raw)
            ob.location = (12 + dx, y, incline(y) - .28 - 2.6)
    for i in range(10):
        y = -5.6 + i * 1.5
        ob = ensure_object("Roller_%d" % i, roller, col, RACE, raw)
        ob.rotation_euler, ob.location = (0, math.pi / 2, 0), (11.25, y, incline(y) - .085)
    a, b = CLIP.LAUNCH
    hit = a + (b - a) * .62
    foam = flat_material("Spray", (.80, .86, .88), .25, 0, .25)
    for i, (y, f0, big, sx) in enumerate(((10.2, hit, 1.0, 1.9), (12.5, hit + 9, 1.25, 2.4), (9.0, hit + 16, .9, 2.0))):
        ob = ensure_object("LaunchSplash_%d" % i, splash_mesh("LaunchSplash_%d" % i, 420, 40 + i, 1.0, 1.0, .018), col, RACE, foam)
        ob.location = (12.0, y, CFG.WATER_Z)
        ob.scale = (0, 0, 0)
        ob.keyframe_insert("scale", frame=1)
        ob.keyframe_insert("scale", frame=f0 - 1)
        for d in range(0, 27, 2):
            t = d / 26
            ob.scale = (sx * (.25 + .75 * t), sx * (.25 + .75 * t), big * max(.01, 4 * t * (1 - t) * 1.5)) if d < 26 else (0, 0, 0)
            ob.keyframe_insert("scale", frame=f0 + d)
    sound(a, "slide", .8)
    sound(hit, "bigsplash", 1.0)
    # ต้นมะพร้าวที่ขวางทางปล่อยเรือ ขยับออกข้าง
    for o in bpy.data.objects:
        if o.name.startswith(CFG.PREFIX + "Palm_") and abs(o.location.x - 12.8) < .5 and o.location.y < 10:
            o.location = (18.5, 6.0, -1.5)


def build_finish(col, toon):
    """เส้นชัย: เสาธงสองต้น ป้ายตาหมากรุก ธงราว และกองเชียร์บนแพ"""
    post, wood = wood_material("Struct"), wood_material("Raw")
    pole = cylinder_mesh("FinishPole", .07, 5.2, 10)
    X, y0, y1 = CLIP.LINE_X, CLIP.LANE_Y - 2.6, CLIP.RIVAL_Y + 2.6
    for i, y in enumerate((y0, y1)):
        ob = ensure_object("FinishPole_%d" % i, pole, col, RACE, post)
        ob.location = (X, y, CFG.WATER_Z - .6)
    n, h, z0 = 22, .22, CFG.WATER_Z + 3.55
    co, fa, mi = [], [], []
    for i in range(n):
        for j in range(3):
            b, a0, a1 = len(co), y0 + (y1 - y0) * i / n, y0 + (y1 - y0) * (i + 1) / n
            co += [(X, a0, z0 + j * h), (X, a1, z0 + j * h), (X, a1, z0 + (j + 1) * h), (X, a0, z0 + (j + 1) * h)]
            fa.append((b, b + 1, b + 2, b + 3))
            mi.append((i + j) % 2)
    me = finish_mesh("FinishBanner", co, fa, smooth=0)
    me.materials.append(flat_material("FlagWhite", (.85, .85, .80), .8, 0, .15))
    me.materials.append(flat_material("FlagBlack", (.02, .02, .025), .8))
    me.polygons.foreach_set("material_index", mi)
    ensure_object("FinishBanner", me, col, RACE)
    # แพกองเชียร์
    from boat_assembly.geometry import board_mesh
    deck = board_mesh("RaftBoard", 24.0, .40, .07, .006, .003, 10, random.Random(3))
    for i in range(8):
        ob = ensure_object("Raft_%d" % i, deck, col, RACE, wood)
        ob.location = (X - 4, y1 + 1.2 + i * .41, CFG.WATER_Z + .25)
    shirts = ((.80, .06, .05), (.95, .62, .05), (.06, .42, .20), (.85, .85, .80), (.55, .10, .40), (.05, .20, .60))
    fans = [fan_mesh("Fan_%d" % i, shirts[i], i) for i in range(6)]
    rng = random.Random(11)
    for i in range(34):
        ob = ensure_object("Fan_%02d" % i, fans[(i * 5 + i // 6) % 6], col, RACE, toon)
        base = Vector((X - 15 + (i % 17) * 1.33 + rng.uniform(-.25, .25), y1 + (2.1 if i < 17 else 3.4) + rng.uniform(-.2, .2), CFG.WATER_Z + .32 + (0 if i < 17 else .28)))
        s = rng.uniform(.92, 1.06)
        ob.scale = (-s if i % 3 == 0 else s, s, s)
        ph, amp = rng.uniform(0, 6), rng.uniform(.06, .15)
        for f in range(shot_range("Front")[0], CLIP.LAST + 1, 3):
            ob.location = base + Vector((0, 0, amp * abs(math.sin(f / 4.2 + ph))))
            ob.keyframe_insert("location", frame=f)
    # ธงราวหลังแพ
    tris = [finish_mesh("Pennant_%d" % i, [(-.13, 0, 0), (.13, 0, 0), (0, 0, -.32)], [(0, 1, 2)], smooth=0) for i in range(3)]
    cols = [flat_material("Pennant_%d" % i, shirts[i], .8, 0, .2) for i in range(3)]
    for i in range(60):
        ob = ensure_object("Pennant_%02d" % i, tris[i % 3], col, RACE, cols[i % 3])
        ob.location = (X - 16 + i * .41, y1 + 4.4, CFG.WATER_Z + 3.3 - .35 * math.sin(math.pi * ((i % 12) / 12)))
