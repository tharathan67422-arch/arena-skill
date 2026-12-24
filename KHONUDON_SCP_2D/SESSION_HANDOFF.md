# SESSION HANDOFF

| หัวข้อ | สถานะ |
|---|---|
| CURRENT EPISODE | EP01: กรุงเทพฯ คืนที่ไฟดับ |
| CURRENT BATCH | จบ BATCH 07 (SC03) |
| LAST COMPLETED SHOT | EP01_SC03_SH10 |
| NEXT SHOT | EP01_SC04_SH01 (BATCH 08) |
| CHARACTERS PRESENT | C02 มีน ข้างรถเก๋ง หันไปทางหลังรถ · C05 พี่ชัย ในที่นั่งคนขับ · C06 นั่งพิงกำแพงหลังเสาไฟ |
| COSTUME STATE | มีน 1 เปียก · พี่ชัย 0 · C06 4 และเปียก |
| PROP STATUS | P001 มือขวามีน เปิดอยู่ ประมาณ 50% · P002 คลิปอกซ้าย · P003 ช่องข้าง P004 · P004 สะพายไหล่ขวาไปสะโพกซ้าย · P026 บนถนนข้างประตูรถเก๋ง |
| CREATURE REVEAL LEVEL | SC03 = 0 · สูงสุดที่คนดูเห็นแล้ว = 2 |
| LOCATION | E001B / E003 รถทั้งสองคันหันขวา |
| LIGHTING | ไฟถนนหรี่ยังติด ไฟหน้ารถทั้งสองคันติด ไฟฉุกเฉินแดงติด เครื่องยนต์รถพยาบาลยังเดิน ฝนเบา |
| OPEN QUESTIONS | หัวข้อ 7 ใน `00_BIBLE/EP01_CANON.md` และการตัดสินใจเรื่องชื่อ SCP กับจุดอพยพ 03 |
| ASSETS CREATED | เอกสารและ Prompt เท่านั้น **ยังไม่มีภาพ เสียง หรือวิดีโอ** |
| ASSETS TO REUSE | BG_E001B, BG_E003, P008, P027, SC03_SH09, SC03_SH06 |
| NEXT ACTION | พิมพ์ "ต่อ" เพื่อแตก SC04 แบบเต็ม |

## วิธีทำต่อ

เพิ่มช็อตใน `tools/ep01_shots.py` และเปลี่ยนค่า air ของฉากนั้นใน `tools/ep01_voice.py` เป็น `None` แล้วรัน `python3 tools/build.py`
