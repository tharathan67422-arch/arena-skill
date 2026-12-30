# -*- coding: utf-8 -*-
"""ตัวรันแบบแยกโมดูล: เปิดไฟล์นี้ใน Scripting Workspace (Text > Open) แล้วกด Run Script
แก้ค่าที่ boat_assembly/config.py แล้วกด Run ซ้ำได้ ไม่เกิด object ซ้ำ"""
import importlib
import os
import sys

import bpy

STAGES = None      # None = ใช้ค่าใน config.py | แก้เฉพาะส่วน เช่น ("camera",) หรือ ("lighting",)


def project_dir():
    if "__file__" in globals() and os.path.isdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), "boat_assembly")):
        return os.path.dirname(os.path.abspath(__file__))
    for text in bpy.data.texts:
        folder = os.path.dirname(bpy.path.abspath(text.filepath)) if text.filepath else ""
        if folder and os.path.isdir(os.path.join(folder, "boat_assembly")):
            return folder
    raise RuntimeError("หาโฟลเดอร์ boat_assembly ไม่พบ: ให้เปิดไฟล์นี้ด้วย Text > Open (อย่าวางโค้ด) "
                       "หรือใช้ไฟล์เดียวจบ dist/boat_assembly_prototype_01.py แทน")


root = project_dir()
if root not in sys.path:
    sys.path.insert(0, root)
for name in [n for n in sys.modules if n.split(".")[0] == "boat_assembly"]:
    del sys.modules[name]
main = importlib.import_module("boat_assembly.main")
scene = main.build(STAGES)
main.validate(scene)
print("พร้อมแล้ว: กด Space เพื่อเล่น หรือ Ctrl+F12 เพื่อเรนเดอร์")
