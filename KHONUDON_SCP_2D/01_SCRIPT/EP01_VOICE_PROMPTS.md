<!-- สร้างโดย tools/build.py — แก้ที่ tools/ep01_voice.py หรือ tools/ep01_shots.py แล้วรันใหม่ -->
# EP01 — บทเสียงสำหรับ Google AI Studio

ต้องอัด **76 ไฟล์** · ใช้ซ้ำ 4 จุด · **ทุกเวลาเป็นค่าประเมินจากจำนวนตัวอักษร ยังไม่มีเสียงจริง**

1. ใช้โหมดพูดคนเดียว เลือกเสียงหนึ่งเสียงต่อหนึ่ง VOICE ID แล้วจดชื่อเสียงไว้ในตารางข้างล่าง ใช้เสียงเดิมทั้งตอน
2. วาง **STYLE** ในช่องกำกับเสียง และวาง **TEXT TO SPEAK** ในช่องบท ไม่ต้องวางรหัสไฟล์
3. อัดทีละ VOICE ID ให้จบก่อนเปลี่ยนตัวละคร น้ำเสียงจะนิ่งกว่า
4. บรรทัดว่างใน TEXT คือจุดแบ่งท่อน ช็อตจะอ้างเป็น `#1 #2 #3`
5. วางไฟล์ที่ตัดแล้วใน `06_AUDIO/VOICE_EDIT/` แล้วรัน `python3 tools/build.py` เวลาทุกตารางจะเปลี่ยนตามเสียงจริง

| VOICE ID | ตัวละคร | จำนวนไฟล์ | ชื่อเสียงที่เลือก (กรอกเอง) |
|---|---|---|---|
| N01 | ผู้บรรยาย | 34 | |
| V02 | มีน | 22 | |
| V05 | เสียงปริศนา | 1 | |
| V06 | เจ้าหน้าที่วิทยุ | 2 | |
| V07 | ชายบาดเจ็บ | 8 | |
| V08 | ประกาศฉุกเฉิน | 2 | |
| V09 | พี่ชัย คนขับรถพยาบาล | 7 | |

---

# SC01 — Cold Open

## SC01_N01_001

VOICE: N01 ผู้บรรยาย · EMOTION: N_SECRET

STYLE / DELIVERY:
```text
Speak Thai naturally. A Thai male storyteller, aged 25 to 35, telling a frightening fictional story to a close friend late at night. Warm, intimate, medium-low pitch, slightly breathy, clear consonants. Never like a news announcer or an advertisement. Do not overact. Do not constantly whisper. Slightly lower volume, confidential, measured pace. Open as if you just remembered something you would rather not talk about.
```
TEXT TO SPEAK:
```text
มึงลองคิดดูนะ...
ถ้าคืนหนึ่ง มึงกำลังนั่งรถกลับบ้านตามปกติ

แล้วไฟทั้งถนน...
ก็ดับพร้อมกัน

รถทุกคันหยุด
โทรศัพท์ไม่มีสัญญาณ
```
TARGET DURATION: ประมาณ 11.0 วินาที · PAUSE AFTER: 0.6 วินาที
FILE NAME: `EP01_SC01_N01_001.wav`

## SC01_N01_002

VOICE: N01 ผู้บรรยาย · EMOTION: N_TENSION

STYLE / DELIVERY:
```text
Speak Thai naturally. A Thai male storyteller, aged 25 to 35, telling a frightening fictional story to a close friend late at night. Warm, intimate, medium-low pitch, slightly breathy, clear consonants. Never like a news announcer or an advertisement. Do not overact. Do not constantly whisper. Controlled tension, shorter phrases, alert but restrained. Let the listener picture the crowd. Hold back before the last phrase.
```
TEXT TO SPEAK:
```text
คนที่ยืนอยู่ข้างหน้ามึง
ค่อย ๆ เงยหน้า มองขึ้นไปบนตึก

แล้วอยู่ดี ๆ เขาก็เริ่มวิ่ง

แต่ไม่มีใครบอกมึงเลยว่า...
พวกเขากำลังหนีอะไร
```
TARGET DURATION: ประมาณ 10.5 วินาที · PAUSE AFTER: 1.0 วินาที
FILE NAME: `EP01_SC01_N01_002.wav`

## SC01_V02_001

VOICE: V02 มีน · EMOTION: WARY

STYLE / DELIVERY:
```text
Speak Thai naturally. A Thai adult female paramedic, 26. Clear, grounded, professional, medium pitch, controlled breathing. When frightened her voice becomes quieter. No cartoonish screaming. Uneasy, choosing words carefully. She believes a person may be trapped. Polite, quiet, one held breath first.
```
TEXT TO SPEAK:
```text
ใครอยู่ใต้รถคะ?
```
TARGET DURATION: ประมาณ 1.1 วินาที · PAUSE AFTER: 1.5 วินาที
FILE NAME: `EP01_SC01_V02_001.wav`

## SC01_V05_001

VOICE: V05 เสียงปริศนา · EMOTION: EERIE

STYLE / DELIVERY:
```text
Speak Thai naturally. A quiet, unsettling young man's voice. Low volume, slow irregular phrasing, distant and hard to locate. No theatrical growling. Flat, gentle, wrong because it is too calm. Speak like a polite young man giving a kind warning. Leave a long gap between the two phrases.
```
TEXT TO SPEAK:
```text
พี่ครับ...

อย่ามองลงมา
```
TARGET DURATION: ประมาณ 2.2 วินาที · PAUSE AFTER: 1.2 วินาที
FILE NAME: `EP01_SC01_V05_001.wav`

## SC01_N01_003

VOICE: N01 ผู้บรรยาย · EMOTION: N_CLIFF

STYLE / DELIVERY:
```text
Speak Thai naturally. A Thai male storyteller, aged 25 to 35, telling a frightening fictional story to a close friend late at night. Warm, intimate, medium-low pitch, slightly breathy, clear consonants. Never like a news announcer or an advertisement. Do not overact. Do not constantly whisper. Very calm and deliberate. Leave space after the last sentence. Close the cold open quietly. No dramatic trailer voice.
```
TEXT TO SPEAK:
```text
และนั่นคือคืนแรก...
ที่กรุงเทพฯ หยุดหายใจ
```
TARGET DURATION: ประมาณ 3.6 วินาที · PAUSE AFTER: 1.0 วินาที
FILE NAME: `EP01_SC01_N01_003.wav`

---

# SC02 — ก่อนเกิดเหตุ

## SC02_N01_001

VOICE: N01 ผู้บรรยาย · EMOTION: N_NORMAL

STYLE / DELIVERY:
```text
Speak Thai naturally. A Thai male storyteller, aged 25 to 35, telling a frightening fictional story to a close friend late at night. Warm, intimate, medium-low pitch, slightly breathy, clear consonants. Never like a news announcer or an advertisement. Do not overact. Do not constantly whisper. Casual, intimate, natural storytelling. Relax completely. An ordinary night, a friend introducing someone.
```
TEXT TO SPEAK:
```text
ย้อนกลับไปประมาณหนึ่งชั่วโมงก่อนหน้านั้น

มีน อายุยี่สิบหก
เป็นเจ้าหน้าที่กู้ชีพ

คืนนั้นเธอเข้าเวรตามปกติ
ฝนกำลังจะตก รถก็ติดเหมือนทุกวัน
```
TARGET DURATION: ประมาณ 11.2 วินาที · PAUSE AFTER: 0.5 วินาที
FILE NAME: `EP01_SC02_N01_001.wav`

## SC02_V09_001

VOICE: V09 พี่ชัย คนขับรถพยาบาล · EMOTION: WARM

STYLE / DELIVERY:
```text
Speak Thai naturally. A Thai man, 48, a veteran ambulance driver. Friendly, slightly hoarse, relaxed Bangkok working-class tone. An older colleague who looks after his partner. Relaxed and teasing. Grumbling fondly at the traffic.
```
TEXT TO SPEAK:
```text
ติดขนาดนี้
กว่าจะได้กินข้าวก็เช้าพอดี
```
TARGET DURATION: ประมาณ 3.1 วินาที · PAUSE AFTER: 0.3 วินาที
FILE NAME: `EP01_SC02_V09_001.wav`

