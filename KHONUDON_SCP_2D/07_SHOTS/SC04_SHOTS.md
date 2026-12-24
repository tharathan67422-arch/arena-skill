<!-- สร้างโดย tools/build.py: แก้ที่ tools/ep01_voice.py หรือ tools/ep01_shots.py แล้วรันใหม่ -->
# SC04: ผู้บาดเจ็บ: Shot-by-Shot

9 ช็อต · 40.5 วินาที · **ทุกเวลาเป็นค่าประเมินจากจำนวนตัวอักษร ยังไม่มีเสียงจริง**

- ภาพ AI ใหม่ 6 · ช็อตที่ใช้ภาพเดิม 3 · กราฟิกตัวอักษร 0
- ช็อตที่ใช้ AI Motion 2 · ช็อตที่ขยับในโปรแกรมตัดต่อ 7
- ถ้าเครื่องมือวิดีโอให้ความยาวตายตัว ให้สร้างยาวกว่าเป้าแล้วตัดออก ห้ามยืดภาพ
- ช็อตที่ใช้ภาพเดิมมี IMAGE PROMPT ไว้สำรองเท่านั้น ลองใช้ภาพเดิมก่อน

---

## EP01_SC04_SH01: แสงไฟฉายเจอคนเจ็บ

| หัวข้อ | รายละเอียด |
|---|---|
| **SCENE** | SC04: ผู้บาดเจ็บ |
| **TIME** | 02:49.5-02:56.0 |
| **TARGET DURATION** | 6.5 วินาที |
| **AUDIO ID** | SC04_N01_001#1 |
| **SCRIPT** | แสงไฟฉายเจอคนเจ็บ |
| **NARRATION** | ผู้บรรยาย: หลังรถคันนั้น มีผู้ชายคนหนึ่งนั่งพิงกำแพงอยู่ เสื้อเปียกทั้งตัว แต่ยังหายใจ |
| **DIALOGUE** | ไม่มี |
| **EMOTION** | ตกใจแล้วตั้งสติ |
| **CHARACTER ID** | C02_MEEN (ด้านหลัง), C06_INJURED |
| **COSTUME STATE** | มีน 1 เปียก · C06 STATE 4 เปียก |
| **PROP ID** | P001_FLASHLIGHT, P002_RADIO, P004_MEDKIT, P027_WRECK |
| **PROP POSITION** | ไฟฉายมือขวามีน สายกระเป๋าพาดหลังจากไหล่ขวาลงสะโพกซ้าย ท้ายรถเก๋งแตะขอบขวาภาพ |
| **ENVIRONMENT ID** | E003: หลังรถเก๋งร้าง 22:46 น. |
| **CREATURE LEVEL** | L0 |
| **ASSET TYPE** | NEW |
| **REFERENCE ASSET** | C06_TURNAROUND + C02_TURNAROUND + BG_E003 |
| **SHOT SIZE** | OTS / WS |
| **CAMERA ANGLE** | ข้ามไหล่ขวามีน ระดับสายตา |
| **CAMERA MOVEMENT** | C14 Reveal ตามลำแสง |
| **COMPOSITION** | ไหล่มีนมืดเป็นกรอบขวา เสาไฟแบ่งภาพ คนเจ็บอยู่หนึ่งในสามซ้ายในวงแสง |
| **CHARACTER POSITION** | มีนขวาภาพ คนเจ็บนั่งพิงกำแพงกลางซ้าย |
| **CHARACTER ACTION** | มีนชะงักหนึ่งจังหวะแล้วก้าวเข้าไป คนเจ็บหายใจตื้น |
| **ACTING BEATS** | ต้น: แสงแตะเสาไฟ · กลาง: แสงเลื่อนพ้นเสา เจอเท้าเปล่าก่อน · ท้าย: แสงขึ้นถึงหน้า เขาไม่หลบแสงและไม่มองเธอ |
| **BODY LANGUAGE** | มีนลดไฟฉายลงไม่ให้แยงตาเขา คนเจ็บกอดตัวเอง ขาซ้ายเหยียด |
| **FACE EXPRESSION** | คนเจ็บซีด เหม่อ |
| **EYE DIRECTION** | คนเจ็บมองพื้นไปซ้ายภาพ |
| **LIP SYNC** | ไม่มี |
| **LIGHTING** | วงแสงไฟฉายขาวเหลือง แดงกะพริบมาจากซ้าย |
| **COLOR** | น้ำเงินเทา เบจหม่น แดงบาง |
| **VFX** | V001, V004, V005 |
| **SFX** | FOL_STEP_01 สองก้าวแล้วหยุด, EMO_BREATH_02 ของคนเจ็บ |
| **MUSIC** | MUS_SILENCE_01 |
| **AMBIENCE** | AMB_RAIN_01 + เครื่องยนต์รถพยาบาลเดินเบาจากซ้าย |
| **MIX PRIORITY** | N01 > ลมหายใจ > เครื่องยนต์ |
| **CUT IN** | T06 ต่อจังหวะหันของมีนใน SC03_SH10 |
| **CUT OUT** | T01 |
| **MOTION METHOD** | ตัดต่อเอง: Mask ลำแสง 3 ตำแหน่ง + Layer ไหล่มีน (0 เครดิตวิดีโอ) |
| **CONTINUITY CHECK** | เท้าเปล่าคือข้าง **ซ้าย** ตรงกับรองเท้าใน SC03_SH08; เสาไฟอยู่ระหว่างกล้องกับเขา; ไฟถนนยังติด |
| **PURPOSE** | เฉลยเงาใน SC03_SH06 และพบคนที่ต้องช่วย |

IMAGE PROMPT:
```text
over-the-shoulder view at night in light rain, dark back of the same Thai woman paramedic with a low ponytail and a muted red jacket on the right edge of the frame, flashlight in her right hand, its pale yellow beam passing a thick concrete utility pole and revealing the same original Thai man, early forties, lean build, gaunt tired face, light stubble, short wet black hair, wet beige long-sleeve work shirt, dark brown trousers, worn gray canvas shoe on the right foot only, left foot bare, sitting against a bare stained wall on the left third, left leg stretched out, arms wrapped around himself, staring at the ground toward the left side of the frame, rear corner of a dull blue sedan on the right edge, premium hand-drawn 2D cinematic horror anime, original mature character design, traditional 2D animation aesthetics, clean controlled dark line art, detailed hand-painted backgrounds, cinematic cel shading, deep atmospheric shadows, grounded Thai architecture, muted blue-gray and dark green palette, restrained emergency red highlights, subtle warm skin tones, dramatic rim lighting, painted atmospheric fog, controlled film grain, layered 2D environments, consistent anatomy, consistent character identity, mature psychological survival horror, high-quality cinematic composition, limited but intentional anime animation, 16:9 framing, no photorealistic skin, no plastic CGI appearance, no childish comedy proportions, no watermark, no random text. STYLE_CODE KHONUDON_SCP_2D_V1.
```
MOTION PROMPT:
```text
Maintain the exact same character identity, face, hairstyle, outfit, props and proportions as the reference image. Restrained realistic anime acting. No facial redesign, no unwanted morphing, no duplicated limbs, no background warping, no new objects.

The flashlight beam slides past the pole, touches his bare left foot first, then rises to his face. She lowers the beam slightly and stops. He breathes shallowly and does not look at the light.

Camera: Slow reveal following the flashlight beam.
Duration: 6.5 seconds.
STYLE_CODE KHONUDON_SCP_2D_V1.
```
NEGATIVE PROMPT:
```text
open wound, blood, man looking at the camera, both shoes on, right foot bare, creature, photorealistic, 3d render, plastic skin, chibi, childish face, comedy deformation, oversaturated colors, extra fingers, extra limbs, duplicated characters, changing face, changing hairstyle, changing clothing, inconsistent anatomy, deformed hands, floating props, incorrect object placement, random letters, watermark, low quality, blurry face, excessive motion blur, camera distortion, unwanted morphing, identity change, uncontrolled flickering, background warping, rubber-like movement, broken perspective.
```

