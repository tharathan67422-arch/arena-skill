# Thai Long Boat Race

## คลิป 60 วินาที: ประกอบเร็ว แล้วไปแข่ง
1. Blender 4.5 → Scripting → Text → Open → `dist/clip60_boat_race.py` → Run Script (หรือ `run_clip60.py` แบบแยกโมดูล)
2. เรนเดอร์เป็น PNG sequence ด้วย Ctrl+F12
3. สร้างเสียง: รัน `run_clip60.py` เพื่อได้ `clip60_events.json` แล้ว `python3 clip60/sfx.py clip60_events.json sfx.wav [โฟลเดอร์คลังเสียง]`

คลิปสร้างบ้าน: เปิด `run_house60.py` หรือ `dist/house60_build_house.py` ปรับเวลาที่ `house60/hsettings.py` เสียงใช้ `python3 clip60/sfx.py house60_events.json out.wav - house`

ปรับที่ `clip60/settings.py`: `FORMAT` (`VERTICAL` / `WIDE`), `FLY` (น้อย = เร็ว), `SHAKE`, `SHOTS`, `PAINT`, `STROKE`; จังหวะแต่ละชิ้นอยู่ใน `clip60/timeline.py`

ประกอบของอย่างอื่น: เรียก `snap(object, เฟรมที่เข้าที่, "metal", น้ำหนัก, ทิศที่พุ่งมา)` เสียงจะตามวัสดุให้เอง

# Prototype 01 "Boat Assembly"

แอนิเมชัน 15 วินาที (360 เฟรม, 24 fps): ไม้แต่ละชิ้นลอยแยกแล้วประกอบเป็นโครงเรือในโรงไม้ริมแม่น้ำ
เป้าหมาย **Blender 4.5 LTS** (ทดสอบ 5.3 ด้วย) ไม่ต้องใช้ add-on หรือไฟล์ texture

## วิธีรัน
**แบบง่าย (ไฟล์เดียว):** Scripting Workspace → Text → Open → `dist/boat_assembly_prototype_01.py` → Run Script (Alt+P)

**แบบแยกโมดูล (สำหรับพัฒนาต่อ):** เปิด `run_in_blender.py` ด้วย Text → Open แล้ว Run ต้องอยู่ข้างโฟลเดอร์ `boat_assembly/`

จากนั้นกด Numpad 0 ดูผ่านกล้อง, Space เล่น, Ctrl+F12 เรนเดอร์เป็น PNG sequence ไปที่ `render_bap01/`
(บันทึก .blend ก่อน เพราะ path เทียบกับไฟล์) ผลตรวจอยู่ใน System Console

สคริปต์สร้าง scene ชื่อ `BAP01_BoatAssembly` แยกต่างหาก ไม่แตะ scene เดิม และรันซ้ำได้โดยไม่เกิด object ซ้ำ

## ไฟล์
| ไฟล์ | หน้าที่ |
|---|---|
| `boat_assembly/config.py` | ตัวแปรทั้งหมด |
| `objects.py` / `geometry.py` | สร้าง object ซ้ำได้ / สมการตัวเรือและชิ้นไม้ |
| `boat.py` | ชิ้นส่วน 37 ชิ้น ตำแหน่งเริ่ม กระจาย จริง และลำดับ |
| `materials.py` / `environment.py` / `lighting.py` | ไม้ / โรงและแม่น้ำ / แสง |
| `animation.py` / `camera.py` | Assembly Progress / กล้อง 5 ช็อต |
| `render.py` / `validation.py` / `export.py` | Preview, Final / ตรวจอัตโนมัติ / ภาพตรวจงาน เรนเดอร์รายช็อต |
| `build_single_file.py` | รวมโมดูลเป็นไฟล์ใน `dist/` (อย่าแก้ `dist/` ตรงๆ) |

## ตัวแปรที่แก้บ่อย (`CFG`)
| อยากได้ | แก้ |
|---|---|
| ภาพคุณภาพสูง | `MODE = "FINAL"` |
| เร็วขึ้น | `HAZE_DENSITY = 0`, ลด `QUALITY`, `SHAVINGS`, `DUST_COUNT` |
| ช้าลง / นุ่มขึ้น | `RIB_TRAVEL`, `EASE_OUT` |
| ทิศแดด / ความแรง | `SUN_AZIMUTH`, `SUN_ELEVATION`, `SUN_STRENGTH` |
| สีไม้ | `WOOD` |
| แก้เฉพาะกล้องหรือแสง | `STAGES = ("camera",)` หรือ `("lighting", "render")` |

ดูสถานะประกอบใดก็ได้: เลือก `BAP_AssemblyController` แล้วแก้ `assembly_progress` (0–1) ใน Custom Properties
(ค่านี้มีคีย์อยู่ ให้ mute หรือลบคีย์ก่อนถ้าจะเลื่อนเอง)

เรนเดอร์ช็อตเดียว: กด Render หลังตั้ง frame range ตามตารางใน `docs/PHASE_A-G_PLAN.md`

## วิธีทดสอบ
Run Script แล้วดู Console ต้องขึ้น PASS ทั้ง 10 ข้อ จากนั้น Run ซ้ำ จำนวน object ต้องเท่าเดิม

## เรนเดอร์ 1080 บนโน้ตบุ๊กที่มีการ์ดจอ
1. เปิด `dist/house_RTX.py` หรือ `dist/boat_RTX.py` ใน Scripting แล้ว Run: ตั้ง Cycles + GPU + 1080x1920 ให้เอง
2. F12 ลองภาพเดียว, Ctrl+F12 ทั้งคลิป ภาพอยู่ที่ `~/ThaiClips/` หยุดแล้วทำต่อได้
3. วาง `house_sound.mp3` / `boat_sound.mp3` ใน Downloads แล้วรัน `notebook/join_video.py`

ตรวจแล้วบน CPU ของ 4.5.18: เรนเดอร์ได้และรวมวิดีโอได้ 1440 เฟรมมีเสียง ยังไม่ได้ทดสอบบนการ์ดจอจริง
