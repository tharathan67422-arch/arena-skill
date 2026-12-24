<!-- สร้างโดย tools/build.py: แก้ที่ tools/ep01_voice.py หรือ tools/ep01_shots.py แล้วรันใหม่ -->
# SC03: ถนนที่เงียบเกินไป: Shot-by-Shot

10 ช็อต · 52.0 วินาที · **ทุกเวลาเป็นค่าประเมินจากจำนวนตัวอักษร ยังไม่มีเสียงจริง**

- ภาพ AI ใหม่ 7 · ช็อตที่ใช้ภาพเดิม 3 · กราฟิกตัวอักษร 0
- ช็อตที่ใช้ AI Motion 2 · ช็อตที่ขยับในโปรแกรมตัดต่อ 8
- ถ้าเครื่องมือวิดีโอให้ความยาวตายตัว ให้สร้างยาวกว่าเป้าแล้วตัดออก ห้ามยืดภาพ
- ช็อตที่ใช้ภาพเดิมมี IMAGE PROMPT ไว้สำรองเท่านั้น ลองใช้ภาพเดิมก่อน

---

## EP01_SC03_SH01: รถพยาบาลเข้าถนนสายเก่า

| หัวข้อ | รายละเอียด |
|---|---|
| **SCENE** | SC03: ถนนที่เงียบเกินไป |
| **TIME** | 01:57.5-02:03.0 |
| **TARGET DURATION** | 5.5 วินาที |
| **AUDIO ID** | SC03_N01_001#1 |
| **SCRIPT** | รถพยาบาลเข้าถนนสายเก่า |
| **NARRATION** | ผู้บรรยาย: พอรถพยาบาลเลี้ยวเข้าถนนเส้นนั้น มีนก็รู้ทันทีว่ามันไม่ปกติ |
| **DIALOGUE** | ไม่มี |
| **EMOTION** | ระแวง |
| **CHARACTER ID** | ไม่มี (คนในรถเป็นเงา) |
| **COSTUME STATE** | ไม่มี |
| **PROP ID** | P008_AMBULANCE |
| **PROP POSITION** | รถเคลื่อนจากซ้ายเข้ากลางภาพ หันขวา ไฟหน้าและไฟฉุกเฉินติด |
| **ENVIRONMENT ID** | E001B: ถนนสายเก่า 22:44 น. ฝนเบา |
| **CREATURE LEVEL** | L0 |
| **ASSET TYPE** | REUSE + REUSE_MOTION |
| **REFERENCE ASSET** | BG_E001B + P008_MASTER |
| **SHOT SIZE** | WS |
| **CAMERA ANGLE** | ระดับสายตา จากกลางถนน |
| **CAMERA MOVEMENT** | C09 Side Tracking ช้า ตามรถ |
| **COMPOSITION** | รถหนึ่งในสามซ้าย ประตูเหล็กปิดเรียงเป็นจังหวะด้านหลัง ปลายถนนขวาว่าง |
| **CHARACTER POSITION** | เงาสองคนหลังกระจก |
| **CHARACTER ACTION** | รถไหลช้าลงเรื่อย ๆ |
| **BODY LANGUAGE** | ไม่มี |
| **FACE EXPRESSION** | ไม่เห็น |
| **EYE DIRECTION** | ไม่มี |
| **LIP SYNC** | ไม่มี |
| **LIGHTING** | ไฟถนนหรี่จากบน ไฟแดงกวาดไปตามประตูเหล็ก |
| **COLOR** | น้ำเงินเทา ปลายถนนเขียวหม่น |
| **VFX** | V001, V005, V010 |
| **SFX** | ยางบดน้ำ เครื่องยนต์รอบต่ำ |
| **MUSIC** | MUS_SILENCE_01 |
| **AMBIENCE** | AMB_RAIN_01 |
| **MIX PRIORITY** | N01 > เครื่องยนต์ > ฝน |
| **CUT IN** | T11 ต่อจากเสียงเมืองที่หายไปใน SC02_SH09 |
| **CUT OUT** | T01 |
| **MOTION METHOD** | ตัดต่อเอง: Layer P008 บน BG_E001B (0 เครดิต) |
| **CONTINUITY CHECK** | รถหันขวา; ไฟถนนยังติด; ต่อทิศจาก SC02_SH09 |
| **PURPOSE** | ให้คนดูเห็นพื้นที่ก่อนรู้ว่าผิดปกติ |

IMAGE PROMPT:
```text
wide eye-level view of a white high-roof Thai ambulance van with a muted red stripe driving slowly to the right along a narrow old Bangkok street at night, light rain, positioned on the left third of the frame, glowing headlights and small red roof beacon, aged shophouses with closed metal shutters behind it, dim street lamps still lit, empty road fading into dull green haze on the right, no people, premium hand-drawn 2D cinematic horror anime, original mature character design, traditional 2D animation aesthetics, clean controlled dark line art, detailed hand-painted backgrounds, cinematic cel shading, deep atmospheric shadows, grounded Thai architecture, muted blue-gray and dark green palette, restrained emergency red highlights, subtle warm skin tones, dramatic rim lighting, painted atmospheric fog, controlled film grain, layered 2D environments, consistent anatomy, consistent character identity, mature psychological survival horror, high-quality cinematic composition, limited but intentional anime animation, 16:9 framing, no photorealistic skin, no plastic CGI appearance, no childish comedy proportions, no watermark, no random text. STYLE_CODE KHONUDON_SCP_2D_V1.
```
MOTION PROMPT:
```text
Maintain the exact same character identity, face, hairstyle, outfit, props and proportions as the reference image. Restrained realistic anime acting. No facial redesign, no unwanted morphing, no duplicated limbs, no background warping, no new objects.

The ambulance rolls slowly from left to right and gradually loses speed. Its red light sweeps across the closed shutters. Rain falls from upper left to lower right. The vehicle keeps its exact shape and its wheels stay on the road.

Camera: Slow side tracking with the vehicle.
Duration: 5.5 seconds.
STYLE_CODE KHONUDON_SCP_2D_V1.
```
NEGATIVE PROMPT:
```text
pedestrians, other moving cars, readable signs, blackout, photorealistic, 3d render, plastic skin, chibi, childish face, comedy deformation, oversaturated colors, extra fingers, extra limbs, duplicated characters, changing face, changing hairstyle, changing clothing, inconsistent anatomy, deformed hands, floating props, incorrect object placement, random letters, watermark, low quality, blurry face, excessive motion blur, camera distortion, unwanted morphing, identity change, uncontrolled flickering, background warping, rubber-like movement, broken perspective.
```

---

## EP01_SC03_SH02: ถนนว่างผ่านกระจกหน้า

