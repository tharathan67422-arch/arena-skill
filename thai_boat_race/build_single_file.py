#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""รวมทุกโมดูลเป็นไฟล์เดียวสำหรับวางใน Blender: python3 build_single_file.py
อย่าแก้ไฟล์ใน dist/ โดยตรง ให้แก้ที่ boat_assembly/ แล้วรันสคริปต์นี้ใหม่"""
import ast
import pathlib

HERE = pathlib.Path(__file__).resolve().parent
BOAT = ("config", "objects", "geometry", "materials", "boat", "environment", "lighting",
        "animation", "camera", "render", "validation", "export", "main")
CLIP = ("settings", "snap", "details", "crew", "race", "timeline", "cams", "main60")
HEAD = """# -*- coding: utf-8 -*-
\"\"\"%s (ไฟล์เดียวจบ สร้างอัตโนมัติจากโมดูล)
เป้าหมาย: Blender 4.5 LTS
วิธีรัน: Scripting Workspace > Text > Open หรือ New แล้ววาง > Run Script (Alt+P)\"\"\"
"""


def bundle(title, modules, tail, target):
    out, seen = [HEAD % title], {}
    for name in modules:
        src = (HERE / (name + ".py")).read_text(encoding="utf-8")
        tree, drop = ast.parse(src), set()
        for node in ast.walk(tree):
            if isinstance(node, ast.ImportFrom) and (node.level or node.module.split(".")[0] in ("boat_assembly", "clip60")):
                drop.update(range(node.lineno, node.end_lineno + 1))
        for node in tree.body:       # ชื่อซ้ำข้ามโมดูลจะทับกันเมื่อรวมไฟล์
            names = [node.name] if isinstance(node, (ast.FunctionDef, ast.ClassDef)) else \
                [t.id for t in node.targets if isinstance(t, ast.Name)] if isinstance(node, ast.Assign) else []
            for n in names:
                if n in seen:
                    raise SystemExit("ชื่อซ้ำ: %s ใน %s และ %s" % (n, seen[n], name))
                seen[n] = name
        out += [ln for i, ln in enumerate(src.splitlines(), 1) if i not in drop and "coding: utf-8" not in ln] + [""]
    text = "\n".join(out + ["", 'if __name__ == "__main__":'] + ["    " + t for t in tail] + [""])
    compile(text, target, "exec")
    (HERE / "dist" / target).write_text(text, encoding="utf-8")
    print("เขียนแล้ว dist/" + target, text.count("\n"), "บรรทัด")


boat = ["boat_assembly/" + m for m in BOAT]
bundle("PROTOTYPE 01: BOAT ASSEMBLY", boat, ["bap_scene = build()", "validate(bap_scene)"],
       "boat_assembly_prototype_01.py")
bundle("CLIP 60s: FAST BUILD + BOAT RACE", boat + ["clip60/" + m for m in CLIP], ["build_clip()"],
       "clip60_boat_race.py")
HOUSE_MODS = ("settings", "snap", "details", "crew", "race", "cams")
bundle("CLIP 60s: BUILD A HOUSE + MOVE IN", boat + ["clip60/" + m for m in HOUSE_MODS] +
       ["house60/" + m for m in ("hsettings", "hparts", "hscene", "hmain")], ["build_house_clip()"],
       "house60_build_house.py")
RTX = ["notebook/rtx_setup"]
bundle("NOTEBOOK RTX: BOAT RACE 1080x1920", boat + ["clip60/" + m for m in CLIP] + RTX,
       ['setup_rtx(build_clip(), "boat")'], "boat_RTX.py")
bundle("NOTEBOOK RTX: BUILD A HOUSE 1080x1920", boat + ["clip60/" + m for m in HOUSE_MODS] +
       ["house60/" + m for m in ("hsettings", "hparts", "hscene", "hmain")] + RTX,
       ['setup_rtx(build_house_clip(), "house")'], "house_RTX.py")
