#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""รวมทุกโมดูลเป็นไฟล์เดียวสำหรับวางใน Blender: python3 build_single_file.py
อย่าแก้ไฟล์ใน dist/ โดยตรง ให้แก้ที่ boat_assembly/ แล้วรันสคริปต์นี้ใหม่"""
import ast
import pathlib

HERE = pathlib.Path(__file__).resolve().parent
ORDER = ("config", "objects", "geometry", "materials", "boat", "environment", "lighting",
         "animation", "camera", "render", "validation", "export", "main")
out = ['# -*- coding: utf-8 -*-',
       '"""PROTOTYPE 01: BOAT ASSEMBLY (ไฟล์เดียวจบ สร้างอัตโนมัติจากโมดูลใน boat_assembly/)',
       'เป้าหมาย: Blender 4.5 LTS (ทดสอบบน 5.3 ด้วย)',
       'วิธีรัน: Scripting Workspace > Text > Open หรือ New แล้ววาง > Run Script (Alt+P)"""', ""]
seen = {}
for name in ORDER:
    src = (HERE / "boat_assembly" / (name + ".py")).read_text(encoding="utf-8")
    tree, drop = ast.parse(src), set()
    for node in ast.walk(tree):
        if isinstance(node, ast.ImportFrom) and node.level:
            drop.update(range(node.lineno, node.end_lineno + 1))
    for node in tree.body:       # ชื่อซ้ำข้ามโมดูลจะทับกันเมื่อรวมไฟล์
        names = [node.name] if isinstance(node, (ast.FunctionDef, ast.ClassDef)) else \
            [t.id for t in node.targets if isinstance(t, ast.Name)] if isinstance(node, ast.Assign) else []
        for n in names:
            if n in seen:
                raise SystemExit("ชื่อซ้ำ: %s ใน %s และ %s" % (n, seen[n], name))
            seen[n] = name
    out += [ln for i, ln in enumerate(src.splitlines(), 1) if i not in drop and "coding: utf-8" not in ln] + [""]
out += ["", 'if __name__ == "__main__":', "    bap_scene = build()", "    validate(bap_scene)", ""]
target = HERE / "dist" / "boat_assembly_prototype_01.py"
target.write_text("\n".join(out), encoding="utf-8")
compile(target.read_text(encoding="utf-8"), str(target), "exec")
print("เขียนแล้ว", target, len(out), "บรรทัด")