---

## EP01_SC04_SH02: เขาไม่ได้มองมีน

| หัวข้อ | รายละเอียด |
|---|---|
| **SCENE** | SC04: ผู้บาดเจ็บ |
| **TIME** | 02:56.0-03:02.5 |
| **TARGET DURATION** | 6.5 วินาที |
| **AUDIO ID** | SC04_N01_001#2 |
| **SCRIPT** | เขาไม่ได้มองมีน |
| **NARRATION** | ผู้บรรยาย: สายตาเขาไม่ได้มองมีนเลย เขามองไปที่พื้น... ใต้รถพยาบาล |
| **DIALOGUE** | ไม่มี |
| **EMOTION** | หวาดระแวง |
| **CHARACTER ID** | C06_INJURED |
| **COSTUME STATE** | STATE 4 เปียก |
| **PROP ID** | ไม่มี |
| **PROP POSITION** | ไม่มี |
| **ENVIRONMENT ID** | E003 |
| **CREATURE LEVEL** | L0 |
| **ASSET TYPE** | NEW |
| **REFERENCE ASSET** | C06_TURNAROUND + C06_EXPRESSION (กลัว) |
| **SHOT SIZE** | CU |
| **CAMERA ANGLE** | ระดับสายตา ด้านหน้า 3/4 |
| **CAMERA MOVEMENT** | C02 Slow Push-In 5% |
| **COMPOSITION** | หน้าอยู่หนึ่งในสามขวา ที่ว่างด้านซ้ายคือทิศที่เขามอง |
| **CHARACTER POSITION** | พิงกำแพง หันหน้าไปซ้ายภาพ |
| **CHARACTER ACTION** | จ้องต่ำไปทางซ้าย กรามเกร็ง |
| **ACTING BEATS** | ต้น: ตานิ่ง · กลาง: แดงกะพริบผ่านหน้า เขาไม่กะพริบตา · ท้าย: ริมฝีปากขยับเหมือนนับจังหวะเครื่องยนต์ |
| **BODY LANGUAGE** | ไม่ขยับ ยกเว้นลมหายใจ |
| **FACE EXPRESSION** | กลัวจนนิ่ง |
| **EYE DIRECTION** | ลงซ้าย ไปใต้รถพยาบาล |
| **LIP SYNC** | ไม่มีเสียง ปากขยับนิดเดียว |
| **LIGHTING** | ครึ่งหน้าขวาอยู่ในเงา แดงกะพริบจากซ้าย |
| **COLOR** | ผิวซีด น้ำเงินเทา แดง |
| **VFX** | V001, V005, V012 |
| **SFX** | EMO_SWALLOW_01 |
| **MUSIC** | MUS_DRONE_01 เข้าเบามากที่คำว่า ใต้รถพยาบาล |
| **AMBIENCE** | เครื่องยนต์เดินเบาชัดขึ้นทีละนิด |
| **MIX PRIORITY** | N01 > เครื่องยนต์ > กลืนน้ำลาย |
| **CUT IN** | T01 |
| **CUT OUT** | T05 |
| **MOTION METHOD** | ภาพนิ่ง + Mask แสงแดง (0 เครดิตวิดีโอ) |
| **CONTINUITY CHECK** | รถพยาบาลอยู่ซ้ายภาพเสมอเมื่อมองจากฝั่งถนน; ใช้ภาพนี้ซ้ำใน SH04 |
| **PURPOSE** | ปฏิกิริยามาก่อนอันตราย คนดูรู้ว่าควรกลัวตรงไหน |

IMAGE PROMPT:
```text
close-up of the same original Thai man, early forties, lean build, gaunt tired face, light stubble, short wet black hair, wet beige long-sleeve work shirt, dark brown trousers, worn gray canvas shoe on the right foot only, left foot bare, face on the right third of the frame turned toward the left, half in shadow, eyes fixed low on something beyond the left edge of the frame, tense jaw, rain on his skin, faint red light pulsing on the left side of his face, bare stained wall behind him, large dark empty space on the left, premium hand-drawn 2D cinematic horror anime, original mature character design, traditional 2D animation aesthetics, clean controlled dark line art, detailed hand-painted backgrounds, cinematic cel shading, deep atmospheric shadows, grounded Thai architecture, muted blue-gray and dark green palette, restrained emergency red highlights, subtle warm skin tones, dramatic rim lighting, painted atmospheric fog, controlled film grain, layered 2D environments, consistent anatomy, consistent character identity, mature psychological survival horror, high-quality cinematic composition, limited but intentional anime animation, 16:9 framing, no photorealistic skin, no plastic CGI appearance, no childish comedy proportions, no watermark, no random text. STYLE_CODE KHONUDON_SCP_2D_V1.
```
MOTION PROMPT:
```text
Maintain the exact same character identity, face, hairstyle, outfit, props and proportions as the reference image. Restrained realistic anime acting. No facial redesign, no unwanted morphing, no duplicated limbs, no background warping, no new objects.

His eyes stay fixed and do not blink. Red light passes over his face once. His lips move almost imperceptibly without sound. Shallow breathing.

Camera: Slow push-in, five percent.
Duration: 6.5 seconds.
STYLE_CODE KHONUDON_SCP_2D_V1.
```
NEGATIVE PROMPT:
```text
looking at the camera, crying, screaming, creature reflection in the eyes, glasses, photorealistic, 3d render, plastic skin, chibi, childish face, comedy deformation, oversaturated colors, extra fingers, extra limbs, duplicated characters, changing face, changing hairstyle, changing clothing, inconsistent anatomy, deformed hands, floating props, incorrect object placement, random letters, watermark, low quality, blurry face, excessive motion blur, camera distortion, unwanted morphing, identity change, uncontrolled flickering, background warping, rubber-like movement, broken perspective.
```

---

## EP01_SC04_SH03: มีนคุกเข่าดูอาการ