## SC02_V02_001

VOICE: V02 มีน · EMOTION: CALM

STYLE / DELIVERY:
```text
Speak Thai naturally. A Thai adult female paramedic, 26. Clear, grounded, professional, medium pitch, controlled breathing. When frightened her voice becomes quieter. No cartoonish screaming. Calm and professional. A small tired smile in the voice.
```
TEXT TO SPEAK:
```text
พี่ชัยพูดแบบนี้ทุกคืนเลยค่ะ
```
TARGET DURATION: ประมาณ 2.1 วินาที · PAUSE AFTER: 0.6 วินาที
FILE NAME: `EP01_SC02_V02_001.wav`

## SC02_N01_002

VOICE: N01 ผู้บรรยาย · EMOTION: N_NORMAL

STYLE / DELIVERY:
```text
Speak Thai naturally. A Thai male storyteller, aged 25 to 35, telling a frightening fictional story to a close friend late at night. Warm, intimate, medium-low pitch, slightly breathy, clear consonants. Never like a news announcer or an advertisement. Do not overact. Do not constantly whisper. Casual, intimate, natural storytelling. Simple, a slight turn in tone.
```
TEXT TO SPEAK:
```text
แล้ววิทยุก็ดังขึ้น
```
TARGET DURATION: ประมาณ 1.4 วินาที · PAUSE AFTER: 0.4 วินาที
FILE NAME: `EP01_SC02_N01_002.wav`

## SC02_V06_001

VOICE: V06 เจ้าหน้าที่วิทยุ · EMOTION: NEUTRAL

STYLE / DELIVERY:
```text
Speak Thai. A clear emergency dispatcher. Short professional phrases, controlled and neutral, slight distance. Fully intelligible; radio distortion is added later. Neutral and official. Routine dispatch. The word one is repeated a little too carefully.
```
TEXT TO SPEAK:
```text
หน่วยกู้ชีพที่ใกล้ที่สุด โปรดตรวจสอบเหตุ
มีรายงานผู้บาดเจ็บหนึ่งราย บริเวณถนนสายเก่า

ย้ำ... หนึ่งราย
```
TARGET DURATION: ประมาณ 8.2 วินาที · PAUSE AFTER: 0.4 วินาที
FILE NAME: `EP01_SC02_V06_001.wav`

## SC02_V02_002

VOICE: V02 มีน · EMOTION: CALM

STYLE / DELIVERY:
```text
Speak Thai naturally. A Thai adult female paramedic, 26. Clear, grounded, professional, medium pitch, controlled breathing. When frightened her voice becomes quieter. No cartoonish screaming. Calm and professional. Professional radio reply.
```
TEXT TO SPEAK:
```text
รับทราบค่ะ กำลังเข้าพื้นที่
ขอรายละเอียดอาการเพิ่มเติมได้ไหมคะ?
```
TARGET DURATION: ประมาณ 4.9 วินาที · PAUSE AFTER: 1.0 วินาที
FILE NAME: `EP01_SC02_V02_002.wav`

## SC02_V06_002

VOICE: V06 เจ้าหน้าที่วิทยุ · EMOTION: NEUTRAL

STYLE / DELIVERY:
```text
Speak Thai. A clear emergency dispatcher. Short professional phrases, controlled and neutral, slight distance. Fully intelligible; radio distortion is added later. Neutral and official. Hesitate before answering, as if reading something odd.
```
TEXT TO SPEAK:
```text
ยังไม่ทราบอาการ
ผู้แจ้ง... ไม่ยอมบอกว่าเห็นอะไร

ขอให้ระวังขณะเข้าพื้นที่
```
TARGET DURATION: ประมาณ 6.2 วินาที · PAUSE AFTER: 0.8 วินาที
FILE NAME: `EP01_SC02_V06_002.wav`

## SC02_N01_003

VOICE: N01 ผู้บรรยาย · EMOTION: N_SECRET

STYLE / DELIVERY:
```text
Speak Thai naturally. A Thai male storyteller, aged 25 to 35, telling a frightening fictional story to a close friend late at night. Warm, intimate, medium-low pitch, slightly breathy, clear consonants. Never like a news announcer or an advertisement. Do not overact. Do not constantly whisper. Slightly lower volume, confidential, measured pace. Lean in. Ask the listener directly.
```
TEXT TO SPEAK:
```text
แปลกใช่ไหม
ปกติถ้ามีคนโทรแจ้ง เขาต้องรีบเล่าว่าเห็นอะไร

แต่อันนี้...
เหมือนคนแจ้งไม่อยากพูดถึง
สิ่งที่ตัวเองเห็น
```
TARGET DURATION: ประมาณ 9.7 วินาที · PAUSE AFTER: 1.0 วินาที
FILE NAME: `EP01_SC02_N01_003.wav`

---

# SC03 — ถนนที่เงียบเกินไป

## SC03_N01_001

VOICE: N01 ผู้บรรยาย · EMOTION: N_TENSION

STYLE / DELIVERY:
```text
Speak Thai naturally. A Thai male storyteller, aged 25 to 35, telling a frightening fictional story to a close friend late at night. Warm, intimate, medium-low pitch, slightly breathy, clear consonants. Never like a news announcer or an advertisement. Do not overact. Do not constantly whisper. Controlled tension, shorter phrases, alert but restrained. Quiet observation. Slow down on the last segment.
```
TEXT TO SPEAK:
```text
พอรถพยาบาลเลี้ยวเข้าถนนเส้นนั้น
มีนก็รู้ทันทีว่ามันไม่ปกติ

ถนนในกรุงเทพฯ ตอนกลางคืน ต่อให้ฝนตก
มันก็ยังต้องมีรถ มีคน มีเสียงอะไรสักอย่าง

แต่ตรงนี้กลับเงียบ...
เงียบจนได้ยินเสียงน้ำฝนไหลลงท่อ
```
TARGET DURATION: ประมาณ 15.7 วินาที · PAUSE AFTER: 0.8 วินาที
FILE NAME: `EP01_SC03_N01_001.wav`

## SC03_V02_001

VOICE: V02 มีน · EMOTION: WARY

STYLE / DELIVERY:
```text
Speak Thai naturally. A Thai adult female paramedic, 26. Clear, grounded, professional, medium pitch, controlled breathing. When frightened her voice becomes quieter. No cartoonish screaming. Uneasy, choosing words carefully. Looking through the windshield.
```
TEXT TO SPEAK:
```text
ตรงนี้แน่เหรอคะพี่ชัย?
ทำไมไม่มีใครอยู่เลย
```
TARGET DURATION: ประมาณ 3.4 วินาที · PAUSE AFTER: 0.4 วินาที
FILE NAME: `EP01_SC03_V02_001.wav`

## SC03_V09_001

VOICE: V09 พี่ชัย คนขับรถพยาบาล · EMOTION: WARM

STYLE / DELIVERY:
```text
Speak Thai naturally. A Thai man, 48, a veteran ambulance driver. Friendly, slightly hoarse, relaxed Bangkok working-class tone. An older colleague who looks after his partner. Relaxed and teasing. Trying to sound casual, slightly uneasy.
```
TEXT TO SPEAK:
```text
หมุดมันขึ้นตรงนี้แหละ
เดี๋ยวพี่ติดเครื่องรอไว้ เผื่อต้องรีบออก
```
TARGET DURATION: ประมาณ 4.9 วินาที · PAUSE AFTER: 0.8 วินาที
FILE NAME: `EP01_SC03_V09_001.wav`

## SC03_N01_002

VOICE: N01 ผู้บรรยาย · EMOTION: N_SECRET

STYLE / DELIVERY:
```text
Speak Thai naturally. A Thai male storyteller, aged 25 to 35, telling a frightening fictional story to a close friend late at night. Warm, intimate, medium-low pitch, slightly breathy, clear consonants. Never like a news announcer or an advertisement. Do not overact. Do not constantly whisper. Slightly lower volume, confidential, measured pace. Describe it plainly; pause before the shoe.
```
TEXT TO SPEAK:
```text
รถคันหนึ่งจอดอยู่ริมทาง ประตูฝั่งคนขับเปิดทิ้งไว้
ไฟหน้ายังติดอยู่ แต่ไม่มีใครอยู่ในรถ

แล้วข้างประตู...
เธอเห็นรองเท้าหนึ่งข้าง
```
TARGET DURATION: ประมาณ 10.6 วินาที · PAUSE AFTER: 0.8 วินาที
FILE NAME: `EP01_SC03_N01_002.wav`

