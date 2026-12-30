# -*- coding: utf-8 -*-
"""PROTOTYPE 01: BOAT ASSEMBLY (ไฟล์เดียวจบ สร้างอัตโนมัติจากโมดูลใน boat_assembly/)
เป้าหมาย: Blender 4.5 LTS (ทดสอบบน 5.3 ด้วย)
วิธีรัน: Scripting Workspace > Text > Open หรือ New แล้ววาง > Run Script (Alt+P)"""

# =============================================================================
# 1) CONFIGURATION : ตัวแปรทั้งหมดที่ปรับได้อยู่ที่นี่ที่เดียว
#    หน่วย: เมตร / เฟรม (24 fps) / องศา    แกน: +X = หัวเรือ, +Y = ฝั่งแม่น้ำ
# =============================================================================
import math


class CFG:
    # --- โหมดทำงาน -----------------------------------------------------------
    MODE = "PREVIEW"            # "PREVIEW" (Eevee เบา) | "FINAL" (Cycles คุณภาพสูง)
    ENGINE = "AUTO"             # AUTO = เลือกตาม MODE | "EEVEE" | "CYCLES"
    # ขั้นตอนที่จะสร้าง: ลบบางตัวออกได้ถ้าต้องการแก้เฉพาะส่วน เช่น ("camera",)
    STAGES = ("boat", "environment", "lighting", "animation", "camera", "render")
    OUTPUT_DIR = "//render_bap01/"
    SEED = 7
    PREFIX = "BAP_"             # ทุก datablock ขึ้นต้นด้วยคำนี้ ไม่ชนงานอื่นของผู้ใช้
    SCENE = "BAP01_BoatAssembly"

    # --- เวลา ------------------------------------------------------------------
    FPS = 24
    FRAME_START, FRAME_END = 1, 360              # 15 วินาที
    ASSEMBLY_START, ASSEMBLY_END = 52, 334       # เฟรมที่ progress = 0.0 และ 1.0

    # --- รูปทรงเรือ (ห้ามเปลี่ยนหลังผ่านอนุมัติ ดู PRODUCTION_BIBLE.md) ------------
    BOAT_LENGTH = 9.0           # ความยาวอ้างอิง (ปลายโขนเลยออกไปอีก 8%)
    BOAT_BEAM = 1.16            # ความกว้างกลางลำ
    BOAT_DEPTH = 0.44           # ความลึกกลางลำ
    KEEL_RISE = 0.95            # ความเชิดของท้องเรือที่ปลาย
    KEEL_POW = 5.0              # มาก = ท้องเรียบยาวแล้วเชิดเร็วช่วงปลาย
    SHEER_RISE = 0.50           # กราบเรือแอ่นขึ้นที่หัว/ท้าย
    HULL_END = 0.93             # จุดที่แผ่นไม้บรรจบทวน (สัดส่วนของครึ่งลำ)
    KEEL_END = 0.74             # จุดต่อกระดูกงูกับทวนหัว/ท้าย
    TIP_BOW, TIP_STERN = 1.08, 1.05
    KEEL_HALF_W, KEEL_H = 0.05, 0.12
    NOTCH = 0.032               # ความลึกร่องบากรับกง
    RIB_COUNT, RIB_SPAN = 13, 0.66
    RIB_W, RIB_H = 0.050, 0.052
    PLANK_T = 0.022
    # แผ่นไม้ต่อข้าง: (ชื่อ, u ล่าง, u บน) เว้นช่องกลางไว้ให้เห็นกง
    STRAKES = (("Garboard", 0.0, 0.215), ("Bilge", 0.232, 0.45), ("Sheer", 0.80, 1.0))
    BOAT_Z = 0.74               # ความสูงของผิวบนกระดูกงูเหนือพื้น

    # --- จังหวะประกอบ : เริ่มลอย, เริ่มเข้าหา, เข้าที่สนิท (เฟรม) ----------------
    T_KEEL = (56, 74, 124)
    T_BOW = (62, 124, 184)
    T_STERN = (62, 116, 172)
    T_RIB_LIFT = (56, 3.0)      # กงตัวแรกเริ่มลอย, เหลื่อมต่อตัว
    T_RIB_DOCK = (184, 6.0)     # กงตัวแรกเข้าที่, เหลื่อมต่อตัว
    RIB_TRAVEL = 58             # เวลาเดินทางของกง (มาก = ช้า)
    HERO_RIB_DOCK = 222         # กงที่ใช้ในช็อตมาโครรอยต่อ
    PEG_DELAY, PEG_TRAVEL = 17, 34
    T_STRAKES = ((100, 212, 268), (106, 226, 284), (112, 242, 300))
    T_CAP = (118, 266, 328)
    JITTER = 2.0                # ความต่างจังหวะแบบสุ่มเล็กน้อย (เฟรม)
    EASE_IN, EASE_OUT = 1.4, 2.4  # OUT มากกว่า IN = ชะลอยาวและหยุดนุ่ม

    # --- กล้อง ----------------------------------------------------------------
    # คัตต่อเนื่องใช้มาร์กเกอร์ผูกกล้อง แก้ทีละช็อตได้
    SHOTS = (("S01_MacroPullout", 1, 126), ("S02_TrackBow", 127, 190),
             ("S03_MacroJoint", 191, 246), ("S04_TopDown", 247, 304),
             ("S05_FinalReveal", 305, 360))
    MACRO_HOLD = 26             # เฟรมที่ค้างมาโครลายไม้ก่อนถอยกล้อง

    # --- แสง ------------------------------------------------------------------
    SUN_AZIMUTH = 52.0          # องศาจาก +X ไป +Y : ส่องเฉียงจากด้านแม่น้ำ
    SUN_ELEVATION = 21.0
    SUN_STRENGTH = 7.0
    SUN_COLOR = (1.0, 0.74, 0.46)          # ~4000K บ่ายแก่
    SUN_ANGLE = 0.9             # องศา: มาก = ขอบเงานุ่ม
    SKY_STRENGTH = 0.9
    FILL_POWER = 160.0
    EXPOSURE = 0.40
    # Eevee ให้แสงฟ้าและหมอกรั่วใต้หลังคามากกว่า Cycles จึงลดเพื่อให้สองโหมดใกล้กัน
    EEVEE_SKY, EEVEE_HAZE, EEVEE_EXPOSURE = 0.58, 0.25, 0.0

    # --- ฉาก ------------------------------------------------------------------
    SHED_X, SHED_Y = 7.4, (-4.7, 3.9)
    EAVE_Z, RIDGE_Z = 3.9, 6.0
    WATER_Z = -1.5
    PILE_Y = 2.35               # ระยะกองไม้จากกลางเรือ
    DUST_COUNT = 600            # ฝุ่นรวมเป็น 3 ชั้น (3 object เท่านั้น)
    HAZE_DENSITY = 0.010        # ละอองในอากาศ 0 = ปิด (เร็วขึ้น)
    SHAVINGS = 130

    # --- สีไม้ (linear RGB) : อ่อน, เข้ม(ลายวงปี), สเกลวงปีต่อเมตร, ความเก่า 0-1 ---
    WOOD = {
        "Keel":   ((0.42, 0.205, 0.080), (0.150, 0.056, 0.020), 95, 0.15),
        "Rib":    ((0.36, 0.150, 0.058), (0.130, 0.042, 0.016), 110, 0.10),
        "Plank":  ((0.52, 0.290, 0.125), (0.230, 0.095, 0.034), 85, 0.05),
        "Peg":    ((0.56, 0.370, 0.190), (0.420, 0.240, 0.110), 160, 0.0),
        "Raw":    ((0.47, 0.320, 0.185), (0.250, 0.145, 0.072), 80, 0.35),
        "Floor":  ((0.200, 0.150, 0.108), (0.085, 0.058, 0.040), 70, 0.80),
        "Struct": ((0.150, 0.092, 0.056), (0.055, 0.031, 0.019), 60, 0.90),
    }

    # --- คุณภาพต่อโหมด : (กว้าง, สูง, สเกล %, samples) -----------------------
    QUALITY = {"PREVIEW": (1280, 720, 50, 16), "FINAL": (1920, 1080, 100, 192)}


