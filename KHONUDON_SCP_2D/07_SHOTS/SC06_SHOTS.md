<!-- สร้างโดย tools/build.py: แก้ที่ tools/ep01_voice.py หรือ tools/ep01_shots.py แล้วรันใหม่ -->
# SC06: เสียงใต้รถ: Shot-by-Shot

12 ช็อต · 52.5 วินาที · **ทุกเวลาเป็นค่าประเมินจากจำนวนตัวอักษร ยังไม่มีเสียงจริง**

- ภาพ AI ใหม่ 6 · ช็อตที่ใช้ภาพเดิม 6 · กราฟิกตัวอักษร 0
- ช็อตที่ใช้ AI Motion 3 · ช็อตที่ขยับในโปรแกรมตัดต่อ 9
- ถ้าเครื่องมือวิดีโอให้ความยาวตายตัว ให้สร้างยาวกว่าเป้าแล้วตัดออก ห้ามยืดภาพ
- ช็อตที่ใช้ภาพเดิมมี IMAGE PROMPT ไว้สำรองเท่านั้น ลองใช้ภาพเดิมก่อน

---

## EP01_SC06_SH01: พาคนเจ็บอ้อมไปอีกฝั่ง

| หัวข้อ | รายละเอียด |
|---|---|
| **SCENE** | SC06: เสียงใต้รถ |
| **TIME** | 04:14.0-04:20.5 |
| **TARGET DURATION** | 6.5 วินาที |
| **AUDIO ID** | SC06_N01_001#1 |
| **SCRIPT** | พาคนเจ็บอ้อมไปอีกฝั่ง |
| **NARRATION** | ผู้บรรยาย: มีนเลยพาคนเจ็บอ้อมมาอีกฝั่งของรถ มือขวาถือไฟฉาย แขนซ้ายประคองเขาไว้ |
| **DIALOGUE** | ไม่มี |
| **EMOTION** | ช้าแต่ต้องไปต่อ |
| **CHARACTER ID** | C02_MEEN, C06_INJURED, C05_CHAI (เงาหลังกระจก) |
| **COSTUME STATE** | มีน 1 เข่าขวาเปื้อน · C06 4 |
| **PROP ID** | P001_FLASHLIGHT, P002_RADIO, P004_MEDKIT, P008_AMBULANCE |
| **PROP POSITION** | ไฟฉายมือขวามีนชี้พื้น แขนซ้ายโอบหลังคนเจ็บ วิทยุอกซ้าย กระเป๋าเลื่อนไปด้านหลังสะโพก |
| **ENVIRONMENT ID** | E001B มองตรงเข้าหน้ารถ 22:48 น. |
| **CREATURE LEVEL** | L0 |
| **ASSET TYPE** | NEW |
| **REFERENCE ASSET** | P008_MASTER (ด้านหน้า) + C02_POSE ประคอง + C06_POSE เดินกะเผลก + BG_E001B |
| **SHOT SIZE** | WS |
| **CAMERA ANGLE** | อยู่บนแกนรถ ระดับสายตา |
| **CAMERA MOVEMENT** | C01 Static |
| **COMPOSITION** | หน้ารถเต็มกลางภาพ ฝั่งถนนมืดอยู่ซ้าย ฝั่งทางเท้าอยู่ขวา ทั้งคู่เล็กข้างรถ |
| **CHARACTER POSITION** | มีนอยู่ฝั่งขวาของคนเจ็บ ทั้งสองเดินเข้าช่องระหว่างรถกับกำแพงทางขวาภาพ |
| **CHARACTER ACTION** | เดินหนีจากกล้องไปทางประตูผู้โดยสาร |
| **ACTING BEATS** | ต้น: ก้าวแรกเขาทรุด มีนรับน้ำหนักไว้ · กลาง: กะเผลกผ่านหน้ารถไปทางขวาภาพ · ท้าย: มีนเหลือบมองพี่ชัย เขายังจ้องพื้นฝั่งตัวเอง |
| **BODY LANGUAGE** | คนเจ็บเขย่งเท้าซ้าย น้ำหนักพิงมีน |
| **FACE EXPRESSION** | เห็นเสี้ยวหน้ามีน เครียด |
| **EYE DIRECTION** | มีนมองประตูรถ แล้วเหลือบพี่ชัย |
| **LIP SYNC** | ไม่มี |
| **LIGHTING** | แดงจากหลังคา วงแสงไฟฉายบนพื้น |
| **COLOR** | ดำ น้ำเงินเทา แดง เหลืองอ่อน |
| **VFX** | V001, V004, V005 |
| **SFX** | ก้าวกะเผลกสลับเท้าเปล่า (FOL_STEP_01 + FOL_STEP_05), HOR_SCRAPE_01 จากซ้ายภาพหนึ่งครั้ง |
| **MUSIC** | MUS_SILENCE_01 |
| **AMBIENCE** | AMB_RAIN_01 |
| **MIX PRIORITY** | N01 > ฝีเท้า > HOR_SCRAPE_01 |
| **CUT IN** | T09 เสียงครูดต่อจาก SC05_SH09 |
| **CUT OUT** | T04 Match Cut จากเท้าไปเท้า |
| **MOTION METHOD** | ตัดต่อเอง: ท่าเดิน 4 ภาพ + เลื่อน Layer (0 เครดิตวิดีโอ) |
| **CONTINUITY CHECK** | มองจากหน้ารถ: ฝั่งถนนอยู่ซ้าย ฝั่งทางเท้าอยู่ขวา; ช็อตบนแกนนี้ใช้พาคนดูข้ามเส้น 180 องศา หลังจากนี้กล้องอยู่ฝั่งทางเท้า |
| **PURPOSE** | พาตัวละครไปหาประตูที่คิดว่าปลอดภัย และย้ายฝั่งกล้องโดยคนดูไม่หลง |

IMAGE PROMPT:
```text
straight frontal wide view of a stopped white ambulance van with headlights off and a small red roof beacon glowing on a blacked-out old Bangkok street at night, light rain, driver silhouette behind the windshield on the left side of the frame, on the right side of the frame between the van and a stained wall, seen from three-quarter behind, the same original Thai adult woman paramedic, 26 years old, practical athletic build, oval face, warm light-tan skin, dark brown eyes with subtle tiredness underneath, black hair in a low ponytail, muted red emergency medical jacket, dark gray trousers, black rescue boots, wet, left arm around the back of a limping man, flashlight in her right hand pointed at the ground; the man is the same original Thai man, early forties, lean build, gaunt tired face, light stubble, short wet black hair, wet beige long-sleeve work shirt, dark brown trousers, worn gray canvas shoe on the right foot only, left foot bare, leaning on her; the left side of the frame is dark empty road, premium hand-drawn 2D cinematic horror anime, original mature character design, traditional 2D animation aesthetics, clean controlled dark line art, detailed hand-painted backgrounds, cinematic cel shading, deep atmospheric shadows, grounded Thai architecture, muted blue-gray and dark green palette, restrained emergency red highlights, subtle warm skin tones, dramatic rim lighting, painted atmospheric fog, controlled film grain, layered 2D environments, consistent anatomy, consistent character identity, mature psychological survival horror, high-quality cinematic composition, limited but intentional anime animation, 16:9 framing, no photorealistic skin, no plastic CGI appearance, no childish comedy proportions, no watermark, no random text. STYLE_CODE KHONUDON_SCP_2D_V1.
```
MOTION PROMPT:
```text
Maintain the exact same character identity, face, hairstyle, outfit, props and proportions as the reference image. Restrained realistic anime acting. No facial redesign, no unwanted morphing, no duplicated limbs, no background warping, no new objects.

The two figures limp slowly away from the camera along the side of the van with believable weight. He keeps his left foot off the ground. She glances once toward the windshield. The driver's silhouette does not move.

Camera: Static.
Duration: 6.5 seconds.
STYLE_CODE KHONUDON_SCP_2D_V1.
```
NEGATIVE PROMPT:
```text
woman on the wrong side, right foot limping, two shoes on the man, flashlight in the left hand, creature, driver on the right side of the frame, photorealistic, 3d render, plastic skin, chibi, childish face, comedy deformation, oversaturated colors, extra fingers, extra limbs, duplicated characters, changing face, changing hairstyle, changing clothing, inconsistent anatomy, deformed hands, floating props, incorrect object placement, random letters, watermark, low quality, blurry face, excessive motion blur, camera distortion, unwanted morphing, identity change, uncontrolled flickering, background warping, rubber-like movement, broken perspective.
```

---

## EP01_SC06_SH02: เสียงหยุดใต้รถ