| หัวข้อ | รายละเอียด |
|---|---|
| **SCENE** | SC04: ผู้บาดเจ็บ |
| **TIME** | 03:02.5-03:08.5 |
| **TARGET DURATION** | 6.0 วินาที |
| **AUDIO ID** | SC04_V02_001 |
| **SCRIPT** | มีนคุกเข่าดูอาการ |
| **NARRATION** | ไม่มี |
| **DIALOGUE** | มีน: คุณคะ ได้ยินไหมคะ? ฉันเป็นเจ้าหน้าที่กู้ชีพ เจ็บตรงไหนหรือเปล่า? |
| **EMOTION** | สงบแบบมืออาชีพ |
| **CHARACTER ID** | C02_MEEN, C06_INJURED |
| **COSTUME STATE** | มีน 1 + เข่าเริ่มเปื้อน · C06 4 |
| **PROP ID** | P001_FLASHLIGHT, P002_RADIO, P004_MEDKIT, P008_AMBULANCE |
| **PROP POSITION** | ไฟฉายมือขวาชี้ลงพื้น มือซ้ายจับชีพจรข้อมือขวาของเขา วิทยุอกซ้าย กระเป๋าสะโพกซ้าย |
| **ENVIRONMENT ID** | E003 เห็นหน้ารถพยาบาลเบลอด้านซ้าย |
| **CREATURE LEVEL** | L0 |
| **ASSET TYPE** | NEW |
| **REFERENCE ASSET** | C02_TURNAROUND + C06_TURNAROUND + BG_E003 + P008_MASTER |
| **SHOT SIZE** | TWO SHOT / MS |
| **CAMERA ANGLE** | ระดับสายตาคนนั่ง จากฝั่งถนน |
| **CAMERA MOVEMENT** | C01 Static |
| **COMPOSITION** | มีนซ้าย คนเจ็บขวา ใต้รถพยาบาลเป็นแถบดำอยู่หลังไหล่มีน อ่านออกแต่ไม่เน้น |
| **CHARACTER POSITION** | มีนหันหลังให้รถพยาบาล เพราะด้านขวาติดท้ายรถเก๋ง |
| **CHARACTER ACTION** | คุกเข่า จับชีพจร ถาม |
| **ACTING BEATS** | ต้น: มีนย่อเข่าลง · กลาง: จับชีพจรพร้อมถาม · ท้าย: สังเกตว่าเขามองผ่านไหล่เธอ ไม่ได้มองเธอ |
| **BODY LANGUAGE** | โน้มเข้าหา ลดระดับตาให้เท่าคนเจ็บ |
| **FACE EXPRESSION** | มีนนิ่ง อ่อนโยน คนเจ็บเหม่อ |
| **EYE DIRECTION** | มีนมองหน้าเขา เขามองผ่านไหล่เธอไปซ้ายภาพ |
| **LIP SYNC** | มี: V02 |
| **LIGHTING** | ไฟฉายสะท้อนพื้นขึ้นหาหน้าทั้งคู่ แดงจากหลังมีน |
| **COLOR** | ผิวอุ่น น้ำเงินเทา แดง Rim |
| **VFX** | V001, V004, V005, V010 |
| **SFX** | เข่าแตะน้ำ (FOL_CROUCH_01), FOL_CLOTH_01 |
| **MUSIC** | ตัด MUS_DRONE_01 |
| **AMBIENCE** | AMB_RAIN_01 + เครื่องยนต์ |
| **MIX PRIORITY** | V02 > ผ้า > เครื่องยนต์ |
| **CUT IN** | T05 |
| **CUT OUT** | T05 |
| **MOTION METHOD** | AI Motion ระดับ 4 หรือ Mouth Sheet มีน + Layer แขน |
| **CONTINUITY CHECK** | ห้ามมีอะไรใต้รถในภาพนี้; มีนหันหลังให้อันตรายไปจนถึง SH06; เข่าขวาเปื้อนตั้งแต่ตรงนี้ |
| **PURPOSE** | มีนทำหน้าที่ของเธอ ส่วนคนดูเห็นสิ่งที่เธอหันหลังให้ |

IMAGE PROMPT:
```text
medium two shot at a seated person's eye level on a wet Bangkok sidewalk at night, on the left the same original Thai adult woman paramedic, 26 years old, practical athletic build, oval face, warm light-tan skin, dark brown eyes with subtle tiredness underneath, black hair in a low ponytail, muted red emergency medical jacket, dark gray trousers, black rescue boots, wet hair and jacket, kneeling and facing right, flashlight in her right hand pointed at the ground, her left hand checking the pulse on the man's right wrist, black radio clipped on her left chest, muted red medical pouch at her left hip; on the right the same original Thai man, early forties, lean build, gaunt tired face, light stubble, short wet black hair, wet beige long-sleeve work shirt, dark brown trousers, worn gray canvas shoe on the right foot only, left foot bare, sitting against a bare wall and staring past her shoulder toward the left; behind her the blurred front of a white ambulance van with a red beacon and a band of darkness beneath it, premium hand-drawn 2D cinematic horror anime, original mature character design, traditional 2D animation aesthetics, clean controlled dark line art, detailed hand-painted backgrounds, cinematic cel shading, deep atmospheric shadows, grounded Thai architecture, muted blue-gray and dark green palette, restrained emergency red highlights, subtle warm skin tones, dramatic rim lighting, painted atmospheric fog, controlled film grain, layered 2D environments, consistent anatomy, consistent character identity, mature psychological survival horror, high-quality cinematic composition, limited but intentional anime animation, 16:9 framing, no photorealistic skin, no plastic CGI appearance, no childish comedy proportions, no watermark, no random text. STYLE_CODE KHONUDON_SCP_2D_V1.
```
MOTION PROMPT:
```text
Maintain the exact same character identity, face, hairstyle, outfit, props and proportions as the reference image. Restrained realistic anime acting. No facial redesign, no unwanted morphing, no duplicated limbs, no background warping, no new objects.

She settles on her knee, holds his wrist and speaks calmly with small natural mouth movement. He keeps staring past her shoulder. The dark area under the ambulance stays completely still.

Camera: Static.
Duration: 6.0 seconds.
STYLE_CODE KHONUDON_SCP_2D_V1.
```
NEGATIVE PROMPT:
```text
something moving under the ambulance, hand under the vehicle, swapped positions, flashlight in the left hand, merged hands, photorealistic, 3d render, plastic skin, chibi, childish face, comedy deformation, oversaturated colors, extra fingers, extra limbs, duplicated characters, changing face, changing hairstyle, changing clothing, inconsistent anatomy, deformed hands, floating props, incorrect object placement, random letters, watermark, low quality, blurry face, excessive motion blur, camera distortion, unwanted morphing, identity change, uncontrolled flickering, background warping, rubber-like movement, broken perspective.
```

---

## EP01_SC04_SH04: อย่าเอารถมาจอดตรงนี้

