# -*- coding: utf-8 -*-
# =============================================================================
# คลิปบ้าน 60 วินาที : ค่าที่ปรับได้
# =============================================================================
from boat_assembly.config import CFG
from clip60.settings import CLIP


class HOUSE:
    LAST = 1440
    SHOTS = (("Rebar", 1), ("Slab", 73), ("Columns", 133), ("Beams", 187), ("BrickFront", 229),
             ("BrickSide", 331), ("Windows", 385), ("Truss", 445), ("Tiles", 505), ("Plaster", 613),
             ("Paint", 661), ("Porch", 709), ("Garden", 769), ("Reveal", 847), ("MoveIn", 901),
             ("Wave", 991), ("Sunset", 1061), ("Dinner", 1181), ("Night", 1311))
    W, D = 2.5, 4.0             # ครึ่งความกว้าง, ความลึก (เมตร)
    FLOOR, TOP = 0.30, 2.80     # ระดับพื้น, หัวกำแพง
    EAVE_Y, SLOPE = 0.70, 0.62  # ชายคายื่น, ความชันหลังคา
    BRICK = (0.32, 0.12, 0.15625)
    DOOR = (1.10, 2.02, 2.10)   # x ซ้าย, x ขวา, สูงจากพื้น
    WIN = (-1.95, -0.70, 0.85, 2.0)
    SIDE_WIN = (1.35, 2.65, 0.85, 2.0)
    LIGHTS_ON = 1122
    DUSK = (1066, 1165)


CFG.PREFIX, CFG.SCENE = "HS60_", "HS60_House"
CFG.OUTPUT_DIR = "//render_house60/"
CFG.FRAME_END = HOUSE.LAST
CFG.SUN_AZIMUTH, CFG.SUN_ELEVATION, CFG.SUN_STRENGTH = -52.0, 36.0, 5.5
CFG.SUN_COLOR, CFG.SKY_STRENGTH, CFG.EXPOSURE = (1.0, .84, .64), 0.85, 0.30


def hshot(name):
    names = [s[0] for s in HOUSE.SHOTS]
    i = names.index(name)
    return HOUSE.SHOTS[i][1], (HOUSE.SHOTS[i + 1][1] - 1 if i + 1 < len(names) else HOUSE.LAST)