| หัวข้อ | รายละเอียด |
|---|---|
| **SCENE** | SC06: เสียงใต้รถ |
| **TIME** | 04:20.5-04:26.0 |
| **TARGET DURATION** | 5.5 วินาที |
| **AUDIO ID** | SC06_N01_001#2 |
| **SCRIPT** | เสียงหยุดใต้รถ |
| **NARRATION** | ผู้บรรยาย: แล้วเสียงนั้น... ก็มาหยุดอยู่ใต้รถพอดี |
| **DIALOGUE** | ไม่มี |
| **EMOTION** | แข็งค้าง |
| **CHARACTER ID** | C02_MEEN (รองเท้า), C06_INJURED (เท้า) |
| **COSTUME STATE** | มีน 1 · C06 4 |
| **PROP ID** | P008_AMBULANCE |
| **PROP POSITION** | ประตูผู้โดยสารอยู่ซ้ายบนนอกกรอบ วงแสงไฟฉายหยุดก่อนถึงเงาใต้รถ |
| **ENVIRONMENT ID** | E004 มองจากฝั่งทางเท้า |
| **CREATURE LEVEL** | L1 (เสียง) |
| **ASSET TYPE** | NEW |
| **REFERENCE ASSET** | C02_TURNAROUND + C06_TURNAROUND + P008_MASTER (ด้านซ้าย) |
| **SHOT SIZE** | Low Ground MS |
| **CAMERA ANGLE** | ติดพื้น ด้านข้าง |
| **CAMERA MOVEMENT** | C20 Locked Frame |
| **COMPOSITION** | ใต้ท้องรถเป็นแถบดำยาวเต็มความกว้าง เท้าสองคนอยู่ขวาของภาพ |
| **CHARACTER POSITION** | หันหน้าเข้าหารถ ห่างขอบรถหนึ่งก้าว |
| **CHARACTER ACTION** | หยุดกลางก้าว ส้นรองเท้ามีนยังไม่แตะพื้น |
| **ACTING BEATS** | ต้น: สองคู่เท้าก้าวเข้ามา · กลาง: เสียงครูดผ่านใต้รถจากไกลเข้าใกล้ · ท้าย: เสียงหยุด แล้วเท้าทุกข้างหยุดพร้อมกัน |
| **BODY LANGUAGE** | นิ้วเท้าเปล่าของเขาจิกพื้น |
| **FACE EXPRESSION** | ไม่เห็น |
| **EYE DIRECTION** | ไม่มี |
| **LIP SYNC** | ไม่มี |
| **LIGHTING** | แดงสะท้อนพื้น วงแสงไฟฉายสั่นเล็กน้อย |
| **COLOR** | ดำ แดง เหลืองอ่อน |
| **VFX** | V001, V004, V017, V019 |
| **SFX** | HOR_SCRAPE_01 เคลื่อนจากไกลเข้าใกล้ แล้วขาดทันที |
| **MUSIC** | MUS_SILENCE_01 |
| **AMBIENCE** | AMB_RAIN_01 เบา |
| **MIX PRIORITY** | N01 > HOR_SCRAPE_01 > ฝน |
| **CUT IN** | T04 |
| **CUT OUT** | T10 |
| **MOTION METHOD** | ตัดต่อเอง: Layer เท้า 2 ท่า (0 เครดิตวิดีโอ) |
| **CONTINUITY CHECK** | เท้าซ้ายเปล่า; ฝั่งทางเท้าหน้ารถอยู่ซ้ายภาพ; ยังไม่เห็นอะไรใต้รถ |
| **PURPOSE** | ตรึงทุกคนไว้กับที่ก่อนเสียงพูดแรก |

IMAGE PROMPT:
```text
ground-level side view from the sidewalk toward the left side of a stopped white ambulance van at night, a long band of darkness beneath the vehicle across the whole frame, on the right side of the frame a woman's black rescue boots and dark gray trousers beside a man's feet, his right foot in a worn gray canvas shoe and his left foot bare, all standing on wet asphalt one step away from the vehicle, a pale flashlight circle stopping just before the darkness, soft red reflections, premium hand-drawn 2D cinematic horror anime, original mature character design, traditional 2D animation aesthetics, clean controlled dark line art, detailed hand-painted backgrounds, cinematic cel shading, deep atmospheric shadows, grounded Thai architecture, muted blue-gray and dark green palette, restrained emergency red highlights, subtle warm skin tones, dramatic rim lighting, painted atmospheric fog, controlled film grain, layered 2D environments, consistent anatomy, consistent character identity, mature psychological survival horror, high-quality cinematic composition, limited but intentional anime animation, 16:9 framing, no photorealistic skin, no plastic CGI appearance, no childish comedy proportions, no watermark, no random text. STYLE_CODE KHONUDON_SCP_2D_V1.
```
MOTION PROMPT:
```text
Maintain the exact same character identity, face, hairstyle, outfit, props and proportions as the reference image. Restrained realistic anime acting. No facial redesign, no unwanted morphing, no duplicated limbs, no background warping, no new objects.

The feet step into place and freeze at the same moment, one boot heel still slightly raised. His bare toes curl. The flashlight circle trembles slightly. Nothing is visible in the darkness.

Camera: Locked frame.
Duration: 5.5 seconds.
STYLE_CODE KHONUDON_SCP_2D_V1.
```
NEGATIVE PROMPT:
```text
creature, hand, eyes, extra legs, shoe on the left foot, moving vehicle, photorealistic, 3d render, plastic skin, chibi, childish face, comedy deformation, oversaturated colors, extra fingers, extra limbs, duplicated characters, changing face, changing hairstyle, changing clothing, inconsistent anatomy, deformed hands, floating props, incorrect object placement, random letters, watermark, low quality, blurry face, excessive motion blur, camera distortion, unwanted morphing, identity change, uncontrolled flickering, background warping, rubber-like movement, broken perspective.
```

---

## EP01_SC06_SH03: ใครอยู่ใต้รถคะ

| หัวข้อ | รายละเอียด |
|---|---|
| **SCENE** | SC06: เสียงใต้รถ |
| **TIME** | 04:26.0-04:29.5 |
| **TARGET DURATION** | 3.5 วินาที |
| **AUDIO ID** | SC06_V02_001 |
| **SCRIPT** | ใครอยู่ใต้รถคะ |
| **NARRATION** | ไม่มี |
| **DIALOGUE** | มีน: ใครอยู่ใต้รถคะ? |
| **EMOTION** | สงสัย |
| **CHARACTER ID** | C02_MEEN (เสียงนอกจอ) |
| **COSTUME STATE** | STATE 1 |
| **PROP ID** | P001_FLASHLIGHT, P008_AMBULANCE |
| **PROP POSITION** | เหมือน SC01_SH08 |
| **ENVIRONMENT ID** | E004 |
| **CREATURE LEVEL** | L2 |
| **ASSET TYPE** | REUSE |
| **REFERENCE ASSET** | EP01_SC01_SH08_KEY + EP01_SC01_SH08_MOTION |
| **SHOT SIZE** | Low Ground Close Shot |
| **CAMERA ANGLE** | เหมือน SC01_SH08 |
| **CAMERA MOVEMENT** | C02 Slow Push-In 3% |
| **COMPOSITION** | เหมือน SC01_SH08 ครอปแน่นขึ้น 8% |
| **CHARACTER POSITION** | ไม่มีตัวละครในกรอบ |
| **CHARACTER ACTION** | เงาขยับครั้งเดียว |
| **ACTING BEATS** | ต้น: เสียงมีน · กลาง: เงียบ · ท้าย: รูปในเงาขยับหนึ่งครั้ง ช้ากว่าใน Cold Open |
| **BODY LANGUAGE** | นิ่งผิดธรรมชาติ |
| **FACE EXPRESSION** | ไม่เห็น |
| **EYE DIRECTION** | ไม่มี |
| **LIP SYNC** | ไม่มี (เสียงนอกจอ) |
| **LIGHTING** | เหมือน SC01_SH08 |
| **COLOR** | ดำ แดง |
| **VFX** | V001, V017, V019, V007 |
| **SFX** | ไม่มี ให้ต่างจาก Cold Open ที่มีเสียงครูด |
| **MUSIC** | MUS_SILENCE_01 |
| **AMBIENCE** | AMB_RAIN_01 อู้ใต้รถ |
| **MIX PRIORITY** | V02 > ความเงียบ |
| **CUT IN** | T10 |
| **CUT OUT** | T05 |
| **MOTION METHOD** | ใช้คลิปเดิมของ SC01_SH08 ลดความเร็วเหลือ 80% (0 เครดิต) |
| **CONTINUITY CHECK** | ช็อตเดียวกับ Cold Open ให้คนดูจำได้ว่าเรื่องวนมาถึงจุดนั้นแล้ว; เสียงใช้ไฟล์ SC01_V02_001 |
| **PURPOSE** | ปิดวง Cold Open แล้วไปต่อในสิ่งที่ยังไม่เคยเห็น |