| หัวข้อ | รายละเอียด |
|---|---|
| **SCENE** | SC04: ผู้บาดเจ็บ |
| **TIME** | 03:08.5-03:12.5 |
| **TARGET DURATION** | 4.0 วินาที |
| **AUDIO ID** | SC04_V07_001 |
| **SCRIPT** | อย่าเอารถมาจอดตรงนี้ |
| **NARRATION** | ไม่มี |
| **DIALOGUE** | ชายบาดเจ็บ: อย่า... อย่าเอารถมาจอดตรงนี้ |
| **EMOTION** | อ้อนวอน |
| **CHARACTER ID** | C06_INJURED, C02_MEEN (แขนเสื้อ) |
| **COSTUME STATE** | C06 4 · มีน 1 |
| **PROP ID** | ไม่มี |
| **PROP POSITION** | มือขวาเขากำแขนเสื้อซ้ายมีน |
| **ENVIRONMENT ID** | E003 |
| **CREATURE LEVEL** | L0 |
| **ASSET TYPE** | REUSE_CROP + NEW_STATE |
| **REFERENCE ASSET** | EP01_SC04_SH02_KEY |
| **SHOT SIZE** | CU |
| **CAMERA ANGLE** | เดียวกับ SH02 |
| **CAMERA MOVEMENT** | C10 Handheld เบามาก |
| **COMPOSITION** | กรอบ SH02 แต่เขาหันจากซ้ายเข้าหากล้องเล็กน้อย มือเข้ากรอบล่าง |
| **CHARACTER POSITION** | ขวาของภาพ |
| **CHARACTER ACTION** | ละสายตาจากรถมามองมีนเป็นครั้งแรก |
| **ACTING BEATS** | ต้น: พูดคำว่า อย่า ออกมาเป็นลม · กลาง: หันมามองมีนครั้งแรก · ท้าย: มือกำแขนเสื้อแน่น |
| **BODY LANGUAGE** | โน้มเข้าหา แขนสั่น |
| **FACE EXPRESSION** | สิ้นหวัง ไม่ใช่โกรธ |
| **EYE DIRECTION** | จากใต้รถ มาที่ตามีน |
| **LIP SYNC** | มี: V07 สั้น หน้าครึ่งเงาช่วยซ่อนปาก |
| **LIGHTING** | เหมือน SH02 |
| **COLOR** | เหมือน SH02 |
| **VFX** | V001, V012 |
| **SFX** | FOL_CLOTH_01 ตอนกำแขนเสื้อ |
| **MUSIC** | MUS_SILENCE_01 |
| **AMBIENCE** | เครื่องยนต์ + ฝน |
| **MIX PRIORITY** | V07 > ผ้า > เครื่องยนต์ |
| **CUT IN** | T05 |
| **CUT OUT** | T03 L-Cut เสียงเขาต่อไปบนหน้ามีน |
| **MOTION METHOD** | AI Motion ระดับ 4 ใช้ภาพ SH02 เป็นอ้างอิง |
| **CONTINUITY CHECK** | มือขวาของเขา แขนเสื้อซ้ายของมีน; ฉากเดียวที่ต้องเห็นปากเขาพูดชัด จึงไม่ต้องทำ C06_MOUTH |
| **PURPOSE** | คำเตือนแรก และทำให้มีนเข้าใจว่าเขากลัวรถ ไม่ได้กลัวเธอ |

IMAGE PROMPT:
```text
close-up of the same original Thai man, early forties, lean build, gaunt tired face, light stubble, short wet black hair, wet beige long-sleeve work shirt, dark brown trousers, worn gray canvas shoe on the right foot only, left foot bare, right side of the frame, half his face in shadow, turning his eyes from the left edge of the frame toward the person in front of him, speaking weakly, his right hand in the lower foreground gripping the wet muted red sleeve of a paramedic, faint red light on his cheek, bare stained wall behind him, premium hand-drawn 2D cinematic horror anime, original mature character design, traditional 2D animation aesthetics, clean controlled dark line art, detailed hand-painted backgrounds, cinematic cel shading, deep atmospheric shadows, grounded Thai architecture, muted blue-gray and dark green palette, restrained emergency red highlights, subtle warm skin tones, dramatic rim lighting, painted atmospheric fog, controlled film grain, layered 2D environments, consistent anatomy, consistent character identity, mature psychological survival horror, high-quality cinematic composition, limited but intentional anime animation, 16:9 framing, no photorealistic skin, no plastic CGI appearance, no childish comedy proportions, no watermark, no random text. STYLE_CODE KHONUDON_SCP_2D_V1.
```
MOTION PROMPT:
```text
Maintain the exact same character identity, face, hairstyle, outfit, props and proportions as the reference image. Restrained realistic anime acting. No facial redesign, no unwanted morphing, no duplicated limbs, no background warping, no new objects.

His eyes leave the left side and lock onto the person in front of him. He speaks two short weak phrases with minimal mouth movement. His right hand tightens on the red sleeve and trembles slightly.

Camera: Barely perceptible handheld movement.
Duration: 4.0 seconds.
STYLE_CODE KHONUDON_SCP_2D_V1.
```
NEGATIVE PROMPT:
```text
shouting, angry face, left hand gripping, extra fingers, fully lit face, photorealistic, 3d render, plastic skin, chibi, childish face, comedy deformation, oversaturated colors, extra fingers, extra limbs, duplicated characters, changing face, changing hairstyle, changing clothing, inconsistent anatomy, deformed hands, floating props, incorrect object placement, random letters, watermark, low quality, blurry face, excessive motion blur, camera distortion, unwanted morphing, identity change, uncontrolled flickering, background warping, rubber-like movement, broken perspective.
```

---

## EP01_SC04_SH05: มันตามเสียงเครื่องยนต์มา