| หัวข้อ | รายละเอียด |
|---|---|
| **SCENE** | SC03: ถนนที่เงียบเกินไป |
| **TIME** | 02:03.0-02:09.5 |
| **TARGET DURATION** | 6.5 วินาที |
| **AUDIO ID** | SC03_N01_001#2 |
| **SCRIPT** | ถนนว่างผ่านกระจกหน้า |
| **NARRATION** | ผู้บรรยาย: ถนนในกรุงเทพฯ ตอนกลางคืน ต่อให้ฝนตก มันก็ยังต้องมีรถ มีคน มีเสียงอะไรสักอย่าง |
| **DIALOGUE** | ไม่มี |
| **EMOTION** | อึดอัด เริ่มนับสิ่งที่หายไป |
| **CHARACTER ID** | C02_MEEN, C05_CHAI (เงาไหล่) |
| **COSTUME STATE** | STATE 0 ทั้งคู่ |
| **PROP ID** | P008_AMBULANCE, P027_WRECK |
| **PROP POSITION** | รถเก๋งร้างเป็นจุดไฟเล็กไกลด้านซ้ายของถนน |
| **ENVIRONMENT ID** | E002 มองออกไป E001B |
| **CREATURE LEVEL** | L0 |
| **ASSET TYPE** | NEW |
| **REFERENCE ASSET** | BG_E002 + BG_E001B + P027_MASTER |
| **SHOT SIZE** | POV / WS |
| **CAMERA ANGLE** | จากหลังเบาะมองผ่านกระจก |
| **CAMERA MOVEMENT** | C02 Slow Push-In 4% |
| **COMPOSITION** | ไหล่สองคนเป็นกรอบมืดซ้ายขวา ถนนว่างอยู่กลาง จุดรวมสายตาอยู่ที่ความมืดปลายถนน |
| **CHARACTER POSITION** | มองจากหลังเบาะ: มีนซ้ายภาพ พี่ชัยขวาภาพ |
| **CHARACTER ACTION** | ที่ปัดน้ำฝนกวาดหนึ่งรอบ แล้วภาพชัดว่าไม่มีใครเลย |
| **BODY LANGUAGE** | มีนโน้มไปข้างหน้าเล็กน้อย |
| **FACE EXPRESSION** | ไม่เห็น |
| **EYE DIRECTION** | ทั้งคู่มองไปข้างหน้า |
| **LIP SYNC** | ไม่มี |
| **LIGHTING** | ไฟหน้ารถส่องถนนเปียก ภายในมืด |
| **COLOR** | น้ำเงินเทา เขียวหม่นปลายถนน |
| **VFX** | V001 บนกระจก, V010 |
| **SFX** | ที่ปัดน้ำฝนหนึ่งจังหวะ |
| **MUSIC** | MUS_SILENCE_01 |
| **AMBIENCE** | ฝนกระทบหลังคารถ + เครื่องยนต์เดินเบา |
| **MIX PRIORITY** | N01 > ที่ปัดน้ำฝน > ฝน |
| **CUT IN** | T01 |
| **CUT OUT** | T09 เสียงน้ำพาไปท่อระบายน้ำ |
| **MOTION METHOD** | ตัดต่อเอง: Layer ที่ปัดน้ำฝน + Parallax 3 ชั้น (0 เครดิตวิดีโอ) |
| **CONTINUITY CHECK** | มองจากหลังเบาะ พี่ชัยอยู่ขวาภาพ กลับกับช็อตที่มองจากหน้ารถ; รถเก๋งชิดขอบทางซ้าย |
| **PURPOSE** | ให้คนดูค้นหาคนเองแล้วไม่เจอ |

IMAGE PROMPT:
```text
view from behind the front seats of a right-hand-drive Thai ambulance van through the wet windshield at night, dark shoulder silhouette of a woman with a low ponytail on the left and of a stocky man at the steering wheel on the right, headlights illuminating a completely empty old Bangkok street, closed metal shutters on both sides, one small stopped dull blue sedan with its headlights on far ahead at the left curb, darkness at the vanishing point, premium hand-drawn 2D cinematic horror anime, original mature character design, traditional 2D animation aesthetics, clean controlled dark line art, detailed hand-painted backgrounds, cinematic cel shading, deep atmospheric shadows, grounded Thai architecture, muted blue-gray and dark green palette, restrained emergency red highlights, subtle warm skin tones, dramatic rim lighting, painted atmospheric fog, controlled film grain, layered 2D environments, consistent anatomy, consistent character identity, mature psychological survival horror, high-quality cinematic composition, limited but intentional anime animation, 16:9 framing, no photorealistic skin, no plastic CGI appearance, no childish comedy proportions, no watermark, no random text. STYLE_CODE KHONUDON_SCP_2D_V1.
```
MOTION PROMPT:
```text
Maintain the exact same character identity, face, hairstyle, outfit, props and proportions as the reference image. Restrained realistic anime acting. No facial redesign, no unwanted morphing, no duplicated limbs, no background warping, no new objects.

The windshield wiper makes one slow pass and clears the view. The woman's silhouette leans forward slightly. The street outside stays empty and still.

Camera: Slow push-in toward the end of the street, four percent.
Duration: 6.5 seconds.
STYLE_CODE KHONUDON_SCP_2D_V1.
```
NEGATIVE PROMPT:
```text
people on the street, figure at the end of the road, steering wheel on the left, faces visible, photorealistic, 3d render, plastic skin, chibi, childish face, comedy deformation, oversaturated colors, extra fingers, extra limbs, duplicated characters, changing face, changing hairstyle, changing clothing, inconsistent anatomy, deformed hands, floating props, incorrect object placement, random letters, watermark, low quality, blurry face, excessive motion blur, camera distortion, unwanted morphing, identity change, uncontrolled flickering, background warping, rubber-like movement, broken perspective.
```

---

## EP01_SC03_SH03: น้ำฝนไหลลงท่อ

| หัวข้อ | รายละเอียด |
|---|---|
| **SCENE** | SC03: ถนนที่เงียบเกินไป |
| **TIME** | 02:09.5-02:15.5 |
| **TARGET DURATION** | 6.0 วินาที |
| **AUDIO ID** | SC03_N01_001#3 |
| **SCRIPT** | น้ำฝนไหลลงท่อ |
| **NARRATION** | ผู้บรรยาย: แต่ตรงนี้กลับเงียบ... เงียบจนได้ยินเสียงน้ำฝนไหลลงท่อ |
| **DIALOGUE** | ไม่มี |
| **EMOTION** | เงียบผิดปกติ |
| **CHARACTER ID** | ไม่มี |
| **COSTUME STATE** | ไม่มี |
| **PROP ID** | ไม่มี |
| **PROP POSITION** | ไม่มี |
| **ENVIRONMENT ID** | E001B ขอบทาง |
| **CREATURE LEVEL** | L0 |
| **ASSET TYPE** | NEW |
| **REFERENCE ASSET** | BG_E001B |
| **SHOT SIZE** | INSERT / CU |
| **CAMERA ANGLE** | ต่ำติดพื้น |
| **CAMERA MOVEMENT** | C20 Locked Frame |
| **COMPOSITION** | ตะแกรงท่ออยู่ล่างกลาง ถนนว่างเบลอด้านบน มืดพอให้หู ทำงานแทนตา |
| **CHARACTER POSITION** | ไม่มี |
| **CHARACTER ACTION** | น้ำวนลงตะแกรง ใบไม้ติดค้างหนึ่งใบ |
| **BODY LANGUAGE** | ไม่มี |
| **FACE EXPRESSION** | ไม่มี |
| **EYE DIRECTION** | ไม่มี |
| **LIP SYNC** | ไม่มี |
| **LIGHTING** | ไฟถนนหรี่สะท้อนผิวน้ำ แดงแตะขอบขวาทุก 2 วินาที |
| **COLOR** | น้ำเงินเทา |
| **VFX** | V017, V010, V019 |
| **SFX** | น้ำไหลลงท่อ ชัดผิดปกติ |
| **MUSIC** | MUS_SILENCE_01 |
| **AMBIENCE** | ลด AMB_RAIN_01 ลง 8 dB และดึงเสียงเครื่องยนต์ออกไปไกล |
| **MIX PRIORITY** | N01 > น้ำลงท่อ > ฝน |
| **CUT IN** | T09 |
| **CUT OUT** | T02 J-Cut เสียงมีนมาก่อนภาพ |
| **MOTION METHOD** | ตัดต่อเอง: Loop ผิวน้ำ 2 เฟรม (0 เครดิตวิดีโอ) |
| **CONTINUITY CHECK** | ห้ามมีอะไรในท่อ ความกลัวของช็อตนี้มาจากเสียงเท่านั้น |
| **PURPOSE** | สอนให้คนดูตั้งใจฟัง ก่อนเรื่องที่ใช้เสียงเป็นกติกา |

