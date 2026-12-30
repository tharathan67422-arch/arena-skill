# -*- coding: utf-8 -*-
# =============================================================================
# HMAIN : กล้องแนวตั้ง + ลำดับการสร้างคลิปบ้าน
# =============================================================================
import bpy
from mathutils import Vector

from boat_assembly.camera import look_matrix
from boat_assembly.config import CFG
from boat_assembly.objects import begin_stage, ensure_collection, ensure_object, ensure_scene, prune_stage
from boat_assembly.render import configure_render
from clip60.cams import shake_at
from clip60.race import smooth01
from clip60.snap import EVENTS, sound
from .hparts import HSTAGE, build_house
from .hscene import build_family, build_fireflies, build_land, build_light
from .hsettings import HOUSE, hshot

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
