# -*- coding: utf-8 -*-
"""NOTEBOOK RTX: BUILD A HOUSE 1080x1920 (ไฟล์เดียวจบ สร้างอัตโนมัติจากโมดูล)
เป้าหมาย: Blender 4.5 LTS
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

# =============================================================================
# คลิป 60 วินาที : ค่าที่ปรับได้ (ทับค่าเดิมใน boat_assembly/config.py)
# =============================================================================


class CLIP:
    FORMAT = "VERTICAL"         # "VERTICAL" 1080x1920 (TikTok/Shorts/Reels) | "WIDE" 1280x720
    LAST = 1440                 # 60 วินาที ที่ 24 fps
    FLY = 9                     # เฟรมที่ชิ้นใหญ่ใช้พุ่งเข้าที่ (น้อย = เร็ว)
    FLY_SMALL = 4               # ตะปู น็อต สลัก
    SHAKE = 0.012               # แรงสะเทือนตอนกระแทก (เมตร)
    # (ชื่อช็อต, เฟรมเริ่ม)
    SHOTS = (("Log", 1), ("Keel", 45), ("Bolts", 79), ("RibRun", 109), ("PlankTop", 201),
             ("PlankSide", 246), ("Nails", 301), ("Inside", 373), ("Gunwale", 441), ("Iron", 491),
             ("Paint", 546), ("Cloth", 607), ("Paddles", 656), ("Reveal", 736), ("Launch", 793),
             ("Crew", 881), ("Start", 946), ("Track", 1011), ("Stroke", 1111), ("Front", 1166),
             ("Finish", 1251), ("Win", 1336))
    PAINT = (549, 597)          # เฟรมที่สีวิ่งจากท้ายไปหัวเรือ
    LAUNCH = (797, 852)
    CREW_IN = 890
    GO, CROSS = 985, 1300       # ออกตัว / เข้าเส้นชัย
    STROKE = 16                 # เฟรมต่อการพายหนึ่งครั้ง
    LANE_Y, RIVAL_Y = 20.0, 23.6
    START_X, LINE_X = -52.0, 12.0
    DRAFT = 0.17                # ระดับน้ำเหนือกระดูกงู


CFG.PREFIX, CFG.SCENE = "BC60_", "BC60_Clip"
CFG.OUTPUT_DIR = "//render_clip60/"
CFG.HAZE_DENSITY = 0.0          # ปิดหมอก เรนเดอร์เร็วขึ้นมาก
CFG.FRAME_END = CLIP.LAST
# เปลือกเรือเต็มลำ 5 แผ่นต่อข้าง (ทรงเรือเดิมทุกค่า)
CFG.STRAKES = (("Garboard", 0.0, 0.215), ("Bilge", 0.232, 0.45), ("SideLow", 0.458, 0.625),
               ("SideHigh", 0.633, 0.792), ("Sheer", 0.80, 1.0))
CFG.T_STRAKES = (CFG.T_STRAKES[0],) * 5


def shot_range(name):
    names = [s[0] for s in CLIP.SHOTS]
    i = names.index(name)
    end = CLIP.SHOTS[i + 1][1] - 1 if i + 1 < len(names) else CLIP.LAST
    return CLIP.SHOTS[i][1], end

# =============================================================================
# SNAP ENGINE : ระบบประกอบแบบ "ปั๊บ" ใช้กับของอะไรก็ได้ (เรือ บ้าน รถ)
#    snap(object, เฟรมที่เข้าที่, วัสดุ, ทิศที่พุ่งมา) แล้วระบบจด event เสียงให้เอง
#    วัสดุ: "wood" "metal" "concrete" "cloth" "glass"
# =============================================================================
import json
import math

from mathutils import Euler, Quaternion, Vector


EVENTS = []         # (เฟรม, ชนิดเสียง, น้ำหนัก 0-1)


def sound(frame, kind, weight=0.5):
    EVENTS.append((round(float(frame), 2), kind, round(float(weight), 3)))


def save_events(path):
    with open(path, "w", encoding="utf-8") as fh:
        json.dump(sorted(EVENTS), fh)


def key(ob, frame, loc=None, rot=None, scale=None):
    if loc is not None:
        ob.location = loc
        ob.keyframe_insert("location", frame=frame)
    if rot is not None:
        ob.rotation_quaternion = rot
        ob.keyframe_insert("rotation_quaternion", frame=frame)
    if scale is not None:
        ob.scale = (scale,) * 3
        ob.keyframe_insert("scale", frame=frame)


def snap(ob, land, material, weight=0.5, off=(0, 0, 1), turn=(0, 0, 0), fly=None,
         bend=None, spin=0.0, vanish=None, silent=False):
    """พุ่งจาก off เข้าตำแหน่งปัจจุบัน แล้วสะท้อนสั้นๆ 5 เฟรม
    bend = shape key ที่ดัดตามตอนกระแทก, spin = จำนวนรอบขันน็อต, vanish = เฟรมที่หายไป"""
    fly = fly or CLIP.FLY
    ob.animation_data_clear()
    ob.rotation_mode = "QUATERNION"
    F, off = ob.location.copy(), Vector(off)
    qF = ob.rotation_quaternion.copy()
    qA = Euler(turn).to_quaternion() @ qF
    axis = off.normalized() if off.length else Vector((0, 0, 1))
    key(ob, land - fly - 1, scale=0.0)
    for i in range(fly + 1):
        t = i / fly
        k = t ** 2.1                                # เร่งเข้าหา แล้วกระแทกหยุดทันที
        q = qA.slerp(qF, min(1, t * 1.25) ** 1.4)
        if spin:
            q = Quaternion(axis, spin * 2 * math.pi * (1 - t)) @ q
        key(ob, land - fly + i, F + off * (1 - k), q, min(1.0, 0.35 + t * 2.2))
    for i, a in enumerate((1.0, -0.45, 0.2, 0.0)):  # เด้งสั้น
        key(ob, land + 1 + i, F + axis * CLIP.SHAKE * a * min(1, weight * 1.6))
    if bend is not None:
        bend.id_data.animation_data_clear()
        for f, v in ((land - fly, 1.0), (land - 2, 1.0), (land + 1, .35), (land + 3, -.06), (land + 5, 0.0)):
            bend.value = max(v, 0)
            bend.keyframe_insert("value", frame=f)
    if vanish:
        key(ob, vanish - 1, scale=1.0)
        key(ob, vanish, scale=0.0)
    if not silent:
        sound(land, material, weight)

# =============================================================================
# DETAILS : ชิ้นเล็กทั้งหมด (ตะปู น็อต เหล็กรัด ที่นั่ง พื้น ผ้า พวงมาลัย ไม้พาย)
# =============================================================================
import math
import random

import bpy
from mathutils import Matrix, Vector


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

# =============================================================================
# CREW : ฝีพายและกองเชียร์ 2D (แผ่นตัด cel-shade) ในฉาก 3D
#    วาดด้วย polygon ในโค้ด ไม่ต้องมีไฟล์ภาพ หันหน้าไปทาง +X
# =============================================================================
import math

import numpy as np


INK = (.035, .018, .015)
SKINS = ((.72, .40, .22), (.56, .28, .14), (.80, .48, .29), (.47, .22, .11))
HAIRS = ((.02, .014, .012), (.05, .025, .015), (.015, .015, .02), (.09, .04, .02))


def toon_material():
    mat, k = ensure_material("Toon2D")
    c = k.new("ShaderNodeAttribute", {"attribute_name": "col"}).outputs["Color"]
    d = k.new("ShaderNodeBsdfDiffuse", Color=c)
    e = k.new("ShaderNodeEmission", Color=c, Strength=1.0)
    m = k.new("ShaderNodeMixShader", Fac=0.62)
    k.link(d.outputs[0], m.inputs[1])
    k.link(e.outputs[0], m.inputs[2])
    out = k.new("ShaderNodeOutputMaterial")
    k.link(m.outputs[0], out.inputs[0])
    return mat


def curve(pts, n=5):
    """เส้นโค้งปิดผ่านทุกจุด (Catmull-Rom)"""
    P, out = [np.array(p, float) for p in pts], []
    m = len(P)
    for i in range(m):
        a, b, c, d = P[i - 1], P[i], P[(i + 1) % m], P[(i + 2) % m]
        for j in range(n):
            t = j / n
            out.append(.5 * (2 * b + (c - a) * t + (2 * a - 5 * b + 4 * c - d) * t * t + (3 * b - a - 3 * c + d) * t ** 3))
    return out


def oval(x, z, rx, rz, n=18, rot=0.0):
    c, s = math.cos(rot), math.sin(rot)
    return [np.array((x + rx * math.cos(a) * c - rz * math.sin(a) * s, z + rx * math.cos(a) * s + rz * math.sin(a) * c))
            for a in (2 * math.pi * i / n for i in range(n))]


def limb(points, widths):
    """แขน/ขา/ด้ามพาย: เส้นหนาหัวมน"""
    left, right = [], []
    P = [np.array(p, float) for p in points]
    for i, p in enumerate(P):
        d = P[min(i + 1, len(P) - 1)] - P[max(i - 1, 0)]
        d /= np.linalg.norm(d)
        n = np.array((-d[1], d[0]))
        left.append(p + n * widths[i])
        right.append(p - n * widths[i])
    return left + right[::-1]


class Paper:
    """เรียงชั้นกระดาษจากหลังมาหน้า (หน้าคือ -Y)"""

    def __init__(self):
        self.co, self.fa, self.colors, self.d = [], [], [], 0.0

    def add(self, pts, color, ink=0.007):
        area = sum(p[0] * q[1] - q[0] * p[1] for p, q in zip(pts, pts[1:] + pts[:1]))
        pts = pts if area > 0 else pts[::-1]
        if ink:
            big = []
            for i, p in enumerate(pts):
                d = pts[(i + 1) % len(pts)] - pts[i - 1]
                L = np.linalg.norm(d) or 1
                big.append(p + np.array((d[1], -d[0])) / L * ink)
            self._poly(big, INK)
        self._poly(pts, color)
        return self

    def _poly(self, pts, color):
        self.d -= .0009
        b = len(self.co)
        self.co += [(p[0], self.d, p[1]) for p in pts]
        self.fa.append(tuple(range(b, b + len(pts))))
        self.colors += [(*color, 1)] * len(pts)

    def mesh(self, name):
        from mathutils.geometry import tessellate_polygon
        from mathutils import Vector
        tris = []
        for f in self.fa:       # แตกสามเหลี่ยมเอง กันรูปเว้าเพี้ยน
            tris += [tuple(f[i] for i in t) for t in tessellate_polygon([[Vector(self.co[i]) for i in f]])]
        me = finish_mesh(name, self.co, tris, smooth=0)
        at = me.color_attributes.new("col", "FLOAT_COLOR", "POINT")
        at.data.foreach_set("color", np.asarray(self.colors, np.float32).ravel())
        return me


def draw_head(p, x, z, skin, hair, band, shout, v):
    p.add(limb([(x - .02, z - .20), (x, z - .08)], (.042, .040)), skin)
    face = curve([(x + .118, z + .02), (x + .112, z - .055), (x + .055, z - .128), (x - .02, z - .115),
                  (x - .088, z - .04), (x - .10, z + .05), (x - .03, z + .13), (x + .07, z + .12)])
    p.add(face, skin)
    p.add(oval(x - .062, z - .018, .022, .032), skin, .005)
    # ตา 2 ข้างแบบ 3/4
    for ex, w in ((.028, .023), (.090, .017)):
        p.add(oval(x + ex, z + .004, w, .031), (.95, .95, .93), .004)
        p.add(oval(x + ex + .006, z + .001, w * .62, .024), (.05, .025, .02), 0)
        p.add(oval(x + ex + .001, z + .012, w * .22, .007), (1, 1, 1), 0)
        p.add(limb([(x + ex - .026, z + .050 + .004 * (v % 2)), (x + ex + .022, z + .040)], (.006, .006)), hair, 0)
    p.add(oval(x + .012, z - .050, .017, .008), tuple(min(1, c * a) for c, a in zip(skin, (1.15, .72, .66))), 0)
    if shout:
        p.add(oval(x + .063, z - .070, .024, .023), (.30, .02, .02), .004)
        p.add(oval(x + .063, z - .056, .018, .006), (.95, .95, .93), 0)
    else:
        p.add(limb([(x + .035, z - .068), (x + .062, z - .080), (x + .088, z - .066)], (.004, .005, .004)), INK, 0)
    top = [(x - .118, z - .03), (x - .135, z + .07), (x - .07, z + .168), (x + .03, z + .180), (x + .115, z + .125), (x + .125, z + .062)]
    fringe = ([(x + .085, z + .082), (x + .060, z + .055), (x + .030, z + .088), (x - .01, z + .052), (x - .045, z + .070), (x - .075, z + .01)]
              if v % 2 else [(x + .07, z + .10), (x + .01, z + .078), (x - .04, z + .085), (x - .07, z + .02)])
    p.add(curve(top + fringe, 3), hair)
    p.add(limb([(x - .122, z + .035), (x - .03, z + .092), (x + .118, z + .080)], (.015, .016, .014)), band, .004)
    p.add(limb([(x - .12, z + .035), (x - .19, z + .005), (x - .235, z - .035)], (.013, .012, .006)), band, .004)


def rower_mesh(name, shirt, band, v):
    """ตัวฝีพายนั่ง จุดหมุนที่สะโพก"""
    p, skin, hair = Paper(), SKINS[v % 4], HAIRS[v % 4]
    dark = tuple(c * .55 for c in shirt)
    p.add(limb([(.0, .03), (.22, .10), (.36, .07)], (.075, .070, .055)), (.05, .06, .13))
    p.add(limb([(.35, .08), (.40, -.06), (.42, -.17)], (.050, .042, .036)), skin)
    p.add(curve([(-.105, -.02), (.10, -.02), (.125, .20), (.135, .38), (.06, .47), (-.06, .47), (-.13, .36), (-.12, .15)], 4), shirt)
    p.add(curve([(-.10, .0), (-.03, .0), (-.045, .22), (-.05, .40), (-.115, .35), (-.112, .15)], 3), dark, 0)
    p.add(limb([(-.095, .125), (.0, .115), (.122, .135)], (.017, .018, .017)), band, 0)
    draw_head(p, .035, .625, skin, hair, band, True, v)
    return p.mesh(name)


def arm_mesh(name, shirt, v):
    """แขน + ไม้พาย จุดหมุนที่ไหล่"""
    p, skin = Paper(), SKINS[v % 4]
    p.add(limb([(.30, .22), (.40, -.10), (.545, -.62)], (.012, .012, .012)), (.62, .38, .17), .004)
    p.add(limb([(.265, .235), (.34, .215)], (.017, .017)), (.62, .38, .17), .004)
    p.add(curve([(.535, -.56), (.592, -.64), (.665, -.90), (.655, -1.03), (.60, -1.03), (.535, -.86), (.513, -.66)], 4), (.66, .04, .035), .005)
    p.add(limb([(.545, -.70), (.632, -.99)], (.006, .006)), (.95, .68, .12), 0)
    p.add(limb([(.02, .01), (.20, .02), (.31, .17)], (.040, .034, .027)), tuple(c * .86 for c in skin))
    p.add(oval(.31, .185, .034, .030), skin, .005)
    p.add(limb([(.0, .0), (.15, -.17), (.275, -.135), (.395, -.115)], (.050, .040, .035, .028)), skin)
    p.add(oval(.405, -.112, .036, .031), skin, .005)
    p.add(limb([(-.01, .03), (.05, -.055), (.095, -.115)], (.066, .062, .056)), shirt)
    return p.mesh(name)


def fan_mesh(name, shirt, v):
    """กองเชียร์ยืนชูแขน สูงราว 1.65 ม."""
    p, skin, hair = Paper(), SKINS[(v + 1) % 4], HAIRS[(v + 2) % 4]
    pants = ((.06, .09, .22), (.20, .10, .06), (.05, .16, .12))[v % 3]
    for dx in (-.075, .075):
        p.add(limb([(dx * .8, .82), (dx, .42), (dx * 1.1, .05)], (.085, .068, .055)), pants)
        p.add(oval(dx * 1.1 + .03, .03, .085, .035), (.08, .05, .04))
    a = .10 * (v % 3)
    p.add(limb([(-.14, 1.24), (-.27, 1.46), (-.24 - a, 1.74)], (.045, .036, .030)), skin)
    p.add(oval(-.24 - a, 1.77, .040, .042), skin, .005)
    p.add(curve([(-.15, .80), (.15, .80), (.165, 1.05), (.18, 1.24), (.07, 1.32), (-.07, 1.32), (-.18, 1.24), (-.16, 1.05)], 4), shirt)
    draw_head(p, 0.0, 1.47, skin, hair, shirt, True, v)
    p.add(limb([(.14, 1.24), (.29, 1.42), (.27 + a, 1.70)], (.045, .036, .030)), skin)
    if v % 2:
        p.add(limb([(.27 + a, 1.62), (.30 + a, 2.12)], (.008, .008)), (.6, .4, .2), .003)
        for k, c in enumerate(((.75, .04, .05), (.95, .95, .92), (.05, .09, .40), (.95, .95, .92), (.75, .04, .05))):
            z = 2.09 - .045 * k
            p.add([np.array(q) for q in ((.30 + a, z), (.62 + a, z - .02), (.62 + a, z - .065), (.30 + a, z - .045))], c, 0)
    p.add(oval(.27 + a, 1.72, .040, .042), skin, .005)
    return p.mesh(name)

# =============================================================================
# RACE : ปล่อยเรือลงน้ำ ฝีพายขึ้นเรือ ออกตัว แข่ง เข้าเส้นชัย
# =============================================================================
import math
import random

import bpy
import numpy as np
from mathutils import Euler, Matrix, Vector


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

# =============================================================================
# CAMS : 22 คัต ตัดไว กล้องขยับนิดเดียวให้ตาจับชิ้นเล็กทัน
#    แต่ละช็อต = (ตำแหน่งเริ่ม, จบ, จุดมองเริ่ม, จบ, เลนส์, f-stop)
# =============================================================================
import math

import bpy
from mathutils import Vector


BENCH = {
    "Log": ((1.5, -3.1, 1.65), (1.1, -2.7, 1.45), (0, 0, .85), (0, 0, .95), 32, 5.6),
    "Keel": ((2.0, -4.5, 1.50), (1.8, -4.2, 1.42), (.75, 0, 1.28), (.75, 0, 1.28), 18, 5.6),
    "Bolts": ((2.82, -.72, .98), (2.92, -.60, .93), (3.20, 0, .76), (3.20, 0, .76), 45, 5.6),
    "RibRun": ((-4.4, -.95, 1.75), (1.2, -.95, 1.75), (-2.6, 0, .95), (3.0, 0, 1.0), 26, 5.6),
    "PlankTop": ((-.5, -.1, 5.1), (.4, -.1, 4.8), (-.5, 0, .9), (.4, 0, .9), 20, 8),
    "PlankSide": ((3.6, -2.5, 1.25), (2.6, -2.3, 1.15), (.9, 0, 1.0), (.4, 0, 1.0), 26, 5.6),
    "Nails": ((-3.8, -1.45, 1.40), (2.6, -1.45, 1.35), (-3.2, -.4, .98), (3.4, -.4, 1.02), 30, 5.6),
    "Inside": ((-3.7, -.75, 2.15), (-3.0, -.60, 2.0), (-.4, 0, .95), (.2, 0, .95), 27, 6.3),
    "Gunwale": ((4.2, -1.7, 1.85), (2.6, -1.6, 1.75), (1.3, 0, 1.12), (.0, 0, 1.12), 27, 5.6),
    "Iron": ((4.02, -1.05, 1.78), (4.14, -.90, 1.74), (4.46, 0, 1.66), (4.46, 0, 1.68), 42, 6.3),
    "Paint": ((-2.6, -4.2, 1.45), (2.6, -4.0, 1.45), (-1.9, 0, 1.1), (2.3, 0, 1.25), 25, 5.6),
    "Cloth": ((3.75, -1.65, 1.70), (3.95, -1.45, 1.66), (4.58, 0, 1.78), (4.60, 0, 1.80), 36, 6.3),
    "Paddles": ((-2.3, -4.3, 1.55), (.9, -4.3, 1.50), (-1.2, -2.35, .40), (1.0, -2.35, .40), 27, 6.3),
    "Reveal": ((6.35, -1.85, .90), (6.45, -3.95, 1.55), (3.2, 0, 1.30), (1.62, 0, 1.26), 26, 5.6),
}


# มุมกล้องแนวตั้ง: มองตามยาวลำเรือ ให้เรือพุ่งเข้าหาจอ เต็มความสูงภาพ
BENCH_TALL = {
    "Log": ((2.7, -2.7, 1.9), (2.4, -2.5, 1.75), (.1, 0, .85), (.1, 0, .95), 27, 5.6),
    "Keel": ((7.6, -2.0, 2.45), (7.3, -1.8, 2.3), (2.2, 0, 1.0), (2.2, 0, 1.0), 25, 5.6),
    "Bolts": ((2.84, -.78, 1.02), (2.94, -.66, .97), (3.20, 0, .77), (3.20, 0, .77), 36, 5.6),
    "RibRun": ((-5.0, -.45, 2.1), (.9, -.45, 2.05), (-2.5, 0, .85), (3.2, 0, .95), 25, 5.6),
    "PlankTop": ((-.2, 0, 5.3), (.5, 0, 5.0), (-.2, 0, .9), (.5, 0, .9), 25, 8),
    "PlankSide": ((6.2, -1.9, 1.9), (5.8, -1.7, 1.75), (1.8, 0, .95), (1.6, 0, .95), 26, 5.6),
    "Nails": ((-4.5, -1.30, 1.45), (2.0, -1.30, 1.40), (-2.9, -.45, 1.0), (3.3, -.40, 1.05), 29, 5.6),
    "Inside": ((-3.9, -.40, 2.35), (-3.3, -.35, 2.2), (.2, 0, .80), (.6, 0, .85), 24, 6.3),
    "Gunwale": ((4.3, -1.15, 2.15), (3.5, -1.05, 2.0), (.3, 0, 1.0), (-.3, 0, 1.0), 25, 5.6),
    "Iron": ((4.00, -1.05, 1.72), (4.12, -.92, 1.70), (4.46, 0, 1.66), (4.47, 0, 1.68), 31, 6.3),
    "Paint": ((7.5, -1.8, 2.25), (7.3, -1.7, 2.1), (1.9, 0, 1.0), (2.1, 0, 1.1), 27, 5.6),
    "Cloth": ((3.75, -1.65, 1.62), (3.95, -1.45, 1.60), (4.62, 0, 1.76), (4.64, 0, 1.78), 30, 6.3),
    "Paddles": ((2.6, -3.5, 1.75), (3.1, -3.4, 1.85), (-.6, -2.35, .35), (.4, -2.35, .35), 26, 6.3),
    "Reveal": ((6.9, -1.0, .70), (8.0, -2.0, 1.95), (3.4, 0, 1.55), (2.5, 0, 1.20), 27, 5.6),
}


def river_tall(name, f, k):
    p = boat_pose(f)[0]
    bx, Y, V = p.x, CLIP.LANE_Y, Vector
    # กล้องอยู่หน้าหัวเรือสูงเล็กน้อย: ลำเรือทอดยาวตามความสูงจอ เห็นหน้าฝีพายทุกแถว
    if name == "Launch":
        return V((14.0, 14.5 + 10.5 * k, 1.3)), V((12.0, p.y + 1.6, -.75)), 28, 8
    if name == "Crew":
        return V((bx + 7.0 - .6 * k, Y - 1.9, 1.75)), V((bx + .9, Y, -.95)), 26, 8
    if name == "Start":
        return V((CLIP.START_X + 9.0 + 1.2 * k, Y - .5, 1.9)), V((bx + 1.7, Y + 1.7, -1.0)), 23, 8
    if name == "Track":
        return V((bx - 1.6 + 3.4 * k, Y - 4.3, -.05)), V((bx - .6 + 2.2 * k, Y + .8, -.68)), 27, 8
    if name == "Stroke":
        return V((bx + 3.3 - .4 * k, Y - 1.75, -.45)), V((bx + .3, Y - .1, -.70)), 27, 6.3
    if name == "Front":
        return V((bx + 8.5 - 1.0 * k, Y - 1.7, 1.25)), V((bx + 2.0, Y + 1.3, -.90)), 24, 8
    if name == "Finish":
        return V((CLIP.LINE_X + 6.4, Y - .3, 1.55)), V((min(bx + 3.0, CLIP.LINE_X), Y + 1.4, -.35)), 22, 8
    return V((bx + 6.8 - .8 * k, Y - 2.2, 1.5)), V((bx + .9, Y + .4, -.35)), 24, 8


def river_cam(name, f, k):
    bx = boat_pose(f)[0].x
    Y, V = CLIP.LANE_Y, Vector
    if name == "Launch":
        y = boat_pose(f)[0].y
        return V((18.6 - .8 * k, 14.6, -.25)), V((12.0, min(y + 2.0, 12.0), -.75)), 27, 8
    if name == "Crew":
        return V((bx + 2.6 - 1.2 * k, Y - 5.4 + .5 * k, .1)), V((bx - .2, Y, -.95)), 27, 8
    if name == "Start":
        return V((CLIP.START_X + 6.6 + 1.2 * k, Y - 5.6, -.15)), V((bx + 1.0, Y + 1.6, -.85)), 27, 8
    if name == "Track":
        return V((bx - 2.2 + 3.4 * k, Y - 7.6, -.15)), V((bx + .8, Y + 1.2, -.95)), 28, 8
    if name == "Stroke":
        return V((bx + 3.1 - .5 * k, Y - 2.0, -1.02)), V((bx - .6, Y - .1, -1.0)), 27, 6.3
    if name == "Front":
        return V((bx + 6.9 - .9 * k, Y - 5.4, -.40)), V((bx + 1.7, Y + 1.5, -.85)), 28, 8
    if name == "Finish":
        x = min(bx + 1.5, CLIP.LINE_X - 1.0)
        return V((CLIP.LINE_X - 3.0, Y - 8.6, .15)), V((max(x, CLIP.LINE_X - 9), Y + 1.5, -.35)), 25, 8
    return V((bx + 4.6 - 1.2 * k, Y - 5.0 - .4 * k, -.45 + .3 * k)), V((bx + .5, Y + .2, -.45)), 27, 8


def shake_at(f):
    """กล้องสะเทือนเล็กน้อยตามแรงกระแทกของชิ้นใหญ่"""
    s = 0.0
    for at, kind, w in EVENTS:
        d = f - at
        if 0 <= d < 6 and w >= .85 and kind in ("wood", "metal", "drum", "bigsplash", "concrete"):
            s += w * (1 - d / 6) * math.sin(d * 2.6 + 1)
    return s


def build_clip_cameras(scene):
    begin_stage()
    col = ensure_collection("Cameras")
    scene.timeline_markers.clear()
    for name, a in CLIP.SHOTS:
        b = shot_range(name)[1]
        full = CFG.PREFIX + "Cam_" + name
        data = bpy.data.cameras.get(full) or bpy.data.cameras.new(full)
        ob = ensure_object("Cam_" + name, data, col, "camera")
        ob.rotation_mode = "QUATERNION"
        data.sensor_width, data.clip_start, data.clip_end, data.dof.use_dof = 36, .02, 600, True
        prev = None
        for f in range(a, b + 1):
            t = (f - a) / max(b - a, 1)
            tall = CLIP.FORMAT == "VERTICAL"
            if name in BENCH:
                p0, p1, a0, a1, lens, stop = (BENCH_TALL if tall else BENCH)[name]
                k = t if name in ("RibRun", "Nails", "Paint", "Paddles") else smooth01(t)
                pos, aim = Vector(p0).lerp(Vector(p1), k), Vector(a0).lerp(Vector(a1), k)
                amp = .010 * (pos - aim).length / 3
            else:
                pos, aim, lens, stop = (river_tall if tall else river_cam)(name, f, smooth01(t))
                amp = .012
            s = shake_at(f) * amp
            aim = aim + Vector((s * .5, 0, s))
            up = Vector((1, 0, 0) if tall else (0, 1, 0)) if name == "PlankTop" else Vector((0, 0, 1))
            q = look_matrix(pos, aim, up).to_quaternion()
            if prev and prev.dot(q) < 0:
                q.negate()
            prev = q.copy()
            ob.location, ob.rotation_quaternion = pos, q
            ob.keyframe_insert("location", frame=f)
            ob.keyframe_insert("rotation_quaternion", frame=f)
            data.dof.focus_distance = (aim - pos).length
            data.dof.keyframe_insert("focus_distance", frame=f)
        data.lens, data.dof.aperture_fstop = lens, stop
        scene.timeline_markers.new(name, frame=a).camera = ob
        if a == 1:
            scene.camera = ob
    prune_stage("camera")

# =============================================================================
# คลิปบ้าน 60 วินาที : ค่าที่ปรับได้
# =============================================================================


class HOUSE:
    LAST = 1440
    SHOTS = (("Rebar", 1), ("Slab", 73), ("Columns", 133), ("Beams", 187), ("BrickFront", 229),
             ("BrickSide", 331), ("Windows", 385), ("Truss", 445), ("Tiles", 505), ("Plaster", 613),
             ("Paint", 661), ("Porch", 709), ("Garden", 769), ("Reveal", 847), ("MoveIn", 901),
             ("Wave", 991), ("Sunset", 1061), ("Dinner", 1181), ("Night", 1311))
    W, D = 2.5, 4.0             # ครึ่งความกว้าง, ความลึก (เมตร)
    FLOOR, TOP = 0.30, 2.80     # ระดับพื้น, หัวกำแพง
    EAVE_Y, SLOPE = 0.70, 0.62  # ชายคายื่น, ความชันหลังคา
    BRICK = (0.32, 0.12, 0.15625)
    DOOR = (1.10, 2.02, 2.10)   # x ซ้าย, x ขวา, สูงจากพื้น
    WIN = (-1.95, -0.70, 0.85, 2.0)
    SIDE_WIN = (1.35, 2.65, 0.85, 2.0)
    LIGHTS_ON = 1122
    DUSK = (1066, 1165)


CFG.PREFIX, CFG.SCENE = "HS60_", "HS60_House"
CFG.OUTPUT_DIR = "//render_house60/"
CFG.FRAME_END = HOUSE.LAST
CFG.SUN_AZIMUTH, CFG.SUN_ELEVATION, CFG.SUN_STRENGTH = -52.0, 36.0, 5.5
CFG.SUN_COLOR, CFG.SKY_STRENGTH, CFG.EXPOSURE = (1.0, .84, .64), 0.85, 0.30


def hshot(name):
    names = [s[0] for s in HOUSE.SHOTS]
    i = names.index(name)
    return HOUSE.SHOTS[i][1], (HOUSE.SHOTS[i + 1][1] - 1 if i + 1 < len(names) else HOUSE.LAST)

# =============================================================================
# HPARTS : ชิ้นส่วนบ้านทั้งหมด แยก object ทุกชิ้น + ตั้งเวลาเข้าที่ด้วย snap()
# =============================================================================
import math
import random

import bpy
from mathutils import Matrix, Vector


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

# =============================================================================
# HSCENE : ทุ่งนา ท้องฟ้ากลางวัน->พลบค่ำ ครอบครัว 2D และมื้อเย็น
# =============================================================================
import math
import random

import bpy
import numpy as np
from mathutils import Euler, Vector, noise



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

# =============================================================================
# HMAIN : กล้องแนวตั้ง + ลำดับการสร้างคลิปบ้าน
# =============================================================================
import bpy
from mathutils import Vector


# ช็อต: (ตำแหน่งเริ่ม, จบ, จุดมองเริ่ม, จบ, เลนส์)
VIEWS = {
    "Rebar": ((4.6, -4.6, 2.5), (4.2, -4.4, 2.3), (.4, 1.4, 1.25), (.4, 1.4, 1.25), 27),
    "Slab": ((5.4, -4.6, 4.6), (5.0, -4.2, 4.2), (.3, 1.7, .4), (.3, 1.7, .5), 27),
    "Columns": ((5.4, -5.2, 1.6), (5.0, -5.0, 1.5), (.4, 1.2, 1.5), (.4, 1.2, 1.6), 27),
    "Beams": ((5.0, -4.6, 4.8), (4.8, -4.2, 4.6), (.3, 1.6, 2.0), (.3, 1.6, 2.1), 27),
    "BrickFront": ((4.9, -4.4, 1.9), (5.4, -4.2, 2.3), (.9, .8, 1.35), (.9, .8, 1.7), 27),
    "BrickSide": ((-5.2, 1.0, 5.2), (-4.8, .4, 5.0), (-.6, 2.4, 1.3), (-.6, 2.4, 1.6), 27),
    "Windows": ((-1.2, -3.6, 1.8), (1.5, -3.8, 1.7), (-1.3, 0, 1.6), (1.4, 0, 1.45), 28),
    "Truss": ((5.2, -4.8, 4.9), (4.9, -4.5, 5.2), (.2, 1.8, 2.8), (.2, 1.8, 3.1), 27),
    "Tiles": ((3.4, -4.6, 6.2), (2.6, -4.2, 6.6), (.3, 1.0, 3.2), (.1, 1.4, 3.3), 26),
    "Plaster": ((4.9, -4.9, 1.9), (4.7, -4.7, 2.0), (.7, .6, 1.85), (.7, .6, 1.95), 27),
    "Paint": ((3.6, -5.9, 1.5), (3.2, -5.7, 1.8), (.4, .6, 1.8), (.4, .6, 2.1), 27),
    "Porch": ((3.7, -4.9, 2.4), (3.0, -4.7, 2.1), (.1, -.7, .75), (.0, -.7, .9), 27),
    "Garden": ((-2.4, -7.6, 1.9), (1.5, -7.6, 2.1), (-.7, -2.2, .9), (1.0, -2.2, 1.0), 26),
    "Reveal": ((2.6, -6.4, .75), (3.6, -9.0, 2.6), (.4, 0, 2.2), (.2, 0, 1.9), 26),
    "MoveIn": ((3.9, -7.3, 1.7), (3.3, -6.2, 1.7), (1.3, -2.4, 1.0), (1.2, -1.2, 1.3), 28),
    "Wave": ((.9, -5.4, 1.35), (.6, -4.6, 1.4), (.0, -.9, 1.35), (.0, -.9, 1.35), 28),
    "Sunset": ((3.8, -9.2, 2.2), (2.8, -9.6, 2.6), (.3, 0, 2.2), (.2, 0, 2.2), 26),
    "Dinner": ((.2, -2.55, 2.30), (-.35, -2.35, 2.20), (-.60, -.72, .66), (-.62, -.72, .66), 19),
    "Night": ((.9, -5.2, 1.7), (2.8, -9.0, 3.4), (-.2, -.6, 1.3), (.2, .2, 2.0), 27),
}


def build_house_cameras(scene):
    begin_stage()
    col = ensure_collection("Cameras")
    scene.timeline_markers.clear()
    for name, a in HOUSE.SHOTS:
        b = hshot(name)[1]
        p0, p1, a0, a1, lens = VIEWS[name]
        full = CFG.PREFIX + "Cam_" + name
        data = bpy.data.cameras.get(full) or bpy.data.cameras.new(full)
        data.lens, data.sensor_width, data.clip_start, data.clip_end = lens, 36, .05, 800
        data.dof.use_dof, data.dof.aperture_fstop = True, 6.3
        ob = ensure_object("Cam_" + name, data, col, "camera")
        ob.rotation_mode = "QUATERNION"
        for f in range(a, b + 1):
            k = smooth01((f - a) / (b - a))
            pos, aim = Vector(p0).lerp(Vector(p1), k), Vector(a0).lerp(Vector(a1), k)
            s = shake_at(f) * .008
            aim += Vector((s * .5, 0, s))
            ob.location = pos
            ob.rotation_quaternion = look_matrix(pos, aim, Vector((0, 0, 1))).to_quaternion()
            data.dof.focus_distance = (aim - pos).length
            ob.keyframe_insert("location", frame=f)
            ob.keyframe_insert("rotation_quaternion", frame=f)
            data.dof.keyframe_insert("focus_distance", frame=f)
        scene.timeline_markers.new(name, frame=a).camera = ob
        if a == 1:
            scene.camera = ob
    prune_stage("camera")


def build_house_clip():
    scene = ensure_scene()
    EVENTS.clear()
    begin_stage()
    bricks, tiles = build_house()
    build_land()
    build_light(scene)
    build_family()
    build_fireflies()
    for f in (853, 865, 877, 889):
        sound(f, "drum", 1.0 if f == 853 else .6)
    sound(889, "bell", 1.0)
    sound(hshot("Night")[0] + 60, "bell", .6)
    prune_stage(HSTAGE)
    build_house_cameras(scene)
    configure_render(scene)
    scene.frame_end = HOUSE.LAST
    scene.render.resolution_x, scene.render.resolution_y = 1080, 1920
    scene.render.use_motion_blur = False
    for me in [m for m in bpy.data.meshes if m.users == 0 and m.name.startswith(CFG.PREFIX)]:
        bpy.data.meshes.remove(me)
    if scene.frame_current < 1:
        scene.frame_set(1)
    bpy.context.view_layer.update()
    print("บ้าน: อิฐ %d ก้อน กระเบื้อง %d แผ่น วัตถุ %d ชิ้น" % (bricks, tiles, len(scene.objects)))
    return scene

# =============================================================================
# RTX : ตั้งค่าเรนเดอร์ 1080x1920 ด้วยการ์ดจอ (ใช้กับโน้ตบุ๊กผู้ใช้)
# =============================================================================
import os

import bpy


def enable_gpu():
    """เปิดการ์ดจอใน Preferences: OptiX > CUDA > HIP คืนชื่อการ์ด หรือ None ถ้าไม่พบ"""
    addon = bpy.context.preferences.addons.get("cycles")
    if not addon:
        return None
    prefs = addon.preferences
    for kind in ("OPTIX", "CUDA", "HIP"):
        try:
            prefs.compute_device_type = kind
            prefs.refresh_devices()
        except (TypeError, AttributeError):
            continue
        cards = [d for d in prefs.devices if d.type == kind]
        if cards:
            for d in prefs.devices:
                d.use = d.type == kind
            return "%s (%s)" % (cards[0].name, kind)
    return None


def setup_rtx(scene, clip):
    folder = os.path.join(os.path.expanduser("~"), "ThaiClips", clip)
    os.makedirs(folder, exist_ok=True)
    gpu, r, c = enable_gpu(), scene.render, scene.cycles
    r.engine = "CYCLES"
    c.device = "GPU" if gpu else "CPU"
    c.samples, c.adaptive_threshold = 32, .04
    c.use_denoising = True
    if gpu:
        for name in ("OPTIX", "OPENIMAGEDENOISE"):
            try:
                c.denoiser = name
                break
            except TypeError:
                continue
    r.resolution_x, r.resolution_y, r.resolution_percentage = 1080, 1920, 100
    scene.view_settings.exposure = CFG.EXPOSURE
    match_engine_look(scene)
    r.image_settings.file_format = "PNG"
    r.filepath = os.path.join(folder, "frame_")
    r.use_overwrite, r.use_placeholder = False, False
    text = ["การ์ดจอ: " + (gpu or "ไม่พบ จะใช้ CPU ซึ่งช้ามาก"), "ภาพจะอยู่ที่: " + folder, "F12 = ลองภาพเดียว   Ctrl+F12 = เรนเดอร์ทั้งคลิป"]
    print("\n".join(text))
    if not bpy.app.background:
        def draw(self, context):
            for t in text:
                self.layout.label(text=t)
        bpy.context.window_manager.popup_menu(draw, title="พร้อมแล้ว", icon="CHECKMARK")
        bpy.context.window.scene = scene


if __name__ == "__main__":
    setup_rtx(build_house_clip(), "house")