IMAGE PROMPT:
```text
low close view of an old metal storm drain grate at the curb of a wet Bangkok street at night, rainwater swirling down between the bars, one dead leaf caught on the grate, blurred empty street and closed shutters in the background, dim lamp reflections on the water, faint red glow at the right edge, premium hand-drawn 2D cinematic horror anime, original mature character design, traditional 2D animation aesthetics, clean controlled dark line art, detailed hand-painted backgrounds, cinematic cel shading, deep atmospheric shadows, grounded Thai architecture, muted blue-gray and dark green palette, restrained emergency red highlights, subtle warm skin tones, dramatic rim lighting, painted atmospheric fog, controlled film grain, layered 2D environments, consistent anatomy, consistent character identity, mature psychological survival horror, high-quality cinematic composition, limited but intentional anime animation, 16:9 framing, no photorealistic skin, no plastic CGI appearance, no childish comedy proportions, no watermark, no random text. STYLE_CODE KHONUDON_SCP_2D_V1.
```
MOTION PROMPT:
```text
Maintain the exact same character identity, face, hairstyle, outfit, props and proportions as the reference image. Restrained realistic anime acting. No facial redesign, no unwanted morphing, no duplicated limbs, no background warping, no new objects.

Water flows steadily into the drain. The leaf trembles but stays caught. The red reflection pulses once.

Camera: Locked frame.
Duration: 6.0 seconds.
STYLE_CODE KHONUDON_SCP_2D_V1.
```
NEGATIVE PROMPT:
```text
hand in the drain, eyes in the drain, trash pile, blood, photorealistic, 3d render, plastic skin, chibi, childish face, comedy deformation, oversaturated colors, extra fingers, extra limbs, duplicated characters, changing face, changing hairstyle, changing clothing, inconsistent anatomy, deformed hands, floating props, incorrect object placement, random letters, watermark, low quality, blurry face, excessive motion blur, camera distortion, unwanted morphing, identity change, uncontrolled flickering, background warping, rubber-like movement, broken perspective.
```

---

## EP01_SC03_SH04: พี่ชัยติดเครื่องรอไว้

| หัวข้อ | รายละเอียด |
|---|---|
| **SCENE** | SC03: ถนนที่เงียบเกินไป |
| **TIME** | 02:15.5-02:25.5 |
| **TARGET DURATION** | 10.0 วินาที |
| **AUDIO ID** | SC03_V02_001, SC03_V09_001 |
| **SCRIPT** | พี่ชัยติดเครื่องรอไว้ |
| **NARRATION** | ไม่มี |
| **DIALOGUE** | มีน: ตรงนี้แน่เหรอคะพี่ชัย? ทำไมไม่มีใครอยู่เลย / พี่ชัย คนขับรถพยาบาล: หมุดมันขึ้นตรงนี้แหละ เดี๋ยวพี่ติดเครื่องรอไว้ เผื่อต้องรีบออก |
| **EMOTION** | ไม่สบายใจ แต่ยังห่วงกัน |
| **CHARACTER ID** | C02_MEEN, C05_CHAI |
| **COSTUME STATE** | STATE 0 ทั้งคู่ |
| **PROP ID** | P004_MEDKIT |
| **PROP POSITION** | กระเป๋าบนตักมีน มือขวาพี่ชัยแตะกุญแจแล้วปล่อย |
| **ENVIRONMENT ID** | E002 รถจอดแล้ว เครื่องยังติด |
| **CREATURE LEVEL** | L0 |
| **ASSET TYPE** | REUSE_LIGHT |
| **REFERENCE ASSET** | EP01_SC02_SH04_KEY + C02_MOUTH + C05_MOUTH |
| **SHOT SIZE** | TWO SHOT / MS |
| **CAMERA ANGLE** | จากหน้ารถผ่านกระจก เหมือน SC02_SH04 |
| **CAMERA MOVEMENT** | C01 Static |
| **COMPOSITION** | กรอบเดียวกับ SC02_SH04 ให้รู้สึกว่าความอบอุ่นหายไปแล้ว |
| **CHARACTER POSITION** | พี่ชัยซ้ายภาพ มีนขวาภาพ |
| **CHARACTER ACTION** | มีนถามโดยไม่ละสายตาจากถนน พี่ชัยเอื้อมจะดับเครื่อง ชะงัก แล้วเปลี่ยนใจ |
| **BODY LANGUAGE** | พี่ชัยนั่งตัวตรง ไม่เอนหลังแล้ว |
| **FACE EXPRESSION** | มีนสงสัย พี่ชัยฝืนทำเหมือนปกติ |
| **EYE DIRECTION** | มีนมองหน้ารถ พี่ชัยมองกุญแจแล้วมองมีน |
| **LIP SYNC** | มี: V02 แล้ว V09 |
| **LIGHTING** | ตัดไฟอุ่นออก เหลือแสงเย็นจากถนนและแดงกะพริบ |
| **COLOR** | น้ำเงินเทา แดงบาง |
| **VFX** | V001 บนกระจก, V005 |
| **SFX** | พวงกุญแจกระทบเบา |
| **MUSIC** | MUS_SILENCE_01 |
| **AMBIENCE** | เครื่องยนต์เดินเบาชัด |
| **MIX PRIORITY** | V02/V09 > กุญแจ > เครื่องยนต์ |
| **CUT IN** | T02 |
| **CUT OUT** | T06 มีนปลดเข็มขัด |
| **MOTION METHOD** | AI Motion ระดับ 4 หรือ Mouth Sheet + Layer มือพี่ชัย |
| **CONTINUITY CHECK** | ที่นั่งเหมือน SC02; กุญแจยังเสียบอยู่; เครื่องยนต์ติดตลอดจนจบ SC04 |
| **PURPOSE** | ความหวังดีของพี่ชัยคือสิ่งที่พาอันตรายมา คนดูจะรู้ใน SC04 |

