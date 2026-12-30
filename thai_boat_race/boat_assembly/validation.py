# -*- coding: utf-8 -*-
# =============================================================================
# 11) VALIDATION : ตรวจอัตโนมัติ พิมพ์ผลใน System Console
# =============================================================================
import math

import bpy
from mathutils import Vector
from mathutils.bvhtree import BVHTree

from .animation import part_pose
from .boat import boat_parts
from .config import CFG
from .objects import TAG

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