| หัวข้อ | รายละเอียด |
|---|---|
| **SCENE** | SC04: ผู้บาดเจ็บ |
| **TIME** | 03:12.5-03:16.5 |
| **TARGET DURATION** | 4.0 วินาที |
| **AUDIO ID** | SC04_V07_002 |
| **SCRIPT** | มันตามเสียงเครื่องยนต์มา |
| **NARRATION** | ไม่มี |
| **DIALOGUE** | ชายบาดเจ็บ: มันตามเสียงเครื่องยนต์มา |
| **EMOTION** | เข้าใจทีละนิด |
| **CHARACTER ID** | C02_MEEN, C06_INJURED (ไหล่) |
| **COSTUME STATE** | มีน 1 |
| **PROP ID** | P002_RADIO, P008_AMBULANCE |
| **PROP POSITION** | วิทยุอกซ้าย รถพยาบาลเบลออยู่หลังเธอทางซ้าย |
| **ENVIRONMENT ID** | E003 มองไปทางรถพยาบาล |
| **CREATURE LEVEL** | L0 |
| **ASSET TYPE** | NEW |
| **REFERENCE ASSET** | C02_TURNAROUND + C02_EXPRESSION (สงสัย) + P008_MASTER |
| **SHOT SIZE** | OTS / MCU |
| **CAMERA ANGLE** | ข้ามไหล่คนเจ็บ ต่ำกว่าสายตามีนเล็กน้อย |
| **CAMERA MOVEMENT** | C12 Rack Focus จำลอง หน้ามีน → ไฟหน้ารถ |
| **COMPOSITION** | มีนกลางขวา รถพยาบาลเบลอเต็มซ้าย ไหล่คนเจ็บมืดที่ขอบขวา |
| **CHARACTER POSITION** | มีนคุกเข่าหันเข้าหาคนเจ็บ |
| **CHARACTER ACTION** | ฟังนิ่ง แล้วได้ยินเครื่องยนต์เป็นครั้งแรกจริง ๆ |
| **ACTING BEATS** | ต้น: ฟังเขา สีหน้ายังเป็นพยาบาล · กลาง: คิ้วตก ตาหยุด · ท้าย: โฟกัสเลื่อนไปไฟหน้ารถก่อนเธอจะหัน |
| **BODY LANGUAGE** | มือที่จับชีพจรคลายออก |
| **FACE EXPRESSION** | สงสัย แล้วเย็นวาบ |
| **EYE DIRECTION** | มองเขา แล้วหลุบลง ฟังข้างหลัง |
| **LIP SYNC** | ไม่มี เสียง V07 อยู่นอกจอ |
| **LIGHTING** | ไฟหน้ารถจากหลังเป็นขอบผม หน้าอยู่ในแสงนุ่มจากพื้น |
| **COLOR** | ผิวอุ่น เหลืองจาง แดง |
| **VFX** | V001, V005 |
| **SFX** | ไม่มี |
| **MUSIC** | MUS_SILENCE_01 |
| **AMBIENCE** | ลดฝน 6 dB ดันเครื่องยนต์ขึ้นหลังจบประโยค |
| **MIX PRIORITY** | V07 > เครื่องยนต์ > ฝน |
| **CUT IN** | T03 |
| **CUT OUT** | T06 มีนหันหลัง |
| **MOTION METHOD** | ตัดต่อเอง: เบลอสลับ 2 Layer + Layer ตา (0 เครดิตวิดีโอ) |
| **CONTINUITY CHECK** | เครื่องยนต์และไฟหน้ายังติด; วิทยุอกซ้ายของเธอ คือขวาภาพเมื่อเธอหันหน้าเข้ากล้อง |
| **PURPOSE** | เสียงที่คนดูได้ยินมาตั้งแต่ SC03 กลายเป็นภัยทันที |

IMAGE PROMPT:
```text
over-the-shoulder medium close-up at night, dark shoulder of a man in a wet beige shirt on the right edge, the same original Thai adult woman paramedic, 26 years old, practical athletic build, oval face, warm light-tan skin, dark brown eyes with subtle tiredness underneath, black hair in a low ponytail, muted red emergency medical jacket, dark gray trousers, black rescue boots, wet hair and jacket, crouching at center right and facing him, listening with quiet growing alarm, black radio with a small green light on her left chest, behind her on the left the softly blurred front of a white ambulance van with glowing headlights and red beacon, headlight rim on her wet hair, premium hand-drawn 2D cinematic horror anime, original mature character design, traditional 2D animation aesthetics, clean controlled dark line art, detailed hand-painted backgrounds, cinematic cel shading, deep atmospheric shadows, grounded Thai architecture, muted blue-gray and dark green palette, restrained emergency red highlights, subtle warm skin tones, dramatic rim lighting, painted atmospheric fog, controlled film grain, layered 2D environments, consistent anatomy, consistent character identity, mature psychological survival horror, high-quality cinematic composition, limited but intentional anime animation, 16:9 framing, no photorealistic skin, no plastic CGI appearance, no childish comedy proportions, no watermark, no random text. STYLE_CODE KHONUDON_SCP_2D_V1.
```
MOTION PROMPT:
```text
Maintain the exact same character identity, face, hairstyle, outfit, props and proportions as the reference image. Restrained realistic anime acting. No facial redesign, no unwanted morphing, no duplicated limbs, no background warping, no new objects.

She listens without moving. Her brows lower slightly and her eyes drop as she notices a sound behind her. Focus shifts slowly from her face to the glowing headlights behind her.

Camera: Locked frame with a simulated rack focus.
Duration: 4.0 seconds.
STYLE_CODE KHONUDON_SCP_2D_V1.
```
NEGATIVE PROMPT:
```text
open mouth, creature behind her, headlights off, radio on the right chest, photorealistic, 3d render, plastic skin, chibi, childish face, comedy deformation, oversaturated colors, extra fingers, extra limbs, duplicated characters, changing face, changing hairstyle, changing clothing, inconsistent anatomy, deformed hands, floating props, incorrect object placement, random letters, watermark, low quality, blurry face, excessive motion blur, camera distortion, unwanted morphing, identity change, uncontrolled flickering, background warping, rubber-like movement, broken perspective.
```

---

## EP01_SC04_SH06: รถพยาบาลที่ยังติดเครื่อง

| หัวข้อ | รายละเอียด |
|---|---|
| **SCENE** | SC04: ผู้บาดเจ็บ |
| **TIME** | 03:16.5-03:21.0 |
| **TARGET DURATION** | 4.5 วินาที |
| **AUDIO ID** | SC04_N01_002 |
| **SCRIPT** | รถพยาบาลที่ยังติดเครื่อง |
| **NARRATION** | ผู้บรรยาย: มีนหันกลับไปมองรถพยาบาล เครื่องยังติดอยู่ |
| **DIALOGUE** | ไม่มี |
| **EMOTION** | หวั่นใจ |
| **CHARACTER ID** | C05_CHAI (เงาหลังกระจก) |
| **COSTUME STATE** | STATE 0 |
| **PROP ID** | P008_AMBULANCE |
| **PROP POSITION** | หน้ารถหันเข้าหากล้องเฉียงขวา ไฟหน้าและไฟแดงติด |
| **ENVIRONMENT ID** | E001B มองจากตำแหน่งคนเจ็บ |
| **CREATURE LEVEL** | L0 |
| **ASSET TYPE** | NEW_ANGLE |
| **REFERENCE ASSET** | P008_MASTER + BG_E001B |
| **SHOT SIZE** | POV / MS |
| **CAMERA ANGLE** | Low Angle ระดับสายตาคนนั่ง |
| **CAMERA MOVEMENT** | C02 Slow Push-In 4% |
| **COMPOSITION** | ไฟหน้าสองดวงอยู่บน ใต้กันชนเป็นแถบดำหนึ่งในสามล่าง |
| **CHARACTER POSITION** | พี่ชัยเป็นเงาหลังพวงมาลัย ซ้ายภาพ |
| **CHARACTER ACTION** | พี่ชัยเคาะพวงมาลัยรอ ไม่รู้เรื่อง |
| **ACTING BEATS** | ต้น: รถสั่นเบาตามเครื่อง · กลาง: ไอเสียลอยหลังล้อ · ท้าย: สายตาไหลลงไปแถบมืดใต้กันชน แล้วหยุดก่อนเห็นอะไร |
| **BODY LANGUAGE** | ผ่อนคลายกว่าทุกคน |
| **FACE EXPRESSION** | ไม่เห็น |
| **EYE DIRECTION** | ไม่เห็น |
| **LIP SYNC** | ไม่มี |
| **LIGHTING** | ไฟหน้าเหลืองนุ่ม แดงกะพริบสะท้อนพื้น |
| **COLOR** | เหลือง แดง ดำ |
| **VFX** | V001, V005, V010, V011 ไอเสียบาง |
| **SFX** | เครื่องยนต์เดินเบา สะดุดหนึ่งครั้ง |
| **MUSIC** | MUS_DRONE_01 กลับมา |
| **AMBIENCE** | AMB_RAIN_01 |
| **MIX PRIORITY** | N01 > เครื่องยนต์ > ดนตรี |
| **CUT IN** | T06 |
| **CUT OUT** | T01 |
| **MOTION METHOD** | ตัดต่อเอง: Parallax + ไอเสีย + Mask ไฟแดง (0 เครดิตวิดีโอ) |
| **CONTINUITY CHECK** | มองจากหน้ารถ คนขับอยู่ซ้ายภาพ; วาดเผื่อครอปใช้ใน SH09, SC05 และ SC06 |
| **PURPOSE** | ให้คนดูจ้องใต้รถโดยไม่ได้อะไร |