IMAGE PROMPT:
```text
medium two shot through the rain-dotted windshield of a stopped right-hand-drive Thai ambulance van at night, on the left side of the frame the same original Thai man, 48 years old, stocky build, round weathered face, short graying black hair, thin mustache, dark navy polo shirt under a muted red safety vest, one hand hovering near the ignition key, forced calm expression; on the right side of the frame the same original Thai adult woman paramedic, 26 years old, practical athletic build, oval face, warm light-tan skin, dark brown eyes with subtle tiredness underneath, black hair in a low ponytail, muted red emergency medical jacket, dark gray trousers, black rescue boots, dry uniform, medical pouch on her lap, looking ahead with quiet suspicion; cold blue street light and soft red beacon glow on their faces, dark rear compartment between them, premium hand-drawn 2D cinematic horror anime, original mature character design, traditional 2D animation aesthetics, clean controlled dark line art, detailed hand-painted backgrounds, cinematic cel shading, deep atmospheric shadows, grounded Thai architecture, muted blue-gray and dark green palette, restrained emergency red highlights, subtle warm skin tones, dramatic rim lighting, painted atmospheric fog, controlled film grain, layered 2D environments, consistent anatomy, consistent character identity, mature psychological survival horror, high-quality cinematic composition, limited but intentional anime animation, 16:9 framing, no photorealistic skin, no plastic CGI appearance, no childish comedy proportions, no watermark, no random text. STYLE_CODE KHONUDON_SCP_2D_V1.
```
MOTION PROMPT:
```text
Maintain the exact same character identity, face, hairstyle, outfit, props and proportions as the reference image. Restrained realistic anime acting. No facial redesign, no unwanted morphing, no duplicated limbs, no background warping, no new objects.

She speaks with small mouth movement while watching the road. He reaches toward the ignition key, hesitates, withdraws his hand and answers her. Raindrops slide on the glass.

Camera: Static.
Duration: 10.0 seconds.
STYLE_CODE KHONUDON_SCP_2D_V1.
```
NEGATIVE PROMPT:
```text
warm light, driver on the right side of the frame, key removed, third person in the back, photorealistic, 3d render, plastic skin, chibi, childish face, comedy deformation, oversaturated colors, extra fingers, extra limbs, duplicated characters, changing face, changing hairstyle, changing clothing, inconsistent anatomy, deformed hands, floating props, incorrect object placement, random letters, watermark, low quality, blurry face, excessive motion blur, camera distortion, unwanted morphing, identity change, uncontrolled flickering, background warping, rubber-like movement, broken perspective.
```

---

## EP01_SC03_SH05: มีนหยิบอุปกรณ์

| หัวข้อ | รายละเอียด |
|---|---|
| **SCENE** | SC03: ถนนที่เงียบเกินไป |
| **TIME** | 02:25.5-02:27.5 |
| **TARGET DURATION** | 2.0 วินาที |
| **AUDIO ID** | ไม่มีเสียงพูด |
| **SCRIPT** | มีนหยิบอุปกรณ์ |
| **NARRATION** | ไม่มี |
| **DIALOGUE** | ไม่มี |
| **EMOTION** | มีสมาธิ |
| **CHARACTER ID** | C02_MEEN (มือและลำตัว) |
| **COSTUME STATE** | STATE 0 |
| **PROP ID** | P001_FLASHLIGHT, P002_RADIO, P004_MEDKIT |
| **PROP POSITION** | ไฟฉายเข้ามือขวา วิทยุหนีบอกซ้าย สายกระเป๋าพาดไหล่ขวาไปสะโพกซ้าย |
| **ENVIRONMENT ID** | E002 เบาะซ้าย |
| **CREATURE LEVEL** | L0 |
| **ASSET TYPE** | NEW |
| **REFERENCE ASSET** | C02_TURNAROUND + P001 + P002 + P004 |
| **SHOT SIZE** | INSERT / MCU ลำตัว |
| **CAMERA ANGLE** | ด้านหน้า ระดับอก |
| **CAMERA MOVEMENT** | C01 Static |
| **COMPOSITION** | ลำตัวเต็มภาพ ไม่เห็นหน้า ให้จำตำแหน่งของสามชิ้น |
| **CHARACTER POSITION** | กลางภาพ |
| **CHARACTER ACTION** | มือซ้ายหนีบวิทยุที่อก มือขวาดึงไฟฉายจากช่องประตู |
| **BODY LANGUAGE** | เร็วแต่เป็นระเบียบ |
| **FACE EXPRESSION** | ไม่เห็น |
| **EYE DIRECTION** | ไม่เห็น |
| **LIP SYNC** | ไม่มี |
| **LIGHTING** | แดงกะพริบ + ไฟสถานะเขียว |
| **COLOR** | แดงหม่น น้ำเงินเทา เขียวจุดเดียว |
| **VFX** | V005 |
| **SFX** | คลิปวิทยุดังคลิก, FOL_CLOTH_01, เปิดประตูรถ (PRP_DOOR_01) |
| **MUSIC** | MUS_SILENCE_01 |
| **AMBIENCE** | เครื่องยนต์เดินเบา |
| **MIX PRIORITY** | คลิก > ผ้า > เครื่องยนต์ |
| **CUT IN** | T06 |
| **CUT OUT** | T06 ประตูเปิด |
| **MOTION METHOD** | ภาพนิ่ง + เลื่อน Layer มือสองข้าง (0 เครดิตวิดีโอ) |
| **CONTINUITY CHECK** | ล็อกตำแหน่งอุปกรณ์ตั้งแต่ช็อตนี้ถึงจบตอน; ไฟฉาย 52%; มือถือยังอยู่ช่องข้างกระเป๋า |
| **PURPOSE** | แสดงของครบก่อนที่มันจะเสียทีละชิ้น |

IMAGE PROMPT:
```text
chest-level insert of an adult woman paramedic's torso, head out of frame, muted red emergency medical jacket, her left hand clipping a black handheld radio with a small green light onto her left chest, her right hand holding an old compact dark gray metal flashlight, black strap of a muted red medical pouch crossing from her right shoulder to her left hip, dark ambulance cab interior, soft red light, premium hand-drawn 2D cinematic horror anime, original mature character design, traditional 2D animation aesthetics, clean controlled dark line art, detailed hand-painted backgrounds, cinematic cel shading, deep atmospheric shadows, grounded Thai architecture, muted blue-gray and dark green palette, restrained emergency red highlights, subtle warm skin tones, dramatic rim lighting, painted atmospheric fog, controlled film grain, layered 2D environments, consistent anatomy, consistent character identity, mature psychological survival horror, high-quality cinematic composition, limited but intentional anime animation, 16:9 framing, no photorealistic skin, no plastic CGI appearance, no childish comedy proportions, no watermark, no random text. STYLE_CODE KHONUDON_SCP_2D_V1.
```
MOTION PROMPT:
```text
Maintain the exact same character identity, face, hairstyle, outfit, props and proportions as the reference image. Restrained realistic anime acting. No facial redesign, no unwanted morphing, no duplicated limbs, no background warping, no new objects.

Her left hand clips the radio to her chest and lets go. Her right hand lifts the flashlight into view. The strap and pouch stay in place.

Camera: Static.
Duration: 2.0 seconds.
STYLE_CODE KHONUDON_SCP_2D_V1.
```
NEGATIVE PROMPT:
```text
radio on the right side, flashlight in the left hand, face visible, extra hands, modern tactical gear, photorealistic, 3d render, plastic skin, chibi, childish face, comedy deformation, oversaturated colors, extra fingers, extra limbs, duplicated characters, changing face, changing hairstyle, changing clothing, inconsistent anatomy, deformed hands, floating props, incorrect object placement, random letters, watermark, low quality, blurry face, excessive motion blur, camera distortion, unwanted morphing, identity change, uncontrolled flickering, background warping, rubber-like movement, broken perspective.
```

