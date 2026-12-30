# -*- coding: utf-8 -*-
"""คลิปสร้างบ้าน 60 วินาที: เปิดไฟล์นี้ใน Scripting Workspace (Text > Open) แล้วกด Run Script
ปรับความเร็ว/ช็อตที่ house60/hsettings.py  ไฟล์เสียงตามเฟรมถูกเขียนเป็น house60_events.json ข้างไฟล์นี้"""
import importlib
import os
import sys

import bpy


def project_dir():
    paths = [globals().get("__file__", "")] + [bpy.path.abspath(t.filepath) for t in bpy.data.texts if t.filepath]
    for p in paths:
        folder = os.path.dirname(os.path.abspath(p)) if p else ""
        if folder and os.path.isdir(os.path.join(folder, "house60")):
            return folder
    raise RuntimeError("หาโฟลเดอร์ house60 ไม่พบ: เปิดไฟล์นี้ด้วย Text > Open หรือใช้ dist/house60_build_house.py")


root = project_dir()
if root not in sys.path:
    sys.path.insert(0, root)
for name in [n for n in sys.modules if n.split(".")[0] in ("boat_assembly", "clip60", "house60")]:
    del sys.modules[name]
scene = importlib.import_module("house60.hmain").build_house_clip()
importlib.import_module("clip60.snap").save_events(os.path.join(root, "house60_events.json"))
print("พร้อมแล้ว: Space เพื่อเล่น, Ctrl+F12 เพื่อเรนเดอร์")
