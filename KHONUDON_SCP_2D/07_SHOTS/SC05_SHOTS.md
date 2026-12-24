<!-- สร้างโดย tools/build.py: แก้ที่ tools/ep01_voice.py หรือ tools/ep01_shots.py แล้วรันใหม่ -->
# SC05: ไฟทั้งถนนดับ: Shot-by-Shot

9 ช็อต · 44.0 วินาที · **ทุกเวลาเป็นค่าประเมินจากจำนวนตัวอักษร ยังไม่มีเสียงจริง**

- ภาพ AI ใหม่ 4 · ช็อตที่ใช้ภาพเดิม 5 · กราฟิกตัวอักษร 0
- ช็อตที่ใช้ AI Motion 2 · ช็อตที่ขยับในโปรแกรมตัดต่อ 7
- ถ้าเครื่องมือวิดีโอให้ความยาวตายตัว ให้สร้างยาวกว่าเป้าแล้วตัดออก ห้ามยืดภาพ
- ช็อตที่ใช้ภาพเดิมมี IMAGE PROMPT ไว้สำรองเท่านั้น ลองใช้ภาพเดิมก่อน

---

## EP01_SC05_SH01: ไฟถนนดับไล่เข้ามา

| หัวข้อ | รายละเอียด |
|---|---|
| **SCENE** | SC05: ไฟทั้งถนนดับ |
| **TIME** | 03:30.0-03:34.0 |
| **TARGET DURATION** | 4.0 วินาที |
| **AUDIO ID** | SC05_N01_001#1 |
| **SCRIPT** | ไฟถนนดับไล่เข้ามา |
| **NARRATION** | ผู้บรรยาย: แล้วไฟถนนก็ดับตามไปทีละดวง |
| **DIALOGUE** | ไม่มี |
| **EMOTION** | ตัวเล็กลงเรื่อย ๆ |
| **CHARACTER ID** | C02_MEEN (เล็กมาก) |
| **COSTUME STATE** | มีน 1 เปียก |
| **PROP ID** | P001_FLASHLIGHT, P008_AMBULANCE, P027_WRECK |
| **PROP POSITION** | ไฟฉายมือขวามีน ไฟหน้ารถพยาบาลดับแล้ว ไฟหน้ารถเก๋งยังติด |
| **ENVIRONMENT ID** | E001B มองจากปลายถนน 22:47 น. |
| **CREATURE LEVEL** | L0 |
| **ASSET TYPE** | REUSE_LIGHT |
| **REFERENCE ASSET** | EP01_SC03_SH10_KEY |
| **SHOT SIZE** | EWS |
| **CAMERA ANGLE** | มุมสูงเล็กน้อย บนแกนถนน เหมือน SC03_SH10 |
| **CAMERA MOVEMENT** | C20 Locked Frame |
| **COMPOSITION** | กรอบเดิมของ SC03_SH10 ความมืดกินจากล่างขึ้นบน เหลือวงสว่างเล็กรอบมีน |
| **CHARACTER POSITION** | มีนยืนหลังรถเก๋ง เยื้องกำแพง |
| **CHARACTER ACTION** | หันตามแสงที่หายไป |
| **ACTING BEATS** | ต้น: เสาต้นใกล้กล้องดับ · กลาง: ดับต้นที่สองและสาม ความมืดเดินไปหามีน · ท้าย: เหลือไฟสองต้นเหนือรถ มีนหันมามองทางกล้อง |
| **BODY LANGUAGE** | ถอยครึ่งก้าว |
| **FACE EXPRESSION** | ไม่เห็น |
| **EYE DIRECTION** | มองมาทางปลายถนน |
| **LIP SYNC** | ไม่มี |
| **LIGHTING** | ไฟถนนหายทีละช่วงจากใกล้กล้องไปไกล |
| **COLOR** | น้ำเงินเทา เหลืองหม่นที่กำลังหาย แดงจุดเดียว |
| **VFX** | V020 แบบไล่ช่วง, V001 |
| **SFX** | TEC_POWER_01 สามจังหวะ เว้นห่างไม่เท่ากัน จังหวะแรกเบาสุด |
| **MUSIC** | MUS_SILENCE_01 |
| **AMBIENCE** | AMB_RAIN_01 |
| **MIX PRIORITY** | N01 > TEC_POWER_01 > ฝน |
| **CUT IN** | T02 J-Cut เสียงไฟดวงแรกดับมาก่อนภาพ |
| **CUT OUT** | T01 ตรงจังหวะไฟดับ |
| **MOTION METHOD** | ตัดต่อเอง: ปิด Layer ไฟทีละต้น + ท่ามีน 2 ท่า (0 เครดิต) |
| **CONTINUITY CHECK** | ทิศดับจากปลายถนนเข้าหารถ ตรงกับบท; เสาต้นแรกคือต้นที่กะพริบใน SC03_SH10; ไฟหน้ารถพยาบาลต้องดับ |
| **PURPOSE** | ความมืดกลายเป็นสิ่งที่เคลื่อนที่ได้ |

IMAGE PROMPT:
```text
the same extreme wide slightly elevated view from the dark far end of a narrow old Bangkok street looking back along its center at night, light rain, the nearest street lamps already dark so that the foreground is swallowed by shadow, only two dim lamps still lit in the distance above a dull blue sedan with headlights on and a white ambulance van with dark headlights and a small red beacon, one tiny silhouette of a woman with a low ponytail holding a flashlight behind the sedan, premium hand-drawn 2D cinematic horror anime, original mature character design, traditional 2D animation aesthetics, clean controlled dark line art, detailed hand-painted backgrounds, cinematic cel shading, deep atmospheric shadows, grounded Thai architecture, muted blue-gray and dark green palette, restrained emergency red highlights, subtle warm skin tones, dramatic rim lighting, painted atmospheric fog, controlled film grain, layered 2D environments, consistent anatomy, consistent character identity, mature psychological survival horror, high-quality cinematic composition, limited but intentional anime animation, 16:9 framing, no photorealistic skin, no plastic CGI appearance, no childish comedy proportions, no watermark, no random text. STYLE_CODE KHONUDON_SCP_2D_V1.
```
MOTION PROMPT:
```text
Maintain the exact same character identity, face, hairstyle, outfit, props and proportions as the reference image. Restrained realistic anime acting. No facial redesign, no unwanted morphing, no duplicated limbs, no background warping, no new objects.

Street lamps go out one after another, starting from the lamp nearest the camera and moving toward the woman. She turns toward the camera and takes half a step back. Rain continues. Vehicles stay still.

Camera: Locked frame.
Duration: 4.0 seconds.
STYLE_CODE KHONUDON_SCP_2D_V1.
```
NEGATIVE PROMPT:
```text
creature, shape in the darkness, all lamps lit, explosion, sparks, total black frame, photorealistic, 3d render, plastic skin, chibi, childish face, comedy deformation, oversaturated colors, extra fingers, extra limbs, duplicated characters, changing face, changing hairstyle, changing clothing, inconsistent anatomy, deformed hands, floating props, incorrect object placement, random letters, watermark, low quality, blurry face, excessive motion blur, camera distortion, unwanted morphing, identity change, uncontrolled flickering, background warping, rubber-like movement, broken perspective.
```