IMAGE PROMPT:
```text
ground-level view beside a stopped ambulance on a wet Bangkok street at night, the dark space beneath the vehicle dominates the frame, one rear tire on the right edge, only a faint elongated hand-like silhouette visible deep in the shadow slightly right of center, the edge of a flashlight beam touches the wet asphalt from the left, soft red emergency reflection, rain ripples, premium hand-drawn 2D cinematic horror anime, original mature character design, traditional 2D animation aesthetics, clean controlled dark line art, detailed hand-painted backgrounds, cinematic cel shading, deep atmospheric shadows, grounded Thai architecture, muted blue-gray and dark green palette, restrained emergency red highlights, subtle warm skin tones, dramatic rim lighting, painted atmospheric fog, controlled film grain, layered 2D environments, consistent anatomy, consistent character identity, mature psychological survival horror, high-quality cinematic composition, limited but intentional anime animation, 16:9 framing, no photorealistic skin, no plastic CGI appearance, no childish comedy proportions, no watermark, no random text. STYLE_CODE KHONUDON_SCP_2D_V1.
```
MOTION PROMPT:
```text
Maintain the exact same character identity, face, hairstyle, outfit, props and proportions as the reference image. Restrained realistic anime acting. No facial redesign, no unwanted morphing, no duplicated limbs, no background warping, no new objects.

Rain ripples gently. The red reflection pulses slowly. After a long stillness the elongated silhouette shifts once, very slightly. The ambulance does not move.

Camera: Slow push toward the dark space, three percent.
Duration: 3.5 seconds.
STYLE_CODE KHONUDON_SCP_2D_V1.
```
NEGATIVE PROMPT:
```text
full creature reveal, creature face, glowing eyes, claws, creature leaving the shadow, photorealistic, 3d render, plastic skin, chibi, childish face, comedy deformation, oversaturated colors, extra fingers, extra limbs, duplicated characters, changing face, changing hairstyle, changing clothing, inconsistent anatomy, deformed hands, floating props, incorrect object placement, random letters, watermark, low quality, blurry face, excessive motion blur, camera distortion, unwanted morphing, identity change, uncontrolled flickering, background warping, rubber-like movement, broken perspective.
```

---

## EP01_SC06_SH04: เสียงตอบว่า พี่ครับ

| หัวข้อ | รายละเอียด |
|---|---|
| **SCENE** | SC06: เสียงใต้รถ |
| **TIME** | 04:29.5-04:32.5 |
| **TARGET DURATION** | 3.0 วินาที |
| **AUDIO ID** | SC06_V05_001 |
| **SCRIPT** | เสียงตอบว่า พี่ครับ |
| **NARRATION** | ไม่มี |
| **DIALOGUE** | เสียงปริศนา: พี่ครับ... |
| **EMOTION** | ใจหาย แล้วสงสาร |
| **CHARACTER ID** | C02_MEEN |
| **COSTUME STATE** | STATE 1 |
| **PROP ID** | P001_FLASHLIGHT |
| **PROP POSITION** | ไฟฉายมือขวานอกกรอบล่าง |
| **ENVIRONMENT ID** | E001B ข้างรถ |
| **CREATURE LEVEL** | L0 |
| **ASSET TYPE** | REUSE |
| **REFERENCE ASSET** | EP01_SC01_SH09_KEY + C02_EXPRESSION (กังวล → สงสาร) |
| **SHOT SIZE** | CU |
| **CAMERA ANGLE** | เหมือน SC01_SH09 |
| **CAMERA MOVEMENT** | C01 Static |
| **COMPOSITION** | กรอบเดิมของ SC01_SH09 แต่ครั้งนี้เสียงมาทับหน้า ไม่ใช่ทับความมืด |
| **CHARACTER POSITION** | ซ้ายของภาพ ก้มขวา |
| **CHARACTER ACTION** | ฟัง แล้วโน้มลงนิดเดียว |
| **ACTING BEATS** | ต้น: กลั้นหายใจ · กลาง: ได้ยินเสียง ตาเบิกเล็กน้อย · ท้าย: คิ้วอ่อนลง เธอเชื่อว่าเป็นคนเจ็บ |
| **BODY LANGUAGE** | ไหล่คลาย |
| **FACE EXPRESSION** | กลัวเปลี่ยนเป็นห่วง |
| **EYE DIRECTION** | ลงขวา |
| **LIP SYNC** | ไม่มี |
| **LIGHTING** | เหมือน SC01_SH09 |
| **COLOR** | น้ำเงินเทา ผิวอุ่น แดงบาง |
| **VFX** | V001, V012 |
| **SFX** | ไม่มี |
| **MUSIC** | MUS_SILENCE_01 |
| **AMBIENCE** | ตัดฝนออกเฉพาะตอนเสียงพูด |
| **MIX PRIORITY** | V05 เท่านั้น อยู่กลาง |
| **CUT IN** | T05 |
| **CUT OUT** | T03 |
| **MOTION METHOD** | ตัดต่อเอง: ภาพเดิม + สลับ Layer คิ้วและตา (0 เครดิต) |
| **CONTINUITY CHECK** | เสียงใช้ SC01_V05_001 ท่อน #1; กรอบแคบจึงไม่เห็นว่าเธอประคองคนอยู่ ห้ามซูมออก |
| **PURPOSE** | ความสงสารคือสิ่งที่ทำให้เธอตอบกลับ |

IMAGE PROMPT:
```text
close-up of the same original Thai adult woman paramedic, 26 years old, practical athletic build, oval face, warm light-tan skin, dark brown eyes with subtle tiredness underneath, black hair in a low ponytail, muted red emergency medical jacket, dark gray trousers, black rescue boots, hair and jacket wet from rain, face on the left third turned toward the right, looking down at something below frame right, lips slightly parted, fear softening into concern, soft bounced flashlight glow under the chin, thin red rim light from the right, dark empty street behind her, premium hand-drawn 2D cinematic horror anime, original mature character design, traditional 2D animation aesthetics, clean controlled dark line art, detailed hand-painted backgrounds, cinematic cel shading, deep atmospheric shadows, grounded Thai architecture, muted blue-gray and dark green palette, restrained emergency red highlights, subtle warm skin tones, dramatic rim lighting, painted atmospheric fog, controlled film grain, layered 2D environments, consistent anatomy, consistent character identity, mature psychological survival horror, high-quality cinematic composition, limited but intentional anime animation, 16:9 framing, no photorealistic skin, no plastic CGI appearance, no childish comedy proportions, no watermark, no random text. STYLE_CODE KHONUDON_SCP_2D_V1.
```
MOTION PROMPT:
```text
Maintain the exact same character identity, face, hairstyle, outfit, props and proportions as the reference image. Restrained realistic anime acting. No facial redesign, no unwanted morphing, no duplicated limbs, no background warping, no new objects.

She holds her breath, then her eyes widen slightly as she hears a voice. Her brows soften and she leans down a very small amount.

Camera: Static.
Duration: 3.0 seconds.
STYLE_CODE KHONUDON_SCP_2D_V1.
```
NEGATIVE PROMPT:
```text
screaming, smile, tears, loose hair, makeup, photorealistic, 3d render, plastic skin, chibi, childish face, comedy deformation, oversaturated colors, extra fingers, extra limbs, duplicated characters, changing face, changing hairstyle, changing clothing, inconsistent anatomy, deformed hands, floating props, incorrect object placement, random letters, watermark, low quality, blurry face, excessive motion blur, camera distortion, unwanted morphing, identity change, uncontrolled flickering, background warping, rubber-like movement, broken perspective.
```

---

## EP01_SC06_SH05: มีนตอบ คนเจ็บหลับตา