---

## EP01_SC03_SH06: มีนเดินผ่านหน้ารถพยาบาล

| หัวข้อ | รายละเอียด |
|---|---|
| **SCENE** | SC03: ถนนที่เงียบเกินไป |
| **TIME** | 02:27.5-02:32.5 |
| **TARGET DURATION** | 5.0 วินาที |
| **AUDIO ID** | SC03_N01_002#1 |
| **SCRIPT** | มีนเดินผ่านหน้ารถพยาบาล |
| **NARRATION** | ผู้บรรยาย: รถคันหนึ่งจอดอยู่ริมทาง ประตูฝั่งคนขับเปิดทิ้งไว้ |
| **DIALOGUE** | ไม่มี |
| **EMOTION** | โดดเดี่ยว ระวังตัว |
| **CHARACTER ID** | C02_MEEN, C05_CHAI (เงาในรถ), C06_INJURED (รูปมืดที่แทบมองไม่ออก) |
| **COSTUME STATE** | มีน STATE 0 → 1 เริ่มเปียก |
| **PROP ID** | P001_FLASHLIGHT, P002_RADIO, P004_MEDKIT, P008_AMBULANCE, P027_WRECK |
| **PROP POSITION** | ไฟฉายมือขวา ลำแสงชี้ไปรถเก๋ง รถเก๋งอยู่ขวาภาพ ประตูขวาเปิด |
| **ENVIRONMENT ID** | E001B |
| **CREATURE LEVEL** | L0 |
| **ASSET TYPE** | REUSE |
| **REFERENCE ASSET** | BG_E001B + P008_MASTER + P027_MASTER + C02_POSE เดิน + C06 เงา |
| **SHOT SIZE** | EWS |
| **CAMERA ANGLE** | ระดับสายตา จากกลางถนน |
| **CAMERA MOVEMENT** | C15 Parallax Drift |
| **COMPOSITION** | รถพยาบาลซ้าย รถเก๋งขวา ช่องมืดหลังเสาไฟอยู่ระหว่างกลาง มีรูปคนนั่งจาง ๆ |
| **CHARACTER POSITION** | มีนเดินซ้าย→ขวา ฝั่งถนน ห่างจากกำแพง |
| **CHARACTER ACTION** | อ้อมหน้ารถพยาบาลออกมาฝั่งถนนแล้วเดินไปรถเก๋ง ไม่ได้ส่องไฟไปหลังเสา |
| **BODY LANGUAGE** | ก้าวสั้น ลำตัวหันเข้าหารถเก๋ง |
| **FACE EXPRESSION** | เล็กเกินจะอ่าน |
| **EYE DIRECTION** | มองรถเก๋ง |
| **LIP SYNC** | ไม่มี |
| **LIGHTING** | ไฟหน้ารถพยาบาลสว่างด้านถนน เสาทอดเงาทับกำแพงด้านหลัง |
| **COLOR** | น้ำเงินเทา เหลืองจากไฟหน้า แดงกะพริบ |
| **VFX** | V001, V004, V005, ไอเสียบาง |
| **SFX** | FOL_STEP_01, เสียงติ๊กของรถเก๋ง |
| **MUSIC** | MUS_SILENCE_01 |
| **AMBIENCE** | AMB_RAIN_01 + เครื่องยนต์ |
| **MIX PRIORITY** | N01 > ฝีเท้า > เครื่องยนต์ |
| **CUT IN** | T06 |
| **CUT OUT** | T01 |
| **MOTION METHOD** | ตัดต่อเอง: Walk Cycle จาก C02_POSE บนฉากประกอบ (0 เครดิตวิดีโอ) |
| **CONTINUITY CHECK** | คนเจ็บต้องแทบมองไม่ออก ความสว่างต่างจากเงาไม่เกิน 5%; มีนอยู่ฝั่งถนนจึงถูกเสาบัง; เธอลงจากประตูซ้ายจึงโผล่จากหน้ารถ |
| **PURPOSE** | ภูมิศาสตร์ของฉาก และซ่อนคนเจ็บให้คนดูย้อนกลับมาหา |

IMAGE PROMPT:
```text
extreme wide side view of a narrow old Bangkok street at night in light rain, on the left a stopped white ambulance van with a muted red stripe facing right with headlights and red beacon on, on the right a dull blue sedan facing right with its right front door open and headlights on, between the two vehicles a thick concrete utility pole casting a deep shadow on the bare wall, a barely visible dark seated human shape inside that shadow, a small figure of the same Thai woman paramedic in a muted red jacket walking to the right on the road side with a flashlight in her right hand aimed at the sedan, premium hand-drawn 2D cinematic horror anime, original mature character design, traditional 2D animation aesthetics, clean controlled dark line art, detailed hand-painted backgrounds, cinematic cel shading, deep atmospheric shadows, grounded Thai architecture, muted blue-gray and dark green palette, restrained emergency red highlights, subtle warm skin tones, dramatic rim lighting, painted atmospheric fog, controlled film grain, layered 2D environments, consistent anatomy, consistent character identity, mature psychological survival horror, high-quality cinematic composition, limited but intentional anime animation, 16:9 framing, no photorealistic skin, no plastic CGI appearance, no childish comedy proportions, no watermark, no random text. STYLE_CODE KHONUDON_SCP_2D_V1.
```
MOTION PROMPT:
```text
Maintain the exact same character identity, face, hairstyle, outfit, props and proportions as the reference image. Restrained realistic anime acting. No facial redesign, no unwanted morphing, no duplicated limbs, no background warping, no new objects.

The woman walks slowly from left to right with natural weight, flashlight steady in her right hand. Thin exhaust drifts behind the ambulance. The dark shape behind the pole does not move at all. Both vehicles stay still.

Camera: Very slight parallax drift to the right.
Duration: 5.0 seconds.
STYLE_CODE KHONUDON_SCP_2D_V1.
```
NEGATIVE PROMPT:
```text
clearly lit seated man, creature, woman walking left, flashlight in the left hand, moving vehicles, photorealistic, 3d render, plastic skin, chibi, childish face, comedy deformation, oversaturated colors, extra fingers, extra limbs, duplicated characters, changing face, changing hairstyle, changing clothing, inconsistent anatomy, deformed hands, floating props, incorrect object placement, random letters, watermark, low quality, blurry face, excessive motion blur, camera distortion, unwanted morphing, identity change, uncontrolled flickering, background warping, rubber-like movement, broken perspective.
```

---

## EP01_SC03_SH07: รถเก๋งไม่มีคนขับ

