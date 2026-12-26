# EP04: บท ภาพ และเสียง

ใช้กับ `11_PRODUCTION_KIT` เอนจินเดียวกัน ไม่ต้องใช้โฟลเดอร์ EP02 หรือ EP03

| ไฟล์ | หน้าที่ |
|---|---|
| `script.py` | บท ช็อต สีซับ และรายการคลิปสั้น |
| `tl.json` | เวลาจริงทุกช็อต |
| `shots/00_chars.js` | เดช หลวงตา ป้าแดง เด็กหญิง ชาวบ้าน และหน้ากาก |
| `shots/01_sets.js` | ศาลา `sala` ถนนหน้าวัด `road` ตลาด โกดังข้าว ห้องใต้ดิน `under` |
| `shots/02_tools.js` | จาน โอ่ง น้ำดำ ไฟ ตะเกียง และผ้า |
| `shots/03_abc.js` ถึง `06_opqt.js` | กำกับทั้ง 184 ช็อต |
| `cues.py`, `reel_cues.py` | เสียงประกอบและดนตรี |
| `thumb.js` | ปก 2 แบบ |
| `docs.py` | สร้างไฟล์บทและกล่องก๊อปวางใหม่ |

ทำซ้ำ: คัดลอก `script.py`, `cues.py`, `reel_cues.py`, `thumb.js` และ `shots/` ไปทับใน `11_PRODUCTION_KIT/episode` (ลบ `01_demo.js`) วางเสียงใน `real/1.wav` ถึง `10.wav` แล้วรัน `kit.py cut build mix render final reel thumb` ทีละคำสั่ง