| หัวข้อ | รายละเอียด |
|---|---|
| **SCENE** | SC06: เสียงใต้รถ |
| **TIME** | 04:32.5-04:37.5 |
| **TARGET DURATION** | 5.0 วินาที |
| **AUDIO ID** | SC06_V02_002 |
| **SCRIPT** | มีนตอบ คนเจ็บหลับตา |
| **NARRATION** | ไม่มี |
| **DIALOGUE** | มีน: เป็นอะไรไหมคะ? ขยับตัวได้ไหม? |
| **EMOTION** | คนหนึ่งห่วง อีกคนจำได้ |
| **CHARACTER ID** | C02_MEEN, C06_INJURED |
| **COSTUME STATE** | มีน 1 · C06 4 |
| **PROP ID** | P001_FLASHLIGHT, P002_RADIO |
| **PROP POSITION** | ไฟฉายมือขวามีน (ซ้ายภาพ) แขนซ้ายโอบหลังเขา วิทยุอกซ้าย |
| **ENVIRONMENT ID** | ฝั่งทางเท้า มองจากรถไปหากำแพง E003 |
| **CREATURE LEVEL** | L0 |
| **ASSET TYPE** | NEW |
| **REFERENCE ASSET** | C02_TURNAROUND + C06_TURNAROUND + C06_EXPRESSION (หลับตาจำได้) + BG_E003 |
| **SHOT SIZE** | TWO SHOT / MCU |
| **CAMERA ANGLE** | ต่ำกว่าสายตาเล็กน้อย เหมือนมองจากข้างรถ |
| **CAMERA MOVEMENT** | C02 Slow Push-In 4% ไปหาคนเจ็บ ไม่ใช่มีน |
| **COMPOSITION** | มีนซ้าย คนเจ็บขวา กำแพงมืดอยู่หลัง ทั้งคู่หันเข้ากล้อง |
| **CHARACTER POSITION** | มีนอยู่ฝั่งขวาของเขา จึงอยู่ซ้ายภาพ |
| **CHARACTER ACTION** | มีนถาม เขากำเสื้อที่ไหล่เธอ |
| **ACTING BEATS** | ต้น: มีนก้มถามด้วยเสียงพยาบาล · กลาง: คนเจ็บหลับตาแน่นและเบือนหน้า · ท้าย: กล้องไปหยุดที่เขา มีนไม่ทันเห็น |
| **BODY LANGUAGE** | เขาเอนหนีจากรถ เธอโน้มเข้าหารถ |
| **FACE EXPRESSION** | มีนห่วง คนเจ็บเจ็บปวดแบบคนรู้สึกผิด |
| **EYE DIRECTION** | มีนมองลงใต้กล้อง คนเจ็บหลับตา |
| **LIP SYNC** | มี: V02 |
| **LIGHTING** | แดงจากบน แสงไฟฉายสะท้อนพื้นขึ้นหน้า |
| **COLOR** | ผิวอุ่น แดง ดำ |
| **VFX** | V001, V004, V005, V012 |
| **SFX** | EMO_BREATH_02 ของคนเจ็บ สะดุดหนึ่งครั้ง |
| **MUSIC** | MUS_SILENCE_01 |
| **AMBIENCE** | AMB_RAIN_01 |
| **MIX PRIORITY** | V02 > ลมหายใจเขา > ฝน |
| **CUT IN** | T03 |
| **CUT OUT** | T11 |
| **MOTION METHOD** | AI Motion ระดับ 4 |
| **CONTINUITY CHECK** | มีนอยู่ฝั่งขวาของเขาตลอด SC06; ใช้ภาพนี้ครอปใน SH09 |
| **PURPOSE** | เบาะแสสำคัญ: เขารู้จักเสียงนั้น |

IMAGE PROMPT:
```text
medium close two shot facing the camera from slightly below at night in light rain, on the left the same original Thai adult woman paramedic, 26 years old, practical athletic build, oval face, warm light-tan skin, dark brown eyes with subtle tiredness underneath, black hair in a low ponytail, muted red emergency medical jacket, dark gray trousers, black rescue boots, wet hair and jacket, leaning forward and looking down below the camera with concern while speaking, flashlight low in her right hand, black radio clipped on her left chest, her left arm around the man beside her; on the right the same original Thai man, early forties, lean build, gaunt tired face, light stubble, short wet black hair, wet beige long-sleeve work shirt, dark brown trousers, worn gray canvas shoe on the right foot only, left foot bare, leaning on her shoulder, eyes shut tight in painful recognition, face turned away; dark stained wall behind them, red light from above, premium hand-drawn 2D cinematic horror anime, original mature character design, traditional 2D animation aesthetics, clean controlled dark line art, detailed hand-painted backgrounds, cinematic cel shading, deep atmospheric shadows, grounded Thai architecture, muted blue-gray and dark green palette, restrained emergency red highlights, subtle warm skin tones, dramatic rim lighting, painted atmospheric fog, controlled film grain, layered 2D environments, consistent anatomy, consistent character identity, mature psychological survival horror, high-quality cinematic composition, limited but intentional anime animation, 16:9 framing, no photorealistic skin, no plastic CGI appearance, no childish comedy proportions, no watermark, no random text. STYLE_CODE KHONUDON_SCP_2D_V1.
```
MOTION PROMPT:
```text
Maintain the exact same character identity, face, hairstyle, outfit, props and proportions as the reference image. Restrained realistic anime acting. No facial redesign, no unwanted morphing, no duplicated limbs, no background warping, no new objects.

She speaks gently with small natural mouth movement, looking down. The man squeezes his eyes shut and turns his face away while his hand tightens on her shoulder. She does not notice.

Camera: Slow push-in, four percent, drifting toward the man.
Duration: 5.0 seconds.
STYLE_CODE KHONUDON_SCP_2D_V1.
```
NEGATIVE PROMPT:
```text
swapped positions, man's eyes open, both looking at the camera, flashlight in the left hand, merged bodies, creature, photorealistic, 3d render, plastic skin, chibi, childish face, comedy deformation, oversaturated colors, extra fingers, extra limbs, duplicated characters, changing face, changing hairstyle, changing clothing, inconsistent anatomy, deformed hands, floating props, incorrect object placement, random letters, watermark, low quality, blurry face, excessive motion blur, camera distortion, unwanted morphing, identity change, uncontrolled flickering, background warping, rubber-like movement, broken perspective.
```

---

## EP01_SC06_SH06: อย่ามองลงมา

| หัวข้อ | รายละเอียด |
|---|---|
| **SCENE** | SC06: เสียงใต้รถ |
| **TIME** | 04:37.5-04:41.0 |
| **TARGET DURATION** | 3.5 วินาที |
| **AUDIO ID** | SC06_V05_002 |
| **SCRIPT** | อย่ามองลงมา |
| **NARRATION** | ไม่มี |
| **DIALOGUE** | เสียงปริศนา: อย่ามองลงมา |
| **EMOTION** | เย็นเฉียบ |
| **CHARACTER ID** | S01 (เสียง) |
| **COSTUME STATE** | ไม่มี |
| **PROP ID** | P008_AMBULANCE |
| **PROP POSITION** | เหมือน SC01_SH10 |
| **ENVIRONMENT ID** | E004 |
| **CREATURE LEVEL** | L0-L1 |
| **ASSET TYPE** | REUSE |
| **REFERENCE ASSET** | EP01_SC01_SH10 |
| **SHOT SIZE** | ECU ของความมืด |
| **CAMERA ANGLE** | เหมือน SC01_SH10 |
| **CAMERA MOVEMENT** | C20 Locked Frame |
| **COMPOSITION** | เหมือน SC01_SH10 |
| **CHARACTER POSITION** | ไม่มี |
| **CHARACTER ACTION** | ไม่มีอะไรขยับ |
| **ACTING BEATS** | ต้น: ไม่มีอะไร · กลาง: เสียงพูด · ท้าย: ค้างไว้ให้คนดูเผลอเพ่งหา |
| **BODY LANGUAGE** | ไม่มี |
| **FACE EXPRESSION** | ไม่เห็น |
| **EYE DIRECTION** | ไม่มี |
| **LIP SYNC** | ไม่มี |
| **LIGHTING** | แดงจางขอบล่าง |
| **COLOR** | ดำ ยังเห็นเนื้อพื้น |
| **VFX** | V015, V016 |
| **SFX** | HOR_SILENCE_01 |
| **MUSIC** | MUS_SILENCE_01 |
| **AMBIENCE** | ตัดทั้งหมด |
| **MIX PRIORITY** | V05 เท่านั้น เริ่มกลาง แล้วจบชิดหูซ้าย |
| **CUT IN** | T11 |
| **CUT OUT** | T05 |
| **MOTION METHOD** | ใช้ภาพเดิมของ SC01_SH10 (0 เครดิต) |
| **CONTINUITY CHECK** | เสียงใช้ SC01_V05_001 ท่อน #2; รูปมือหายไปจากที่ที่เห็นใน SH03 |
| **PURPOSE** | มันย้ายที่แล้ว คนดูควรรู้ก่อนมีน |