| หัวข้อ | รายละเอียด |
|---|---|
| **SCENE** | SC03: ถนนที่เงียบเกินไป |
| **TIME** | 02:32.5-02:36.0 |
| **TARGET DURATION** | 3.5 วินาที |
| **AUDIO ID** | SC03_N01_002#2 |
| **SCRIPT** | รถเก๋งไม่มีคนขับ |
| **NARRATION** | ผู้บรรยาย: ไฟหน้ายังติดอยู่ แต่ไม่มีใครอยู่ในรถ |
| **DIALOGUE** | ไม่มี |
| **EMOTION** | ค้นหา |
| **CHARACTER ID** | C02_MEEN (สะท้อนกระจก) |
| **COSTUME STATE** | STATE 1 เปียก |
| **PROP ID** | P027_WRECK, P001_FLASHLIGHT |
| **PROP POSITION** | ลำแสงจากซ้ายกวาดผ่านเบาะว่าง ไฟฉายมือขวานอกกรอบ |
| **ENVIRONMENT ID** | E003: ข้างรถเก๋งร้าง |
| **CREATURE LEVEL** | L0 |
| **ASSET TYPE** | NEW |
| **REFERENCE ASSET** | P027_MASTER + BG_E003 |
| **SHOT SIZE** | MS |
| **CAMERA ANGLE** | ฝั่งถนน มองเข้าประตูขวาที่เปิด |
| **CAMERA MOVEMENT** | C05 Pan Right ช้า ตามลำแสง |
| **COMPOSITION** | กรอบประตูเป็นเฟรมซ้อน เบาะว่างอยู่กลาง |
| **CHARACTER POSITION** | มีนนอกกรอบซ้าย เห็นเงาสะท้อนบนกระจก |
| **CHARACTER ACTION** | แสงผ่านพวงมาลัย เบาะ แล้วไปหยุดที่เข็มขัดนิรภัยซึ่งยังห้อยแกว่ง |
| **BODY LANGUAGE** | ไม่เห็น |
| **FACE EXPRESSION** | เงาสะท้อนไม่ชัด |
| **EYE DIRECTION** | ไม่มี |
| **LIP SYNC** | ไม่มี |
| **LIGHTING** | ลำแสงไฟฉายขาวเหลือง หน้าปัดรถจาง |
| **COLOR** | น้ำเงินเทา เหลืองอ่อน |
| **VFX** | V004, V001, V003 |
| **SFX** | เสียงเตือนประตูเปิดเบาเป็นจังหวะ |
| **MUSIC** | MUS_SILENCE_01 |
| **AMBIENCE** | AMB_RAIN_01 |
| **MIX PRIORITY** | N01 > เสียงเตือนประตู > ฝน |
| **CUT IN** | T01 |
| **CUT OUT** | T10 |
| **MOTION METHOD** | ตัดต่อเอง: Mask ลำแสง + Layer เข็มขัด (0 เครดิตวิดีโอ) |
| **CONTINUITY CHECK** | ประตูขวา พวงมาลัยขวา; ไฟหน้ารถยังติดจนถึง 22:47; เข็มขัดแกว่งเพราะลมฝน |
| **PURPOSE** | เข็มขัดที่แกว่งทำให้รู้สึกว่าเพิ่งมีคนออกไป |

IMAGE PROMPT:
```text
medium view from the road into an abandoned older dull blue right-hand-drive sedan at night, the right front door hanging open, empty driver's seat, steering wheel, a loose seat belt hanging from its slot, a pale yellow flashlight beam crossing the wet seat from the left, weak dashboard glow, rain on the door frame, premium hand-drawn 2D cinematic horror anime, original mature character design, traditional 2D animation aesthetics, clean controlled dark line art, detailed hand-painted backgrounds, cinematic cel shading, deep atmospheric shadows, grounded Thai architecture, muted blue-gray and dark green palette, restrained emergency red highlights, subtle warm skin tones, dramatic rim lighting, painted atmospheric fog, controlled film grain, layered 2D environments, consistent anatomy, consistent character identity, mature psychological survival horror, high-quality cinematic composition, limited but intentional anime animation, 16:9 framing, no photorealistic skin, no plastic CGI appearance, no childish comedy proportions, no watermark, no random text. STYLE_CODE KHONUDON_SCP_2D_V1.
```
MOTION PROMPT:
```text
Maintain the exact same character identity, face, hairstyle, outfit, props and proportions as the reference image. Restrained realistic anime acting. No facial redesign, no unwanted morphing, no duplicated limbs, no background warping, no new objects.

The flashlight beam moves slowly across the steering wheel and the empty seat, then stops on the seat belt, which sways very slightly. Nothing else moves.

Camera: Slow pan right following the beam.
Duration: 3.5 seconds.
STYLE_CODE KHONUDON_SCP_2D_V1.
```
NEGATIVE PROMPT:
```text
driver, body, blood, broken windshield, steering wheel on the left, brand logo, photorealistic, 3d render, plastic skin, chibi, childish face, comedy deformation, oversaturated colors, extra fingers, extra limbs, duplicated characters, changing face, changing hairstyle, changing clothing, inconsistent anatomy, deformed hands, floating props, incorrect object placement, random letters, watermark, low quality, blurry face, excessive motion blur, camera distortion, unwanted morphing, identity change, uncontrolled flickering, background warping, rubber-like movement, broken perspective.
```

---

## EP01_SC03_SH08: รองเท้าหนึ่งข้าง

| หัวข้อ | รายละเอียด |
|---|---|
| **SCENE** | SC03: ถนนที่เงียบเกินไป |
| **TIME** | 02:36.0-02:41.0 |
| **TARGET DURATION** | 5.0 วินาที |
| **AUDIO ID** | SC03_N01_002#3 |
| **SCRIPT** | รองเท้าหนึ่งข้าง |
| **NARRATION** | ผู้บรรยาย: แล้วข้างประตู... เธอเห็นรองเท้าหนึ่งข้าง |
| **DIALOGUE** | ไม่มี |
| **EMOTION** | ใจหาย |
| **CHARACTER ID** | ไม่มี |
| **COSTUME STATE** | ไม่มี |
| **PROP ID** | P026_SHOE, P001_FLASHLIGHT |
| **PROP POSITION** | รองเท้าซ้ายบนถนนข้างประตู หัวชี้ไปทางท้ายรถและกำแพง |
| **ENVIRONMENT ID** | E003 |
| **CREATURE LEVEL** | L0 |
| **ASSET TYPE** | NEW |
| **REFERENCE ASSET** | P026_MASTER + BG_E003 |
| **SHOT SIZE** | INSERT / CU |
| **CAMERA ANGLE** | มุมสูง มองลงพื้น |
| **CAMERA MOVEMENT** | C11 Slow Zoom 4% |
| **COMPOSITION** | รองเท้าหนึ่งในสามขวา รอยน้ำลากจาง ๆ พาตาออกจากกรอบซ้าย |
| **CHARACTER POSITION** | ไม่มี |
| **CHARACTER ACTION** | ลำแสงเลื่อนลงมาหยุดที่รองเท้า |
| **BODY LANGUAGE** | ไม่มี |
| **FACE EXPRESSION** | ไม่มี |
| **EYE DIRECTION** | ไม่มี |
| **LIP SYNC** | ไม่มี |
| **LIGHTING** | วงแสงไฟฉาย นอกวงมืด |
| **COLOR** | เทาซีด น้ำเงินเทา |
| **VFX** | V004, V017 |
| **SFX** | หยดน้ำตกในรองเท้า |
| **MUSIC** | MUS_DRONE_01 เบามาก |
| **AMBIENCE** | AMB_RAIN_01 |
| **MIX PRIORITY** | N01 > หยดน้ำ > ดนตรี |
| **CUT IN** | T10 |
| **CUT OUT** | T05 ไปหน้ามีน |
| **MOTION METHOD** | ตัดต่อเอง: Mask วงแสง + น้ำกระเพื่อม (0 เครดิตวิดีโอ) |
| **CONTINUITY CHECK** | ข้างซ้าย ตรงกับเท้าเปล่าของ C06 ใน SC04; หัวรองเท้าชี้ซ้ายภาพไปหาคนเจ็บ |
| **PURPOSE** | เบาะแสชี้ทางโดยไม่ต้องพูด |