---

## EP01_SC05_SH02: แสงหายไปจากหน้ามีน

| หัวข้อ | รายละเอียด |
|---|---|
| **SCENE** | SC05: ไฟทั้งถนนดับ |
| **TIME** | 03:34.0-03:38.0 |
| **TARGET DURATION** | 4.0 วินาที |
| **AUDIO ID** | SC05_N01_001#2 |
| **SCRIPT** | แสงหายไปจากหน้ามีน |
| **NARRATION** | ผู้บรรยาย: จากปลายถนน... เข้ามาหาพวกเขา |
| **DIALOGUE** | ไม่มี |
| **EMOTION** | กลั้นหายใจ |
| **CHARACTER ID** | C02_MEEN |
| **COSTUME STATE** | STATE 1 เปียก |
| **PROP ID** | P001_FLASHLIGHT, P002_RADIO, P004_MEDKIT |
| **PROP POSITION** | ไฟฉายมือขวาระดับเอว วิทยุอกซ้าย สายกระเป๋าพาดจากไหล่ขวา |
| **ENVIRONMENT ID** | E003 |
| **CREATURE LEVEL** | L0 |
| **ASSET TYPE** | REUSE_LIGHT |
| **REFERENCE ASSET** | EP01_SC03_SH09_KEY + C02_EXPRESSION (กลัว) |
| **SHOT SIZE** | MCU |
| **CAMERA ANGLE** | ระดับสายตา |
| **CAMERA MOVEMENT** | C02 Slow Push-In 4% |
| **COMPOSITION** | มีนซ้ายของภาพ หันขวา ที่ว่างด้านขวาเปลี่ยนจากถนนเป็นความดำ |
| **CHARACTER POSITION** | ยืนใกล้คนเจ็บ หันไปทางปลายถนน |
| **CHARACTER ACTION** | มองตามไฟที่ดับ แล้วเงยมองเสาเหนือหัว |
| **ACTING BEATS** | ต้น: แสงถนนยังอยู่บนผม · กลาง: ไฟดวงสุดท้ายและไฟหน้ารถเก๋งดับ หน้าจมมืด · ท้าย: ไฟฉายกลายเป็นแสงเดียว มีนยกมันขึ้น |
| **BODY LANGUAGE** | ไหล่ยก มือกำไฟฉาย |
| **FACE EXPRESSION** | กังวลเป็นกลัว ปากปิด |
| **EYE DIRECTION** | ขวา แล้วขึ้นบน แล้วกลับมาขวา |
| **LIP SYNC** | ไม่มี |
| **LIGHTING** | Rim อุ่นจากขวาดับลง เหลือแสงไฟฉายสะท้อนพื้นกับแดงจากซ้าย |
| **COLOR** | เหลืองหายหมด เหลือน้ำเงินเทา แดง |
| **VFX** | V001, V004, V006 หนึ่งครั้ง |
| **SFX** | TEC_POWER_01 หนึ่งครั้ง ใกล้และดังที่สุด, EMO_BREATH_02 |
| **MUSIC** | MUS_SILENCE_01 |
| **AMBIENCE** | เสียงหม้อแปลงหายไป เหลือฝน |
| **MIX PRIORITY** | N01 > ไฟดับ > ลมหายใจ |
| **CUT IN** | T01 |
| **CUT OUT** | T02 J-Cut เสียงมีนเรียกพี่ชัย |
| **MOTION METHOD** | ตัดต่อเอง: ปิด Layer แสงอุ่น + Layer ตาจาก Expression (0 เครดิตวิดีโอ) |
| **CONTINUITY CHECK** | ใช้หน้าปากปิดจาก Expression แทนปากที่เปิดใน SC03_SH09; ไฟหน้ารถเก๋งดับที่ช็อตนี้; ไฟฉายประมาณ 48% |
| **PURPOSE** | พาคนดูจากถนนกว้างมาติดอยู่ในวงแสงเล็กกับมีน |

IMAGE PROMPT:
```text
medium close-up of the same original Thai adult woman paramedic, 26 years old, practical athletic build, oval face, warm light-tan skin, dark brown eyes with subtle tiredness underneath, black hair in a low ponytail, muted red emergency medical jacket, dark gray trousers, black rescue boots, wet hair and jacket, on the left third of the frame facing right on an old Bangkok street during a sudden blackout, lips closed, controlled fear, flashlight at waist level in her right hand giving soft bounced light under her face, black radio with a small green light on her left chest, black pouch strap from her right shoulder, faint red light behind her on the left, solid darkness on the right side of the frame, premium hand-drawn 2D cinematic horror anime, original mature character design, traditional 2D animation aesthetics, clean controlled dark line art, detailed hand-painted backgrounds, cinematic cel shading, deep atmospheric shadows, grounded Thai architecture, muted blue-gray and dark green palette, restrained emergency red highlights, subtle warm skin tones, dramatic rim lighting, painted atmospheric fog, controlled film grain, layered 2D environments, consistent anatomy, consistent character identity, mature psychological survival horror, high-quality cinematic composition, limited but intentional anime animation, 16:9 framing, no photorealistic skin, no plastic CGI appearance, no childish comedy proportions, no watermark, no random text. STYLE_CODE KHONUDON_SCP_2D_V1.
```
MOTION PROMPT:
```text
Maintain the exact same character identity, face, hairstyle, outfit, props and proportions as the reference image. Restrained realistic anime acting. No facial redesign, no unwanted morphing, no duplicated limbs, no background warping, no new objects.

The last warm light on her hair flickers once and disappears. Her eyes look up, then back to the right. She raises the flashlight slightly. One held breath.

Camera: Slow push-in, four percent.
Duration: 4.0 seconds.
STYLE_CODE KHONUDON_SCP_2D_V1.
```
NEGATIVE PROMPT:
```text
open mouth, creature in the darkness, warm light, dry hair, flashlight in the left hand, photorealistic, 3d render, plastic skin, chibi, childish face, comedy deformation, oversaturated colors, extra fingers, extra limbs, duplicated characters, changing face, changing hairstyle, changing clothing, inconsistent anatomy, deformed hands, floating props, incorrect object placement, random letters, watermark, low quality, blurry face, excessive motion blur, camera distortion, unwanted morphing, identity change, uncontrolled flickering, background warping, rubber-like movement, broken perspective.
```