IMAGE PROMPT:
```text
extreme close view into the darkness beneath an ambulance, only wet asphalt texture and a very faint red reflection along the bottom edge are visible, no silhouette, overwhelming empty black space, quiet and still, premium hand-drawn 2D cinematic horror anime, original mature character design, traditional 2D animation aesthetics, clean controlled dark line art, detailed hand-painted backgrounds, cinematic cel shading, deep atmospheric shadows, grounded Thai architecture, muted blue-gray and dark green palette, restrained emergency red highlights, subtle warm skin tones, dramatic rim lighting, painted atmospheric fog, controlled film grain, layered 2D environments, consistent anatomy, consistent character identity, mature psychological survival horror, high-quality cinematic composition, limited but intentional anime animation, 16:9 framing, no photorealistic skin, no plastic CGI appearance, no childish comedy proportions, no watermark, no random text. STYLE_CODE KHONUDON_SCP_2D_V1.
```
MOTION PROMPT:
```text
Maintain the exact same character identity, face, hairstyle, outfit, props and proportions as the reference image. Restrained realistic anime acting. No facial redesign, no unwanted morphing, no duplicated limbs, no background warping, no new objects.

Nothing moves except one faint pulse of red light on the wet ground.

Camera: Locked frame.
Duration: 3.5 seconds.
STYLE_CODE KHONUDON_SCP_2D_V1.
```
NEGATIVE PROMPT:
```text
eyes in the dark, face, hand, creature, pure black frame, photorealistic, 3d render, plastic skin, chibi, childish face, comedy deformation, oversaturated colors, extra fingers, extra limbs, duplicated characters, changing face, changing hairstyle, changing clothing, inconsistent anatomy, deformed hands, floating props, incorrect object placement, random letters, watermark, low quality, blurry face, excessive motion blur, camera distortion, unwanted morphing, identity change, uncontrolled flickering, background warping, rubber-like movement, broken perspective.
```

---

## EP01_SC06_SH07: เสียงอยู่ข้างหู

| หัวข้อ | รายละเอียด |
|---|---|
| **SCENE** | SC06: เสียงใต้รถ |
| **TIME** | 04:41.0-04:49.5 |
| **TARGET DURATION** | 8.5 วินาที |
| **AUDIO ID** | SC06_N01_002 |
| **SCRIPT** | เสียงอยู่ข้างหู |
| **NARRATION** | ผู้บรรยาย: แต่เสียงเมื่อกี้... มันฟังเหมือนอยู่ใต้รถ แล้วก็เหมือนอยู่ข้างหูเธอ... ในเวลาเดียวกัน |
| **DIALOGUE** | ไม่มี |
| **EMOTION** | ไม่เชื่อหูตัวเอง |
| **CHARACTER ID** | C02_MEEN |
| **COSTUME STATE** | STATE 1 |
| **PROP ID** | ไม่มี |
| **PROP POSITION** | ไม่มี |
| **ENVIRONMENT ID** | E001B ข้างรถ |
| **CREATURE LEVEL** | L0 |
| **ASSET TYPE** | REUSE_CROP |
| **REFERENCE ASSET** | EP01_SC01_SH09_KEY |
| **SHOT SIZE** | ECU หูและต้นคอ |
| **CAMERA ANGLE** | เหมือน SC01_SH09 |
| **CAMERA MOVEMENT** | C11 Slow Zoom 5% |
| **COMPOSITION** | หูและกรามอยู่ซ้าย ความมืดหลังคอกินครึ่งภาพ |
| **CHARACTER POSITION** | เหมือน SH04 |
| **CHARACTER ACTION** | นิ่ง ขยับแค่ตา |
| **ACTING BEATS** | ต้น: ปอยผมเปียกแนบแก้ม · กลาง: ปอยผมไหวหนึ่งครั้งทั้งที่ไม่มีลม · ท้าย: ตาเธอเลื่อนไปทางหู แต่ไม่กล้าหัน |
| **BODY LANGUAGE** | ขนต้นคอลุก กล้ามเนื้อคอตึง |
| **FACE EXPRESSION** | แข็งค้าง |
| **EYE DIRECTION** | เลื่อนไปขอบตา |
| **LIP SYNC** | ไม่มี |
| **LIGHTING** | แดงบางตามขอบหู |
| **COLOR** | ผิวอุ่น ดำ แดง |
| **VFX** | V012 เฉพาะลมหายใจของเธอเอง |
| **SFX** | HOR_BREATH_01 เบามาก ชิดหูซ้าย |
| **MUSIC** | MUS_SILENCE_01 |
| **AMBIENCE** | ฝนกลับมาช้า ๆ |
| **MIX PRIORITY** | N01 > HOR_BREATH_01 > ฝน |
| **CUT IN** | T05 |
| **CUT OUT** | T07 Smash Cut เสียงพี่ชัย |
| **MOTION METHOD** | ตัดต่อเอง: ครอป SC01_SH09 + Layer ปอยผม (0 เครดิต) |
| **CONTINUITY CHECK** | ด้านหลังต้องว่างจริง; ต้องสร้าง SC01_SH09 ขนาดใหญ่พอให้ครอป; กล้องกลับไปมุมเดิมโดยไม่เห็นคนเจ็บ |
| **PURPOSE** | ทำให้เห็นว่าเสียงไม่เชื่อฟังตำแหน่ง |

IMAGE PROMPT:
```text
extreme close-up of the ear, jaw and neck of the same original Thai adult woman paramedic, 26 years old, practical athletic build, oval face, warm light-tan skin, dark brown eyes with subtle tiredness underneath, black hair in a low ponytail, muted red emergency medical jacket, dark gray trousers, black rescue boots, wet strands of black hair against her skin, eyes at the edge of the frame glancing sideways, thin red rim light along the ear, deep empty darkness behind her neck filling half of the frame, light rain, premium hand-drawn 2D cinematic horror anime, original mature character design, traditional 2D animation aesthetics, clean controlled dark line art, detailed hand-painted backgrounds, cinematic cel shading, deep atmospheric shadows, grounded Thai architecture, muted blue-gray and dark green palette, restrained emergency red highlights, subtle warm skin tones, dramatic rim lighting, painted atmospheric fog, controlled film grain, layered 2D environments, consistent anatomy, consistent character identity, mature psychological survival horror, high-quality cinematic composition, limited but intentional anime animation, 16:9 framing, no photorealistic skin, no plastic CGI appearance, no childish comedy proportions, no watermark, no random text. STYLE_CODE KHONUDON_SCP_2D_V1.
```
MOTION PROMPT:
```text
Maintain the exact same character identity, face, hairstyle, outfit, props and proportions as the reference image. Restrained realistic anime acting. No facial redesign, no unwanted morphing, no duplicated limbs, no background warping, no new objects.

One wet strand of hair moves once as if touched by a faint breath. Her eyes shift sideways toward her ear. Her head does not turn.

Camera: Slow zoom in, five percent.
Duration: 8.5 seconds.
STYLE_CODE KHONUDON_SCP_2D_V1.
```
NEGATIVE PROMPT:
```text
creature behind her, second face, hand on her neck, mouth near the ear, earrings, photorealistic, 3d render, plastic skin, chibi, childish face, comedy deformation, oversaturated colors, extra fingers, extra limbs, duplicated characters, changing face, changing hairstyle, changing clothing, inconsistent anatomy, deformed hands, floating props, incorrect object placement, random letters, watermark, low quality, blurry face, excessive motion blur, camera distortion, unwanted morphing, identity change, uncontrolled flickering, background warping, rubber-like movement, broken perspective.
```

---

## EP01_SC06_SH08: พี่ชัยตะโกนให้ขึ้นรถ

| หัวข้อ | รายละเอียด |
|---|---|
| **SCENE** | SC06: เสียงใต้รถ |
| **TIME** | 04:49.5-04:51.5 |
| **TARGET DURATION** | 2.0 วินาที |
| **AUDIO ID** | SC06_V09_001 |
| **SCRIPT** | พี่ชัยตะโกนให้ขึ้นรถ |
| **NARRATION** | ไม่มี |
| **DIALOGUE** | พี่ชัย คนขับรถพยาบาล: มีน! ขึ้นรถเดี๋ยวนี้! |
| **EMOTION** | ฉุกเฉิน |
| **CHARACTER ID** | C05_CHAI, C02_MEEN (ไหล่) |
| **COSTUME STATE** | พี่ชัย 0 · มีน 1 |
| **PROP ID** | P008_AMBULANCE |
| **PROP POSITION** | ประตูผู้โดยสารแง้มออกหนึ่งฝ่ามือ มือซ้ายพี่ชัยผลักจากข้างใน |
| **ENVIRONMENT ID** | มองจากทางเท้าผ่านหน้าต่างซ้าย E002 |
| **CREATURE LEVEL** | L0 |
| **ASSET TYPE** | NEW |
| **REFERENCE ASSET** | C05_POSE เอนไปหน้าต่าง + C05_EXPRESSION (ตะโกน) + P008_MASTER (ด้านซ้าย) |
| **SHOT SIZE** | MS |
| **CAMERA ANGLE** | ข้ามไหล่มีน ระดับสายตา |
| **CAMERA MOVEMENT** | C10 Handheld |
| **COMPOSITION** | หน้าพี่ชัยอยู่ในกรอบหน้าต่าง ไหล่มีนมืดขอบขวา ใต้ประตูเป็นแถบดำที่ขอบล่าง |
| **CHARACTER POSITION** | พี่ชัยเอนจากที่นั่งคนขับมาทางเบาะมีน |
| **CHARACTER ACTION** | ผลักประตู ตะโกน ยื่นมือให้ |
| **ACTING BEATS** | ต้น: ประตูแง้มดังปัง · กลาง: เขาเอนตัวข้ามเบาะมาตะโกน · ท้าย: ตาเขาตกลงไปที่พื้นใต้ประตู |
| **BODY LANGUAGE** | ทั้งตัวเหยียดออกมาหาเธอ |
| **FACE EXPRESSION** | กลัวจัด เพราะรู้ว่าอยู่ตรงไหน |
| **EYE DIRECTION** | มีน แล้วลงพื้น |
| **LIP SYNC** | มี: V09 |
| **LIGHTING** | แดงจากบน แสงไฟฉายจากล่าง |
| **COLOR** | แดง ดำ ผิวอุ่น |
| **VFX** | V001, V005 |
| **SFX** | PRP_DOOR_01 กระแทก |
| **MUSIC** | MUS_TENSION_01 เข้า |
| **AMBIENCE** | AMB_RAIN_01 |
| **MIX PRIORITY** | V09 > ประตู > ดนตรี |
| **CUT IN** | T07 |
| **CUT OUT** | T05 |
| **MOTION METHOD** | AI Motion ระดับ 5 |
| **CONTINUITY CHECK** | ประตูผู้โดยสารคือด้านซ้ายของรถ; ครอปหน้าไปใช้ SH10; ประตูแง้มค้างไว้จนจบฉาก |
| **PURPOSE** | ทางรอดเปิดอยู่ตรงหน้า ห่างแค่หนึ่งก้าว |