IMAGE PROMPT:
```text
high angle close view of one worn gray canvas sneaker for the left foot lying on wet asphalt beside the bottom edge of an open car door at night, untied laces, toe pointing toward the left side of the frame, inside a small pale yellow circle of flashlight, faint smeared water trail leading out of frame to the left, rain ripples, premium hand-drawn 2D cinematic horror anime, original mature character design, traditional 2D animation aesthetics, clean controlled dark line art, detailed hand-painted backgrounds, cinematic cel shading, deep atmospheric shadows, grounded Thai architecture, muted blue-gray and dark green palette, restrained emergency red highlights, subtle warm skin tones, dramatic rim lighting, painted atmospheric fog, controlled film grain, layered 2D environments, consistent anatomy, consistent character identity, mature psychological survival horror, high-quality cinematic composition, limited but intentional anime animation, 16:9 framing, no photorealistic skin, no plastic CGI appearance, no childish comedy proportions, no watermark, no random text. STYLE_CODE KHONUDON_SCP_2D_V1.
```
MOTION PROMPT:
```text
Maintain the exact same character identity, face, hairstyle, outfit, props and proportions as the reference image. Restrained realistic anime acting. No facial redesign, no unwanted morphing, no duplicated limbs, no background warping, no new objects.

The circle of flashlight slides in and stops on the shoe. Raindrops ripple around it. The shoe does not move.

Camera: Slow zoom in, four percent.
Duration: 5.0 seconds.
STYLE_CODE KHONUDON_SCP_2D_V1.
```
NEGATIVE PROMPT:
```text
pair of shoes, foot, blood, right shoe, brand logo, photorealistic, 3d render, plastic skin, chibi, childish face, comedy deformation, oversaturated colors, extra fingers, extra limbs, duplicated characters, changing face, changing hairstyle, changing clothing, inconsistent anatomy, deformed hands, floating props, incorrect object placement, random letters, watermark, low quality, blurry face, excessive motion blur, camera distortion, unwanted morphing, identity change, uncontrolled flickering, background warping, rubber-like movement, broken perspective.
```

---

## EP01_SC03_SH09: มีนตะโกนเรียก

| หัวข้อ | รายละเอียด |
|---|---|
| **SCENE** | SC03: ถนนที่เงียบเกินไป |
| **TIME** | 02:41.0-02:46.5 |
| **TARGET DURATION** | 5.5 วินาที |
| **AUDIO ID** | SC03_V02_002 |
| **SCRIPT** | มีนตะโกนเรียก |
| **NARRATION** | ไม่มี |
| **DIALOGUE** | มีน: สวัสดีค่ะ หน่วยกู้ชีพค่ะ! มีใครได้ยินไหมคะ? |
| **EMOTION** | มืออาชีพ แต่เริ่มกลัว |
| **CHARACTER ID** | C02_MEEN |
| **COSTUME STATE** | STATE 1 เปียก |
| **PROP ID** | P001_FLASHLIGHT, P002_RADIO, P004_MEDKIT |
| **PROP POSITION** | ไฟฉายมือขวาระดับเอว วิทยุอกซ้าย สายกระเป๋าพาดอก |
| **ENVIRONMENT ID** | E003 |
| **CREATURE LEVEL** | L0 |
| **ASSET TYPE** | NEW |
| **REFERENCE ASSET** | C02_TURNAROUND + C02_EXPRESSION (กังวล) + C02_MOUTH |
| **SHOT SIZE** | MCU |
| **CAMERA ANGLE** | ระดับสายตา |
| **CAMERA MOVEMENT** | C01 Static |
| **COMPOSITION** | มีนซ้ายของภาพ หันขวา ด้านขวาว่างให้เสียงเรียกหายไป |
| **CHARACTER POSITION** | ยืนข้างประตูรถเก๋ง |
| **CHARACTER ACTION** | ตะโกน รอ แล้วเอียงหูฟัง ไม่มีใครตอบ |
| **BODY LANGUAGE** | อกยกตอนสูดลม หลังพูดแล้วค้างนิ่ง |
| **FACE EXPRESSION** | มั่นใจตอนเรียก ค่อย ๆ จางเป็นกังวล |
| **EYE DIRECTION** | กวาดขวา แล้วหยุด |
| **LIP SYNC** | มี: V02 |
| **LIGHTING** | ไฟหน้ารถเก๋งจากขวาเป็น Rim อุ่น แดงจากซ้ายด้านหลัง |
| **COLOR** | น้ำเงินเทา ผิวอุ่น |
| **VFX** | V001, V012 |
| **SFX** | เสียงเธอก้องกลับหนึ่งครั้ง |
| **MUSIC** | MUS_SILENCE_01 |
| **AMBIENCE** | AMB_RAIN_01 ค่อย ๆ ลด |
| **MIX PRIORITY** | V02 > เสียงก้อง > ฝน |
| **CUT IN** | T05 |
| **CUT OUT** | T03 L-Cut เสียงก้องค้างไปภาพกว้าง |
| **MOTION METHOD** | AI Motion ระดับ 4 ตัดเหลือช่วงพูดกับช่วงฟัง |
| **CONTINUITY CHECK** | เปียก STATE 1; วิทยุอกซ้าย; ใช้ภาพนี้ซ้ำใน SC05 ได้ |
| **PURPOSE** | เธอเรียกหาคนตอบ ซึ่งเป็นกติกาที่จะย้อนมาทำร้ายเธอ |