---

## EP01_SC05_SH03: รถสตาร์ตไม่ติด

| หัวข้อ | รายละเอียด |
|---|---|
| **SCENE** | SC05: ไฟทั้งถนนดับ |
| **TIME** | 03:38.0-03:43.0 |
| **TARGET DURATION** | 5.0 วินาที |
| **AUDIO ID** | SC05_V02_001, SC05_V09_001 |
| **SCRIPT** | รถสตาร์ตไม่ติด |
| **NARRATION** | ไม่มี |
| **DIALOGUE** | มีน: พี่ชัย! ยังอยู่ไหมคะ? / พี่ชัย คนขับรถพยาบาล: อยู่! แต่รถสตาร์ตไม่ติดเลย! |
| **EMOTION** | ร้อนรน |
| **CHARACTER ID** | C05_CHAI |
| **COSTUME STATE** | STATE 0 |
| **PROP ID** | P008_AMBULANCE (กุญแจ), P012_CLOCK |
| **PROP POSITION** | มือขวาบิดกุญแจข้างขวาคอพวงมาลัย มือซ้ายกำพวงมาลัย นาฬิกาคอนโซลดับ |
| **ENVIRONMENT ID** | E002 ไฟหน้าปัดดับหมด |
| **CREATURE LEVEL** | L0 |
| **ASSET TYPE** | NEW |
| **REFERENCE ASSET** | C05_TURNAROUND + C05_EXPRESSION (กลัว) + BG_E002 |
| **SHOT SIZE** | MCU |
| **CAMERA ANGLE** | จากเบาะซ้าย ระดับสายตา |
| **CAMERA MOVEMENT** | C10 Handheld เบา |
| **COMPOSITION** | พี่ชัยขวาของภาพ ด้านซ้ายคือกระจกหน้าที่มืดสนิท หน้าต่างคนขับอยู่หลังศีรษะ |
| **CHARACTER POSITION** | ที่นั่งคนขับ เห็นด้านข้างซ้ายของหน้า |
| **CHARACTER ACTION** | บิดกุญแจสองครั้ง มีแต่เสียงแกรก |
| **ACTING BEATS** | ต้น: เสียงมีนมาจากข้างนอก เขาบิดกุญแจซ้ำ · กลาง: ตะโกนตอบโดยยังมองกุญแจ · ท้าย: หยุดบิด เพราะได้ยินอะไรบางอย่างทางหน้าต่างขวา |
| **BODY LANGUAGE** | ไหล่เกร็ง โน้มเข้าหาพวงมาลัย |
| **FACE EXPRESSION** | ร้อนรน เหงื่อซึม |
| **EYE DIRECTION** | กุญแจ แล้วเหลือบไปหน้าต่างขวา |
| **LIP SYNC** | มี: V09 |
| **LIGHTING** | แดงกะพริบผ่านกระจก แสงไฟฉายของมีนแตะเพดานรถแผ่ว ๆ |
| **COLOR** | ดำ แดง น้ำเงินเทา |
| **VFX** | V005, V001 บนกระจก |
| **SFX** | สตาร์ตไม่ติดแกรกสองครั้ง |
| **MUSIC** | MUS_SILENCE_01 |
| **AMBIENCE** | ฝนบนหลังคารถ |
| **MIX PRIORITY** | V02/V09 > แกรก > ฝน |
| **CUT IN** | T02 |
| **CUT OUT** | T01 |
| **MOTION METHOD** | AI Motion ระดับ 4 |
| **CONTINUITY CHECK** | หน้าปัดและนาฬิกาดับ; ไฟแดงหลังคายังติด; หน้าต่างขวาต้องว่างเปล่า |
| **PURPOSE** | ปิดทางหนีด้วยรถ และส่งต่อความกลัวไปฝั่งพี่ชัย |

IMAGE PROMPT:
```text
medium close-up from the left passenger seat inside a dark right-hand-drive ambulance cab at night, the same original Thai man, 48 years old, stocky build, round weathered face, short graying black hair, thin mustache, dark navy polo shirt under a muted red safety vest, on the right side of the frame in profile, right hand turning the ignition key on the right side of the steering column, left hand gripping the wheel, anxious sweating face, all dashboard lights and the clock dark, rain on the black windshield at the left, soft red pulses of light, dark driver's window behind his head, premium hand-drawn 2D cinematic horror anime, original mature character design, traditional 2D animation aesthetics, clean controlled dark line art, detailed hand-painted backgrounds, cinematic cel shading, deep atmospheric shadows, grounded Thai architecture, muted blue-gray and dark green palette, restrained emergency red highlights, subtle warm skin tones, dramatic rim lighting, painted atmospheric fog, controlled film grain, layered 2D environments, consistent anatomy, consistent character identity, mature psychological survival horror, high-quality cinematic composition, limited but intentional anime animation, 16:9 framing, no photorealistic skin, no plastic CGI appearance, no childish comedy proportions, no watermark, no random text. STYLE_CODE KHONUDON_SCP_2D_V1.
```
MOTION PROMPT:
```text
Maintain the exact same character identity, face, hairstyle, outfit, props and proportions as the reference image. Restrained realistic anime acting. No facial redesign, no unwanted morphing, no duplicated limbs, no background warping, no new objects.

He turns the key twice with short sharp movements and calls out toward the street. Then his hand stops. His eyes slowly shift toward the driver's window behind him.

Camera: Very slight handheld movement.
Duration: 5.0 seconds.
STYLE_CODE KHONUDON_SCP_2D_V1.
```
NEGATIVE PROMPT:
```text
dashboard lights on, face at the window, hand on the glass, steering wheel on the left, left hand on the key, photorealistic, 3d render, plastic skin, chibi, childish face, comedy deformation, oversaturated colors, extra fingers, extra limbs, duplicated characters, changing face, changing hairstyle, changing clothing, inconsistent anatomy, deformed hands, floating props, incorrect object placement, random letters, watermark, low quality, blurry face, excessive motion blur, camera distortion, unwanted morphing, identity change, uncontrolled flickering, background warping, rubber-like movement, broken perspective.
```

---

## EP01_SC05_SH04: เมืองทั้งแถบหายไป