IMAGE PROMPT:
```text
medium shot from the sidewalk over the dark shoulder of a woman in a wet muted red jacket on the right edge, looking at the left passenger door of a white ambulance van slightly open at night, through the window the same original Thai man, 48 years old, stocky build, round weathered face, short graying black hair, thin mustache, dark navy polo shirt under a muted red safety vest, leaning across the seats toward her, left hand pushing the door from inside, shouting with real fear, red light from above, a band of darkness under the door at the bottom of the frame, premium hand-drawn 2D cinematic horror anime, original mature character design, traditional 2D animation aesthetics, clean controlled dark line art, detailed hand-painted backgrounds, cinematic cel shading, deep atmospheric shadows, grounded Thai architecture, muted blue-gray and dark green palette, restrained emergency red highlights, subtle warm skin tones, dramatic rim lighting, painted atmospheric fog, controlled film grain, layered 2D environments, consistent anatomy, consistent character identity, mature psychological survival horror, high-quality cinematic composition, limited but intentional anime animation, 16:9 framing, no photorealistic skin, no plastic CGI appearance, no childish comedy proportions, no watermark, no random text. STYLE_CODE KHONUDON_SCP_2D_V1.
```
MOTION PROMPT:
```text
Maintain the exact same character identity, face, hairstyle, outfit, props and proportions as the reference image. Restrained realistic anime acting. No facial redesign, no unwanted morphing, no duplicated limbs, no background warping, no new objects.

The door jolts open by a hand's width. He leans across the seat and shouts with natural mouth movement, reaching toward her. At the end his eyes drop to the ground below the door.

Camera: Light handheld movement.
Duration: 2.0 seconds.
STYLE_CODE KHONUDON_SCP_2D_V1.
```
NEGATIVE PROMPT:
```text
creature, hand from below, driver's side door, two drivers, door fully open, broken window, photorealistic, 3d render, plastic skin, chibi, childish face, comedy deformation, oversaturated colors, extra fingers, extra limbs, duplicated characters, changing face, changing hairstyle, changing clothing, inconsistent anatomy, deformed hands, floating props, incorrect object placement, random letters, watermark, low quality, blurry face, excessive motion blur, camera distortion, unwanted morphing, identity change, uncontrolled flickering, background warping, rubber-like movement, broken perspective.
```

---

## EP01_SC06_SH09: แต่ข้างล่างเหมือนมีคน

| หัวข้อ | รายละเอียด |
|---|---|
| **SCENE** | SC06: เสียงใต้รถ |
| **TIME** | 04:51.5-04:54.0 |
| **TARGET DURATION** | 2.5 วินาที |
| **AUDIO ID** | SC06_V02_003 |
| **SCRIPT** | แต่ข้างล่างเหมือนมีคน |
| **NARRATION** | ไม่มี |
| **DIALOGUE** | มีน: แต่ข้างล่างเหมือนมีคน... |
| **EMOTION** | ลังเลเพราะเป็นกู้ชีพ |
| **CHARACTER ID** | C02_MEEN |
| **COSTUME STATE** | STATE 1 |
| **PROP ID** | P001_FLASHLIGHT, P002_RADIO |
| **PROP POSITION** | ไฟฉายมือขวาลดต่ำลงไปทางใต้รถ |
| **ENVIRONMENT ID** | E003 |
| **CREATURE LEVEL** | L0 |
| **ASSET TYPE** | REUSE_CROP |
| **REFERENCE ASSET** | EP01_SC06_SH05_KEY + C02_MOUTH |
| **SHOT SIZE** | CU |
| **CAMERA ANGLE** | เหมือน SH05 |
| **CAMERA MOVEMENT** | C01 Static |
| **COMPOSITION** | ครอปครึ่งซ้ายของ SH05 เห็นมีนคนเดียว มือคนเจ็บที่ไหล่เธออยู่ขอบภาพ |
| **CHARACTER POSITION** | กลางภาพ |
| **CHARACTER ACTION** | มองพี่ชัยแล้วเหลือบลงใต้รถ |
| **ACTING BEATS** | ต้น: เงยมองพี่ชัย · กลาง: เถียงเบา ๆ · ท้าย: ถูกตัดคำ ปากยังค้าง |
| **BODY LANGUAGE** | เท้าขยับไปข้างหน้าครึ่งก้าว |
| **FACE EXPRESSION** | ลังเล |
| **EYE DIRECTION** | ขึ้นระดับหน้าต่างรถ แล้วลง |
| **LIP SYNC** | มี: V02 จบแบบขาดคำ |
| **LIGHTING** | เหมือน SH05 |
| **COLOR** | เหมือน SH05 |
| **VFX** | V001, V005 |
| **SFX** | ไม่มี |
| **MUSIC** | MUS_TENSION_01 |
| **AMBIENCE** | AMB_RAIN_01 |
| **MIX PRIORITY** | V02 > ดนตรี |
| **CUT IN** | T05 |
| **CUT OUT** | T07 ตัดก่อนคำจบ |
| **MOTION METHOD** | ตัดต่อเอง: ครอป SH05 + Mouth Sheet (0 เครดิต) |
| **CONTINUITY CHECK** | มือที่ไหล่คือมือขวาของคนเจ็บ; ตัดภาพซ้อนเสียงพี่ชัยได้ 0.1 วินาที |
| **PURPOSE** | จุดอ่อนของมีนคือหน้าที่ของเธอ |

IMAGE PROMPT:
```text
close-up facing the camera from slightly below at night, the same original Thai adult woman paramedic, 26 years old, practical athletic build, oval face, warm light-tan skin, dark brown eyes with subtle tiredness underneath, black hair in a low ponytail, muted red emergency medical jacket, dark gray trousers, black rescue boots, wet hair and jacket, conflicted worried expression, mouth slightly open mid-sentence, eyes flicking from someone in front of her down toward the ground, a man's hand gripping her shoulder at the right edge, dark stained wall behind her, red light from above, premium hand-drawn 2D cinematic horror anime, original mature character design, traditional 2D animation aesthetics, clean controlled dark line art, detailed hand-painted backgrounds, cinematic cel shading, deep atmospheric shadows, grounded Thai architecture, muted blue-gray and dark green palette, restrained emergency red highlights, subtle warm skin tones, dramatic rim lighting, painted atmospheric fog, controlled film grain, layered 2D environments, consistent anatomy, consistent character identity, mature psychological survival horror, high-quality cinematic composition, limited but intentional anime animation, 16:9 framing, no photorealistic skin, no plastic CGI appearance, no childish comedy proportions, no watermark, no random text. STYLE_CODE KHONUDON_SCP_2D_V1.
```
MOTION PROMPT:
```text
Maintain the exact same character identity, face, hairstyle, outfit, props and proportions as the reference image. Restrained realistic anime acting. No facial redesign, no unwanted morphing, no duplicated limbs, no background warping, no new objects.

She looks up, speaks a short unfinished phrase with small mouth movement, and her eyes drop toward the ground. Her mouth stays slightly open when she is interrupted.

Camera: Static.
Duration: 2.5 seconds.
STYLE_CODE KHONUDON_SCP_2D_V1.
```
NEGATIVE PROMPT:
```text
shouting, looking into the lens, creature, extra hands, photorealistic, 3d render, plastic skin, chibi, childish face, comedy deformation, oversaturated colors, extra fingers, extra limbs, duplicated characters, changing face, changing hairstyle, changing clothing, inconsistent anatomy, deformed hands, floating props, incorrect object placement, random letters, watermark, low quality, blurry face, excessive motion blur, camera distortion, unwanted morphing, identity change, uncontrolled flickering, background warping, rubber-like movement, broken perspective.
```