## SC03_V02_002

VOICE: V02 มีน · EMOTION: CALM

STYLE / DELIVERY:
```text
Speak Thai naturally. A Thai adult female paramedic, 26. Clear, grounded, professional, medium pitch, controlled breathing. When frightened her voice becomes quieter. No cartoonish screaming. Calm and professional. Calling out across an empty street, projected but not shouting.
```
TEXT TO SPEAK:
```text
สวัสดีค่ะ หน่วยกู้ชีพค่ะ!
มีใครได้ยินไหมคะ?
```
TARGET DURATION: ประมาณ 3.3 วินาที · PAUSE AFTER: 1.5 วินาที
FILE NAME: `EP01_SC03_V02_002.wav`

---

# SC04 — ผู้บาดเจ็บ

## SC04_N01_001

VOICE: N01 ผู้บรรยาย · EMOTION: N_NORMAL

STYLE / DELIVERY:
```text
Speak Thai naturally. A Thai male storyteller, aged 25 to 35, telling a frightening fictional story to a close friend late at night. Warm, intimate, medium-low pitch, slightly breathy, clear consonants. Never like a news announcer or an advertisement. Do not overact. Do not constantly whisper. Casual, intimate, natural storytelling. Calm, then lower the voice for the last phrase.
```
TEXT TO SPEAK:
```text
หลังรถคันนั้น มีผู้ชายคนหนึ่งนั่งพิงกำแพงอยู่
เสื้อเปียกทั้งตัว แต่ยังหายใจ

สายตาเขาไม่ได้มองมีนเลย
เขามองไปที่พื้น...
ใต้รถพยาบาล
```
TARGET DURATION: ประมาณ 11.0 วินาที · PAUSE AFTER: 0.8 วินาที
FILE NAME: `EP01_SC04_N01_001.wav`

## SC04_V02_001

VOICE: V02 มีน · EMOTION: CALM

STYLE / DELIVERY:
```text
Speak Thai naturally. A Thai adult female paramedic, 26. Clear, grounded, professional, medium pitch, controlled breathing. When frightened her voice becomes quieter. No cartoonish screaming. Calm and professional. Kneeling beside a patient, gentle and clear.
```
TEXT TO SPEAK:
```text
คุณคะ ได้ยินไหมคะ?
ฉันเป็นเจ้าหน้าที่กู้ชีพ เจ็บตรงไหนหรือเปล่า?
```
TARGET DURATION: ประมาณ 4.8 วินาที · PAUSE AFTER: 0.8 วินาที
FILE NAME: `EP01_SC04_V02_001.wav`

## SC04_V07_001

VOICE: V07 ชายบาดเจ็บ · EMOTION: WEAK

STYLE / DELIVERY:
```text
Speak Thai naturally. A Thai man in his early forties, exhausted and cold, weak dry voice, short breath between phrases. Frightened but hiding something. Never theatrical. Weak and strained. Barely able to speak, urgent underneath.
```
TEXT TO SPEAK:
```text
อย่า...
อย่าเอารถมาจอดตรงนี้
```
TARGET DURATION: ประมาณ 2.6 วินาที · PAUSE AFTER: 1.0 วินาที
FILE NAME: `EP01_SC04_V07_001.wav`

## SC04_V07_002

VOICE: V07 ชายบาดเจ็บ · EMOTION: FEAR

STYLE / DELIVERY:
```text
Speak Thai naturally. A Thai man in his early forties, exhausted and cold, weak dry voice, short breath between phrases. Frightened but hiding something. Never theatrical. Frightened, holding it in. Flat certainty.
```
TEXT TO SPEAK:
```text
มันตามเสียงเครื่องยนต์มา
```
TARGET DURATION: ประมาณ 1.8 วินาที · PAUSE AFTER: 1.2 วินาที
FILE NAME: `EP01_SC04_V07_002.wav`

## SC04_N01_002

VOICE: N01 ผู้บรรยาย · EMOTION: N_SECRET

STYLE / DELIVERY:
```text
Speak Thai naturally. A Thai male storyteller, aged 25 to 35, telling a frightening fictional story to a close friend late at night. Warm, intimate, medium-low pitch, slightly breathy, clear consonants. Never like a news announcer or an advertisement. Do not overact. Do not constantly whisper. Slightly lower volume, confidential, measured pace. Slow realization.
```
TEXT TO SPEAK:
```text
มีนหันกลับไปมองรถพยาบาล
เครื่องยังติดอยู่
```
TARGET DURATION: ประมาณ 3.4 วินาที · PAUSE AFTER: 0.4 วินาที
FILE NAME: `EP01_SC04_N01_002.wav`

## SC04_V02_002

VOICE: V02 มีน · EMOTION: URGENT

STYLE / DELIVERY:
```text
Speak Thai naturally. A Thai adult female paramedic, 26. Clear, grounded, professional, medium pitch, controlled breathing. When frightened her voice becomes quieter. No cartoonish screaming. Urgent, projected but controlled. Calling to her partner.
```
TEXT TO SPEAK:
```text
พี่ชัยคะ! ดับเครื่องก่อนค่ะ!
```
TARGET DURATION: ประมาณ 1.9 วินาที · PAUSE AFTER: 0.4 วินาที
FILE NAME: `EP01_SC04_V02_002.wav`

## SC04_N01_003

VOICE: N01 ผู้บรรยาย · EMOTION: N_TENSION

STYLE / DELIVERY:
```text
Speak Thai naturally. A Thai male storyteller, aged 25 to 35, telling a frightening fictional story to a close friend late at night. Warm, intimate, medium-low pitch, slightly breathy, clear consonants. Never like a news announcer or an advertisement. Do not overact. Do not constantly whisper. Controlled tension, shorter phrases, alert but restrained. Stop just before the last phrase.
```
TEXT TO SPEAK:
```text
แต่พี่ชัยยังไม่ทันแตะกุญแจ...
เครื่องยนต์ก็ดับเอง
```
TARGET DURATION: ประมาณ 4.3 วินาที · PAUSE AFTER: 1.5 วินาที
FILE NAME: `EP01_SC04_N01_003.wav`

---

# SC05 — ไฟทั้งถนนดับ

## SC05_N01_001

VOICE: N01 ผู้บรรยาย · EMOTION: N_TENSION

STYLE / DELIVERY:
```text
Speak Thai naturally. A Thai male storyteller, aged 25 to 35, telling a frightening fictional story to a close friend late at night. Warm, intimate, medium-low pitch, slightly breathy, clear consonants. Never like a news announcer or an advertisement. Do not overact. Do not constantly whisper. Controlled tension, shorter phrases, alert but restrained. Each phrase one step closer.
```
TEXT TO SPEAK:
```text
แล้วไฟถนนก็ดับตามไปทีละดวง

จากปลายถนน...
เข้ามาหาพวกเขา
```
TARGET DURATION: ประมาณ 4.9 วินาที · PAUSE AFTER: 0.5 วินาที
FILE NAME: `EP01_SC05_N01_001.wav`

## SC05_V02_001

VOICE: V02 มีน · EMOTION: URGENT

STYLE / DELIVERY:
```text
Speak Thai naturally. A Thai adult female paramedic, 26. Clear, grounded, professional, medium pitch, controlled breathing. When frightened her voice becomes quieter. No cartoonish screaming. Urgent, projected but controlled. Checking on her partner in the dark.
```
TEXT TO SPEAK:
```text
พี่ชัย! ยังอยู่ไหมคะ?
```
TARGET DURATION: ประมาณ 1.4 วินาที · PAUSE AFTER: 0.4 วินาที
FILE NAME: `EP01_SC05_V02_001.wav`

## SC05_V09_001

VOICE: V09 พี่ชัย คนขับรถพยาบาล · EMOTION: URGENT