| หัวข้อ | รายละเอียด |
|---|---|
| **SCENE** | SC05: ไฟทั้งถนนดับ |
| **TIME** | 03:43.0-03:51.0 |
| **TARGET DURATION** | 8.0 วินาที |
| **AUDIO ID** | SC05_N01_002 |
| **SCRIPT** | เมืองทั้งแถบหายไป |
| **NARRATION** | ผู้บรรยาย: แล้วมันไม่ใช่แค่ถนนเส้นนี้นะ ไกลออกไป ตึกทั้งแถบ... ก็หายไปในความมืดเหมือนกัน |
| **DIALOGUE** | ไม่มี |
| **EMOTION** | ใหญ่เกินจะเข้าใจ |
| **CHARACTER ID** | ไม่มี |
| **COSTUME STATE** | ไม่มี |
| **PROP ID** | ไม่มี |
| **PROP POSITION** | ไม่มี |
| **ENVIRONMENT ID** | E001B มองเหนือหลังคาไปเห็นตึกของ E001A |
| **CREATURE LEVEL** | L0 |
| **ASSET TYPE** | REUSE_CROP + REUSE_LIGHT |
| **REFERENCE ASSET** | EP01_SC01_SH01_BG (ครึ่งบน) + BG_E001B (หลังคาตึกแถว) |
| **SHOT SIZE** | EWS |
| **CAMERA ANGLE** | เงยจากถนนขึ้นไปเหนือหลังคา |
| **CAMERA MOVEMENT** | C06 Tilt Up ช้า |
| **COMPOSITION** | หลังคาเป็นแถบดำหนึ่งในสามล่าง ตึกไกลเรียงตรงกลาง ท้องฟ้าว่างด้านบน |
| **CHARACTER POSITION** | ไม่มี |
| **CHARACTER ACTION** | ตึกดับเป็นกลุ่ม |
| **ACTING BEATS** | ต้น: หลังคามืดบังภาพ · กลาง: กล้องพ้นหลังคา เห็นตึกไกลยังสว่าง · ท้าย: ตึกดับจากขวาไปซ้ายสามจังหวะ เหลือเส้นขอบ |
| **BODY LANGUAGE** | ไม่มี |
| **FACE EXPRESSION** | ไม่มี |
| **EYE DIRECTION** | ไม่มี |
| **LIP SYNC** | ไม่มี |
| **LIGHTING** | หน้าต่างอุ่นไกล ๆ หายไป ฟ้าสะท้อนจาง |
| **COLOR** | เหลืองอุ่น → น้ำเงินเทาเข้ม |
| **VFX** | V020, V001, V002 |
| **SFX** | TEC_POWER_01 ไกลมาก แล้วเสียงคนฮือไกล ๆ จาก AMB_CITY_01 ที่ขาดหายไป |
| **MUSIC** | MUS_DRONE_01 เข้าเบา |
| **AMBIENCE** | AMB_CITY_02 |
| **MIX PRIORITY** | N01 > ดนตรี > เมืองไกล |
| **CUT IN** | T01 |
| **CUT OUT** | T11 ทุกเสียงหายพร้อมไฟตึกสุดท้าย |
| **MOTION METHOD** | ตัดต่อเอง: ครอปครึ่งบนของ SC01_SH01 + Layer หลังคา (0 เครดิต) |
| **CONTINUITY CHECK** | เป็นเหตุการณ์เดียวกับ SC01_SH02; ต้องมีภาพ SC01_SH01 ขนาดใหญ่พอให้ครอปแล้วคม; ถ้าไม่คมจึงใช้ Prompt นี้ |
| **PURPOSE** | ต่อเหตุการณ์กับ Cold Open ให้คนดูเข้าใจว่าเรากลับมาถึงจุดเดิมแล้ว |

IMAGE PROMPT:
```text
view looking up from an old Bangkok street at night over the black silhouettes of shophouse roofs and tangled power cables toward distant concrete apartment towers, half of the towers already completely dark and the rest with a few warm windows, light rain, low clouds, large empty night sky, premium hand-drawn 2D cinematic horror anime, original mature character design, traditional 2D animation aesthetics, clean controlled dark line art, detailed hand-painted backgrounds, cinematic cel shading, deep atmospheric shadows, grounded Thai architecture, muted blue-gray and dark green palette, restrained emergency red highlights, subtle warm skin tones, dramatic rim lighting, painted atmospheric fog, controlled film grain, layered 2D environments, consistent anatomy, consistent character identity, mature psychological survival horror, high-quality cinematic composition, limited but intentional anime animation, 16:9 framing, no photorealistic skin, no plastic CGI appearance, no childish comedy proportions, no watermark, no random text. STYLE_CODE KHONUDON_SCP_2D_V1.
```
MOTION PROMPT:
```text
Maintain the exact same character identity, face, hairstyle, outfit, props and proportions as the reference image. Restrained realistic anime acting. No facial redesign, no unwanted morphing, no duplicated limbs, no background warping, no new objects.

The view rises slowly above the dark rooftops. Distant towers lose their window lights in three groups, from right to left, until only their outlines remain. Clouds drift very slowly.

Camera: Slow tilt up.
Duration: 8.0 seconds.
STYLE_CODE KHONUDON_SCP_2D_V1.
```
NEGATIVE PROMPT:
```text
famous landmarks, fire, airplanes, people, lightning, photorealistic, 3d render, plastic skin, chibi, childish face, comedy deformation, oversaturated colors, extra fingers, extra limbs, duplicated characters, changing face, changing hairstyle, changing clothing, inconsistent anatomy, deformed hands, floating props, incorrect object placement, random letters, watermark, low quality, blurry face, excessive motion blur, camera distortion, unwanted morphing, identity change, uncontrolled flickering, background warping, rubber-like movement, broken perspective.
```

---

## EP01_SC05_SH05: เสียงลากผ่านพื้นถนน