---

## EP01_SC06_SH10: ไม่มีคนอยู่ข้างล่าง

| หัวข้อ | รายละเอียด |
|---|---|
| **SCENE** | SC06: เสียงใต้รถ |
| **TIME** | 04:54.0-04:57.5 |
| **TARGET DURATION** | 3.5 วินาที |
| **AUDIO ID** | SC06_V09_002 |
| **SCRIPT** | ไม่มีคนอยู่ข้างล่าง |
| **NARRATION** | ไม่มี |
| **DIALOGUE** | พี่ชัย คนขับรถพยาบาล: ไม่มีคนอยู่ข้างล่าง! |
| **EMOTION** | สุดเสียง |
| **CHARACTER ID** | C05_CHAI |
| **COSTUME STATE** | STATE 0 |
| **PROP ID** | ไม่มี |
| **PROP POSITION** | ไม่มี |
| **ENVIRONMENT ID** | E002 ผ่านหน้าต่างซ้าย |
| **CREATURE LEVEL** | L0 |
| **ASSET TYPE** | REUSE_CROP |
| **REFERENCE ASSET** | EP01_SC06_SH08_KEY |
| **SHOT SIZE** | CU |
| **CAMERA ANGLE** | เหมือน SH08 |
| **CAMERA MOVEMENT** | C20 Locked Frame |
| **COMPOSITION** | ครอปหน้าเต็มกรอบหน้าต่าง |
| **CHARACTER POSITION** | เอนข้ามเบาะ |
| **CHARACTER ACTION** | ตะโกนแล้วค้าง |
| **ACTING BEATS** | ต้น: ตะโกนสุดเสียง · กลาง: เสียงแตก · ท้าย: เงียบ ปากยังเปิด ตาเลื่อนลงไปที่พื้น |
| **BODY LANGUAGE** | มือที่ยื่นมาชะงัก |
| **FACE EXPRESSION** | สยอง |
| **EYE DIRECTION** | มีน แล้วลงพื้นหน้าเท้าเธอ |
| **LIP SYNC** | มี: V09 |
| **LIGHTING** | แดงเต็มหน้าหนึ่งจังหวะ แล้วมืดลงครึ่งหนึ่ง |
| **COLOR** | แดง ดำ |
| **VFX** | V001, V005 |
| **SFX** | ไม่มี |
| **MUSIC** | ตัด MUS_TENSION_01 ทันทีที่คำจบ |
| **AMBIENCE** | เงียบ 1.5 วินาที |
| **MIX PRIORITY** | V09 > ความเงียบ |
| **CUT IN** | T07 |
| **CUT OUT** | T12 |
| **MOTION METHOD** | ตัดต่อเอง: ครอปช่วงท้ายคลิป SH08 + Mouth Sheet (0 เครดิต) |
| **CONTINUITY CHECK** | ภาพสุดท้ายของพี่ชัยในตอนนี้ ห้ามใช้ภาพใหม่ของเขาหลังช็อตนี้ |
| **PURPOSE** | บอกความจริงด้วยคำเดียวกับที่มีนใช้ และส่งสายตาไปที่มือ |

IMAGE PROMPT:
```text
close-up through the left passenger window of an ambulance cab at night, the same original Thai man, 48 years old, stocky build, round weathered face, short graying black hair, thin mustache, dark navy polo shirt under a muted red safety vest, leaning toward the camera side, shouting with raw fear, eyes wide and dropping toward the ground, wet window frame in the foreground, strong red light on his face from above, premium hand-drawn 2D cinematic horror anime, original mature character design, traditional 2D animation aesthetics, clean controlled dark line art, detailed hand-painted backgrounds, cinematic cel shading, deep atmospheric shadows, grounded Thai architecture, muted blue-gray and dark green palette, restrained emergency red highlights, subtle warm skin tones, dramatic rim lighting, painted atmospheric fog, controlled film grain, layered 2D environments, consistent anatomy, consistent character identity, mature psychological survival horror, high-quality cinematic composition, limited but intentional anime animation, 16:9 framing, no photorealistic skin, no plastic CGI appearance, no childish comedy proportions, no watermark, no random text. STYLE_CODE KHONUDON_SCP_2D_V1.
```
MOTION PROMPT:
```text
Maintain the exact same character identity, face, hairstyle, outfit, props and proportions as the reference image. Restrained realistic anime acting. No facial redesign, no unwanted morphing, no duplicated limbs, no background warping, no new objects.

He shouts one short sentence, then freezes with his mouth still open. His eyes move slowly down toward the ground.

Camera: Locked frame.
Duration: 3.5 seconds.
STYLE_CODE KHONUDON_SCP_2D_V1.
```
NEGATIVE PROMPT:
```text
cartoonish scream, looking into the lens, creature, blood, photorealistic, 3d render, plastic skin, chibi, childish face, comedy deformation, oversaturated colors, extra fingers, extra limbs, duplicated characters, changing face, changing hairstyle, changing clothing, inconsistent anatomy, deformed hands, floating props, incorrect object placement, random letters, watermark, low quality, blurry face, excessive motion blur, camera distortion, unwanted morphing, identity change, uncontrolled flickering, background warping, rubber-like movement, broken perspective.
```

---

## EP01_SC06_SH11: มือยื่นออกมาจากเงา

| หัวข้อ | รายละเอียด |
|---|---|
| **SCENE** | SC06: เสียงใต้รถ |
| **TIME** | 04:57.5-05:02.5 |
| **TARGET DURATION** | 5.0 วินาที |
| **AUDIO ID** | SC06_N01_003#1 |
| **SCRIPT** | มือยื่นออกมาจากเงา |
| **NARRATION** | ผู้บรรยาย: แล้วเธอก็เห็นมือข้างหนึ่ง ค่อย ๆ ยื่นออกมาจากเงา |
| **DIALOGUE** | ไม่มี |
| **EMOTION** | ช็อกแบบเงียบ |
| **CHARACTER ID** | S01 (มือ), C02_MEEN (รองเท้า) |
| **COSTUME STATE** | มีน 1 |
| **PROP ID** | P008_AMBULANCE, P001_FLASHLIGHT |
| **PROP POSITION** | ขอบประตูที่แง้มอยู่ซ้ายบน วงแสงไฟฉายสั่นบนพื้น |
| **ENVIRONMENT ID** | E004 มองจากฝั่งทางเท้า |
| **CREATURE LEVEL** | L2 |
| **ASSET TYPE** | NEW |
| **REFERENCE ASSET** | S01_PARTIAL_HAND + EP01_SC06_SH02_KEY + P008_MASTER (ด้านซ้าย) |
| **SHOT SIZE** | Low Ground CU |
| **CAMERA ANGLE** | ติดพื้น ด้านข้าง เหมือน SH02 |
| **CAMERA MOVEMENT** | C20 Locked Frame |
| **COMPOSITION** | มือออกจากดำทางซ้ายเข้าหาแสงกลางภาพ รองเท้ามีนอยู่ขวา ล้อหลังเบลอไกลให้เทียบขนาด |
| **CHARACTER POSITION** | รองเท้ามีนห่างปลายนิ้วหนึ่งฝ่ามือ |
| **CHARACTER ACTION** | มือเคลื่อนช้า แล้วหยุดนานเกินคาด |
| **ACTING BEATS** | ต้น: ปลายนิ้วเดียวแตะขอบแสง หยุด 1 วินาที · กลาง: นิ้วที่เหลือตามมาทีละนิ้ว ไม่รีบ · ท้าย: ฝ่ามือวางราบระหว่างรองเท้ามีนกับประตู แล้วนิ่งสนิท |
| **BODY LANGUAGE** | ข้อนิ้วงอเกินหนึ่งข้อ น้ำหนักกดลงพื้นจริง |
| **FACE EXPRESSION** | ไม่เห็น |
| **EYE DIRECTION** | ไม่มี |
| **LIP SYNC** | ไม่มี |
| **LIGHTING** | ไฟฉายเหลืองอ่อนแตะแค่นิ้ว แขนยังอยู่ในดำ แดงกะพริบ |
| **COLOR** | ดำถ่าน เหลืองอ่อน แดง |
| **VFX** | V001, V004, V007, V017 |
| **SFX** | เล็บแตะน้ำห้าครั้งไม่พร้อมกัน |
| **MUSIC** | MUS_SILENCE_01 |
| **AMBIENCE** | ตัดฝนเหลือ 20% |
| **MIX PRIORITY** | N01 > ปลายนิ้ว > ความเงียบ |
| **CUT IN** | T12 |
| **CUT OUT** | T01 |
| **MOTION METHOD** | AI Motion ระดับ 6 ช็อตเปิดเผยหลักของครึ่งแรก สร้างเผื่อเลือก 3 รอบ |
| **CONTINUITY CHECK** | ห้านิ้ว แต่มีข้อเกินหนึ่งข้อ; มืออยู่ระหว่างมีนกับประตู ปิดทางขึ้นรถ; ห้ามเห็นเกินท่อนแขนล่าง |
| **PURPOSE** | เปิดเผยระดับ 2 และปิดทางหนีด้วยรถ |

