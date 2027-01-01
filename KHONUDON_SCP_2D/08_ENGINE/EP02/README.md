# เอนจินภาพและเสียง EP02

โค้ดที่ใช้วาดและเรนเดอร์ EP02 กับ Reel ฉากเป็น 3 มิติ (three.js r170) ลงเส้นหมึก ตัวละครและมือเป็น 2 มิติ

สคริปต์อ้างไฟล์ฐานที่ `../vid/` ให้วางไฟล์ใน `base/` ไว้ที่นั่น พร้อมฟอนต์ Kanit จาก npm (`fontsource kanit`) และวาง `three@0.170.0` ที่ `three/package/`

1. ตัดเสียงจริงจาก AI Studio ด้วย `cut.py` ได้ไฟล์ `v/<ช็อต>_<ลำดับ>.wav` (หรือรัน `guide.py` เพื่อสร้างเสียงไกด์)
2. `python tl.py` คำนวณเวลาใหม่ตามเสียง แล้ว `bash build.sh`
3. `python go.py` เรนเดอร์ภาพ และ `python mix.py` ผสมเสียง
4. Reel: `python reel_tl.py`, `python build_r.py`, `python gor.py`, `python reel_mix.py`

เสียงเอฟเฟกต์มาจากคลัง legendblock-sound-library ดนตรีสังเคราะห์เองทั้งหมด
