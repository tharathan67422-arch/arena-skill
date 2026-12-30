# -*- coding: utf-8 -*-
# =============================================================================
# CREW : ฝีพายและกองเชียร์ 2D (แผ่นตัด cel-shade) ในฉาก 3D
#    วาดด้วย polygon ในโค้ด ไม่ต้องมีไฟล์ภาพ หันหน้าไปทาง +X
# =============================================================================
import math

import numpy as np

from boat_assembly.config import CFG
from boat_assembly.materials import ensure_material
from boat_assembly.geometry import finish_mesh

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