| หัวข้อ | รายละเอียด |
|---|---|
| **SCENE** | SC05: ไฟทั้งถนนดับ |
| **TIME** | 03:51.0-03:58.0 |
| **TARGET DURATION** | 7.0 วินาที |
| **AUDIO ID** | SC05_N01_003#1 |
| **SCRIPT** | เสียงลากผ่านพื้นถนน |
| **NARRATION** | ผู้บรรยาย: แล้วเธอก็ได้ยินเสียงหนึ่ง ไม่ดังมาก คล้ายอะไรสักอย่าง กำลังลากตัวเองผ่านพื้นถนน |
| **DIALOGUE** | ไม่มี |
| **EMOTION** | เงี่ยหูฟัง |
| **CHARACTER ID** | ไม่มี |
| **COSTUME STATE** | ไม่มี |
| **PROP ID** | P001_FLASHLIGHT |
| **PROP POSITION** | ลำแสงมาจากซ้าย ไฟฉายอยู่นอกกรอบในมือขวามีน |
| **ENVIRONMENT ID** | E001B ผิวถนนไปทางปลายถนน |
| **CREATURE LEVEL** | L0 |
| **ASSET TYPE** | NEW |
| **REFERENCE ASSET** | BG_E001B |
| **SHOT SIZE** | POV / Low Ground WS |
| **CAMERA ANGLE** | ต่ำเหนือพื้น มองไปขวาภาพ |
| **CAMERA MOVEMENT** | C18 Low Ground Tracking ช้ามาก |
| **COMPOSITION** | วงแสงอยู่ซ้าย แอ่งน้ำอยู่ขอบระหว่างแสงกับมืด ครึ่งขวาดำแต่ยังเห็นเนื้อถนน |
| **CHARACTER POSITION** | ไม่มี |
| **CHARACTER ACTION** | ไม่มีอะไรในภาพขยับ นอกจากแสงและน้ำ |
| **ACTING BEATS** | ต้น: แสงกวาดถนนว่าง · กลาง: เสียงครูดครั้งแรก แสงหยุด · ท้าย: วงน้ำในแอ่งนอกวงแสงสั่นสวนทางกับฝน |
| **BODY LANGUAGE** | ไม่มี |
| **FACE EXPRESSION** | ไม่มี |
| **EYE DIRECTION** | ไม่มี |
| **LIP SYNC** | ไม่มี |
| **LIGHTING** | ลำแสงไฟฉายเหลืองอ่อน ขอบแดงจากซ้าย |
| **COLOR** | ดำ น้ำเงินเทา เหลืองอ่อน |
| **VFX** | V004, V001, V017 |
| **SFX** | HOR_SCRAPE_01 สองครั้ง ไกลด้านขวา เว้น 1.5 วินาที |
| **MUSIC** | MUS_SILENCE_01 |
| **AMBIENCE** | AMB_RAIN_01 ลด 6 dB |
| **MIX PRIORITY** | N01 > HOR_SCRAPE_01 > ฝน |
| **CUT IN** | T11 |
| **CUT OUT** | T05 |
| **MOTION METHOD** | ตัดต่อเอง: Mask ลำแสง + วงน้ำเพิ่มหนึ่งชุด (0 เครดิตวิดีโอ) |
| **CONTINUITY CHECK** | เสียงมาจากขวา คือปลายถนน; ห้ามเห็นตัว |
| **PURPOSE** | เสียงประจำ S01 ในเวลาจริงครั้งแรก ให้หูรู้ก่อนตา |

IMAGE PROMPT:
```text
very low view just above wet asphalt on an old Bangkok street during a blackout, a pale yellow flashlight beam entering from the left and ending in the middle of the road, a shallow puddle exactly at the border between light and darkness, unusual rings on its surface, the right half of the frame fading into deep readable shadow, light rain, closed shutters barely visible, premium hand-drawn 2D cinematic horror anime, original mature character design, traditional 2D animation aesthetics, clean controlled dark line art, detailed hand-painted backgrounds, cinematic cel shading, deep atmospheric shadows, grounded Thai architecture, muted blue-gray and dark green palette, restrained emergency red highlights, subtle warm skin tones, dramatic rim lighting, painted atmospheric fog, controlled film grain, layered 2D environments, consistent anatomy, consistent character identity, mature psychological survival horror, high-quality cinematic composition, limited but intentional anime animation, 16:9 framing, no photorealistic skin, no plastic CGI appearance, no childish comedy proportions, no watermark, no random text. STYLE_CODE KHONUDON_SCP_2D_V1.
```
MOTION PROMPT:
```text
Maintain the exact same character identity, face, hairstyle, outfit, props and proportions as the reference image. Restrained realistic anime acting. No facial redesign, no unwanted morphing, no duplicated limbs, no background warping, no new objects.

The flashlight beam sweeps slowly to the right and stops. Rain falls evenly. At the edge of the light, one set of wider ripples spreads across the puddle from the dark side. Nothing else appears.

Camera: Extremely slow low forward movement.
Duration: 7.0 seconds.
STYLE_CODE KHONUDON_SCP_2D_V1.
```
NEGATIVE PROMPT:
```text
creature, hand, footprints, eyes, person standing in the dark, photorealistic, 3d render, plastic skin, chibi, childish face, comedy deformation, oversaturated colors, extra fingers, extra limbs, duplicated characters, changing face, changing hairstyle, changing clothing, inconsistent anatomy, deformed hands, floating props, incorrect object placement, random letters, watermark, low quality, blurry face, excessive motion blur, camera distortion, unwanted morphing, identity change, uncontrolled flickering, background warping, rubber-like movement, broken perspective.
```

---

## EP01_SC05_SH06: สายตาคนเจ็บตามเสียง

| หัวข้อ | รายละเอียด |
|---|---|
| **SCENE** | SC05: ไฟทั้งถนนดับ |
| **TIME** | 03:58.0-04:03.5 |
| **TARGET DURATION** | 5.5 วินาที |
| **AUDIO ID** | SC05_N01_003#2 |
| **SCRIPT** | สายตาคนเจ็บตามเสียง |
| **NARRATION** | ผู้บรรยาย: มันไม่ได้วิ่ง... แต่มันกำลังเข้ามาใกล้ |
| **DIALOGUE** | ไม่มี |
| **EMOTION** | รู้ว่ากำลังจะเกิดอะไร |
| **CHARACTER ID** | C06_INJURED |
| **COSTUME STATE** | STATE 4 เปียก |
| **PROP ID** | ไม่มี |
| **PROP POSITION** | ไม่มี |
| **ENVIRONMENT ID** | E003 |
| **CREATURE LEVEL** | L0 |
| **ASSET TYPE** | REUSE_LIGHT |
| **REFERENCE ASSET** | EP01_SC04_SH02_KEY + C06_EXPRESSION |
| **SHOT SIZE** | ECU ดวงตา |
| **CAMERA ANGLE** | เดียวกับ SC04_SH02 |
| **CAMERA MOVEMENT** | C20 Locked Frame |
| **COMPOSITION** | ครอปดวงตาเต็มความกว้างภาพ สันจมูกแบ่งแสงกับเงา |
| **CHARACTER POSITION** | พิงกำแพง |
| **CHARACTER ACTION** | ขยับแค่ลูกตา |
| **ACTING BEATS** | ต้น: ตาอยู่ขวาสุด · กลาง: เลื่อนมาตรงกลางทีละช่วงตามเสียงครูด · ท้าย: ถึงซ้ายล่าง ใต้รถพยาบาล แล้วค้าง |
| **BODY LANGUAGE** | ลมหายใจหยุด |
| **FACE EXPRESSION** | นิ่ง ยอมรับ |
| **EYE DIRECTION** | ขวา → กลาง → ซ้ายล่าง |
| **LIP SYNC** | ไม่มี |
| **LIGHTING** | แดงกะพริบจากซ้าย ไฟฉายสะท้อนจาง |
| **COLOR** | ผิวซีด แดง ดำ |
| **VFX** | V005, V015 |
| **SFX** | HOR_SCRAPE_01 สามครั้ง แพนจากขวาไปซ้ายตรงกับลูกตา |
| **MUSIC** | MUS_SILENCE_01 |
| **AMBIENCE** | AMB_RAIN_01 เบามาก |
| **MIX PRIORITY** | N01 > HOR_SCRAPE_01 > ความเงียบ |
| **CUT IN** | T05 |
| **CUT OUT** | T05 |
| **MOTION METHOD** | ตัดต่อเอง: ครอป SC04_SH02 + Layer ลูกตา 3 ตำแหน่ง (0 เครดิต) |
| **CONTINUITY CHECK** | ทิศเสียงกับทิศตาต้องตรงกัน; คนฟังลำโพงมือถือไม่ได้ยินการแพน ลูกตาจึงเป็นตัวบอกหลัก |
| **PURPOSE** | แสดงเส้นทางของสิ่งที่มองไม่เห็น |

