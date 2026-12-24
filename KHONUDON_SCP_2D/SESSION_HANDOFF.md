# SESSION HANDOFF

| หัวข้อ | สถานะ |
|---|---|
| CURRENT EPISODE | EP01 — กรุงเทพฯ คืนที่ไฟดับ |
| CURRENT BATCH | จบ BATCH 01–06 (Timeline และตรวจงานทำเฉพาะขอบเขตที่มี) |
| LAST COMPLETED SHOT | EP01_SC02_SH09 |
| NEXT SHOT | EP01_SC03_SH01 (BATCH 07) |
| CHARACTERS PRESENT | C02 มีน, C05 พี่ชัย อยู่ในรถ |
| PROP STATUS | P001 ในรถ 52% · P002 มือซ้ายมีน ต้องย้ายไปคลิปอกซ้ายตอนลงรถ · P003 ในช่องข้าง P004 62% · P004 บนตักมีน |
| CREATURE REVEAL LEVEL | ย้อนเวลา = 0 · สูงสุดที่คนดูเห็นแล้ว = 2 |
| LOCATION | E001B ปากถนนสายเก่า รถหันขวา |
| LIGHTING | ไฟถนนหรี่แต่ยังติด ไฟฉุกเฉินแดงติด ฝนเบาเฉียงซ้ายบนไปขวาล่าง |
| OPEN QUESTIONS | ดูหัวข้อ 7 ใน `00_BIBLE/EP01_CANON.md` |
| ASSETS CREATED | เอกสารและ Prompt เท่านั้น **ยังไม่มีภาพ เสียง หรือวิดีโอ** |
| ASSETS TO REUSE | BG_E001B, BG_E002, P008_MASTER, SC02_SH02, SC02_SH04 |
| NEXT ACTION | พิมพ์ "ต่อ" เพื่อแตก SC03 แบบเต็ม |

## วิธีทำต่อ

เพิ่มช็อตใน `tools/ep01_shots.py` เปลี่ยนค่า air ของฉากนั้นใน `tools/ep01_voice.py` เป็น `None` และเพิ่มฉากในรายการ `("SC01", "SC02")` ของ `tools/build.py` แล้วรัน `python3 tools/build.py`
