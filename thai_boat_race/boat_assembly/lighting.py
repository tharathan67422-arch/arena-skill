# -*- coding: utf-8 -*-
# =============================================================================
# 7) LIGHTING GENERATOR : แดดบ่ายเฉียงข้างจากฝั่งแม่น้ำ ทิศเดียวทุกช็อต
# =============================================================================
import math

import bpy
from mathutils import Vector

from .config import CFG, deg
from .materials import NodeKit
from .objects import begin_stage, ensure_collection, ensure_object, prune_stage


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