IMAGE PROMPT:
```text
extreme close-up of the eyes and nose bridge of the same original Thai man, early forties, lean build, gaunt tired face, light stubble, short wet black hair, wet beige long-sleeve work shirt, dark brown trousers, worn gray canvas shoe on the right foot only, left foot bare, wet skin, half in shadow, eyes looking toward the far right side of the frame, faint red light from the left, completely still expression of dread, premium hand-drawn 2D cinematic horror anime, original mature character design, traditional 2D animation aesthetics, clean controlled dark line art, detailed hand-painted backgrounds, cinematic cel shading, deep atmospheric shadows, grounded Thai architecture, muted blue-gray and dark green palette, restrained emergency red highlights, subtle warm skin tones, dramatic rim lighting, painted atmospheric fog, controlled film grain, layered 2D environments, consistent anatomy, consistent character identity, mature psychological survival horror, high-quality cinematic composition, limited but intentional anime animation, 16:9 framing, no photorealistic skin, no plastic CGI appearance, no childish comedy proportions, no watermark, no random text. STYLE_CODE KHONUDON_SCP_2D_V1.
```
MOTION PROMPT:
```text
Maintain the exact same character identity, face, hairstyle, outfit, props and proportions as the reference image. Restrained realistic anime acting. No facial redesign, no unwanted morphing, no duplicated limbs, no background warping, no new objects.

Only his eyes move. They travel from the far right to the center and then to the lower left in three small separate steps, and stop there. No blink. The face stays still.

Camera: Locked frame.
Duration: 5.5 seconds.
STYLE_CODE KHONUDON_SCP_2D_V1.
```
NEGATIVE PROMPT:
```text
reflection of a creature in the eyes, tears, blinking repeatedly, eyebrows deforming, glasses, photorealistic, 3d render, plastic skin, chibi, childish face, comedy deformation, oversaturated colors, extra fingers, extra limbs, duplicated characters, changing face, changing hairstyle, changing clothing, inconsistent anatomy, deformed hands, floating props, incorrect object placement, random letters, watermark, low quality, blurry face, excessive motion blur, camera distortion, unwanted morphing, identity change, uncontrolled flickering, background warping, rubber-like movement, broken perspective.
```

---

## EP01_SC05_SH07: มีนถามว่าเสียงอะไร

| หัวข้อ | รายละเอียด |
|---|---|
| **SCENE** | SC05: ไฟทั้งถนนดับ |
| **TIME** | 04:03.5-04:06.5 |
| **TARGET DURATION** | 3.0 วินาที |
| **AUDIO ID** | SC05_V02_002 |
| **SCRIPT** | มีนถามว่าเสียงอะไร |
| **NARRATION** | ไม่มี |
| **DIALOGUE** | มีน: เมื่อกี้... เสียงอะไรคะ? |
| **EMOTION** | ระวังเสียงตัวเอง |
| **CHARACTER ID** | C02_MEEN, C06_INJURED (ไหล่) |
| **COSTUME STATE** | มีน 1 |
| **PROP ID** | P002_RADIO, P001_FLASHLIGHT, P008_AMBULANCE |
| **PROP POSITION** | วิทยุอกซ้าย ไฟฉายมือขวาชี้พื้น |
| **ENVIRONMENT ID** | E003 |
| **CREATURE LEVEL** | L0 |
| **ASSET TYPE** | REUSE_LIGHT |
| **REFERENCE ASSET** | EP01_SC04_SH05_KEY + C02_MOUTH |
| **SHOT SIZE** | OTS / MCU |
| **CAMERA ANGLE** | เดียวกับ SC04_SH05 |
| **CAMERA MOVEMENT** | C01 Static |
| **COMPOSITION** | กรอบ SC04_SH05 แต่ไฟหน้ารถดับ รถเหลือเป็นเงาก้อนดำกับจุดแดง |
| **CHARACTER POSITION** | กลางขวา |
| **CHARACTER ACTION** | หันไปซ้ายครึ่งหน้า ถามพี่ชัย |
| **ACTING BEATS** | ต้น: มีนย่อลงข้างคนเจ็บ · กลาง: หันหน้าไปทางรถแล้วถามเบา · ท้าย: รอคำตอบ ไม่กล้าหายใจ |
| **BODY LANGUAGE** | มือซ้ายยื่นไปแตะไหล่คนเจ็บ |
| **FACE EXPRESSION** | กังวล ปากเปิดเล็ก |
| **EYE DIRECTION** | ไปที่รถ |
| **LIP SYNC** | มี: V02 สั้น |
| **LIGHTING** | ไฟฉายสะท้อนพื้น แดงจากหลัง |
| **COLOR** | น้ำเงินเทา แดง ผิวอุ่นจาง |
| **VFX** | V001, V005, V012 |
| **SFX** | ไม่มี เสียงครูดหยุดก่อนเธอพูด |
| **MUSIC** | MUS_SILENCE_01 |
| **AMBIENCE** | AMB_RAIN_01 |
| **MIX PRIORITY** | V02 > ความเงียบ |
| **CUT IN** | T05 |
| **CUT OUT** | T05 |
| **MOTION METHOD** | ตัดต่อเอง: ปิดไฟหน้า + Mouth Sheet 3 รูป (0 เครดิตวิดีโอ) |
| **CONTINUITY CHECK** | เสียงครูดหยุดทุกครั้งที่มีคนพูด เป็นกติกาที่คนดูช่างสังเกตจับได้; ไฟหน้ารถดับ |
| **PURPOSE** | มีนยังไม่รู้ว่าสิ่งนั้นกำลังฟังเธออยู่ |

