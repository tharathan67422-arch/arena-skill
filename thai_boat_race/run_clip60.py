# -*- coding: utf-8 -*-
"""คลิป 60 วินาที: เปิดไฟล์นี้ใน Scripting Workspace (Text > Open) แล้วกด Run Script
ปรับความเร็ว/ช็อตที่ clip60/settings.py  ไฟล์เสียงตามเฟรมถูกเขียนเป็น clip60_events.json ข้างไฟล์นี้"""
import importlib
import os
import sys

import bpy


def project_dir():
    paths = [globals().get("__file__", "")] + [bpy.path.abspath(t.filepath) for t in bpy.data.texts if t.filepath]
    for p in paths:
        folder = os.path.dirname(os.path.abspath(p)) if p else ""
        if folder and os.path.isdir(os.path.join(folder, "clip60")):
            return folder
    raise RuntimeError("หาโฟลเดอร์ clip60 ไม่พบ: เปิดไฟล์นี้ด้วย Text > Open หรือใช้ dist/clip60_boat_race.py")


root = project_dir()
if root not in sys.path:
    sys.path.insert(0, root)
for name in [n for n in sys.modules if n.split(".")[0] in ("boat_assembly", "clip60")]:
    del sys.modules[name]
scene = importlib.import_module("clip60.main60").build_clip()
importlib.import_module("clip60.snap").save_events(os.path.join(root, "clip60_events.json"))
print("พร้อมแล้ว: Space เพื่อเล่น, Ctrl+F12 เพื่อเรนเดอร์")