STYLE / DELIVERY:
```text
Speak Thai naturally. A Thai man, 48, a veteran ambulance driver. Friendly, slightly hoarse, relaxed Bangkok working-class tone. An older colleague who looks after his partner. Urgent, projected but controlled. Tense, over the click of a dead ignition.
```
TEXT TO SPEAK:
```text
อยู่!
แต่รถสตาร์ตไม่ติดเลย!
```
TARGET DURATION: ประมาณ 2.1 วินาที · PAUSE AFTER: 0.6 วินาที
FILE NAME: `EP01_SC05_V09_001.wav`

## SC05_N01_002

VOICE: N01 ผู้บรรยาย · EMOTION: N_SECRET

STYLE / DELIVERY:
```text
Speak Thai naturally. A Thai male storyteller, aged 25 to 35, telling a frightening fictional story to a close friend late at night. Warm, intimate, medium-low pitch, slightly breathy, clear consonants. Never like a news announcer or an advertisement. Do not overact. Do not constantly whisper. Slightly lower volume, confidential, measured pace. Widen the scale quietly.
```
TEXT TO SPEAK:
```text
แล้วมันไม่ใช่แค่ถนนเส้นนี้นะ
ไกลออกไป ตึกทั้งแถบ... ก็หายไปในความมืดเหมือนกัน
```
TARGET DURATION: ประมาณ 6.3 วินาที · PAUSE AFTER: 1.0 วินาที
FILE NAME: `EP01_SC05_N01_002.wav`

## SC05_N01_003

VOICE: N01 ผู้บรรยาย · EMOTION: N_TENSION

STYLE / DELIVERY:
```text
Speak Thai naturally. A Thai male storyteller, aged 25 to 35, telling a frightening fictional story to a close friend late at night. Warm, intimate, medium-low pitch, slightly breathy, clear consonants. Never like a news announcer or an advertisement. Do not overact. Do not constantly whisper. Controlled tension, shorter phrases, alert but restrained. Very controlled, listening while speaking.
```
TEXT TO SPEAK:
```text
แล้วเธอก็ได้ยินเสียงหนึ่ง ไม่ดังมาก
คล้ายอะไรสักอย่าง กำลังลากตัวเองผ่านพื้นถนน

มันไม่ได้วิ่ง...
แต่มันกำลังเข้ามาใกล้
```
TARGET DURATION: ประมาณ 9.9 วินาที · PAUSE AFTER: 1.2 วินาที
FILE NAME: `EP01_SC05_N01_003.wav`

## SC05_V02_002

VOICE: V02 มีน · EMOTION: WARY

STYLE / DELIVERY:
```text
Speak Thai naturally. A Thai adult female paramedic, 26. Clear, grounded, professional, medium pitch, controlled breathing. When frightened her voice becomes quieter. No cartoonish screaming. Uneasy, choosing words carefully. Low voice.
```
TEXT TO SPEAK:
```text
เมื่อกี้... เสียงอะไรคะ?
```
TARGET DURATION: ประมาณ 2.0 วินาที · PAUSE AFTER: 0.8 วินาที
FILE NAME: `EP01_SC05_V02_002.wav`

## SC05_V09_002

VOICE: V09 พี่ชัย คนขับรถพยาบาล · EMOTION: FEAR

STYLE / DELIVERY:
```text
Speak Thai naturally. A Thai man, 48, a veteran ambulance driver. Friendly, slightly hoarse, relaxed Bangkok working-class tone. An older colleague who looks after his partner. Frightened, holding it in. He has seen something on his side and does not want to say it.
```
TEXT TO SPEAK:
```text
พี่ไม่รู้
แต่มีน... อย่าเดินมาฝั่งพี่นะ
```
TARGET DURATION: ประมาณ 3.4 วินาที · PAUSE AFTER: 1.2 วินาที
FILE NAME: `EP01_SC05_V09_002.wav`

---

# SC06 — เสียงใต้รถ

## SC06_N01_001

VOICE: N01 ผู้บรรยาย · EMOTION: N_SECRET

STYLE / DELIVERY:
```text
Speak Thai naturally. A Thai male storyteller, aged 25 to 35, telling a frightening fictional story to a close friend late at night. Warm, intimate, medium-low pitch, slightly breathy, clear consonants. Never like a news announcer or an advertisement. Do not overact. Do not constantly whisper. Slightly lower volume, confidential, measured pace. Measured. Leave air before the final phrase.
```
TEXT TO SPEAK:
```text
มีนเลยพาคนเจ็บอ้อมมาอีกฝั่งของรถ
มือขวาถือไฟฉาย แขนซ้ายประคองเขาไว้

แล้วเสียงนั้น...
ก็มาหยุดอยู่ใต้รถพอดี
```
TARGET DURATION: ประมาณ 9.0 วินาที · PAUSE AFTER: 1.2 วินาที
FILE NAME: `EP01_SC06_N01_001.wav`

## SC06_V02_001

VOICE: V02 มีน · EMOTION: WARY

**ไม่ต้องอัดใหม่** ใช้ `EP01_SC01_V02_001.wav` ท่อน #ทั้งหมด · บท: ใครอยู่ใต้รถคะ? · PAUSE AFTER 2.0 วินาที

## SC06_V05_001

VOICE: V05 เสียงปริศนา · EMOTION: EERIE

**ไม่ต้องอัดใหม่** ใช้ `EP01_SC01_V05_001.wav` ท่อน #1 · บท: พี่ครับ... · PAUSE AFTER 0.8 วินาที

## SC06_V02_002

VOICE: V02 มีน · EMOTION: CALM

STYLE / DELIVERY:
```text
Speak Thai naturally. A Thai adult female paramedic, 26. Clear, grounded, professional, medium pitch, controlled breathing. When frightened her voice becomes quieter. No cartoonish screaming. Calm and professional. Professional instinct takes over.
```
TEXT TO SPEAK:
```text
เป็นอะไรไหมคะ?
ขยับตัวได้ไหม?
```
TARGET DURATION: ประมาณ 2.3 วินาที · PAUSE AFTER: 1.8 วินาที
FILE NAME: `EP01_SC06_V02_002.wav`

## SC06_V05_002

VOICE: V05 เสียงปริศนา · EMOTION: EERIE

**ไม่ต้องอัดใหม่** ใช้ `EP01_SC01_V05_001.wav` ท่อน #2 · บท: อย่ามองลงมา · PAUSE AFTER 1.5 วินาที

## SC06_N01_002

VOICE: N01 ผู้บรรยาย · EMOTION: N_SECRET

STYLE / DELIVERY:
```text
Speak Thai naturally. A Thai male storyteller, aged 25 to 35, telling a frightening fictional story to a close friend late at night. Warm, intimate, medium-low pitch, slightly breathy, clear consonants. Never like a news announcer or an advertisement. Do not overact. Do not constantly whisper. Slightly lower volume, confidential, measured pace. Slow the final phrase right down.
```
TEXT TO SPEAK:
```text
แต่เสียงเมื่อกี้...
มันฟังเหมือนอยู่ใต้รถ
แล้วก็เหมือนอยู่ข้างหูเธอ... ในเวลาเดียวกัน
```
TARGET DURATION: ประมาณ 7.4 วินาที · PAUSE AFTER: 0.8 วินาที
FILE NAME: `EP01_SC06_N01_002.wav`

## SC06_V09_001

VOICE: V09 พี่ชัย คนขับรถพยาบาล · EMOTION: URGENT

STYLE / DELIVERY:
```text
Speak Thai naturally. A Thai man, 48, a veteran ambulance driver. Friendly, slightly hoarse, relaxed Bangkok working-class tone. An older colleague who looks after his partner. Urgent, projected but controlled. A real shout from inside the cab.
```
TEXT TO SPEAK:
```text
มีน! ขึ้นรถเดี๋ยวนี้!
```
TARGET DURATION: ประมาณ 1.4 วินาที · PAUSE AFTER: 0.2 วินาที
FILE NAME: `EP01_SC06_V09_001.wav`

## SC06_V02_003

VOICE: V02 มีน · EMOTION: WARY