IMAGE PROMPT:
```text
over-the-shoulder medium close-up at night during a blackout, dark shoulder of a man in a wet beige shirt on the right edge, the same original Thai adult woman paramedic, 26 years old, practical athletic build, oval face, warm light-tan skin, dark brown eyes with subtle tiredness underneath, black hair in a low ponytail, muted red emergency medical jacket, dark gray trousers, black rescue boots, wet hair and jacket, crouching at center right, head turned halfway toward the left, speaking very quietly, black radio with a small green light on her left chest, soft flashlight bounce from the ground, behind her on the left the dark shape of an ambulance van with headlights off and only a small red beacon glowing, premium hand-drawn 2D cinematic horror anime, original mature character design, traditional 2D animation aesthetics, clean controlled dark line art, detailed hand-painted backgrounds, cinematic cel shading, deep atmospheric shadows, grounded Thai architecture, muted blue-gray and dark green palette, restrained emergency red highlights, subtle warm skin tones, dramatic rim lighting, painted atmospheric fog, controlled film grain, layered 2D environments, consistent anatomy, consistent character identity, mature psychological survival horror, high-quality cinematic composition, limited but intentional anime animation, 16:9 framing, no photorealistic skin, no plastic CGI appearance, no childish comedy proportions, no watermark, no random text. STYLE_CODE KHONUDON_SCP_2D_V1.
```
MOTION PROMPT:
```text
Maintain the exact same character identity, face, hairstyle, outfit, props and proportions as the reference image. Restrained realistic anime acting. No facial redesign, no unwanted morphing, no duplicated limbs, no background warping, no new objects.

She turns her head halfway toward the dark ambulance and speaks one short quiet phrase with small mouth movement. Then she waits without breathing.

Camera: Static.
Duration: 3.0 seconds.
STYLE_CODE KHONUDON_SCP_2D_V1.
```
NEGATIVE PROMPT:
```text
headlights on, shouting, creature near the ambulance, radio on the right chest, photorealistic, 3d render, plastic skin, chibi, childish face, comedy deformation, oversaturated colors, extra fingers, extra limbs, duplicated characters, changing face, changing hairstyle, changing clothing, inconsistent anatomy, deformed hands, floating props, incorrect object placement, random letters, watermark, low quality, blurry face, excessive motion blur, camera distortion, unwanted morphing, identity change, uncontrolled flickering, background warping, rubber-like movement, broken perspective.
```

---

## EP01_SC05_SH08: พี่ชัยเห็นบางอย่างฝั่งเขา

| หัวข้อ | รายละเอียด |
|---|---|
| **SCENE** | SC05: ไฟทั้งถนนดับ |
| **TIME** | 04:06.5-04:11.5 |
| **TARGET DURATION** | 5.0 วินาที |
| **AUDIO ID** | SC05_V09_002 |
| **SCRIPT** | พี่ชัยเห็นบางอย่างฝั่งเขา |
| **NARRATION** | ไม่มี |
| **DIALOGUE** | พี่ชัย คนขับรถพยาบาล: พี่ไม่รู้ แต่มีน... อย่าเดินมาฝั่งพี่นะ |
| **EMOTION** | กลัวแต่พยายามให้เสียงนิ่ง |
| **CHARACTER ID** | C05_CHAI |
| **COSTUME STATE** | STATE 0 |
| **PROP ID** | P008_AMBULANCE |
| **PROP POSITION** | มือขวาวางขอบหน้าต่าง กระจกลดลงครึ่งหนึ่ง |
| **ENVIRONMENT ID** | นอกหน้าต่างคนขับ E001B ฝั่งถนน |
| **CREATURE LEVEL** | L0 |
| **ASSET TYPE** | NEW |
| **REFERENCE ASSET** | C05_TURNAROUND + C05_EXPRESSION (กลัว) + P008_MASTER |
| **SHOT SIZE** | CU |
| **CAMERA ANGLE** | จากนอกรถ ต่ำกว่าหน้าต่าง เงยขึ้น |
| **CAMERA MOVEMENT** | C02 Slow Push-In 4% |
| **COMPOSITION** | หน้าอยู่ในกรอบหน้าต่าง ขอบประตูดำกินครึ่งล่าง คนดูอยู่ในตำแหน่งของสิ่งที่เขามอง |
| **CHARACTER POSITION** | ที่นั่งคนขับ |
| **CHARACTER ACTION** | ก้มมอง พูดเบาแต่ชัด |
| **ACTING BEATS** | ต้น: เขาจ้องพื้นถนนใต้หน้าต่าง · กลาง: พูดกับมีนโดยไม่ละสายตา · ท้าย: ค่อย ๆ ดึงมือขวากลับเข้าในรถ |
| **BODY LANGUAGE** | แข็งเกร็ง ขยับแค่มือ |
| **FACE EXPRESSION** | ตาค้าง ฝืนให้เสียงปกติ |
| **EYE DIRECTION** | ลงต่ำ เฉียดกล้อง ไม่มองกล้องตรง |
| **LIP SYNC** | มี: V09 |
| **LIGHTING** | แดงกะพริบจากหลังคาลงบนหน้าผาก เงาใต้ตา |
| **COLOR** | แดง ดำ น้ำเงินเทา |
| **VFX** | V001, V005, V012 |
| **SFX** | มือถูขอบกระจกเปียก |
| **MUSIC** | MUS_DRONE_01 เบามาก |
| **AMBIENCE** | AMB_RAIN_01 |
| **MIX PRIORITY** | V09 > ฝน > ดนตรี |
| **CUT IN** | T05 |
| **CUT OUT** | T12 Delayed Reveal |
| **MOTION METHOD** | AI Motion ระดับ 4 |
| **CONTINUITY CHECK** | ฝั่งคนขับคือฝั่งถนน; เป็นภาพใกล้สุดท้ายของพี่ชัยที่เห็นหน้าชัดก่อนหายไป; ห้ามเฉลยว่าเขาเห็นอะไร |
| **PURPOSE** | เขาเห็นแล้วแต่เลือกปกป้องมีน และเป็นภาพจำก่อนการหายตัว |

