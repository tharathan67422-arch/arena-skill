# SESSION HANDOFF

| หัวข้อ | สถานะ |
|---|---|
| CURRENT EPISODE | EP01: กรุงเทพฯ คืนที่ไฟดับ |
| CURRENT BATCH | จบ BATCH 08 (SC04) |
| LAST COMPLETED SHOT | EP01_SC04_SH09 |
| NEXT SHOT | EP01_SC05_SH01 (BATCH 09) |
| CHARACTERS PRESENT | C02 มีน ยืนหน้าคนเจ็บ หันซ้ายไปทางรถ · C05 พี่ชัย ในที่นั่งคนขับ · C06 นั่งพิงกำแพงหลังเสาไฟ |
| COSTUME STATE | มีน 1 เปียก เข่าขวาเปื้อน · พี่ชัย 0 · C06 4 และเปียก |
| PROP STATUS | P001 มือขวามีน เปิดอยู่ ประมาณ 49% · P002 คลิปอกซ้าย · P003 ช่องข้าง P004 · P004 สะพายไหล่ขวาไปสะโพกซ้าย · กุญแจรถคาที่ ON |
| CREATURE REVEAL LEVEL | SC04 = 0 · สูงสุดที่คนดูเห็นแล้ว = 2 |
| LOCATION | E001B / E003 รถทั้งสองคันหันขวา |
| LIGHTING | 22:47 เครื่องยนต์และไฟหน้ารถพยาบาลดับแล้ว ไฟแดงบนหลังคายังติดด้วยแบตเตอรี่ ไฟถนนยังติดและจะเริ่มดับใน SC05_SH01 ฝนเบา |
| OPEN QUESTIONS | หัวข้อ 7 ใน `00_BIBLE/EP01_CANON.md` และการตัดสินใจเรื่องชื่อ SCP กับจุดอพยพ 03 |
| ASSETS CREATED | เอกสารและ Prompt เท่านั้น **ยังไม่มีภาพ เสียง หรือวิดีโอ** |
| ASSETS TO REUSE | SC04_SH06, SC04_SH02, SC03_SH09, SC03_SH10, BG_E001B, P008, P027 |
| NEXT ACTION | พิมพ์ "ต่อ" เพื่อแตก SC05 แบบเต็ม |

## วิธีทำต่อ

เพิ่มช็อตใน `tools/ep01_shots.py` และเปลี่ยนค่า air ของฉากนั้นใน `tools/ep01_voice.py` เป็น `None` แล้วรัน `python3 tools/build.py`