IMAGE PROMPT:
```text
low angle view from the eye level of someone sitting on the sidewalk, the front three-quarter of a stopped white Thai ambulance van with a muted red stripe on a wet old Bangkok street at night, headlights and red roof beacon glowing, silhouette of a stocky driver behind the windshield on the left side of the frame, thin exhaust drifting behind the wheels, a deep band of darkness under the front bumper across the lower third of the frame, light rain, premium hand-drawn 2D cinematic horror anime, original mature character design, traditional 2D animation aesthetics, clean controlled dark line art, detailed hand-painted backgrounds, cinematic cel shading, deep atmospheric shadows, grounded Thai architecture, muted blue-gray and dark green palette, restrained emergency red highlights, subtle warm skin tones, dramatic rim lighting, painted atmospheric fog, controlled film grain, layered 2D environments, consistent anatomy, consistent character identity, mature psychological survival horror, high-quality cinematic composition, limited but intentional anime animation, 16:9 framing, no photorealistic skin, no plastic CGI appearance, no childish comedy proportions, no watermark, no random text. STYLE_CODE KHONUDON_SCP_2D_V1.
```
MOTION PROMPT:
```text
Maintain the exact same character identity, face, hairstyle, outfit, props and proportions as the reference image. Restrained realistic anime acting. No facial redesign, no unwanted morphing, no duplicated limbs, no background warping, no new objects.

The van vibrates almost imperceptibly from its engine. Thin exhaust drifts. The driver's silhouette taps the wheel. Red reflections pulse on the wet ground. The darkness beneath the bumper does not change.

Camera: Slow push-in and slightly downward, four percent.
Duration: 4.5 seconds.
STYLE_CODE KHONUDON_SCP_2D_V1.
```
NEGATIVE PROMPT:
```text
creature, hand, eyes under the vehicle, logo, readable plate, driver on the right side of the frame, photorealistic, 3d render, plastic skin, chibi, childish face, comedy deformation, oversaturated colors, extra fingers, extra limbs, duplicated characters, changing face, changing hairstyle, changing clothing, inconsistent anatomy, deformed hands, floating props, incorrect object placement, random letters, watermark, low quality, blurry face, excessive motion blur, camera distortion, unwanted morphing, identity change, uncontrolled flickering, background warping, rubber-like movement, broken perspective.
```

---

## EP01_SC04_SH07: มีนตะโกนให้ดับเครื่อง

| หัวข้อ | รายละเอียด |
|---|---|
| **SCENE** | SC04: ผู้บาดเจ็บ |
| **TIME** | 03:21.0-03:23.5 |
| **TARGET DURATION** | 2.5 วินาที |
| **AUDIO ID** | SC04_V02_002 |
| **SCRIPT** | มีนตะโกนให้ดับเครื่อง |
| **NARRATION** | ไม่มี |
| **DIALOGUE** | มีน: พี่ชัยคะ! ดับเครื่องก่อนค่ะ! |
| **EMOTION** | เร่งด่วน |
| **CHARACTER ID** | C02_MEEN, C05_CHAI, C06_INJURED |
| **COSTUME STATE** | มีน 1 · C05 0 · C06 4 |
| **PROP ID** | P001_FLASHLIGHT, P008_AMBULANCE, P027_WRECK |
| **PROP POSITION** | ไฟฉายมือขวาชี้พื้น มือซ้ายทำท่าบิดกุญแจ |
| **ENVIRONMENT ID** | E001B |
| **CREATURE LEVEL** | L0 |
| **ASSET TYPE** | REUSE |
| **REFERENCE ASSET** | BG_E001B + P008_MASTER + P027_MASTER + C02_POSE + EP01_SC03_SH06 (การจัดวาง) |
| **SHOT SIZE** | WS |
| **CAMERA ANGLE** | ระดับสายตา จากกลางถนน |
| **CAMERA MOVEMENT** | C01 Static |
| **COMPOSITION** | กรอบเดียวกับ SC03_SH06 แต่ตอนนี้คนเจ็บมองเห็นชัดแล้ว ระยะระหว่างมีนกับรถเป็นที่ว่างกลางภาพ |
| **CHARACTER POSITION** | รถซ้าย มีนยืนกลางค่อนขวา คนเจ็บนั่งหลังเสา รถเก๋งขวา |
| **CHARACTER ACTION** | ลุก หันซ้าย ตะโกน |
| **ACTING BEATS** | ต้น: มีนลุกพรวด · กลาง: ตะโกนพร้อมทำท่าบิดกุญแจ · ท้าย: พี่ชัยยกมือรับรู้ |
| **BODY LANGUAGE** | แขนซ้ายเหยียดไปทางรถ |
| **FACE EXPRESSION** | ไกลเกินอ่าน |
| **EYE DIRECTION** | ไปที่พี่ชัย ซ้ายภาพ |
| **LIP SYNC** | ไม่ต้อง หน้าเล็กและหันข้าง |
| **LIGHTING** | ไฟหน้ารถส่องเธอเต็มตัว เงายาวไปขวา |
| **COLOR** | น้ำเงินเทา เหลือง แดง |
| **VFX** | V001, V004, V005 |
| **SFX** | FOL_MOVE_01, เสียงก้องสั้น |
| **MUSIC** | ตัด MUS_DRONE_01 |
| **AMBIENCE** | เครื่องยนต์ + ฝน |
| **MIX PRIORITY** | V02 > เสียงก้อง > เครื่องยนต์ |
| **CUT IN** | T01 |
| **CUT OUT** | T13 Cross Cut เข้าในรถ |
| **MOTION METHOD** | ตัดต่อเอง: 3 ท่าจาก C02_POSE (0 เครดิตวิดีโอ) |
| **CONTINUITY CHECK** | มีนหันซ้ายแล้ว ห้ามกลับด้านภาพ SC03_SH09 มาใช้ เพราะวิทยุกับสายกระเป๋าจะผิดข้าง |
| **PURPOSE** | มีนแก้ปัญหาถูกต้อง แต่ช้าไปหนึ่งวินาที |