STYLE / DELIVERY:
```text
Speak Thai naturally. A Thai adult female paramedic, 26. Clear, grounded, professional, medium pitch, controlled breathing. When frightened her voice becomes quieter. No cartoonish screaming. Uneasy, choosing words carefully. Cut off by him; end unfinished.
```
TEXT TO SPEAK:
```text
แต่ข้างล่างเหมือนมีคน...
```
TARGET DURATION: ประมาณ 2.1 วินาที · PAUSE AFTER: 0.1 วินาที
FILE NAME: `EP01_SC06_V02_003.wav`

## SC06_V09_002

VOICE: V09 พี่ชัย คนขับรถพยาบาล · EMOTION: FEAR

STYLE / DELIVERY:
```text
Speak Thai naturally. A Thai man, 48, a veteran ambulance driver. Friendly, slightly hoarse, relaxed Bangkok working-class tone. An older colleague who looks after his partner. Frightened, holding it in. Voice cracks.
```
TEXT TO SPEAK:
```text
ไม่มีคนอยู่ข้างล่าง!
```
TARGET DURATION: ประมาณ 1.5 วินาที · PAUSE AFTER: 1.5 วินาที
FILE NAME: `EP01_SC06_V09_002.wav`

## SC06_N01_003

VOICE: N01 ผู้บรรยาย · EMOTION: N_SHOCK

STYLE / DELIVERY:
```text
Speak Thai naturally. A Thai male storyteller, aged 25 to 35, telling a frightening fictional story to a close friend late at night. Warm, intimate, medium-low pitch, slightly breathy, clear consonants. Never like a news announcer or an advertisement. Do not overact. Do not constantly whisper. A brief shock, then slow down and speak clearly. Nearly a whisper by the end.
```
TEXT TO SPEAK:
```text
แล้วเธอก็เห็นมือข้างหนึ่ง
ค่อย ๆ ยื่นออกมาจากเงา

ยาว... เกินกว่าจะเป็นมือคน
```
TARGET DURATION: ประมาณ 6.3 วินาที · PAUSE AFTER: 1.2 วินาที
FILE NAME: `EP01_SC06_N01_003.wav`

---

# SC07 — หนีเข้าตึก

## SC07_V02_001

VOICE: V02 มีน · EMOTION: URGENT

STYLE / DELIVERY:
```text
Speak Thai naturally. A Thai adult female paramedic, 26. Clear, grounded, professional, medium pitch, controlled breathing. When frightened her voice becomes quieter. No cartoonish screaming. Urgent, projected but controlled. Short breaths, moving.
```
TEXT TO SPEAK:
```text
ทางนี้ค่ะ! จับมือฉันไว้
อย่าปล่อยนะ!
```
TARGET DURATION: ประมาณ 2.8 วินาที · PAUSE AFTER: 0.3 วินาที
FILE NAME: `EP01_SC07_V02_001.wav`

## SC07_V02_002

VOICE: V02 มีน · EMOTION: URGENT

STYLE / DELIVERY:
```text
Speak Thai naturally. A Thai adult female paramedic, 26. Clear, grounded, professional, medium pitch, controlled breathing. When frightened her voice becomes quieter. No cartoonish screaming. Urgent, projected but controlled. Calling back from the doorway.
```
TEXT TO SPEAK:
```text
พี่ชัย! ตามมาค่ะ!
```
TARGET DURATION: ประมาณ 1.1 วินาที · PAUSE AFTER: 1.4 วินาที
FILE NAME: `EP01_SC07_V02_002.wav`

## SC07_N01_001

VOICE: N01 ผู้บรรยาย · EMOTION: N_TENSION

STYLE / DELIVERY:
```text
Speak Thai naturally. A Thai male storyteller, aged 25 to 35, telling a frightening fictional story to a close friend late at night. Warm, intimate, medium-low pitch, slightly breathy, clear consonants. Never like a news announcer or an advertisement. Do not overact. Do not constantly whisper. Controlled tension, shorter phrases, alert but restrained. Drop the energy suddenly.
```
TEXT TO SPEAK:
```text
ไม่มีเสียงตอบ

ประตูฝั่งคนขับเปิดอยู่...
แต่พี่ชัยไม่ได้อยู่ตรงนั้นแล้ว
```
TARGET DURATION: ประมาณ 6.1 วินาที · PAUSE AFTER: 1.5 วินาที
FILE NAME: `EP01_SC07_N01_001.wav`

## SC07_N01_002

VOICE: N01 ผู้บรรยาย · EMOTION: N_SECRET

STYLE / DELIVERY:
```text
Speak Thai naturally. A Thai male storyteller, aged 25 to 35, telling a frightening fictional story to a close friend late at night. Warm, intimate, medium-low pitch, slightly breathy, clear consonants. Never like a news announcer or an advertisement. Do not overact. Do not constantly whisper. Slightly lower volume, confidential, measured pace. Dry, a little doubtful.
```
TEXT TO SPEAK:
```text
ข้างในตึกมืดสนิท แต่ยังดีกว่าอยู่กลางถนน
อย่างน้อย... เธอก็คิดแบบนั้น
```
TARGET DURATION: ประมาณ 5.6 วินาที · PAUSE AFTER: 0.8 วินาที
FILE NAME: `EP01_SC07_N01_002.wav`

## SC07_V02_003

VOICE: V02 มีน · EMOTION: CALM

STYLE / DELIVERY:
```text
Speak Thai naturally. A Thai adult female paramedic, 26. Clear, grounded, professional, medium pitch, controlled breathing. When frightened her voice becomes quieter. No cartoonish screaming. Calm and professional. Forcing herself back into routine. Slight tremor.
```
TEXT TO SPEAK:
```text
นั่งตรงนี้ก่อนค่ะ ฉันจะดูแผลให้
หายใจเข้าลึก ๆ นะคะ
```
TARGET DURATION: ประมาณ 3.9 วินาที · PAUSE AFTER: 0.8 วินาที
FILE NAME: `EP01_SC07_V02_003.wav`

## SC07_N01_003

VOICE: N01 ผู้บรรยาย · EMOTION: N_SECRET

STYLE / DELIVERY:
```text
Speak Thai naturally. A Thai male storyteller, aged 25 to 35, telling a frightening fictional story to a close friend late at night. Warm, intimate, medium-low pitch, slightly breathy, clear consonants. Never like a news announcer or an advertisement. Do not overact. Do not constantly whisper. Slightly lower volume, confidential, measured pace. Clinical at first, then disturbed.
```
TEXT TO SPEAK:
```text
ที่ข้อเท้าเขามีรอยช้ำ
เหมือนถูกมือใครกำไว้

แต่รอยนิ้ว...
มันยาวพันรอบขาได้เกือบสองรอบ
```
TARGET DURATION: ประมาณ 7.5 วินาที · PAUSE AFTER: 1.0 วินาที
FILE NAME: `EP01_SC07_N01_003.wav`

## SC07_V07_001

VOICE: V07 ชายบาดเจ็บ · EMOTION: WEAK

STYLE / DELIVERY:
```text
Speak Thai naturally. A Thai man in his early forties, exhausted and cold, weak dry voice, short breath between phrases. Frightened but hiding something. Never theatrical. Weak and strained. Low warning.
```
TEXT TO SPEAK:
```text
คุณไม่ควรเปิดไฟค้างไว้
มันจะรู้ว่าเราอยู่ตรงไหน
```
TARGET DURATION: ประมาณ 3.8 วินาที · PAUSE AFTER: 1.0 วินาที
FILE NAME: `EP01_SC07_V07_001.wav`

## SC07_N01_004

VOICE: N01 ผู้บรรยาย · EMOTION: N_SECRET

STYLE / DELIVERY:
```text
Speak Thai naturally. A Thai male storyteller, aged 25 to 35, telling a frightening fictional story to a close friend late at night. Warm, intimate, medium-low pitch, slightly breathy, clear consonants. Never like a news announcer or an advertisement. Do not overact. Do not constantly whisper. Slightly lower volume, confidential, measured pace. Hold before the choice.
```
TEXT TO SPEAK:
```text
มีนมองไฟฉายในมือ แสงเริ่มเหลืองแล้ว
แบตเหลือไม่ถึงครึ่ง

เธอต้องเลือกว่าจะปิดมัน...
หรือยอมมองเห็น ในสิ่งที่ไม่อยากเห็น
```
TARGET DURATION: ประมาณ 9.9 วินาที · PAUSE AFTER: 1.2 วินาที
FILE NAME: `EP01_SC07_N01_004.wav`