IMAGE PROMPT:
```text
ground-level side view beside the left side of a white ambulance van at night, an abnormally long charcoal-black hand with subtle uneven pale markings and very long thin fingers, each with one extra joint, resting flat on wet asphalt just outside the darkness beneath the vehicle, only the fingers lit by a pale trembling flashlight circle, forearm disappearing into black shadow on the left, a woman's black rescue boot on the right a palm's width away, blurred rear tire far behind for scale, soft red reflections, premium hand-drawn 2D cinematic horror anime, original mature character design, traditional 2D animation aesthetics, clean controlled dark line art, detailed hand-painted backgrounds, cinematic cel shading, deep atmospheric shadows, grounded Thai architecture, muted blue-gray and dark green palette, restrained emergency red highlights, subtle warm skin tones, dramatic rim lighting, painted atmospheric fog, controlled film grain, layered 2D environments, consistent anatomy, consistent character identity, mature psychological survival horror, high-quality cinematic composition, limited but intentional anime animation, 16:9 framing, no photorealistic skin, no plastic CGI appearance, no childish comedy proportions, no watermark, no random text. STYLE_CODE KHONUDON_SCP_2D_V1.
```
MOTION PROMPT:
```text
Maintain the exact same character identity, face, hairstyle, outfit, props and proportions as the reference image. Restrained realistic anime acting. No facial redesign, no unwanted morphing, no duplicated limbs, no background warping, no new objects.

One fingertip slides slowly out of the darkness into the light and stops. The other fingers follow one by one, unhurried. The palm settles flat on the wet ground and becomes completely still. The boot does not move.

Camera: Locked frame.
Duration: 5.0 seconds.
STYLE_CODE KHONUDON_SCP_2D_V1.
```
NEGATIVE PROMPT:
```text
fast grabbing, claws, second hand, creature face, arm fully lit, gore, human skin color, fingers merging, six fingers, photorealistic, 3d render, plastic skin, chibi, childish face, comedy deformation, oversaturated colors, extra fingers, extra limbs, duplicated characters, changing face, changing hairstyle, changing clothing, inconsistent anatomy, deformed hands, floating props, incorrect object placement, random letters, watermark, low quality, blurry face, excessive motion blur, camera distortion, unwanted morphing, identity change, uncontrolled flickering, background warping, rubber-like movement, broken perspective.
```

---

## EP01_SC06_SH12: ยาวเกินกว่าจะเป็นมือคน

| หัวข้อ | รายละเอียด |
|---|---|
| **SCENE** | SC06: เสียงใต้รถ |
| **TIME** | 05:02.5-05:06.5 |
| **TARGET DURATION** | 4.0 วินาที |
| **AUDIO ID** | SC06_N01_003#2 |
| **SCRIPT** | ยาวเกินกว่าจะเป็นมือคน |
| **NARRATION** | ผู้บรรยาย: ยาว... เกินกว่าจะเป็นมือคน |
| **DIALOGUE** | ไม่มี |
| **EMOTION** | สมองปฏิเสธสิ่งที่เห็น |
| **CHARACTER ID** | S01 (มือและแขนท่อนล่าง), C02_MEEN (รองเท้า) |
| **COSTUME STATE** | มีน 1 |
| **PROP ID** | P008_AMBULANCE, P001_FLASHLIGHT |
| **PROP POSITION** | วงแสงไฟฉายตามมือที่ยังยาวออกมา |
| **ENVIRONMENT ID** | พื้นข้างรถฝั่งทางเท้า |
| **CREATURE LEVEL** | L2 |
| **ASSET TYPE** | NEW |
| **REFERENCE ASSET** | EP01_SC06_SH11_KEY + S01_PARTIAL_HAND |
| **SHOT SIZE** | Overhead CU |
| **CAMERA ANGLE** | C19 Overhead จากสายตามีน |
| **CAMERA MOVEMENT** | C03 Pull-Back 6% |
| **COMPOSITION** | มือเทียบกับรองเท้าในภาพเดียว นิ้วยาวกว่ารองเท้า แขนทอดเข้าไปในดำด้านบน |
| **CHARACTER POSITION** | รองเท้ามีนอยู่ขอบล่าง หันปลายขึ้น |
| **CHARACTER ACTION** | แขนเลื่อนออกมาอีกหนึ่งช่วง |
| **ACTING BEATS** | ต้น: เห็นแค่มือ · กลาง: กล้องถอย แขนยังไม่จบ · ท้าย: ปลายนิ้วขยับหนึ่งนิ้วไปทางรองเท้า มีนถอยพรวด |
| **BODY LANGUAGE** | เคลื่อนสั้นแล้วหยุด |
| **FACE EXPRESSION** | ไม่เห็น |
| **EYE DIRECTION** | POV มีน |
| **LIP SYNC** | ไม่มี |
| **LIGHTING** | วงไฟฉายสั่น ขอบมืด |
| **COLOR** | ดำถ่าน เหลืองอ่อน แดงบาง |
| **VFX** | V001, V004, C16 สั่นเบาตอนถอย |
| **SFX** | HOR_SCRAPE_01 สั้น แล้ว FOL_STEP_02 ถอยหนึ่งก้าว |
| **MUSIC** | TRN_RISER_01 สั้น แล้วตัด |
| **AMBIENCE** | ฝนพุ่งกลับมาเต็มตอนมีนถอย |
| **MIX PRIORITY** | N01 > HOR_SCRAPE_01 > ฝน |
| **CUT IN** | T01 |
| **CUT OUT** | T06 ตัดกลางจังหวะถอย เข้า SC07 |
| **MOTION METHOD** | ตัดต่อเอง: Layer แขนเลื่อนออก + Layer นิ้ว 1 ข้อ (0 เครดิตวิดีโอ) |
| **CONTINUITY CHECK** | แขนเห็นไม่ถึงข้อศอก; ความยาวนิ้วต้องตรงกับรอยช้ำบนข้อเท้าใน SC07; ไฟฉายยังอยู่มือขวา |
| **PURPOSE** | ใช้ขนาดเทียบเป็นความกลัว แทน Jump Scare |

IMAGE PROMPT:
```text
overhead view from a standing person's point of view looking down at wet asphalt at night, an abnormally long charcoal-black hand and thin forearm with subtle uneven pale markings extending from the black edge under a white ambulance van at the top of the frame, fingers with one extra joint each, visibly longer than the woman's black rescue boot at the bottom edge of the frame, trembling pale flashlight circle, faint red reflections, rain, premium hand-drawn 2D cinematic horror anime, original mature character design, traditional 2D animation aesthetics, clean controlled dark line art, detailed hand-painted backgrounds, cinematic cel shading, deep atmospheric shadows, grounded Thai architecture, muted blue-gray and dark green palette, restrained emergency red highlights, subtle warm skin tones, dramatic rim lighting, painted atmospheric fog, controlled film grain, layered 2D environments, consistent anatomy, consistent character identity, mature psychological survival horror, high-quality cinematic composition, limited but intentional anime animation, 16:9 framing, no photorealistic skin, no plastic CGI appearance, no childish comedy proportions, no watermark, no random text. STYLE_CODE KHONUDON_SCP_2D_V1.
```
MOTION PROMPT:
```text
Maintain the exact same character identity, face, hairstyle, outfit, props and proportions as the reference image. Restrained realistic anime acting. No facial redesign, no unwanted morphing, no duplicated limbs, no background warping, no new objects.

The forearm slides a little further out of the darkness and stops. One finger lifts and moves slightly toward the boot. The boot suddenly steps back out of frame.

Camera: Slow pull-back, six percent, with one small shake at the end.
Duration: 4.0 seconds.
STYLE_CODE KHONUDON_SCP_2D_V1.
```
NEGATIVE PROMPT:
```text
full creature, elbow and shoulder visible, face, hand grabbing the boot, gore, claws, second hand, photorealistic, 3d render, plastic skin, chibi, childish face, comedy deformation, oversaturated colors, extra fingers, extra limbs, duplicated characters, changing face, changing hairstyle, changing clothing, inconsistent anatomy, deformed hands, floating props, incorrect object placement, random letters, watermark, low quality, blurry face, excessive motion blur, camera distortion, unwanted morphing, identity change, uncontrolled flickering, background warping, rubber-like movement, broken perspective.
```