IMAGE PROMPT:
```text
low angle close-up from outside the driver's window of a white ambulance van on a dark wet street at night, the same original Thai man, 48 years old, stocky build, round weathered face, short graying black hair, thin mustache, dark navy polo shirt under a muted red safety vest, framed by the half-lowered window, right hand resting on the wet window edge, staring down at the road just below the camera with wide controlled fear, speaking quietly, red beacon light falling on his forehead from above, black door panel filling the lower half of the frame, premium hand-drawn 2D cinematic horror anime, original mature character design, traditional 2D animation aesthetics, clean controlled dark line art, detailed hand-painted backgrounds, cinematic cel shading, deep atmospheric shadows, grounded Thai architecture, muted blue-gray and dark green palette, restrained emergency red highlights, subtle warm skin tones, dramatic rim lighting, painted atmospheric fog, controlled film grain, layered 2D environments, consistent anatomy, consistent character identity, mature psychological survival horror, high-quality cinematic composition, limited but intentional anime animation, 16:9 framing, no photorealistic skin, no plastic CGI appearance, no childish comedy proportions, no watermark, no random text. STYLE_CODE KHONUDON_SCP_2D_V1.
```
MOTION PROMPT:
```text
Maintain the exact same character identity, face, hairstyle, outfit, props and proportions as the reference image. Restrained realistic anime acting. No facial redesign, no unwanted morphing, no duplicated limbs, no background warping, no new objects.

He keeps staring down at the road while speaking quietly with restrained mouth movement. After the last word he slowly withdraws his right hand from the window edge into the cab.

Camera: Slow push-in, four percent.
Duration: 5.0 seconds.
STYLE_CODE KHONUDON_SCP_2D_V1.
```
NEGATIVE PROMPT:
```text
looking straight into the camera, creature, hand reaching up, screaming, broken glass, left hand on the window, photorealistic, 3d render, plastic skin, chibi, childish face, comedy deformation, oversaturated colors, extra fingers, extra limbs, duplicated characters, changing face, changing hairstyle, changing clothing, inconsistent anatomy, deformed hands, floating props, incorrect object placement, random letters, watermark, low quality, blurry face, excessive motion blur, camera distortion, unwanted morphing, identity change, uncontrolled flickering, background warping, rubber-like movement, broken perspective.
```

---

## EP01_SC05_SH09: รอยลากข้างรถ

| หัวข้อ | รายละเอียด |
|---|---|
| **SCENE** | SC05: ไฟทั้งถนนดับ |
| **TIME** | 04:11.5-04:14.0 |
| **TARGET DURATION** | 2.5 วินาที |
| **AUDIO ID** | ไม่มีเสียงพูด |
| **SCRIPT** | รอยลากข้างรถ |
| **NARRATION** | ไม่มี |
| **DIALOGUE** | ไม่มี |
| **EMOTION** | ขนลุก |
| **CHARACTER ID** | ไม่มี |
| **COSTUME STATE** | ไม่มี |
| **PROP ID** | P008_AMBULANCE |
| **PROP POSITION** | ล้อหน้าขวาของรถอยู่ขอบซ้ายภาพ |
| **ENVIRONMENT ID** | E001B พื้นถนนฝั่งคนขับ |
| **CREATURE LEVEL** | L1 (ร่องรอย) |
| **ASSET TYPE** | NEW |
| **REFERENCE ASSET** | P008_MASTER + BG_E001B |
| **SHOT SIZE** | Low Ground CU |
| **CAMERA ANGLE** | ติดพื้น |
| **CAMERA MOVEMENT** | C04 Pan Left ช้า |
| **COMPOSITION** | รอยกว้างหนึ่งเส้นพาตาจากมืดขวาไปล้อรถซ้าย |
| **CHARACTER POSITION** | ไม่มี |
| **CHARACTER ACTION** | ไม่มีใคร มีแต่ฝนที่ลบรอย |
| **ACTING BEATS** | ต้น: รอยน้ำถูกปาดจากขวา · กลาง: ตามรอยมาทางซ้าย · ท้าย: รอยหยุดห่างล้อหน้าหนึ่งช่วงแขน แล้วหยดฝนเริ่มลบมัน |
| **BODY LANGUAGE** | ไม่มี |
| **FACE EXPRESSION** | ไม่มี |
| **EYE DIRECTION** | ไม่มี |
| **LIP SYNC** | ไม่มี |
| **LIGHTING** | แดงกะพริบเผยรอยทีละจังหวะ |
| **COLOR** | ดำ แดง น้ำเงินเทา |
| **VFX** | V001, V010, V019 |
| **SFX** | เงียบ แล้ว HOR_SCRAPE_01 หนึ่งครั้งใกล้มาก หลังตัดดำ 0.3 วินาที |
| **MUSIC** | MUS_SILENCE_01 |
| **AMBIENCE** | AMB_RAIN_01 |
| **MIX PRIORITY** | ความเงียบ > ฝน |
| **CUT IN** | T12 |
| **CUT OUT** | T09 เสียงครูดข้ามไป SC06 |
| **MOTION METHOD** | ตัดต่อเอง: ภาพกว้างแล้วแพนครอป + Mask แดง (0 เครดิตวิดีโอ) |
| **CONTINUITY CHECK** | รอยเป็นน้ำถูกปาด ไม่ใช่เลือด; รอยยังไม่ถึงใต้รถ เพราะเสียงจะไปหยุดใต้รถใน SC06_SH01; สร้างภาพกว้างพอให้แพน |
| **PURPOSE** | ยืนยันว่ามีบางอย่างมาถึงแล้ว และส่งเข้า SC06 |

IMAGE PROMPT:
```text
ground-level close view of wet asphalt beside the front right wheel of a stopped white ambulance van at night, one broad smeared drag trail through the thin layer of rainwater coming from the dark right side and stopping about an arm's length before the wheel, soft red light reflecting along the trail, raindrops beginning to erase it, wheel at the left edge of the frame, premium hand-drawn 2D cinematic horror anime, original mature character design, traditional 2D animation aesthetics, clean controlled dark line art, detailed hand-painted backgrounds, cinematic cel shading, deep atmospheric shadows, grounded Thai architecture, muted blue-gray and dark green palette, restrained emergency red highlights, subtle warm skin tones, dramatic rim lighting, painted atmospheric fog, controlled film grain, layered 2D environments, consistent anatomy, consistent character identity, mature psychological survival horror, high-quality cinematic composition, limited but intentional anime animation, 16:9 framing, no photorealistic skin, no plastic CGI appearance, no childish comedy proportions, no watermark, no random text. STYLE_CODE KHONUDON_SCP_2D_V1.
```
MOTION PROMPT:
```text
Maintain the exact same character identity, face, hairstyle, outfit, props and proportions as the reference image. Restrained realistic anime acting. No facial redesign, no unwanted morphing, no duplicated limbs, no background warping, no new objects.

Red light pulses once and reveals the smeared trail. Raindrops slowly blur its edges. Nothing else moves. The wheel stays still.

Camera: Slow pan left along the trail.
Duration: 2.5 seconds.
STYLE_CODE KHONUDON_SCP_2D_V1.
```
NEGATIVE PROMPT:
```text
blood, footprints, handprint, creature, claw marks, slime, photorealistic, 3d render, plastic skin, chibi, childish face, comedy deformation, oversaturated colors, extra fingers, extra limbs, duplicated characters, changing face, changing hairstyle, changing clothing, inconsistent anatomy, deformed hands, floating props, incorrect object placement, random letters, watermark, low quality, blurry face, excessive motion blur, camera distortion, unwanted morphing, identity change, uncontrolled flickering, background warping, rubber-like movement, broken perspective.
```