---

# SC08 — ประกาศฉุกเฉิน

## SC08_V08_001

VOICE: V08 ประกาศฉุกเฉิน · EMOTION: NEUTRAL

STYLE / DELIVERY:
```text
Speak Thai. A calm official emergency announcement. Measured, clear, emotionally neutral, natural pauses. No panic. Neutral and official. A recorded public announcement.
```
TEXT TO SPEAK:
```text
ประกาศถึงผู้ที่ยังมีชีวิต

ห้ามตอบกลับเสียง ที่ไม่สามารถระบุแหล่งที่มาได้
หลีกเลี่ยงการอยู่เพียงลำพัง

หากพบจุดอพยพหมายเลขศูนย์สาม
ให้รอคำยืนยันจากเจ้าหน้าที่ ก่อนเข้าพื้นที่
```
TARGET DURATION: ประมาณ 14.0 วินาที · PAUSE AFTER: 0.4 วินาที
FILE NAME: `EP01_SC08_V08_001.wav`

## SC08_V02_001

VOICE: V02 มีน · EMOTION: URGENT

STYLE / DELIVERY:
```text
Speak Thai naturally. A Thai adult female paramedic, 26. Clear, grounded, professional, medium pitch, controlled breathing. When frightened her voice becomes quieter. No cartoonish screaming. Urgent, projected but controlled. Relief at hearing a human voice. She speaks before thinking.
```
TEXT TO SPEAK:
```text
ใครพูดคะ?
จุดอพยพอยู่ที่ไหน?
```
TARGET DURATION: ประมาณ 2.2 วินาที · PAUSE AFTER: 1.5 วินาที
FILE NAME: `EP01_SC08_V02_001.wav`

## SC08_N01_001

VOICE: N01 ผู้บรรยาย · EMOTION: N_SECRET

STYLE / DELIVERY:
```text
Speak Thai naturally. A Thai male storyteller, aged 25 to 35, telling a frightening fictional story to a close friend late at night. Warm, intimate, medium-low pitch, slightly breathy, clear consonants. Never like a news announcer or an advertisement. Do not overact. Do not constantly whisper. Slightly lower volume, confidential, measured pace. Address the listener like a friend who just noticed the mistake.
```
TEXT TO SPEAK:
```text
มึงได้ยินใช่ไหม
เขาเพิ่งบอกไปเองว่าห้ามตอบ

แล้วก็ไม่มีคำตอบกลับมา
มีแค่เสียงหายใจเบา ๆ จากวิทยุ
```
TARGET DURATION: ประมาณ 7.8 วินาที · PAUSE AFTER: 1.8 วินาที
FILE NAME: `EP01_SC08_N01_001.wav`

## SC08_V05_001

VOICE: V05 เสียงปริศนา · EMOTION: EERIE

**ไม่ต้องอัดใหม่** ใช้ `EP01_SC01_V05_001.wav` ท่อน #2 · บท: อย่ามองลงมา · PAUSE AFTER 1.2 วินาที

## SC08_V02_002

VOICE: V02 มีน · EMOTION: WHISPER

STYLE / DELIVERY:
```text
Speak Thai naturally. A Thai adult female paramedic, 26. Clear, grounded, professional, medium pitch, controlled breathing. When frightened her voice becomes quieter. No cartoonish screaming. Very quiet, close to the microphone, still intelligible. Fear breaking through her control.
```
TEXT TO SPEAK:
```text
ปิดมัน...
ปิดวิทยุเดี๋ยวนี้
```
TARGET DURATION: ประมาณ 2.6 วินาที · PAUSE AFTER: 0.5 วินาที
FILE NAME: `EP01_SC08_V02_002.wav`

## SC08_N01_002

VOICE: N01 ผู้บรรยาย · EMOTION: N_TENSION

STYLE / DELIVERY:
```text
Speak Thai naturally. A Thai male storyteller, aged 25 to 35, telling a frightening fictional story to a close friend late at night. Warm, intimate, medium-low pitch, slightly breathy, clear consonants. Never like a news announcer or an advertisement. Do not overact. Do not constantly whisper. Controlled tension, shorter phrases, alert but restrained. Matter of fact.
```
TEXT TO SPEAK:
```text
คนเจ็บเอื้อมมือไป แต่ยังไม่ทันแตะปุ่ม
วิทยุก็ดับเอง

มีนบิดสวิตช์ไปที่ปิดซ้ำอีกรอบ
เพื่อความแน่ใจ
```
TARGET DURATION: ประมาณ 8.0 วินาที · PAUSE AFTER: 1.5 วินาที
FILE NAME: `EP01_SC08_N01_002.wav`

---

# SC09 — สิ่งที่อยู่บนบันได

## SC09_N01_001

VOICE: N01 ผู้บรรยาย · EMOTION: N_TENSION

STYLE / DELIVERY:
```text
Speak Thai naturally. A Thai male storyteller, aged 25 to 35, telling a frightening fictional story to a close friend late at night. Warm, intimate, medium-low pitch, slightly breathy, clear consonants. Never like a news announcer or an advertisement. Do not overact. Do not constantly whisper. Controlled tension, shorter phrases, alert but restrained. Count the steps slowly, one breath apart.
```
TEXT TO SPEAK:
```text
แล้วก็มีเสียงจากบันได

หนึ่งก้าว...
สองก้าว...
สามก้าว

แล้วมันก็หยุด
เหมือนกำลังฟัง ว่าพวกเธออยู่ตรงไหน
```
TARGET DURATION: ประมาณ 9.4 วินาที · PAUSE AFTER: 1.5 วินาที
FILE NAME: `EP01_SC09_N01_001.wav`

## SC09_V02_001

VOICE: V02 มีน · EMOTION: WHISPER

STYLE / DELIVERY:
```text
Speak Thai naturally. A Thai adult female paramedic, 26. Clear, grounded, professional, medium pitch, controlled breathing. When frightened her voice becomes quieter. No cartoonish screaming. Very quiet, close to the microphone, still intelligible. Almost only breath.
```
TEXT TO SPEAK:
```text
อย่าขยับนะคะ
```
TARGET DURATION: ประมาณ 0.9 วินาที · PAUSE AFTER: 1.0 วินาที
FILE NAME: `EP01_SC09_V02_001.wav`

## SC09_V07_001

VOICE: V07 ชายบาดเจ็บ · EMOTION: WHISPER

STYLE / DELIVERY:
```text
Speak Thai naturally. A Thai man in his early forties, exhausted and cold, weak dry voice, short breath between phrases. Frightened but hiding something. Never theatrical. Very quiet, close to the microphone, still intelligible. Oddly calm.
```
TEXT TO SPEAK:
```text
คุณเห็นมันหรือยัง?
```
TARGET DURATION: ประมาณ 1.3 วินาที · PAUSE AFTER: 0.8 วินาที
FILE NAME: `EP01_SC09_V07_001.wav`

## SC09_V02_002

VOICE: V02 มีน · EMOTION: WHISPER

STYLE / DELIVERY:
```text
Speak Thai naturally. A Thai adult female paramedic, 26. Clear, grounded, professional, medium pitch, controlled breathing. When frightened her voice becomes quieter. No cartoonish screaming. Very quiet, close to the microphone, still intelligible. Suspicion under fear.
```
TEXT TO SPEAK:
```text
ยังค่ะ...
แล้วคุณเห็นมันได้ยังไง?
```
TARGET DURATION: ประมาณ 3.0 วินาที · PAUSE AFTER: 1.0 วินาที
FILE NAME: `EP01_SC09_V02_002.wav`

## SC09_V07_002

VOICE: V07 ชายบาดเจ็บ · EMOTION: WHISPER

