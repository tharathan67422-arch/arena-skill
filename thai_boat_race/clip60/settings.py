# -*- coding: utf-8 -*-
# =============================================================================
# คลิป 60 วินาที : ค่าที่ปรับได้ (ทับค่าเดิมใน boat_assembly/config.py)
# =============================================================================
from boat_assembly.config import CFG


class CLIP:
    FORMAT = "VERTICAL"         # "VERTICAL" 1080x1920 (TikTok/Shorts/Reels) | "WIDE" 1280x720
    LAST = 1440                 # 60 วินาที ที่ 24 fps
    FLY = 9                     # เฟรมที่ชิ้นใหญ่ใช้พุ่งเข้าที่ (น้อย = เร็ว)
    FLY_SMALL = 4               # ตะปู น็อต สลัก
    SHAKE = 0.012               # แรงสะเทือนตอนกระแทก (เมตร)
    # (ชื่อช็อต, เฟรมเริ่ม)
    SHOTS = (("Log", 1), ("Keel", 45), ("Bolts", 79), ("RibRun", 109), ("PlankTop", 201),
             ("PlankSide", 246), ("Nails", 301), ("Inside", 373), ("Gunwale", 441), ("Iron", 491),
             ("Paint", 546), ("Cloth", 607), ("Paddles", 656), ("Reveal", 736), ("Launch", 793),
             ("Crew", 881), ("Start", 946), ("Track", 1011), ("Stroke", 1111), ("Front", 1166),
             ("Finish", 1251), ("Win", 1336))
    PAINT = (549, 597)          # เฟรมที่สีวิ่งจากท้ายไปหัวเรือ
    LAUNCH = (797, 852)
    CREW_IN = 890
    GO, CROSS = 985, 1300       # ออกตัว / เข้าเส้นชัย
    STROKE = 16                 # เฟรมต่อการพายหนึ่งครั้ง
    LANE_Y, RIVAL_Y = 20.0, 23.6
    START_X, LINE_X = -52.0, 12.0
    DRAFT = 0.17                # ระดับน้ำเหนือกระดูกงู


CFG.PREFIX, CFG.SCENE = "BC60_", "BC60_Clip"
CFG.OUTPUT_DIR = "//render_clip60/"
CFG.HAZE_DENSITY = 0.0          # ปิดหมอก เรนเดอร์เร็วขึ้นมาก
CFG.FRAME_END = CLIP.LAST
# เปลือกเรือเต็มลำ 5 แผ่นต่อข้าง (ทรงเรือเดิมทุกค่า)
CFG.STRAKES = (("Garboard", 0.0, 0.215), ("Bilge", 0.232, 0.45), ("SideLow", 0.458, 0.625),
               ("SideHigh", 0.633, 0.792), ("Sheer", 0.80, 1.0))
CFG.T_STRAKES = (CFG.T_STRAKES[0],) * 5


def shot_range(name):
    names = [s[0] for s in CLIP.SHOTS]
    i = names.index(name)
    end = CLIP.SHOTS[i + 1][1] - 1 if i + 1 < len(names) else CLIP.LAST
    return CLIP.SHOTS[i][1], end
