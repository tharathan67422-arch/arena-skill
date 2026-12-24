# SESSION HANDOFF

| หัวข้อ | สถานะ |
|---|---|
| CURRENT EPISODE | EP01: กรุงเทพฯ คืนที่ไฟดับ |
| CURRENT BATCH | จบ BATCH 09 (SC05) |
| LAST COMPLETED SHOT | EP01_SC05_SH09 |
| NEXT SHOT | EP01_SC06_SH01 (BATCH 10) |
| CHARACTERS PRESENT | C02 มีน ย่ออยู่ข้างคนเจ็บ · C05 พี่ชัย ในที่นั่งคนขับ หน้าต่างลดครึ่ง · C06 นั่งพิงกำแพง · S01 อยู่ข้างล้อหน้าขวา ฝั่งถนน มองไม่เห็นตัว |
| COSTUME STATE | มีน 1 เปียก เข่าขวาเปื้อน · พี่ชัย 0 · C06 4 และเปียก |
| PROP STATUS | P001 มือขวามีน เปิดอยู่ ประมาณ 47% · P002 คลิปอกซ้าย · P003 ช่องข้าง P004 · P004 สะพายไหล่ขวาไปสะโพกซ้าย · กุญแจรถคาที่ ON · P012 ดับ |
| CREATURE REVEAL LEVEL | SC05 = 1 (รอยลาก) · สูงสุดที่คนดูเห็นแล้ว = 2 |
| LOCATION | E001B / E003 รถทั้งสองคันหันขวา |
| LIGHTING | ไฟถนน ไฟเมือง และไฟหน้ารถทั้งสองคันดับหมด เหลือไฟฉายมีนกับไฟแดงบนหลังคารถ ฝนเบา |
| OPEN QUESTIONS | หัวข้อ 7 ใน `00_BIBLE/EP01_CANON.md` และการตัดสินใจเรื่องชื่อ SCP กับจุดอพยพ 03 |
| ASSETS CREATED | เอกสารและ Prompt เท่านั้น **ยังไม่มีภาพ เสียง หรือวิดีโอ** |
| ASSETS TO REUSE | SC01_SH08, SC01_SH09, SC01_SH10, SC05_SH08, S01_PARTIAL_HAND, P008 |
| NEXT ACTION | พิมพ์ "ต่อ" เพื่อแตก SC06 แบบเต็ม |

## วิธีทำต่อ

เพิ่มช็อตใน `tools/ep01_shots.py` และเปลี่ยนค่า air ของฉากนั้นใน `tools/ep01_voice.py` เป็น `None` แล้วรัน `python3 tools/build.py`