STYLE / DELIVERY:
```text
Speak Thai naturally. A Thai man in his early forties, exhausted and cold, weak dry voice, short breath between phrases. Frightened but hiding something. Never theatrical. Very quiet, close to the microphone, still intelligible. Do not rush the last phrase.
```
TEXT TO SPEAK:
```text
เพราะเมื่อกี้...
มันยืนอยู่ข้างหลังคุณ
```
TARGET DURATION: ประมาณ 3.4 วินาที · PAUSE AFTER: 1.8 วินาที
FILE NAME: `EP01_SC09_V07_002.wav`

## SC09_N01_002

VOICE: N01 ผู้บรรยาย · EMOTION: N_SHOCK

STYLE / DELIVERY:
```text
Speak Thai naturally. A Thai male storyteller, aged 25 to 35, telling a frightening fictional story to a close friend late at night. Warm, intimate, medium-low pitch, slightly breathy, clear consonants. Never like a news announcer or an advertisement. Do not overact. Do not constantly whisper. A brief shock, then slow down and speak clearly. Start tight, then slow and very clear.
```
TEXT TO SPEAK:
```text
ไฟฉายหลุดจากมือมีน

ในแสงที่กลิ้งไปกับพื้น เธอไม่เห็นหน้ามัน
เธอเห็นแค่เงา

เงาที่สูงขึ้นเรื่อย ๆ บนกำแพง
ทั้งที่สิ่งนั้น... ยังยืนอยู่ที่เดิม
```
TARGET DURATION: ประมาณ 11.6 วินาที · PAUSE AFTER: 1.5 วินาที
FILE NAME: `EP01_SC09_N01_002.wav`

## SC09_V09_001

VOICE: V09 พี่ชัย คนขับรถพยาบาล · EMOTION: EERIE

STYLE / DELIVERY:
```text
Speak Thai naturally. A Thai man, 48, a veteran ambulance driver. Friendly, slightly hoarse, relaxed Bangkok working-class tone. An older colleague who looks after his partner. Flat, gentle, wrong because it is too calm. The same driver's voice, but emptied of all feeling. Same words he shouted earlier, now slow and flat, like a recording of someone who is gone.
```
TEXT TO SPEAK:
```text
มีน...
ขึ้นรถเดี๋ยวนี้
```
TARGET DURATION: ประมาณ 2.2 วินาที · PAUSE AFTER: 1.8 วินาที
FILE NAME: `EP01_SC09_V09_001.wav`

## SC09_N01_003

VOICE: N01 ผู้บรรยาย · EMOTION: N_SECRET

STYLE / DELIVERY:
```text
Speak Thai naturally. A Thai male storyteller, aged 25 to 35, telling a frightening fictional story to a close friend late at night. Warm, intimate, medium-low pitch, slightly breathy, clear consonants. Never like a news announcer or an advertisement. Do not overact. Do not constantly whisper. Slightly lower volume, confidential, measured pace. Quiet heartbreak, then resolve.
```
TEXT TO SPEAK:
```text
เสียงพี่ชัย...
แต่มันมาจากบนบันได

มีนเอามือปิดปากตัวเองไว้แน่น
ครั้งนี้... เธอไม่ตอบ
```
TARGET DURATION: ประมาณ 7.6 วินาที · PAUSE AFTER: 2.0 วินาที
FILE NAME: `EP01_SC09_N01_003.wav`

## SC09_N01_004

VOICE: N01 ผู้บรรยาย · EMOTION: N_TENSION

STYLE / DELIVERY:
```text
Speak Thai naturally. A Thai male storyteller, aged 25 to 35, telling a frightening fictional story to a close friend late at night. Warm, intimate, medium-low pitch, slightly breathy, clear consonants. Never like a news announcer or an advertisement. Do not overact. Do not constantly whisper. Controlled tension, shorter phrases, alert but restrained. Puzzled, no relief yet.
```
TEXT TO SPEAK:
```text
แล้วข้างนอกตึก...
เครื่องยนต์รถพยาบาลก็ติดขึ้นมาเอง

เงานั้นหันตามเสียง
แล้วค่อย ๆ ถอยออกไป
```
TARGET DURATION: ประมาณ 7.7 วินาที · PAUSE AFTER: 1.2 วินาที
FILE NAME: `EP01_SC09_N01_004.wav`

---

# SC10 — จุดอพยพ 03

## SC10_N01_001

VOICE: N01 ผู้บรรยาย · EMOTION: N_SECRET

STYLE / DELIVERY:
```text
Speak Thai naturally. A Thai male storyteller, aged 25 to 35, telling a frightening fictional story to a close friend late at night. Warm, intimate, medium-low pitch, slightly breathy, clear consonants. Never like a news announcer or an advertisement. Do not overact. Do not constantly whisper. Slightly lower volume, confidential, measured pace. Catching the breath after the danger.
```
TEXT TO SPEAK:
```text
เครื่องยนต์ดังอยู่ไม่ถึงนาที แล้วก็เงียบไป

มีนเก็บไฟฉายขึ้นมา เลนส์ร้าว แต่ยังพอมีแสง
```
TARGET DURATION: ประมาณ 6.5 วินาที · PAUSE AFTER: 0.6 วินาที
FILE NAME: `EP01_SC10_N01_001.wav`

## SC10_N01_002

VOICE: N01 ผู้บรรยาย · EMOTION: N_TENSION

STYLE / DELIVERY:
```text
Speak Thai naturally. A Thai male storyteller, aged 25 to 35, telling a frightening fictional story to a close friend late at night. Warm, intimate, medium-low pitch, slightly breathy, clear consonants. Never like a news announcer or an advertisement. Do not overact. Do not constantly whisper. Controlled tension, shorter phrases, alert but restrained. Land softly on the last phrase.
```
TEXT TO SPEAK:
```text
แล้ววิทยุก็ดังขึ้นอีก...
ทั้งที่สวิตช์ยังอยู่ที่ปิด
```
TARGET DURATION: ประมาณ 4.4 วินาที · PAUSE AFTER: 0.6 วินาที
FILE NAME: `EP01_SC10_N01_002.wav`

## SC10_V08_001

VOICE: V08 ประกาศฉุกเฉิน · EMOTION: NEUTRAL

STYLE / DELIVERY:
```text
Speak Thai. A calm official emergency announcement. Measured, clear, emotionally neutral, natural pauses. No panic. Neutral and official. Same announcer, very slightly too eager.
```
TEXT TO SPEAK:
```text
ผู้รอดชีวิตบริเวณกรุงเทพฯ
จุดอพยพศูนย์สามยังเปิดอยู่
หากเดินทางมาได้ โปรดมาโดยเร็ว
```
TARGET DURATION: ประมาณ 6.7 วินาที · PAUSE AFTER: 1.0 วินาที
FILE NAME: `EP01_SC10_V08_001.wav`

## SC10_V02_001

VOICE: V02 มีน · EMOTION: WHISPER

STYLE / DELIVERY:
```text
Speak Thai naturally. A Thai adult female paramedic, 26. Clear, grounded, professional, medium pitch, controlled breathing. When frightened her voice becomes quieter. No cartoonish screaming. Very quiet, close to the microphone, still intelligible. Speaking to the injured man, not to the radio.
```
TEXT TO SPEAK:
```text
เมื่อกี้ยังบอกให้รอคำยืนยันอยู่เลย...
ศูนย์สามมันอยู่ที่ไหนกันแน่
```
TARGET DURATION: ประมาณ 5.5 วินาที · PAUSE AFTER: 0.8 วินาที
FILE NAME: `EP01_SC10_V02_001.wav`

## SC10_V07_001

VOICE: V07 ชายบาดเจ็บ · EMOTION: WEAK

STYLE / DELIVERY:
```text
Speak Thai naturally. A Thai man in his early forties, exhausted and cold, weak dry voice, short breath between phrases. Frightened but hiding something. Never theatrical. Weak and strained. Said to the floor.
```
TEXT TO SPEAK:
```text
ผมรู้จักที่นั่น
```
TARGET DURATION: ประมาณ 1.2 วินาที · PAUSE AFTER: 0.6 วินาที
FILE NAME: `EP01_SC10_V07_001.wav`

## SC10_V02_002

VOICE: V02 มีน · EMOTION: WARY

