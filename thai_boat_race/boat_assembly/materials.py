# -*- coding: utf-8 -*-
# =============================================================================
# 5) MATERIAL GENERATOR : ไม้ procedural (ไม่ต้องใช้ไฟล์ texture)
# =============================================================================
import bpy

from .config import CFG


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