IMAGE PROMPT:
```text
medium close-up of the same original Thai adult woman paramedic, 26 years old, practical athletic build, oval face, warm light-tan skin, dark brown eyes with subtle tiredness underneath, black hair in a low ponytail, muted red emergency medical jacket, dark gray trousers, black rescue boots, hair and jacket wet from light rain, standing on the left third of the frame facing right on an old Bangkok street at night, calling out, flashlight held at waist level in her right hand, black radio with a small green light clipped on her left chest, black pouch strap crossing from her right shoulder, warm rim light from the right, faint red light behind her on the left, empty dark street on the right, premium hand-drawn 2D cinematic horror anime, original mature character design, traditional 2D animation aesthetics, clean controlled dark line art, detailed hand-painted backgrounds, cinematic cel shading, deep atmospheric shadows, grounded Thai architecture, muted blue-gray and dark green palette, restrained emergency red highlights, subtle warm skin tones, dramatic rim lighting, painted atmospheric fog, controlled film grain, layered 2D environments, consistent anatomy, consistent character identity, mature psychological survival horror, high-quality cinematic composition, limited but intentional anime animation, 16:9 framing, no photorealistic skin, no plastic CGI appearance, no childish comedy proportions, no watermark, no random text. STYLE_CODE KHONUDON_SCP_2D_V1.
```
MOTION PROMPT:
```text
Maintain the exact same character identity, face, hairstyle, outfit, props and proportions as the reference image. Restrained realistic anime acting. No facial redesign, no unwanted morphing, no duplicated limbs, no background warping, no new objects.

She takes a breath and calls out with clear natural mouth movement. Then she stops, tilts her head slightly and listens. Her eyes scan to the right and stay still. One blink.

Camera: Static.
Duration: 5.5 seconds.
STYLE_CODE KHONUDON_SCP_2D_V1.
```
NEGATIVE PROMPT:
```text
screaming face, radio in hand, flashlight in the left hand, dry hair, jacket color change, photorealistic, 3d render, plastic skin, chibi, childish face, comedy deformation, oversaturated colors, extra fingers, extra limbs, duplicated characters, changing face, changing hairstyle, changing clothing, inconsistent anatomy, deformed hands, floating props, incorrect object placement, random letters, watermark, low quality, blurry face, excessive motion blur, camera distortion, unwanted morphing, identity change, uncontrolled flickering, background warping, rubber-like movement, broken perspective.
```

---

## EP01_SC03_SH10: ไม่มีใครตอบ

| หัวข้อ | รายละเอียด |
|---|---|
| **SCENE** | SC03: ถนนที่เงียบเกินไป |
| **TIME** | 02:46.5-02:49.5 |
| **TARGET DURATION** | 3.0 วินาที |
| **AUDIO ID** | ไม่มีเสียงพูด |
| **SCRIPT** | ไม่มีใครตอบ |
| **NARRATION** | ไม่มี |
| **DIALOGUE** | ไม่มี |
| **EMOTION** | เล็กและถูกมอง |
| **CHARACTER ID** | C02_MEEN (เล็กมาก) |
| **COSTUME STATE** | STATE 1 เปียก |
| **PROP ID** | P008_AMBULANCE, P027_WRECK, P001_FLASHLIGHT |
| **PROP POSITION** | รถทั้งสองคันหันเข้าหากล้อง ไฟฉายมือขวามีนเป็นจุดแสงเล็ก |
| **ENVIRONMENT ID** | E001B มองจากปลายถนนกลับมา |
| **CREATURE LEVEL** | L0 |
| **ASSET TYPE** | NEW_ANGLE |
| **REFERENCE ASSET** | BG_E001B + P008_MASTER + P027_MASTER |
| **SHOT SIZE** | EWS |
| **CAMERA ANGLE** | มุมสูงเล็กน้อย บนแกนถนน |
| **CAMERA MOVEMENT** | C20 Locked Frame |
| **COMPOSITION** | สองในสามของภาพเป็นถนนมืดด้านหน้า มีนเป็นจุดเดียวที่ขยับ เสาไฟต้นใกล้สุดอยู่ขอบขวา |
| **CHARACTER POSITION** | มีนยืนข้างรถเก๋ง กลางภาพส่วนบน |
| **CHARACTER ACTION** | มีนหมุนตัวช้า ๆ ไฟเสาต้นใกล้กล้องกะพริบหนึ่งครั้ง แล้วมีเสียงครูดรองเท้าจากหลังรถเก๋ง เธอหันขวับ |
| **BODY LANGUAGE** | ชะงักกลางการหมุน |
| **FACE EXPRESSION** | ไม่เห็น |
| **EYE DIRECTION** | ไปทางเสียง |
| **LIP SYNC** | ไม่มี |
| **LIGHTING** | ไฟหน้ารถสองคันย้อนเข้ากล้อง ไฟถนนหรี่ |
| **COLOR** | น้ำเงินเทา แดงจุดเดียว |
| **VFX** | V001, V002, V006 หนึ่งครั้ง |
| **SFX** | ไฟเสาดังแกรกเบา แล้วเสียงพื้นรองเท้าครูดปูนหนึ่งครั้ง (ของคนเจ็บ ไม่ใช่ HOR_SCRAPE_01) |
| **MUSIC** | MUS_SILENCE_01 |
| **AMBIENCE** | AMB_RAIN_01 เบาสุดของฉาก |
| **MIX PRIORITY** | ครูดรองเท้า > ไฟกะพริบ > ฝน |
| **CUT IN** | T03 |
| **CUT OUT** | T06 ตัดตอนเธอหัน เข้า SC04 |
| **MOTION METHOD** | ตัดต่อเอง: Layer มีน 3 ท่า + ไฟกะพริบ (0 เครดิตวิดีโอ) |
| **CONTINUITY CHECK** | กล้องอยู่บนแกนถนน ไม่ข้ามเส้น 180 องศา; เสาที่กะพริบคือต้นแรกที่จะดับใน SC05; ไม่มี SCP ในภาพ |
| **PURPOSE** | ทำให้คนดูรู้สึกว่ามีบางอย่างมองจากปลายถนน แล้วใช้เสียงพาเข้า SC04 |

IMAGE PROMPT:
```text
extreme wide slightly elevated view from the dark far end of a narrow old Bangkok street looking back along its center, light rain, two thirds of the frame is empty wet road in the foreground, in the distance a dull blue sedan and behind it a white ambulance van with a small red beacon, both facing the camera at the same curb with headlights on, one tiny silhouette of a woman with a low ponytail holding a small flashlight beside the sedan, a dim street lamp close to the camera at the right edge, premium hand-drawn 2D cinematic horror anime, original mature character design, traditional 2D animation aesthetics, clean controlled dark line art, detailed hand-painted backgrounds, cinematic cel shading, deep atmospheric shadows, grounded Thai architecture, muted blue-gray and dark green palette, restrained emergency red highlights, subtle warm skin tones, dramatic rim lighting, painted atmospheric fog, controlled film grain, layered 2D environments, consistent anatomy, consistent character identity, mature psychological survival horror, high-quality cinematic composition, limited but intentional anime animation, 16:9 framing, no photorealistic skin, no plastic CGI appearance, no childish comedy proportions, no watermark, no random text. STYLE_CODE KHONUDON_SCP_2D_V1.
```
MOTION PROMPT:
```text
Maintain the exact same character identity, face, hairstyle, outfit, props and proportions as the reference image. Restrained realistic anime acting. No facial redesign, no unwanted morphing, no duplicated limbs, no background warping, no new objects.

The tiny woman turns slowly in place. The nearest street lamp flickers once. She suddenly stops and turns her head toward the space behind the sedan. Rain continues. Vehicles stay still.

Camera: Locked frame.
Duration: 3.0 seconds.
STYLE_CODE KHONUDON_SCP_2D_V1.
```
NEGATIVE PROMPT:
```text
creature, figure in the foreground, shadow of a monster, blackout, lens flare covering the woman, photorealistic, 3d render, plastic skin, chibi, childish face, comedy deformation, oversaturated colors, extra fingers, extra limbs, duplicated characters, changing face, changing hairstyle, changing clothing, inconsistent anatomy, deformed hands, floating props, incorrect object placement, random letters, watermark, low quality, blurry face, excessive motion blur, camera distortion, unwanted morphing, identity change, uncontrolled flickering, background warping, rubber-like movement, broken perspective.
```