STYLE / DELIVERY:
```text
Speak Thai naturally. A Thai adult female paramedic, 26. Clear, grounded, professional, medium pitch, controlled breathing. When frightened her voice becomes quieter. No cartoonish screaming. Uneasy, choosing words carefully. Firm, professional patience running out.
```
TEXT TO SPEAK:
```text
คุณรู้ได้ยังไง?
คุณยังไม่บอกฉันเลย ว่าคุณเป็นใคร
```
TARGET DURATION: ประมาณ 3.8 วินาที · PAUSE AFTER: 0.8 วินาที
FILE NAME: `EP01_SC10_V02_002.wav`

## SC10_V07_002

VOICE: V07 ชายบาดเจ็บ · EMOTION: WEAK

STYLE / DELIVERY:
```text
Speak Thai naturally. A Thai man in his early forties, exhausted and cold, weak dry voice, short breath between phrases. Frightened but hiding something. Never theatrical. Weak and strained. A bargain, not a promise.
```
TEXT TO SPEAK:
```text
ถ้าเราออกไปจากตึกนี้ได้...
ผมจะบอกทุกอย่าง
```
TARGET DURATION: ประมาณ 3.7 วินาที · PAUSE AFTER: 0.6 วินาที
FILE NAME: `EP01_SC10_V07_002.wav`

## SC10_N01_003

VOICE: N01 ผู้บรรยาย · EMOTION: N_SECRET

STYLE / DELIVERY:
```text
Speak Thai naturally. A Thai male storyteller, aged 25 to 35, telling a frightening fictional story to a close friend late at night. Warm, intimate, medium-low pitch, slightly breathy, clear consonants. Never like a news announcer or an advertisement. Do not overact. Do not constantly whisper. Slightly lower volume, confidential, measured pace. Slow down on the number.
```
TEXT TO SPEAK:
```text
ตอนพยุงเขาลุกขึ้น มีบางอย่างหล่นออกมาจากใต้เสื้อ

บัตรสีแดง...
มีหมายเลขศูนย์สามอยู่ตรงกลาง
```
TARGET DURATION: ประมาณ 7.6 วินาที · PAUSE AFTER: 0.8 วินาที
FILE NAME: `EP01_SC10_N01_003.wav`

## SC10_V02_003

VOICE: V02 มีน · EMOTION: WARY

STYLE / DELIVERY:
```text
Speak Thai naturally. A Thai adult female paramedic, 26. Clear, grounded, professional, medium pitch, controlled breathing. When frightened her voice becomes quieter. No cartoonish screaming. Uneasy, choosing words carefully. Quiet question.
```
TEXT TO SPEAK:
```text
บัตรนี่...
ของคุณใช่ไหมคะ?
```
TARGET DURATION: ประมาณ 2.4 วินาที · PAUSE AFTER: 1.0 วินาที
FILE NAME: `EP01_SC10_V02_003.wav`

## SC10_V07_003

VOICE: V07 ชายบาดเจ็บ · EMOTION: FEAR

STYLE / DELIVERY:
```text
Speak Thai naturally. A Thai man in his early forties, exhausted and cold, weak dry voice, short breath between phrases. Frightened but hiding something. Never theatrical. Frightened, holding it in. Guilt. Long pause before the last word.
```
TEXT TO SPEAK:
```text
ไม่ใช่

มันเป็นของคนที่ผมทิ้งไว้...
ข้างล่าง
```
TARGET DURATION: ประมาณ 4.0 วินาที · PAUSE AFTER: 1.2 วินาที
FILE NAME: `EP01_SC10_V07_003.wav`

---

# SC11 — ข้อความสุดท้าย

## SC11_N01_001

VOICE: N01 ผู้บรรยาย · EMOTION: N_CLIFF

STYLE / DELIVERY:
```text
Speak Thai naturally. A Thai male storyteller, aged 25 to 35, telling a frightening fictional story to a close friend late at night. Warm, intimate, medium-low pitch, slightly breathy, clear consonants. Never like a news announcer or an advertisement. Do not overact. Do not constantly whisper. Very calm and deliberate. Leave space after the last sentence. Unhurried, each traveller gets a breath.
```
TEXT TO SPEAK:
```text
มีนยังไม่รู้เลยว่า ที่ที่เธอกำลังจะไป
มีคนอีกสามคน กำลังเดินทางไปเหมือนกัน

คนหนึ่ง... มาจากอุดรธานี

คนหนึ่ง... ออกมาจากโรงพยาบาล

และอีกคน...
เพิ่งหนีออกมาจากสถานที่
ที่ไม่ควรมีอยู่ใต้ประเทศไทย
```
TARGET DURATION: ประมาณ 16.6 วินาที · PAUSE AFTER: 1.0 วินาที
FILE NAME: `EP01_SC11_N01_001.wav`

## SC11_N01_002

VOICE: N01 ผู้บรรยาย · EMOTION: N_SECRET

STYLE / DELIVERY:
```text
Speak Thai naturally. A Thai male storyteller, aged 25 to 35, telling a frightening fictional story to a close friend late at night. Warm, intimate, medium-low pitch, slightly breathy, clear consonants. Never like a news announcer or an advertisement. Do not overact. Do not constantly whisper. Slightly lower volume, confidential, measured pace. Read the message without emotion.
```
TEXT TO SPEAK:
```text
แต่ก่อนที่เธอจะได้ออกจากตึก
โทรศัพท์ของเธอก็สั่น

หน้าจอที่ไม่มีสัญญาณ...
มีข้อความขึ้นมาหนึ่งข้อความ

จุดอพยพศูนย์สาม... ปิดไปแล้ว
```
TARGET DURATION: ประมาณ 11.3 วินาที · PAUSE AFTER: 0.6 วินาที
FILE NAME: `EP01_SC11_N01_002.wav`

## SC11_V02_001

VOICE: V02 มีน · EMOTION: WHISPER

STYLE / DELIVERY:
```text
Speak Thai naturally. A Thai adult female paramedic, 26. Clear, grounded, professional, medium pitch, controlled breathing. When frightened her voice becomes quieter. No cartoonish screaming. Very quiet, close to the microphone, still intelligible. Disbelief.
```
TEXT TO SPEAK:
```text
อะไรนะ?
```
TARGET DURATION: ประมาณ 0.5 วินาที · PAUSE AFTER: 0.8 วินาที
FILE NAME: `EP01_SC11_V02_001.wav`

## SC11_N01_003

VOICE: N01 ผู้บรรยาย · EMOTION: N_SECRET

STYLE / DELIVERY:
```text
Speak Thai naturally. A Thai male storyteller, aged 25 to 35, telling a frightening fictional story to a close friend late at night. Warm, intimate, medium-low pitch, slightly breathy, clear consonants. Never like a news announcer or an advertisement. Do not overact. Do not constantly whisper. Slightly lower volume, confidential, measured pace. The key revelation. Slow and clear.
```
TEXT TO SPEAK:
```text
แต่ที่แปลกกว่านั้น คือเวลาที่ส่ง

สามทุ่มสี่สิบเจ็ด
หนึ่งชั่วโมงเต็ม... ก่อนที่ไฟจะดับ
```
TARGET DURATION: ประมาณ 7.1 วินาที · PAUSE AFTER: 1.5 วินาที
FILE NAME: `EP01_SC11_N01_003.wav`

## SC11_N01_004

VOICE: N01 ผู้บรรยาย · EMOTION: N_CLIFF

STYLE / DELIVERY:
```text
Speak Thai naturally. A Thai male storyteller, aged 25 to 35, telling a frightening fictional story to a close friend late at night. Warm, intimate, medium-low pitch, slightly breathy, clear consonants. Never like a news announcer or an advertisement. Do not overact. Do not constantly whisper. Very calm and deliberate. Leave space after the last sentence. Last line of the episode. Then silence.
```
TEXT TO SPEAK:
```text
แล้วใคร...
เป็นคนบอกให้พวกเขาไปที่นั่น?
```
TARGET DURATION: ประมาณ 3.4 วินาที · PAUSE AFTER: 2.5 วินาที
FILE NAME: `EP01_SC11_N01_004.wav`