IMAGE PROMPT:
```text
wide side view of an old Bangkok street at night in light rain, a white ambulance van on the left facing right with headlights and red beacon on, the same Thai woman paramedic in a wet muted red jacket standing at center right facing left toward the van, left arm extended with a key-turning gesture, flashlight in her right hand aimed at the ground, a man in a beige shirt sitting against the wall behind a concrete utility pole, a dull blue sedan with its headlights on at the right edge, her long shadow stretching to the right, premium hand-drawn 2D cinematic horror anime, original mature character design, traditional 2D animation aesthetics, clean controlled dark line art, detailed hand-painted backgrounds, cinematic cel shading, deep atmospheric shadows, grounded Thai architecture, muted blue-gray and dark green palette, restrained emergency red highlights, subtle warm skin tones, dramatic rim lighting, painted atmospheric fog, controlled film grain, layered 2D environments, consistent anatomy, consistent character identity, mature psychological survival horror, high-quality cinematic composition, limited but intentional anime animation, 16:9 framing, no photorealistic skin, no plastic CGI appearance, no childish comedy proportions, no watermark, no random text. STYLE_CODE KHONUDON_SCP_2D_V1.
```
MOTION PROMPT:
```text
Maintain the exact same character identity, face, hairstyle, outfit, props and proportions as the reference image. Restrained realistic anime acting. No facial redesign, no unwanted morphing, no duplicated limbs, no background warping, no new objects.

She rises quickly, turns to the left and extends her left arm with a key-turning gesture. The driver's silhouette raises one hand. The seated man and both vehicles stay still.

Camera: Static.
Duration: 2.5 seconds.
STYLE_CODE KHONUDON_SCP_2D_V1.
```
NEGATIVE PROMPT:
```text
woman facing right, moving vehicles, flashlight in the left hand, creature, photorealistic, 3d render, plastic skin, chibi, childish face, comedy deformation, oversaturated colors, extra fingers, extra limbs, duplicated characters, changing face, changing hairstyle, changing clothing, inconsistent anatomy, deformed hands, floating props, incorrect object placement, random letters, watermark, low quality, blurry face, excessive motion blur, camera distortion, unwanted morphing, identity change, uncontrolled flickering, background warping, rubber-like movement, broken perspective.
```

---

## EP01_SC04_SH08: มือพี่ชัยกับกุญแจ

| หัวข้อ | รายละเอียด |
|---|---|
| **SCENE** | SC04: ผู้บาดเจ็บ |
| **TIME** | 03:23.5-03:26.5 |
| **TARGET DURATION** | 3.0 วินาที |
| **AUDIO ID** | SC04_N01_003#1 |
| **SCRIPT** | มือพี่ชัยกับกุญแจ |
| **NARRATION** | ผู้บรรยาย: แต่พี่ชัยยังไม่ทันแตะกุญแจ... |
| **DIALOGUE** | ไม่มี |
| **EMOTION** | ลุ้น |
| **CHARACTER ID** | C05_CHAI (มือ) |
| **COSTUME STATE** | STATE 0 |
| **PROP ID** | P008_AMBULANCE (กุญแจ) |
| **PROP POSITION** | กุญแจเสียบข้างขวาคอพวงมาลัย มือขวาห่างหนึ่งนิ้ว |
| **ENVIRONMENT ID** | E002 |
| **CREATURE LEVEL** | L0 |
| **ASSET TYPE** | NEW |
| **REFERENCE ASSET** | C05_TURNAROUND + BG_E002 |
| **SHOT SIZE** | ECU / INSERT |
| **CAMERA ANGLE** | ด้านข้าง ระดับกุญแจ |
| **CAMERA MOVEMENT** | C20 Locked Frame |
| **COMPOSITION** | กุญแจกลางภาพ ช่องว่างระหว่างนิ้วกับกุญแจคือจุดสนใจ |
| **CHARACTER POSITION** | มือเข้าจากขวา |
| **CHARACTER ACTION** | มือชะงักกลางอากาศ |
| **ACTING BEATS** | ต้น: มือเอื้อมเข้ามา · กลาง: พวงกุญแจสั่นตามเครื่อง · ท้าย: พวงกุญแจหยุดสั่น ทั้งที่นิ้วยังไม่แตะ |
| **BODY LANGUAGE** | นิ้วค้าง |
| **FACE EXPRESSION** | ไม่เห็น |
| **EYE DIRECTION** | ไม่มี |
| **LIP SYNC** | ไม่มี |
| **LIGHTING** | ไฟหน้าปัดเขียวจาง แดงกะพริบผ่านกระจก |
| **COLOR** | เขียวหม่น แดง ดำ |
| **VFX** | V005 |
| **SFX** | พวงกุญแจกระทบถี่ แล้วเงียบ |
| **MUSIC** | MUS_SILENCE_01 |
| **AMBIENCE** | เครื่องยนต์จากในรถ หนาและใกล้ |
| **MIX PRIORITY** | N01 > พวงกุญแจ > เครื่องยนต์ |
| **CUT IN** | T13 |
| **CUT OUT** | T11 Silence Cut |
| **MOTION METHOD** | ภาพนิ่ง + เลื่อน Layer มือ + สั่นพวงกุญแจ (0 เครดิตวิดีโอ) |
| **CONTINUITY CHECK** | นิ้วต้องไม่แตะกุญแจ; กุญแจคาอยู่ที่ ON จึงมีเหตุให้รถติดเองได้ใน SC09 |
| **PURPOSE** | พิสูจน์ด้วยภาพว่าไม่มีใครดับเครื่อง |