def is_preview():
    return CFG.MODE.upper() != "FINAL"


def deg(value):
    return math.radians(value)

# =============================================================================
# 2) OBJECT GENERATOR : สร้าง/ใช้ซ้ำ object, collection, scene อย่างปลอดภัย
#    แตะเฉพาะสิ่งที่มี tag ของโปรเจกต์นี้ ไม่ลบงานอื่นของผู้ใช้
# =============================================================================
import bpy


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

# =============================================================================
# 3) GEOMETRY GENERATOR : สมการรูปทรงเรือ + ตัวสร้างชิ้นไม้
#    แนวคิด: ไม้ทุกชิ้นคือ "ท่อนไม้ตรง" ในพิกัดเสี้ยน (ยาว, กว้าง, หนา)
#    แล้วค่อย warp ไปเป็นรูปจริง ลายไม้จึงวิ่งตามความโค้งและหน้าตัดถูกต้อง
# =============================================================================
import math

import bmesh
import bpy
import numpy as np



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

# =============================================================================
# 5) MATERIAL GENERATOR : ไม้ procedural (ไม่ต้องใช้ไฟล์ texture)
# =============================================================================
import bpy



class NodeKit:
    """ตัวช่วยต่อ node ให้โค้ดอ่านง่าย"""

    def __init__(self, tree):
        self.t, self.x = tree, 0
        tree.nodes.clear()

    def new(self, kind, props=None, **inputs):
        nd = self.t.nodes.new(kind)
        self.x += 1
        nd.location = (170 * (self.x % 14), -230 * (self.x // 14))
        for k, v in (props or {}).items():
            setattr(nd, k, v)
        for k, v in inputs.items():
            self.link(v, nd.inputs[k.replace("_", " ")])
        return nd

    def link(self, value, socket):
        if hasattr(value, "is_output") or isinstance(value, bpy.types.NodeSocket):
            self.t.links.new(value, socket)
        else:
            socket.default_value = value

    def math(self, op, a, b=0.0, c=0.0, clamp=False):
        nd = self.new("ShaderNodeMath", {"operation": op, "use_clamp": clamp})
        for sock, v in zip(nd.inputs, (a, b, c)):
            self.link(v, sock)
        return nd.outputs[0]

    def vec(self, x, y, z):
        nd = self.new("ShaderNodeCombineXYZ")
        for sock, v in zip(nd.inputs, (x, y, z)):
            self.link(v, sock)
        return nd.outputs[0]

    def noise(self, co, scale=1.0, detail=2.0, rough=0.5, dist=0.0):
        return self.new("ShaderNodeTexNoise", Vector=co, Scale=scale, Detail=detail,
                        Roughness=rough, Distortion=dist).outputs[0]

    def remap(self, v, a, b, c=0.0, d=1.0, smooth=False):
        nd = self.new("ShaderNodeMapRange",
                      {"interpolation_type": "SMOOTHSTEP" if smooth else "LINEAR"})
        for i, val in enumerate((v, a, b, c, d)):
            self.link(val, nd.inputs[i])
        return nd.outputs[0]

    def mix(self, fac, a, b, mode="MIX"):
        nd = self.new("ShaderNodeMix", {"data_type": "RGBA", "blend_type": mode})
        self.link(fac, nd.inputs[0])
        for sock, v in ((nd.inputs[6], a), (nd.inputs[7], b)):
            self.link(v if hasattr(v, "node") else (*v[:3], 1.0), sock)
        return nd.outputs[2]


def ensure_material(name):
    full = CFG.PREFIX + name
    mat = bpy.data.materials.get(full) or bpy.data.materials.new(full)
    if not mat.use_nodes:
        mat.use_nodes = True
    return mat, NodeKit(mat.node_tree)


def finish_surface(k, **principled):
    bsdf = k.new("ShaderNodeBsdfPrincipled", **principled)
    out = k.new("ShaderNodeOutputMaterial")
    k.link(bsdf.outputs[0], out.inputs[0])
    return bsdf


def wood_material(kind):
    """ไม้ตัน: วงปี + เสี้ยนละเอียด + รูพรุน + ตาไม้ + รอยเลื่อย + ขอบสึก
    รายละเอียดเล็กจางลงตามระยะกล้อง (LOD) เพื่อลดภาพซ่าและประหยัด sample"""
    light, dark, rings_pm, age = CFG.WOOD[kind]
    mat, k = ensure_material("Wood_" + kind)
    mat.diffuse_color = (*light, 1)
    rnd = k.new("ShaderNodeObjectInfo").outputs["Random"]
    g = k.new("ShaderNodeAttribute", {"attribute_name": "grain"})
    sep = k.new("ShaderNodeSeparateXYZ", Vector=g.outputs["Vector"])
    gx = k.math("ADD", sep.outputs[0], k.math("MULTIPLY", rnd, 83.0))
    gy, gz = sep.outputs[1], sep.outputs[2]
    r2 = k.math("FRACT", k.math("MULTIPLY", rnd, 17.31))
    r3 = k.math("FRACT", k.math("MULTIPLY", rnd, 41.77))
    dist = k.new("ShaderNodeCameraData").outputs["View Distance"]
    near = k.remap(dist, 0.6, 5.0, 1.0, 0.12, True)     # 1 = ใกล้กล้อง
    macro = k.remap(dist, 0.3, 1.6, 1.0, 0.0, True)

    # --- ตาไม้ดันวงปีให้โก่งรอบ
    kn = k.new("ShaderNodeTexVoronoi", {"feature": "F1"},
               Vector=k.vec(k.math("MULTIPLY", gx, 1.0), k.math("MULTIPLY", gy, 4.5),
                            k.math("MULTIPLY", gz, 1.5)), Scale=1.15)
    knot = k.remap(kn.outputs["Distance"], 0.02, 0.24, 1.0, 0.0, True)
    # --- วงปี: ระยะจากแกนไม้ที่อยู่นอกแผ่น + ความคดของลำต้น
    warp = k.noise(k.vec(k.math("MULTIPLY", gx, 0.9), k.math("MULTIPLY", gy, 5.0),
                         k.math("MULTIPLY", gz, 5.0)), 1.0, 2.0)
    wob = k.math("MULTIPLY", k.math("SUBTRACT", warp, 0.5), 0.085)
    py = k.math("ADD", gy, k.math("MULTIPLY", k.math("SUBTRACT", r2, 0.5), 0.16))
    pz = k.math("ADD", gz, k.math("ADD", 0.05, k.math("MULTIPLY", r3, 0.10)))
    rad = k.math("SQRT", k.math("ADD", k.math("MULTIPLY", py, py), k.math("MULTIPLY", pz, pz)))
    rad = k.math("ADD", k.math("ADD", rad, wob), k.math("MULTIPLY", knot, 0.035))
    phase = k.math("FRACT", k.math("MULTIPLY", rad, float(rings_pm)))
    ring = k.math("MULTIPLY", k.remap(phase, 0.15, 0.86, 0, 1, True),
                  k.remap(phase, 0.90, 1.0, 1, 0, True))
    # --- เสี้ยน (ยืดตามยาว) และรูพรุนขีดสั้น
    fib = k.noise(k.vec(k.math("MULTIPLY", gx, 7.0), k.math("MULTIPLY", gy, 330.0),
                        k.math("MULTIPLY", gz, 330.0)), 1.0, 3.0, 0.6)
    pore = k.remap(k.noise(k.vec(k.math("MULTIPLY", gx, 42.0), k.math("MULTIPLY", gy, 1250.0),
                                 k.math("MULTIPLY", gz, 1250.0)), 1.0, 0.0),
                   0.60, 0.72, 0, 1, True)
    pore = k.math("MULTIPLY", pore, macro)
    blotch = k.noise(k.vec(k.math("MULTIPLY", gx, 1.6), k.math("MULTIPLY", gy, 9.0),
                           k.math("MULTIPLY", gz, 9.0)), 1.0, 3.0, 0.6)

    # --- สี
    col = k.mix(k.math("MULTIPLY", ring, 0.72), light, dark)
    col = k.mix(k.math("MULTIPLY", knot, 0.75), col, tuple(c * 0.45 for c in dark))
    fval = k.remap(fib, 0.28, 0.72, 0.72, 1.22)
    bval = k.remap(blotch, 0.25, 0.75, 0.70 - 0.15 * age, 1.22)
    tone = k.remap(rnd, 0, 1, 0.78 - 0.12 * age, 1.20)
    val = k.math("MULTIPLY", k.math("MULTIPLY", fval, bval), tone)
    val = k.math("MULTIPLY", val, k.math("SUBTRACT", 1.0, k.math("MULTIPLY", pore, 0.55)))
    hsv = k.new("ShaderNodeHueSaturation", Hue=k.remap(r2, 0, 1, 0.488, 0.512),
                Saturation=1.0 - 0.25 * age, Value=val, Color=col)
    edge = k.new("ShaderNodeAttribute", {"attribute_name": "edge"}).outputs["Fac"]
    wear = k.math("MULTIPLY", k.math("MULTIPLY", edge, k.remap(blotch, 0.35, 0.65)),
                  0.30 + 0.25 * age)
    col = k.mix(wear, hsv.outputs[0], tuple(min(1, c * 1.55 + 0.03) for c in light))

    # --- ผิวสัมผัส
    saw = k.new("ShaderNodeTexWave", {"wave_type": "BANDS", "bands_direction": "X"},
                Vector=k.vec(k.math("ADD", gx, k.math("MULTIPLY", gy, 0.35)), gy, gz),
                Scale=17.0, Distortion=3.0, Detail=2.0).outputs["Fac"]
    h = k.math("ADD", k.math("MULTIPLY", fib, 0.9), k.math("MULTIPLY", ring, 0.30))
    h = k.math("ADD", h, k.math("MULTIPLY", saw, 0.015 + 0.14 * age))
    h = k.math("SUBTRACT", h, k.math("MULTIPLY", pore, 0.55))
    bump = k.new("ShaderNodeBump", Strength=k.math("MULTIPLY", near, 0.62), Distance=0.0016,
                 Height=h)
    rough = k.remap(k.math("ADD", fib, k.math("MULTIPLY", ring, -0.25)), 0.15, 0.75,
                    0.48 + 0.18 * age, 0.72 + 0.18 * age)
    finish_surface(k, Base_Color=col, Roughness=rough, Normal=bump.outputs[0])
    return mat


def simple_material(name, color, rough=0.8, scale=6.0, contrast=0.35, bump=0.2, vary=0.0):
    """วัสดุพื้นหลัง: สี + noise + bump (เบา ใช้กับของไกลกล้อง)"""
    mat, k = ensure_material(name)
    mat.diffuse_color = (*color, 1)
    co = k.new("ShaderNodeTexCoord").outputs["Object"]
    n = k.noise(co, scale, 3.0, 0.6)
    val = k.remap(n, 0.3, 0.7, 1 - contrast, 1 + contrast)
    if vary:
        rnd = k.new("ShaderNodeObjectInfo").outputs["Random"]
        val = k.math("MULTIPLY", val, k.remap(rnd, 0, 1, 1 - vary, 1 + vary))
    hsv = k.new("ShaderNodeHueSaturation", Value=val, Color=(*color, 1))
    b = k.new("ShaderNodeBump", Strength=bump, Distance=0.02, Height=n)
    finish_surface(k, Base_Color=hsv.outputs[0], Roughness=rough, Normal=b.outputs[0])
    return mat


def water_material():
    """น้ำแม่น้ำขุ่นอมเขียว คลื่นเคลื่อนด้วย W ของ noise 4D"""
    mat, k = ensure_material("Water")
    sep = k.new("ShaderNodeSeparateXYZ", Vector=k.new("ShaderNodeNewGeometry").outputs["Position"])
    co = k.vec(k.math("MULTIPLY", sep.outputs[0], 0.55), k.math("MULTIPLY", sep.outputs[1], 1.7), 0.0)
    waves = []
    for name, sc, det in (("WaveBig", 0.5, 2.0), ("WaveSmall", 2.6, 2.0)):
        nd = k.new("ShaderNodeTexNoise", {"noise_dimensions": "4D"}, Vector=co, Scale=sc, Detail=det)
        nd.name = name
        waves.append(nd.outputs[0])
    h = k.math("ADD", waves[0], k.math("MULTIPLY", waves[1], 0.35))
    b = k.new("ShaderNodeBump", Strength=0.55, Distance=0.12, Height=h)
    finish_surface(k, Base_Color=(0.045, 0.060, 0.038, 1), Roughness=0.10, Normal=b.outputs[0])
    return mat


def dust_material():
    """ฝุ่นรับแดด: โปร่งแสง + เรืองเล็กน้อย ไม่ต้องใช้ particle system"""
    mat, k = ensure_material("Dust")
    a = k.new("ShaderNodeBsdfTranslucent", Color=(1.0, 0.86, 0.66, 1))
    e = k.new("ShaderNodeEmission", Color=(1.0, 0.80, 0.55, 1), Strength=0.35)
    add = k.new("ShaderNodeAddShader")
    k.link(a.outputs[0], add.inputs[0])
    k.link(e.outputs[0], add.inputs[1])
    out = k.new("ShaderNodeOutputMaterial")
    k.link(add.outputs[0], out.inputs[0])
    return mat


def haze_material():
    mat, k = ensure_material("Haze")
    v = k.new("ShaderNodeVolumeScatter", Color=(1, 0.93, 0.84, 1), Density=CFG.HAZE_DENSITY,
              Anisotropy=0.55)
    out = k.new("ShaderNodeOutputMaterial")
    k.link(v.outputs[0], out.inputs[1])
    return mat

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

# =============================================================================
# 6) ENVIRONMENT GENERATOR : โรงไม้ริมแม่น้ำไทย
#    Foreground = เสา/ขี้กบ, Midground = กองไม้/ขาหยั่ง, Background = น้ำ/ฝั่ง/มะพร้าว
#    ของซ้ำใช้ mesh ร่วมกัน (instance) เพื่อประหยัด RAM
# =============================================================================
import math
import random

from mathutils import Euler, Vector, noise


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

# =============================================================================
# 7) LIGHTING GENERATOR : แดดบ่ายเฉียงข้างจากฝั่งแม่น้ำ ทิศเดียวทุกช็อต
# =============================================================================
import math

import bpy
from mathutils import Vector



def sun_vector():
    a, e = deg(CFG.SUN_AZIMUTH), deg(CFG.SUN_ELEVATION)
    return Vector((math.cos(a) * math.cos(e), math.sin(a) * math.cos(e), math.sin(e)))


def make_light(name, kind, col, energy, color, loc, aim):
    full = CFG.PREFIX + name
    data = bpy.data.lights.get(full)
    if data is None or data.type != kind:
        data = bpy.data.lights.new(full, kind)
    data.energy, data.color = energy, color
    ob = ensure_object(name, data, col, "lighting")
    ob.location = loc
    ob.rotation_euler = (Vector(aim) - Vector(loc)).to_track_quat("-Z", "Y").to_euler()
    return ob, data


def build_world(scene):
    """ท้องฟ้าไล่สีอุ่นที่ขอบฟ้า (ไม่ใช้ Sky Texture เพราะชื่อโหมดต่างกันในแต่ละเวอร์ชัน)"""
    name = CFG.PREFIX + "Sky"
    w = bpy.data.worlds.get(name) or bpy.data.worlds.new(name)
    if not w.use_nodes:
        w.use_nodes = True
    k = NodeKit(w.node_tree)
    d = k.new("ShaderNodeSeparateXYZ", Vector=k.new("ShaderNodeTexCoord").outputs["Generated"])
    ramp = k.new("ShaderNodeValToRGB", Fac=k.remap(d.outputs[2], -0.05, 0.75))
    el = ramp.color_ramp.elements
    while len(el) > 2:
        el.remove(el[-1])
    el[0].position, el[0].color = 0.0, (1.0, 0.70, 0.44, 1)
    el[1].position, el[1].color = 1.0, (0.20, 0.36, 0.62, 1)
    e = el.new(0.28)
    e.color = (0.72, 0.68, 0.62, 1)
    # เมฆบางๆ ไม่ให้ฟ้าโล่งแบน
    gen = k.new("ShaderNodeTexCoord").outputs["Generated"]
    cloud = k.noise(k.new("ShaderNodeMapping", Vector=gen, Scale=(1.6, 1.6, 7.0)).outputs[0], 1.4, 5.0, 0.6)
    sky = k.mix(k.remap(cloud, 0.48, 0.72, 0.0, 0.55, True), ramp.outputs[0], (1.0, 0.90, 0.78))
    bg = k.new("ShaderNodeBackground", Color=sky, Strength=CFG.SKY_STRENGTH)
    out = k.new("ShaderNodeOutputWorld")
    k.link(bg.outputs[0], out.inputs[0])
    scene.world = w


def build_lighting(scene):
    begin_stage()
    col = ensure_collection("Lighting")
    v = sun_vector()
    # Key: ดวงอาทิตย์
    _, sun = make_light("Key_Sun", "SUN", col, CFG.SUN_STRENGTH, CFG.SUN_COLOR, v * 20, (0, 0, 0))
    sun.angle = deg(CFG.SUN_ANGLE)
    # Fill: ท้องฟ้าเย็นสะท้อนเข้าด้านเงาฝั่งกล้อง (อยู่นอกโรง ไม่เห็นในภาพ)
    _, f = make_light("Fill_Sky", "AREA", col, CFG.FILL_POWER, (0.72, 0.84, 1.0), (-2, -7.5, 4.2), (0, 0, .8))
    f.shape, f.size, f.size_y = "RECTANGLE", 9.0, 3.0
    # Rim: แสงสะท้อนจากผิวน้ำ อุ่นอ่อนๆ เสยใต้ท้องเรือ
    _, r = make_light("Rim_WaterBounce", "AREA", col, CFG.FILL_POWER * .8, (1.0, .82, .58), (1.5, 6.5, -.6), (0, 0, 1.0))
    r.shape, r.size, r.size_y = "RECTANGLE", 11.0, 1.5
    for light in (f, r):
        light.specular_factor = 0.35
    build_world(scene)
    prune_stage("lighting")

# =============================================================================
# 8) ANIMATION GENERATOR : ระบบ Assembly Progress 0.0 - 1.0
#    ทุกชิ้นถูกขับด้วย driver จาก property เดียว: BAP_AssemblyController["assembly_progress"]
#    เส้นโค้งการเคลื่อนที่อยู่ใน F-Curve ของ driver จึงไม่ต้องใช้ Python ตอนเล่น
#    และเลื่อนค่า 0-1 ด้วยมือเพื่อดูสถานะประกอบใดก็ได้
# =============================================================================
import math

import numpy as np
from mathutils import Quaternion, Vector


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

# =============================================================================
# 9) CAMERA GENERATOR : 1 กล้องต่อ 1 คัต ผูกกับ timeline marker
#    แต่ละช็อตเป็นฟังก์ชัน f(เฟรม) -> dict(pos, aim, focus, lens, fstop, up)
#    แก้ช็อตเดียว: แก้ฟังก์ชันนั้นแล้วรันด้วย STAGES = ("camera",)
# =============================================================================
import math

import bpy
from mathutils import Matrix, Vector



def find_part(token):
    return next(sp for ob, sp in boat_parts() if token in ob.name)


def smooth_part_pos(spec, f, width=9):
    """ตำแหน่งชิ้นไม้แบบหน่วงนุ่ม ให้กล้องตามแบบคนถือ ไม่ล็อกแข็ง"""
    acc, tot = Vector(), 0.0
    for d in range(-width, width + 1, 3):
        w = math.exp(-(d / width) ** 2)
        acc += part_pose(spec, f + d)[0] * w
        tot += w
    return acc / tot


def shot_s01(f, a, b):
    """Macro ลายไม้บนกระดูกงู -> ถอยกล้องต่อเนื่องจนเห็นทุกชิ้นลอยแยก"""
    keel = part_pose(find_part("Keel"), f)[0]       # เกาะกระดูกงูตลอดช่วงต้น
    spot = keel + Vector((0.16 + 0.0011 * min(f, 70), -0.012, 0.0))
    k = ease((f - CFG.MACRO_HOLD) / (b - CFG.MACRO_HOLD + 4), 1.3, 1.9)
    d0, d1 = 0.23, 7.7
    d = d0 * (d1 / d0) ** k                      # ถอยแบบ exponential: ขนาดภาพเปลี่ยนสม่ำเสมอ
    v0, v1 = Vector((-.62, -.60, .50)).normalized(), Vector((.07, -.93, .23)).normalized()
    v = v0.lerp(v1, min(1, k * 1.15)).normalized()
    aim = spot.lerp(Vector((0.15, 0.15, 1.25)), min(1, k ** 2.2))
    lens = 60 + (23 - 60) * k ** 1.2
    pos = aim + v * d
    return dict(pos=pos, aim=aim, focus=(spot - pos).length, lens=lens, fstop=9 + (4 - 9) * k)


def shot_s02(f, a, b):
    """Tracking ตามทวนหัวที่หมุนแล้วเลื่อนเข้าปากฉลาม"""
    p = smooth_part_pos(find_part("BowStem"), f)
    k = ease((f - a) / (b - a), 1.0, 1.4)
    pos = p + Vector((1.75, -3.35, .55)).lerp(Vector((.30, -3.0, .50)), k)
    aim = p.lerp(Vector((hull_x(.80), 0, CFG.BOAT_Z + hull_keel_z(.80))), .45 * k) + Vector((-.15, 0, .16))
    return dict(pos=pos, aim=aim, focus=(p - pos).length, lens=32 + 5 * k, fstop=2.8)


def shot_s03(f, a, b):
    """Macro รอยต่อ: กงลงร่องบากพอดี แล้วสลักไม้ถูกตอกตาม"""
    s = rib_stations()[hero_rib_index()]
    j = Vector((hull_x(s), 0, CFG.BOAT_Z + hull_keel_z(s) + .012))
    k = ease((f - a) / (b - a), 1.0, 1.0)
    pos = j + Vector((-.44, -.50, .25)).lerp(Vector((-.31, -.42, .22)), k)
    return dict(pos=pos, aim=j + Vector((0, 0, .035 - .02 * k)), focus=(j - pos).length - .03,
                lens=50, fstop=7.0)


def shot_s04(f, a, b):
    """Top-down: แผ่นไม้สองข้างเลื่อนเข้าโอบกงพร้อมกัน"""
    k = ease((f - a) / (b - a), .8, 1.0)
    x = -.75 + 1.5 * k
    pos = Vector((x, -.1, 5.05 - .25 * k))
    return dict(pos=pos, aim=Vector((x, -.02, .9)), focus=4.1, lens=22, fstop=5.6,
                up=Vector((.035 - .07 * k, 1, 0)))


def shot_s05(f, a, b):
    """Final Reveal: ต่ำใกล้หัวเรือแล้วยกกล้องถอยจนเห็นทั้งลำ ก่อนค้างนิ่ง"""
    k = ease((f - a) / (b - a - 8), 1.0, 1.9)
    pos = Vector((6.35, -1.75, .85)).lerp(Vector((6.45, -3.95, 1.55)), k)
    aim = Vector((3.4, 0, 1.25)).lerp(Vector((1.62, 0, 1.24)), k)
    return dict(pos=pos, aim=aim, focus=(Vector((3.9 - 1.6 * k, 0, 1.2)) - pos).length,
                lens=30 - 5 * k, fstop=3.2 + 1.2 * k)


SHOT_FUNCS = {"S01_MacroPullout": shot_s01, "S02_TrackBow": shot_s02, "S03_MacroJoint": shot_s03,
              "S04_TopDown": shot_s04, "S05_FinalReveal": shot_s05}


def look_matrix(pos, aim, up):
    z = (pos - aim).normalized()
    x = up.cross(z).normalized()
    return Matrix((x, z.cross(x), z)).transposed()


def bake_camera(name, a, b, col):
    full = CFG.PREFIX + "Cam_" + name
    data = bpy.data.cameras.get(full) or bpy.data.cameras.new(full)
    data.animation_data_clear()
    ob = ensure_object("Cam_" + name, data, col, "camera")
    ob.rotation_mode = "QUATERNION"
    data.sensor_width, data.clip_start, data.clip_end = 36.0, 0.01, 600.0
    data.dof.use_dof = True
    data.dof.aperture_blades = 7
    prev = None
    for f in range(a, b + 1):
        r = SHOT_FUNCS[name](f, a, b)
        q = look_matrix(r["pos"], r["aim"], r.get("up", Vector((0, 0, 1)))).to_quaternion()
        if prev and prev.dot(q) < 0:
            q.negate()
        prev = q.copy()
        ob.location, ob.rotation_quaternion = r["pos"], q
        data.lens, data.dof.focus_distance, data.dof.aperture_fstop = r["lens"], r["focus"], r["fstop"]
        for idb, path in ((ob, "location"), (ob, "rotation_quaternion"), (data, "lens"),
                          (data, "dof.focus_distance"), (data, "dof.aperture_fstop")):
            idb.keyframe_insert(path, frame=f)
    return ob


def build_cameras(scene):
    begin_stage()
    col = ensure_collection("Cameras")
    names = {s[0] for s in CFG.SHOTS}
    for m in [m for m in scene.timeline_markers if m.name in names]:
        scene.timeline_markers.remove(m)
    for name, a, b in CFG.SHOTS:
        ob = bake_camera(name, a, b, col)
        scene.timeline_markers.new(name, frame=a).camera = ob
        if a == CFG.FRAME_START:
            scene.camera = ob
    prune_stage("camera")

# =============================================================================
# 10) RENDER CONFIGURATION : Preview (Eevee) / Final (Cycles)
# =============================================================================
import bpy



def pick_engine():
    want = CFG.ENGINE.upper()
    if want == "AUTO":
        want = "EEVEE" if is_preview() else "CYCLES"
    return want


def set_engine(scene, want):
    if want == "CYCLES":
        scene.render.engine = "CYCLES"
        return
    # ชื่อ Eevee: 4.2-4.5 = BLENDER_EEVEE_NEXT, 5.x = BLENDER_EEVEE
    for ident in ("BLENDER_EEVEE_NEXT", "BLENDER_EEVEE"):
        try:
            scene.render.engine = ident
            return
        except TypeError:
            continue


def set_if(owner, **values):
    """ตั้งค่าเฉพาะ property ที่มีจริงใน Blender เวอร์ชันนั้น"""
    for key, val in values.items():
        if hasattr(owner, key):
            setattr(owner, key, val)


def match_engine_look(scene):
    """ชดเชยความต่างของ Eevee กับ Cycles (แสงฟ้า / หมอก / exposure)"""
    ee = pick_engine() == "EEVEE"
    if scene.world:
        for nd in scene.world.node_tree.nodes:
            if nd.type == "BACKGROUND":
                nd.inputs["Strength"].default_value = CFG.SKY_STRENGTH * (CFG.EEVEE_SKY if ee else 1)
    haze = bpy.data.materials.get(CFG.PREFIX + "Haze")
    if haze:
        for nd in haze.node_tree.nodes:
            if nd.type == "VOLUME_SCATTER":
                nd.inputs["Density"].default_value = CFG.HAZE_DENSITY * (CFG.EEVEE_HAZE if ee else 1)
    if ee:
        scene.view_settings.exposure = CFG.EXPOSURE + CFG.EEVEE_EXPOSURE


def configure_render(scene):
    w, h, pct, samples = CFG.QUALITY["PREVIEW" if is_preview() else "FINAL"]
    r = scene.render
    r.resolution_x, r.resolution_y, r.resolution_percentage = w, h, pct
    r.fps, r.fps_base = CFG.FPS, 1.0
    scene.frame_start, scene.frame_end = CFG.FRAME_START, CFG.FRAME_END
    set_engine(scene, pick_engine())
    set_if(scene.eevee, taa_render_samples=samples if is_preview() else 96, taa_samples=8,
           use_raytracing=True, use_shadows=True, shadow_ray_count=1, shadow_step_count=6,
           volumetric_tile_size="8" if is_preview() else "4", volumetric_samples=48,
           volumetric_end=40.0, use_volumetric_shadows=True, volumetric_shadow_samples=12)
    set_if(scene.cycles, samples=samples, use_adaptive_sampling=True,
           adaptive_threshold=0.05 if is_preview() else 0.015, use_denoising=True,
           max_bounces=4 if is_preview() else 8, diffuse_bounces=2 if is_preview() else 4,
           glossy_bounces=2, volume_bounces=0, use_light_tree=False, transparent_max_bounces=4,
           sample_clamp_indirect=4.0, caustics_reflective=False, caustics_refractive=False)
    r.use_motion_blur = not is_preview()        # Final เท่านั้น ประหยัดเวลา preview
    r.motion_blur_shutter = 0.4
    r.use_persistent_data = True
    v = scene.view_settings
    v.view_transform = "AgX"
    try:
        v.look = "AgX - Medium High Contrast"
    except TypeError:
        pass
    v.exposure = CFG.EXPOSURE
    match_engine_look(scene)
    # Image Sequence: หยุดกลางคันแล้วเรนเดอร์ต่อได้
    r.image_settings.file_format = "PNG"
    r.filepath = CFG.OUTPUT_DIR + ("preview" if is_preview() else "final") + "/frame_"
    r.use_overwrite, r.use_placeholder = False, True

# =============================================================================
# 11) VALIDATION : ตรวจอัตโนมัติ พิมพ์ผลใน System Console
# =============================================================================
import math

import bpy
from mathutils import Vector
from mathutils.bvhtree import BVHTree


MAX_SPEED = 3.2       # เมตร/วินาที สูงสุดของชิ้นใหญ่ เร็วกว่านี้ตามองไม่ทัน


def world_bvh(ob, deps):
    ev = ob.evaluated_get(deps)
    me = ev.to_mesh()
    mw = ev.matrix_world.copy()
    tree = BVHTree.FromPolygons([mw @ v.co for v in me.vertices], [tuple(p.vertices) for p in me.polygons])
    ev.to_mesh_clear()
    return tree


def overlapping_pairs(obs, deps):
    trees = [(o.name, world_bvh(o, deps)) for o in obs]
    return [(na, nb) for i, (na, ta) in enumerate(trees) for nb, tb in trees[i + 1:] if ta.overlap(tb)]


def validate(scene, quick=False):
    parts, report = boat_parts(), []

    def check(label, ok, info=""):
        report.append((label, bool(ok), info))
    want = 3 + CFG.RIB_COUNT * 2 + len(CFG.STRAKES) * 2 + 2
    check("จำนวนชิ้นส่วนแยก object", len(parts) == want, "%d/%d" % (len(parts), want))
    check("ทุกชิ้นมีวัสดุ", all(ob.data.materials and ob.data.materials[0] for ob, _ in parts))
    check("mesh ของชิ้นส่วนไม่ใช้ร่วมกัน", len({ob.data.name for ob, _ in parts}) == len(parts))
    dup = [o.name for o in bpy.data.objects if o.get(TAG) and o.name[-4:-3] == "."]
    check("ไม่มี object ซ้ำ (.001)", not dup, ", ".join(dup[:4]))
    cams = [m for m in scene.timeline_markers if m.camera]
    check("กล้องผูก marker ครบทุกช็อต", len(cams) >= len(CFG.SHOTS), str(len(cams)))
    span = [(a, b) for _, a, b in CFG.SHOTS]
    check("ช็อตต่อเนื่องไม่มีช่องว่าง", span[0][0] == CFG.FRAME_START and span[-1][1] == CFG.FRAME_END and
          all(p[1] + 1 == q[0] for p, q in zip(span, span[1:])))
    # ความเร็วสูงสุด
    worst = (0, "")
    for ob, sp in parts:
        if sp["kind"] == "Peg":
            continue
        prev = None
        for f in range(int(sp["times"][0]), int(sp["times"][2]) + 2):
            p = part_pose(sp, f)[0]
            if prev:
                worst = max(worst, ((p - prev).length * CFG.FPS, ob.name))
            prev = p
    check("ความเร็วชิ้นไม้ไม่เกิน %.1f m/s" % MAX_SPEED, worst[0] <= MAX_SPEED, "%.2f %s" % worst)
    if not quick:
        keep = scene.frame_current
        solids = [ob for ob, sp in parts if sp["kind"] != "Peg"]
        # สลักตั้งใจให้ฝังในกง/กระดูกงู จึงไม่นับ
        for f, label in ((CFG.FRAME_START, "ตอนเริ่ม (บนกองไม้)"), (CFG.FRAME_END, "เรือประกอบเสร็จ")):
            scene.frame_set(f)
            deps = bpy.context.evaluated_depsgraph_get()
            extra = [o for o in scene.objects if o.type == "MESH" and
                     any(k in o.name for k in ("Trestle", "RawBoard", "Sticker"))]
            hits = overlapping_pairs(solids, deps)
            trees = [(o.name, world_bvh(o, deps)) for o in extra]
            for s in solids:
                t = world_bvh(s, deps)
                hits += [(s.name, n) for n, e in trees if t.overlap(e)]
            check("ไม่ทะลุกัน: " + label, not hits, "; ".join("%s x %s" % h for h in hits[:6]))
        bad = max((max((ob.matrix_world.translation - Vector(sp["final"])).length,
                       2 * math.acos(min(1, abs(ob.matrix_world.to_quaternion().w))))) for ob, sp in parts)
        check("ทุกชิ้นถึงตำแหน่งจริงที่ progress = 1", bad < 2e-3, "คลาดสูงสุด %.5f" % bad)
        scene.frame_set(keep)
    print("\n===== BAP01 VALIDATION (Blender %s) =====" % bpy.app.version_string)
    for label, ok, info in report:
        print(" [%s] %s %s" % ("PASS" if ok else "FAIL", label, ("- " + info) if info else ""))
    return all(ok for _, ok, _ in report)

# =============================================================================
# 12) EXPORT : ภาพนิ่งตรวจงาน, เรนเดอร์รายช็อต, บันทึก .blend
#    เรียกเองจาก Python Console เมื่อต้องการ (ไม่ทำงานอัตโนมัติ)
# =============================================================================
import os

import bpy


REVIEW_FRAMES = (12, 80, 122, 160, 218, 240, 278, 312, 360)


def render_stills(scene, folder, frames=REVIEW_FRAMES):
    """เรนเดอร์ภาพนิ่งจุดสำคัญ เพื่อส่งให้ตรวจก่อนเรนเดอร์เต็ม"""
    old = scene.render.filepath
    for f in frames:
        scene.frame_set(f)
        scene.render.filepath = os.path.join(folder, "review_%04d.png" % f)
        bpy.ops.render.render(write_still=True, scene=scene.name)
    scene.render.filepath = old


def render_range(scene, first, last):
    """เรนเดอร์ image sequence เฉพาะช่วงเฟรม"""
    scene.frame_start, scene.frame_end = first, last
    bpy.ops.render.render(animation=True, scene=scene.name)
    scene.frame_start, scene.frame_end = CFG.FRAME_START, CFG.FRAME_END


def render_shot(scene, name):
    """เช่น render_shot(scene, "S03_MacroJoint")"""
    first, last = next((a, b) for n, a, b in CFG.SHOTS if n == name)
    render_range(scene, first, last)


def save_blend(path):
    bpy.ops.wm.save_as_mainfile(filepath=path)

# =============================================================================
# 13) MAIN : เรียกแต่ละ stage ตาม CFG.STAGES
# =============================================================================
import bpy



def build(stages=None):
    stages = tuple(stages or CFG.STAGES)
    scene = ensure_scene()
    if "boat" not in stages and not boat_parts():
        raise RuntimeError("ยังไม่มีชิ้นส่วนเรือในไฟล์นี้ ให้รันครบทุก STAGES ก่อนหนึ่งครั้ง")
    if "boat" in stages:
        build_boat()
    if "environment" in stages:
        build_environment()
    if "lighting" in stages:
        build_lighting(scene)
    if "animation" in stages or "boat" in stages:   # สร้างเรือใหม่ต้องผูก driver ใหม่เสมอ
        build_animation()
    if "camera" in stages:
        build_cameras(scene)
    if "render" in stages:
        configure_render(scene)
    if scene.frame_current < CFG.FRAME_START:
        scene.frame_set(CFG.FRAME_START)
    bpy.context.view_layer.update()
    return scene


if __name__ == "__main__":
    bap_scene = build()
    validate(bap_scene)
