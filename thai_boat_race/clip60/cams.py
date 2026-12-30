# -*- coding: utf-8 -*-
# =============================================================================
# CAMS : 22 คัต ตัดไว กล้องขยับนิดเดียวให้ตาจับชิ้นเล็กทัน
#    แต่ละช็อต = (ตำแหน่งเริ่ม, จบ, จุดมองเริ่ม, จบ, เลนส์, f-stop)
# =============================================================================
import math

import bpy
from mathutils import Vector

from boat_assembly.camera import look_matrix
from boat_assembly.config import CFG
from boat_assembly.objects import begin_stage, ensure_collection, ensure_object, prune_stage
from .race import boat_pose, race_x, smooth01
from .settings import CLIP, shot_range
from .snap import EVENTS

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
