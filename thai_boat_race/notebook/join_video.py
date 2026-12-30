# -*- coding: utf-8 -*-
"""รวมภาพ + เสียงเป็นวิดีโอ: เปิดใน Blender > Scripting > Run Script (รอจนหน้าต่างหายค้าง)
วางไฟล์เสียงไว้ในโฟลเดอร์ Downloads หรือ ThaiClips"""
import os

import bpy

HOME = os.path.expanduser("~")
BASE = os.path.join(HOME, "ThaiClips")
LAST = 1440


def join(clip):
    folder = os.path.join(BASE, clip)
    names = ["frame_%04d.png" % f for f in range(1, LAST + 1)]
    bad = [n for n in names if not os.path.isfile(os.path.join(folder, n)) or os.path.getsize(os.path.join(folder, n)) < 1000]
    if bad:
        return "%s: ยังขาด %d ภาพ (เริ่มที่ %s) กด Ctrl+F12 เรนเดอร์ต่อก่อน" % (clip, len(bad), bad[0])
    audio = next((p for d in (BASE, folder, os.path.join(HOME, "Downloads"), os.path.join(HOME, "Desktop"))
                  for p in [os.path.join(d, clip + "_sound.mp3")] if os.path.isfile(p)), None)
    if not audio:
        return "%s: หาไฟล์ %s_sound.mp3 ไม่พบ ย้ายไปไว้ใน %s" % (clip, clip, BASE)
    sc = bpy.data.scenes.new("JOIN_" + clip)
    try:
        ed = sc.sequence_editor_create()
        strips = ed.strips if hasattr(ed, "strips") else ed.sequences
        im = strips.new_image("img", os.path.join(folder, names[0]), 1, 1)
        for n in names[1:]:
            im.elements.append(n)
        im.frame_final_duration = LAST
        w = im.elements[0].orig_width or bpy.data.images.load(os.path.join(folder, names[0])).size[0]
        im.transform.scale_x = im.transform.scale_y = 1080 / w      # เต็มจอเสมอ แม้เรนเดอร์เล็ก
        strips.new_sound("snd", audio, 2, 1)
        sc.frame_start, sc.frame_end = 1, LAST
        r = sc.render
        r.fps, r.resolution_x, r.resolution_y, r.resolution_percentage = 24, 1080, 1920, 100
        sc.view_settings.view_transform = "Standard"
        if hasattr(r.image_settings, "media_type"):
            r.image_settings.media_type = "VIDEO"
        r.image_settings.file_format = "FFMPEG"
        f = r.ffmpeg
        f.format, f.codec, f.constant_rate_factor = "MPEG4", "H264", "HIGH"
        f.audio_codec, f.audio_bitrate = "AAC", 192
        sc.render.use_file_extension = False
        out = os.path.join(BASE, clip + "_1080.mp4")
        r.filepath = out
        bpy.ops.render.render(animation=True, scene=sc.name)
    finally:
        bpy.data.scenes.remove(sc)
    return "เสร็จแล้ว: " + out


found = [c for c in ("house", "boat") if os.path.isdir(os.path.join(BASE, c)) and os.listdir(os.path.join(BASE, c))]
report = [join(c) for c in found] or ["ยังไม่มีภาพใน " + BASE]
print("\n".join(report))
if not bpy.app.background:
    def draw(self, context):
        for t in report:
            self.layout.label(text=t)
    bpy.context.window_manager.popup_menu(draw, title="รวมวิดีโอ", icon="INFO")