IMAGE PROMPT:
```text
extreme close-up inside a right-hand-drive ambulance cab at night, a plain key with a small ring of keys in the ignition on the right side of the steering column, the right hand of a stocky man stopped in mid-air about one inch away from it, dull green dashboard glow, faint red light through the windshield, premium hand-drawn 2D cinematic horror anime, original mature character design, traditional 2D animation aesthetics, clean controlled dark line art, detailed hand-painted backgrounds, cinematic cel shading, deep atmospheric shadows, grounded Thai architecture, muted blue-gray and dark green palette, restrained emergency red highlights, subtle warm skin tones, dramatic rim lighting, painted atmospheric fog, controlled film grain, layered 2D environments, consistent anatomy, consistent character identity, mature psychological survival horror, high-quality cinematic composition, limited but intentional anime animation, 16:9 framing, no photorealistic skin, no plastic CGI appearance, no childish comedy proportions, no watermark, no random text. STYLE_CODE KHONUDON_SCP_2D_V1.
```
MOTION PROMPT:
```text
Maintain the exact same character identity, face, hairstyle, outfit, props and proportions as the reference image. Restrained realistic anime acting. No facial redesign, no unwanted morphing, no duplicated limbs, no background warping, no new objects.

The hand reaches in from the right and stops just before touching the key. The hanging keys tremble with the engine, then become completely still. The key never turns.

Camera: Locked frame.
Duration: 3.0 seconds.
STYLE_CODE KHONUDON_SCP_2D_V1.
```
NEGATIVE PROMPT:
```text
fingers touching the key, key turning, left hand, extra fingers, brand logo, photorealistic, 3d render, plastic skin, chibi, childish face, comedy deformation, oversaturated colors, extra fingers, extra limbs, duplicated characters, changing face, changing hairstyle, changing clothing, inconsistent anatomy, deformed hands, floating props, incorrect object placement, random letters, watermark, low quality, blurry face, excessive motion blur, camera distortion, unwanted morphing, identity change, uncontrolled flickering, background warping, rubber-like movement, broken perspective.
```

---

## EP01_SC04_SH09: เครื่องยนต์ดับเอง

| หัวข้อ | รายละเอียด |
|---|---|
| **SCENE** | SC04: ผู้บาดเจ็บ |
| **TIME** | 03:26.5-03:30.0 |
| **TARGET DURATION** | 3.5 วินาที |
| **AUDIO ID** | SC04_N01_003#2 |
| **SCRIPT** | เครื่องยนต์ดับเอง |
| **NARRATION** | ผู้บรรยาย: เครื่องยนต์ก็ดับเอง |
| **DIALOGUE** | ไม่มี |
| **EMOTION** | เงียบจนกลัว |
| **CHARACTER ID** | C05_CHAI (เงา) |
| **COSTUME STATE** | STATE 0 |
| **PROP ID** | P008_AMBULANCE |
| **PROP POSITION** | ตำแหน่งเดิม ไฟหน้าดับ ไฟแดงยังกะพริบอ่อน |
| **ENVIRONMENT ID** | E001B |
| **CREATURE LEVEL** | L0 |
| **ASSET TYPE** | REUSE_LIGHT |
| **REFERENCE ASSET** | EP01_SC04_SH06_KEY |
| **SHOT SIZE** | MS |
| **CAMERA ANGLE** | เดียวกับ SH06 |
| **CAMERA MOVEMENT** | C20 Locked Frame |
| **COMPOSITION** | กรอบ SH06 เดิม เมื่อไฟหน้าดับ แถบมืดใต้รถกลืนครึ่งล่างของภาพ |
| **CHARACTER POSITION** | เงาพี่ชัยนิ่ง ซ้ายภาพ |
| **CHARACTER ACTION** | พี่ชัยค่อย ๆ ลดมือ |
| **ACTING BEATS** | ต้น: เครื่องสะดุดแล้วดับ · กลาง: ไฟหน้าหรี่จนมืด เหลือไฟแดง · ท้าย: เงียบสนิท ถือไว้จนไฟแดงกะพริบอีกหนึ่งครั้ง |
| **BODY LANGUAGE** | แข็งค้าง |
| **FACE EXPRESSION** | ไม่เห็น |
| **EYE DIRECTION** | ไม่เห็น |
| **LIP SYNC** | ไม่มี |
| **LIGHTING** | เหลืองหายไป เหลือแดงจุดเดียวกับไฟถนนหรี่ |
| **COLOR** | น้ำเงินเทาเข้ม แดง |
| **VFX** | V001, V005, V011 ไอเสียจาง |
| **SFX** | TEC_ENGINE_01, โลหะร้อนติ๊กสามครั้ง |
| **MUSIC** | MUS_SILENCE_01 |
| **AMBIENCE** | หลังเครื่องดับ ให้ AMB_RAIN_01 เป็นเสียงเดียวที่เหลือ |
| **MIX PRIORITY** | N01 > TEC_ENGINE_01 > ความเงียบ |
| **CUT IN** | T11 |
| **CUT OUT** | T02 J-Cut เสียงไฟถนนดวงแรกดับจาก SC05 |
| **MOTION METHOD** | ตัดต่อเอง: ปิด Layer ไฟหน้าของ SH06 (0 เครดิต) |
| **CONTINUITY CHECK** | ไฟถนนยังติดในช็อตนี้ จะเริ่มดับใน SC05_SH01; ไฟแดงใช้แบตเตอรี่; เวลา 22:47 |
| **PURPOSE** | ตัดเสียงที่คนดูคุ้นหูออก ให้ความเงียบเป็นตัวเปิด SC05 |

IMAGE PROMPT:
```text
the same low angle front three-quarter view of the stopped white ambulance van on the wet old Bangkok street at night, headlights now completely dark, only the small red roof beacon still glowing weakly, dim street lamps above, motionless driver silhouette behind the windshield on the left side of the frame, last thin exhaust fading, darkness under the bumper spreading across the lower half of the frame, light rain, premium hand-drawn 2D cinematic horror anime, original mature character design, traditional 2D animation aesthetics, clean controlled dark line art, detailed hand-painted backgrounds, cinematic cel shading, deep atmospheric shadows, grounded Thai architecture, muted blue-gray and dark green palette, restrained emergency red highlights, subtle warm skin tones, dramatic rim lighting, painted atmospheric fog, controlled film grain, layered 2D environments, consistent anatomy, consistent character identity, mature psychological survival horror, high-quality cinematic composition, limited but intentional anime animation, 16:9 framing, no photorealistic skin, no plastic CGI appearance, no childish comedy proportions, no watermark, no random text. STYLE_CODE KHONUDON_SCP_2D_V1.
```
MOTION PROMPT:
```text
Maintain the exact same character identity, face, hairstyle, outfit, props and proportions as the reference image. Restrained realistic anime acting. No facial redesign, no unwanted morphing, no duplicated limbs, no background warping, no new objects.

The van shudders once and becomes still. The headlights fade out. The last exhaust thins away. The red beacon pulses one more time. Nothing under the vehicle moves.

Camera: Locked frame.
Duration: 3.5 seconds.
STYLE_CODE KHONUDON_SCP_2D_V1.
```
NEGATIVE PROMPT:
```text
creature, smoke explosion, sparks, street lamps off, total black frame, photorealistic, 3d render, plastic skin, chibi, childish face, comedy deformation, oversaturated colors, extra fingers, extra limbs, duplicated characters, changing face, changing hairstyle, changing clothing, inconsistent anatomy, deformed hands, floating props, incorrect object placement, random letters, watermark, low quality, blurry face, excessive motion blur, camera distortion, unwanted morphing, identity change, uncontrolled flickering, background warping, rubber-like movement, broken perspective.
```
