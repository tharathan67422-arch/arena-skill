<!-- สร้างโดย tools/build.py: แก้ที่ tools/ep01_voice.py หรือ tools/ep01_shots.py แล้วรันใหม่ -->
# SC08: ประกาศฉุกเฉิน: Shot-by-Shot

12 ช็อต · 52.0 วินาที · **ทุกเวลาเป็นค่าประเมินจากจำนวนตัวอักษร ยังไม่มีเสียงจริง**

- ภาพ AI ใหม่ 5 · ช็อตที่ใช้ภาพเดิม 7 · กราฟิกตัวอักษร 0
- ช็อตที่ใช้ AI Motion 3 · ช็อตที่ขยับในโปรแกรมตัดต่อ 9
- ถ้าเครื่องมือวิดีโอให้ความยาวตายตัว ให้สร้างยาวกว่าเป้าแล้วตัดออก ห้ามยืดภาพ
- ช็อตที่ใช้ภาพเดิมมี IMAGE PROMPT ไว้สำรองเท่านั้น ลองใช้ภาพเดิมก่อน

---

## EP01_SC08_SH01: วิทยุดังขึ้นเอง

| หัวข้อ | รายละเอียด |
|---|---|
| **SCENE** | SC08: ประกาศฉุกเฉิน |
| **TIME** | 06:04.0-06:07.0 |
| **TARGET DURATION** | 3.0 วินาที |
| **AUDIO ID** | SC08_V08_001#1 |
| **SCRIPT** | วิทยุดังขึ้นเอง |
| **NARRATION** | ไม่มี |
| **DIALOGUE** | ประกาศฉุกเฉิน: ประกาศถึงผู้ที่ยังมีชีวิต |
| **EMOTION** | สะดุ้ง แล้วมีหวัง |
| **CHARACTER ID** | C02_MEEN (อก คาง) |
| **COSTUME STATE** | STATE 1 + เข่าเปื้อน |
| **PROP ID** | P002_RADIO |
| **PROP POSITION** | วิทยุคลิปอกซ้าย เสาชี้ขึ้น ไฟเขียวติด ปุ่มหมุนด้านบน จุดขาวชี้ตำแหน่งเปิด |
| **ENVIRONMENT ID** | E005 |
| **CREATURE LEVEL** | L0 |
| **ASSET TYPE** | NEW |
| **REFERENCE ASSET** | P002_RADIO + C02_TURNAROUND |
| **SHOT SIZE** | CU |
| **CAMERA ANGLE** | ระดับอก เฉียง 3/4 |
| **CAMERA MOVEMENT** | C02 Slow Push-In 4% |
| **COMPOSITION** | วิทยุกลางค่อนขวา เห็นคางกับปากมีนแค่ขอบบน |
| **CHARACTER POSITION** | มีนยืน อกเต็มกรอบ |
| **CHARACTER ACTION** | หยุดหายใจ แล้วก้มมอง |
| **ACTING BEATS** | ต้น: เสียงซ่า ไฟเขียวกะพริบรัว · กลาง: เสียงคนชัดขึ้นมาแทน ไฟนิ่ง · ท้าย: คางมีนก้มลงมาหาวิทยุ |
| **BODY LANGUAGE** | อกหยุดขยับหนึ่งจังหวะ |
| **FACE EXPRESSION** | เห็นแค่ปากที่ปิดแน่น |
| **EYE DIRECTION** | ไม่เห็น |
| **LIP SYNC** | ไม่มี (เสียงจากวิทยุ) |
| **LIGHTING** | ไฟเขียวเล็กส่องผ้าแดงหม่น อำพันจากพื้น |
| **COLOR** | แดงหม่น เขียวจุดเดียว ดำ |
| **VFX** | V004 |
| **SFX** | PRP_RADIO_01 ซ่า, TEC_RADIO_01 |
| **MUSIC** | ไม่มี |
| **AMBIENCE** | AMB_ROOM_01 + ฝนไกล |
| **MIX PRIORITY** | V08 (กรองเสียงวิทยุ) > ซ่า > ห้อง |
| **CUT IN** | T02 J-Cut เสียงซ่าจาก SC07_SH13 |
| **CUT OUT** | T05 Reaction Cut |
| **MOTION METHOD** | ตัดต่อเอง: ไฟเขียวกะพริบ + Layer คาง (0 เครดิตวิดีโอ) |
| **CONTINUITY CHECK** | วิทยุอยู่อกซ้ายของเธอ คือขวาภาพเมื่อหันหน้ามา; ปุ่มหมุนอยู่ที่เปิด; สร้างภาพกว้างพอครอปใช้ใน SH06 และ SH11 |
| **PURPOSE** | เสียงคนครั้งแรกหลังไฟดับ และล็อกหน้าตาปุ่มที่สำคัญใน SC10 |

IMAGE PROMPT:
```text
close-up at chest height in a dark lobby of a compact black two-way radio with a short antenna and a top rotary knob marked by one white dot, a small green status light glowing, clipped on the left chest of a wet muted red emergency medical jacket, only the chin and closed mouth of a Thai woman visible at the top edge, black strap crossing the jacket, weak amber light from below, premium hand-drawn 2D cinematic horror anime, original mature character design, traditional 2D animation aesthetics, clean controlled dark line art, detailed hand-painted backgrounds, cinematic cel shading, deep atmospheric shadows, grounded Thai architecture, muted blue-gray and dark green palette, restrained emergency red highlights, subtle warm skin tones, dramatic rim lighting, painted atmospheric fog, controlled film grain, layered 2D environments, consistent anatomy, consistent character identity, mature psychological survival horror, high-quality cinematic composition, limited but intentional anime animation, 16:9 framing, no photorealistic skin, no plastic CGI appearance, no childish comedy proportions, no watermark, no random text. STYLE_CODE KHONUDON_SCP_2D_V1.
```
MOTION PROMPT:
```text
Maintain the exact same character identity, face, hairstyle, outfit, props and proportions as the reference image. Restrained realistic anime acting. No facial redesign, no unwanted morphing, no duplicated limbs, no background warping, no new objects.

The green light flickers rapidly, then becomes steady. The woman's breathing stops for a moment, then her chin lowers toward the radio.

Camera: Slow push-in, four percent.
Duration: 3.0 seconds.
STYLE_CODE KHONUDON_SCP_2D_V1.
```
NEGATIVE PROMPT:
```text
readable display, brand logo, letters on the knob, smartphone, red light on the radio, photorealistic, 3d render, plastic skin, chibi, childish face, comedy deformation, oversaturated colors, extra fingers, extra limbs, duplicated characters, changing face, changing hairstyle, changing clothing, inconsistent anatomy, deformed hands, floating props, incorrect object placement, random letters, watermark, low quality, blurry face, excessive motion blur, camera distortion, unwanted morphing, identity change, uncontrolled flickering, background warping, rubber-like movement, broken perspective.
```

---

## EP01_SC08_SH02: ห้ามตอบกลับเสียง

| หัวข้อ | รายละเอียด |
|---|---|
| **SCENE** | SC08: ประกาศฉุกเฉิน |
| **TIME** | 06:07.0-06:13.5 |
| **TARGET DURATION** | 6.5 วินาที |
| **AUDIO ID** | SC08_V08_001#2 |
| **SCRIPT** | ห้ามตอบกลับเสียง |
| **NARRATION** | ไม่มี |
| **DIALOGUE** | ประกาศฉุกเฉิน: ห้ามตอบกลับเสียง ที่ไม่สามารถระบุแหล่งที่มาได้ หลีกเลี่ยงการอยู่เพียงลำพัง |
| **EMOTION** | คนหนึ่งโล่งใจ อีกคนไม่ |
| **CHARACTER ID** | C02_MEEN, C06_INJURED |
| **COSTUME STATE** | มีน 1 + เข่าเปื้อน · C06 4 + ผ้าพันข้อเท้าซ้าย |
| **PROP ID** | P001_FLASHLIGHT, P002_RADIO |
| **PROP POSITION** | ไฟฉายมือขวาชี้ลงพื้น มือซ้ายมีนแตะวิทยุที่อก |
| **ENVIRONMENT ID** | E005 หน้าม้านั่ง |
| **CREATURE LEVEL** | L0 |
| **ASSET TYPE** | NEW |
| **REFERENCE ASSET** | C02_POSE + C06_POSE (นั่งม้านั่ง) + BG_E005 + EP01_SC07_SH13_KEY (แสง) |
| **SHOT SIZE** | MS |
| **CAMERA ANGLE** | ระดับอก ด้านหน้าสองคน |
| **CAMERA MOVEMENT** | C15 Parallax Drift |
| **COMPOSITION** | มีนยืนซ้าย คนเจ็บนั่งต่ำกว่าอยู่ขวา ปากบันไดดำคั่นกลางไกล ๆ |
| **CHARACTER POSITION** | ห่างกันหนึ่งช่วงแขน |
| **CHARACTER ACTION** | มีนปลดวิทยุออกจากคลิปด้วยมือซ้าย |
| **ACTING BEATS** | ต้น: มีนยิ้มบาง ๆ อย่างไม่รู้ตัวเมื่อได้ยินเสียงคน · กลาง: เธอฟังเอาน้ำเสียง ไม่ได้ฟังคำ · ท้าย: ตรงคำว่าลำพัง คนเจ็บขยับเข้าใกล้เธอหนึ่งนิ้ว |
| **BODY LANGUAGE** | มีนยืดตัวขึ้น เขาห่อตัวลง |
| **FACE EXPRESSION** | มีนมีหวัง เขาตั้งใจฟังจนหน้านิ่ง |
| **EYE DIRECTION** | มีนมองวิทยุ เขามองพื้น |
| **LIP SYNC** | ไม่มี |
| **LIGHTING** | อำพันจากพื้น เขียวเล็กที่มือเธอ แดงจางจากซ้าย |
| **COLOR** | อำพัน น้ำเงินเทา |
| **VFX** | V004, V005 |
| **SFX** | คลิปวิทยุดังแกร๊กเบา |
| **MUSIC** | ไม่มี |
| **AMBIENCE** | AMB_ROOM_01 |
| **MIX PRIORITY** | V08 > ห้อง |
| **CUT IN** | T05 |
| **CUT OUT** | T05 |
| **MOTION METHOD** | ตัดต่อเอง: แยก Layer สองคนกับฉากหลัง + Layer แขนซ้าย (0 เครดิตวิดีโอ) |
| **CONTINUITY CHECK** | มือซ้ายวิทยุ มือขวาไฟฉาย ตั้งแต่ช็อตนี้ถึงจบฉาก; บันไดว่าง |
| **PURPOSE** | วางคำเตือนให้คนดูได้ยินชัด ก่อนมีนจะทำผิด |

IMAGE PROMPT:
```text
medium two-shot in a dark old Bangkok lobby at night, on the left the same original Thai adult woman paramedic, 26 years old, practical athletic build, oval face, warm light-tan skin, dark brown eyes with subtle tiredness underneath, black hair in a low ponytail, muted red emergency medical jacket, dark gray trousers, black rescue boots, standing, one dirty knee, flashlight in her right hand pointed at the floor, her left hand lifting a black two-way radio with a small green light off her chest, faint hopeful expression; on the right the same original Thai man, early forties, lean build, gaunt tired face, light stubble, short wet black hair, wet beige long-sleeve work shirt, dark brown trousers, worn gray canvas shoe on the right foot only, left foot bare, white bandage on his left ankle, sitting lower on a wooden bench, very still and listening, eyes down; empty black staircase opening far between them, weak amber floor light, premium hand-drawn 2D cinematic horror anime, original mature character design, traditional 2D animation aesthetics, clean controlled dark line art, detailed hand-painted backgrounds, cinematic cel shading, deep atmospheric shadows, grounded Thai architecture, muted blue-gray and dark green palette, restrained emergency red highlights, subtle warm skin tones, dramatic rim lighting, painted atmospheric fog, controlled film grain, layered 2D environments, consistent anatomy, consistent character identity, mature psychological survival horror, high-quality cinematic composition, limited but intentional anime animation, 16:9 framing, no photorealistic skin, no plastic CGI appearance, no childish comedy proportions, no watermark, no random text. STYLE_CODE KHONUDON_SCP_2D_V1.
```
MOTION PROMPT:
```text
Maintain the exact same character identity, face, hairstyle, outfit, props and proportions as the reference image. Restrained realistic anime acting. No facial redesign, no unwanted morphing, no duplicated limbs, no background warping, no new objects.

She slowly lifts the radio from her chest, her shoulders loosening. He stays almost motionless, then shifts slightly closer to her at the end.

Camera: Subtle parallax drift.
Duration: 6.5 seconds.
STYLE_CODE KHONUDON_SCP_2D_V1.
```
NEGATIVE PROMPT:
```text
figure on the stairs, radio in her right hand, both looking at camera, big smile, talking, photorealistic, 3d render, plastic skin, chibi, childish face, comedy deformation, oversaturated colors, extra fingers, extra limbs, duplicated characters, changing face, changing hairstyle, changing clothing, inconsistent anatomy, deformed hands, floating props, incorrect object placement, random letters, watermark, low quality, blurry face, excessive motion blur, camera distortion, unwanted morphing, identity change, uncontrolled flickering, background warping, rubber-like movement, broken perspective.
```

---

## EP01_SC08_SH03: จุดอพยพหมายเลขศูนย์สาม

| หัวข้อ | รายละเอียด |
|---|---|
| **SCENE** | SC08: ประกาศฉุกเฉิน |
| **TIME** | 06:13.5-06:20.0 |
| **TARGET DURATION** | 6.5 วินาที |
| **AUDIO ID** | SC08_V08_001#3 |
| **SCRIPT** | จุดอพยพหมายเลขศูนย์สาม |
| **NARRATION** | ไม่มี |
| **DIALOGUE** | ประกาศฉุกเฉิน: หากพบจุดอพยพหมายเลขศูนย์สาม ให้รอคำยืนยันจากเจ้าหน้าที่ ก่อนเข้าพื้นที่ |
| **EMOTION** | จำได้ แต่ปิดไว้ |
| **CHARACTER ID** | C06_INJURED |
| **COSTUME STATE** | STATE 4 + ผ้าพันข้อเท้าซ้าย |
| **PROP ID** | P005_CARD03 (ซ่อนใต้เสื้อ ไม่เห็น) |
| **PROP POSITION** | บัตรอยู่ใต้เสื้อ ห้ามเห็นขอบหรือสี |
| **ENVIRONMENT ID** | E005 |
| **CREATURE LEVEL** | L0 |
| **ASSET TYPE** | REUSE_CROP |
| **REFERENCE ASSET** | EP01_SC07_SH10_KEY + C06_EXPRESSION (นิ่งซ่อน) |
| **SHOT SIZE** | CU |
| **CAMERA ANGLE** | เหมือน SC07_SH10 |
| **CAMERA MOVEMENT** | C11 Slow Zoom 5% |
| **COMPOSITION** | หน้าเขากลางค่อนขวา มือเข้ากรอบล่างท้ายช็อต |
| **CHARACTER POSITION** | นั่งม้านั่ง |
| **CHARACTER ACTION** | แตะอกเสื้อหนึ่งครั้ง |
| **ACTING BEATS** | ต้น: หน้านิ่ง · กลาง: ได้ยินคำว่าศูนย์สาม ตากะพริบช้าหนึ่งครั้ง · ท้าย: มือยกขึ้นแตะอกเสื้อเหมือนจัดเสื้อเปียก |
| **BODY LANGUAGE** | ไหล่เกร็ง |
| **FACE EXPRESSION** | แทบไม่เปลี่ยน |
| **EYE DIRECTION** | วิทยุ แล้วหลบลง |
| **LIP SYNC** | ไม่มี |
| **LIGHTING** | อำพันจากล่าง ต้องเห็นตาชัด |
| **COLOR** | อำพัน น้ำเงินเทา |
| **VFX** | V004 |
| **SFX** | FOL_CLOTH_01 ผ้าเปียก |
| **MUSIC** | MUS_MYSTERY_01 โน้ตเดียว |
| **AMBIENCE** | AMB_ROOM_01 |
| **MIX PRIORITY** | V08 > โน้ต > ผ้า |
| **CUT IN** | T05 |
| **CUT OUT** | T06 |
| **MOTION METHOD** | ตัดต่อเอง: Layer ตา + Layer มือ (0 เครดิตวิดีโอ) |
| **CONTINUITY CHECK** | มือแตะตรงที่บัตรจะหล่นใน SC10; ห้ามซูมมือ; มีนไม่เห็นท่านี้ |
| **PURPOSE** | ปูบัตร 03 ให้คนที่ดูรอบสองเท่านั้น |

IMAGE PROMPT:
```text
close-up from slightly below of the same original Thai man, early forties, lean build, gaunt tired face, light stubble, short wet black hair, wet beige long-sleeve work shirt, dark brown trousers, worn gray canvas shoe on the right foot only, left foot bare, sitting in a dark lobby, still guarded expression as if hiding that he recognizes something, one hand touching the chest of his wet shirt, weak amber light from below, eyes clearly visible, premium hand-drawn 2D cinematic horror anime, original mature character design, traditional 2D animation aesthetics, clean controlled dark line art, detailed hand-painted backgrounds, cinematic cel shading, deep atmospheric shadows, grounded Thai architecture, muted blue-gray and dark green palette, restrained emergency red highlights, subtle warm skin tones, dramatic rim lighting, painted atmospheric fog, controlled film grain, layered 2D environments, consistent anatomy, consistent character identity, mature psychological survival horror, high-quality cinematic composition, limited but intentional anime animation, 16:9 framing, no photorealistic skin, no plastic CGI appearance, no childish comedy proportions, no watermark, no random text. STYLE_CODE KHONUDON_SCP_2D_V1.
```
MOTION PROMPT:
```text
Maintain the exact same character identity, face, hairstyle, outfit, props and proportions as the reference image. Restrained realistic anime acting. No facial redesign, no unwanted morphing, no duplicated limbs, no background warping, no new objects.

He blinks once, slowly. His hand rises and rests on the chest of his shirt, then his eyes drop away.

Camera: Slow zoom in, five percent.
Duration: 6.5 seconds.
STYLE_CODE KHONUDON_SCP_2D_V1.
```
NEGATIVE PROMPT:
```text
visible card, red object, necklace, talking, evil expression, photorealistic, 3d render, plastic skin, chibi, childish face, comedy deformation, oversaturated colors, extra fingers, extra limbs, duplicated characters, changing face, changing hairstyle, changing clothing, inconsistent anatomy, deformed hands, floating props, incorrect object placement, random letters, watermark, low quality, blurry face, excessive motion blur, camera distortion, unwanted morphing, identity change, uncontrolled flickering, background warping, rubber-like movement, broken perspective.
```

---

## EP01_SC08_SH04: ใครพูดคะ

| หัวข้อ | รายละเอียด |
|---|---|
| **SCENE** | SC08: ประกาศฉุกเฉิน |
| **TIME** | 06:20.0-06:24.0 |
| **TARGET DURATION** | 4.0 วินาที |
| **AUDIO ID** | SC08_V02_001 |
| **SCRIPT** | ใครพูดคะ |
| **NARRATION** | ไม่มี |
| **DIALOGUE** | มีน: ใครพูดคะ? จุดอพยพอยู่ที่ไหน? |
| **EMOTION** | ดีใจจนลืมคำเตือน |
| **CHARACTER ID** | C02_MEEN |
| **COSTUME STATE** | STATE 1 + เข่าเปื้อน |
| **PROP ID** | P001_FLASHLIGHT, P002_RADIO |
| **PROP POSITION** | วิทยุมือซ้ายใกล้ปาก นิ้วโป้งกดปุ่มข้าง ไฟฉายมือขวาต่ำนอกกรอบ |
| **ENVIRONMENT ID** | E005 |
| **CREATURE LEVEL** | L0 |
| **ASSET TYPE** | NEW |
| **REFERENCE ASSET** | C02_TURNAROUND + C02_MOUTH + P002_RADIO |
| **SHOT SIZE** | CU |
| **CAMERA ANGLE** | ระดับสายตา ด้านหน้า 3/4 |
| **CAMERA MOVEMENT** | C10 Handheld เบา |
| **COMPOSITION** | หน้ามีนครึ่งซ้าย วิทยุคั่นขวา ฉากหลังดำโล่ง |
| **CHARACTER POSITION** | ยืน ก้มหาวิทยุเล็กน้อย |
| **CHARACTER ACTION** | กด พูด ปล่อย ฟัง |
| **ACTING BEATS** | ต้น: กดปุ่มทันทีที่ประกาศจบ ไม่มีจังหวะคิด · กลาง: ถามเร็ว เสียงมีหวัง · ท้าย: ปล่อยปุ่ม เสียงแกร๊ก แล้วรอยยิ้มค่อย ๆ ค้าง |
| **BODY LANGUAGE** | โน้มเข้าหาเสียง |
| **FACE EXPRESSION** | หวัง แล้วเริ่มรู้ตัว |
| **EYE DIRECTION** | วิทยุ แล้วเหลือบขึ้นตอนท้าย |
| **LIP SYNC** | มี: V02 |
| **LIGHTING** | เขียวแตะริมฝีปากล่าง อำพันจากล่าง |
| **COLOR** | ผิวอุ่น เขียวจุดเดียว ดำ |
| **VFX** | V004 |
| **SFX** | ปุ่มกด, TEC_RADIO_02 ตอนปล่อย |
| **MUSIC** | ไม่มี |
| **AMBIENCE** | AMB_ROOM_01 |
| **MIX PRIORITY** | V02 > ปุ่ม > ห้อง |
| **CUT IN** | T06 |
| **CUT OUT** | T11 Silence Cut |
| **MOTION METHOD** | AI Motion ระดับ 5 |
| **CONTINUITY CHECK** | เธอตอบเสียงที่ไม่รู้ที่มา เป็นครั้งที่สองของตอนต่อจาก SC06_SH05; ไฟแดงบนวิทยุห้ามมี |
| **PURPOSE** | ความผิดพลาดที่คนดูเห็นก่อนเธอ |

IMAGE PROMPT:
```text
close-up three-quarter front view of the same original Thai adult woman paramedic, 26 years old, practical athletic build, oval face, warm light-tan skin, dark brown eyes with subtle tiredness underneath, black hair in a low ponytail, muted red emergency medical jacket, dark gray trousers, black rescue boots, damp hair strands, holding a black two-way radio near her mouth in her left hand with the thumb on its side button, relieved urgent hopeful expression, speaking, small green light touching her lower lip, weak amber light from below, dark empty lobby behind, premium hand-drawn 2D cinematic horror anime, original mature character design, traditional 2D animation aesthetics, clean controlled dark line art, detailed hand-painted backgrounds, cinematic cel shading, deep atmospheric shadows, grounded Thai architecture, muted blue-gray and dark green palette, restrained emergency red highlights, subtle warm skin tones, dramatic rim lighting, painted atmospheric fog, controlled film grain, layered 2D environments, consistent anatomy, consistent character identity, mature psychological survival horror, high-quality cinematic composition, limited but intentional anime animation, 16:9 framing, no photorealistic skin, no plastic CGI appearance, no childish comedy proportions, no watermark, no random text. STYLE_CODE KHONUDON_SCP_2D_V1.
```
MOTION PROMPT:
```text
Maintain the exact same character identity, face, hairstyle, outfit, props and proportions as the reference image. Restrained realistic anime acting. No facial redesign, no unwanted morphing, no duplicated limbs, no background warping, no new objects.

She presses the button and speaks quickly with natural mouth movement. She releases the button and waits. Her hopeful expression slowly freezes.

Camera: Very light handheld movement.
Duration: 4.0 seconds.
STYLE_CODE KHONUDON_SCP_2D_V1.
```
NEGATIVE PROMPT:
```text
radio in her right hand, phone, shouting, crying, looking at the camera, figure behind her, photorealistic, 3d render, plastic skin, chibi, childish face, comedy deformation, oversaturated colors, extra fingers, extra limbs, duplicated characters, changing face, changing hairstyle, changing clothing, inconsistent anatomy, deformed hands, floating props, incorrect object placement, random letters, watermark, low quality, blurry face, excessive motion blur, camera distortion, unwanted morphing, identity change, uncontrolled flickering, background warping, rubber-like movement, broken perspective.
```

---

## EP01_SC08_SH05: มึงได้ยินใช่ไหม

| หัวข้อ | รายละเอียด |
|---|---|
| **SCENE** | SC08: ประกาศฉุกเฉิน |
| **TIME** | 06:24.0-06:28.5 |
| **TARGET DURATION** | 4.5 วินาที |
| **AUDIO ID** | SC08_N01_001#1 |
| **SCRIPT** | มึงได้ยินใช่ไหม |
| **NARRATION** | ผู้บรรยาย: มึงได้ยินใช่ไหม เขาเพิ่งบอกไปเองว่าห้ามตอบ |
| **DIALOGUE** | ไม่มี |
| **EMOTION** | รู้ตัวช้าไปหนึ่งวินาที |
| **CHARACTER ID** | C02_MEEN, C06_INJURED |
| **COSTUME STATE** | มีน 1 + เข่าเปื้อน · C06 4 + ผ้าพันข้อเท้าซ้าย |
| **PROP ID** | P001_FLASHLIGHT, P002_RADIO |
| **PROP POSITION** | วิทยุค้างใกล้ปาก มือซ้าย |
| **ENVIRONMENT ID** | E005 หน้าม้านั่ง |
| **CREATURE LEVEL** | L0 |
| **ASSET TYPE** | REUSE |
| **REFERENCE ASSET** | EP01_SC08_SH02_KEY + C06_EXPRESSION (มองนิ่ง) |
| **SHOT SIZE** | MS |
| **CAMERA ANGLE** | เหมือน SH02 |
| **CAMERA MOVEMENT** | C20 Locked Frame |
| **COMPOSITION** | กรอบเดิมของ SH02 แต่ความหมายกลับด้าน |
| **CHARACTER POSITION** | เหมือน SH02 |
| **CHARACTER ACTION** | เขาหัน เธอแข็ง |
| **ACTING BEATS** | ต้น: ไม่มีใครขยับ · กลาง: คนเจ็บหันหน้ามาหามีนช้า ๆ · ท้าย: มีนเห็นสายตาเขา แล้วเข้าใจ |
| **BODY LANGUAGE** | มีนค้างทั้งตัว |
| **FACE EXPRESSION** | เขาไม่ได้โกรธ แค่เสียใจแทน |
| **EYE DIRECTION** | เขามองเธอ เธอมองเขา |
| **LIP SYNC** | ไม่มี |
| **LIGHTING** | เหมือน SH02 แดงจากประตูหายไปหนึ่งจังหวะ |
| **COLOR** | อำพัน น้ำเงินเทา |
| **VFX** | V004 |
| **SFX** | หยดน้ำหนึ่งครั้ง |
| **MUSIC** | MUS_SILENCE_01 |
| **AMBIENCE** | AMB_ROOM_01 ลดครึ่ง |
| **MIX PRIORITY** | N01 > ความเงียบ |
| **CUT IN** | T11 |
| **CUT OUT** | T01 |
| **MOTION METHOD** | ตัดต่อเอง: Layer หัวคนเจ็บ + Layer ตามีน (0 เครดิตวิดีโอ) |
| **CONTINUITY CHECK** | ทับกรอบ SH02; มือซ้ายวิทยุ มือขวาไฟฉาย |
| **PURPOSE** | ผู้บรรยายกับคนดูอยู่ฝั่งเดียวกันโดยตรงเป็นครั้งแรก |

IMAGE PROMPT:
```text
medium two-shot in a dark old Bangkok lobby at night, on the left the same original Thai adult woman paramedic, 26 years old, practical athletic build, oval face, warm light-tan skin, dark brown eyes with subtle tiredness underneath, black hair in a low ponytail, muted red emergency medical jacket, dark gray trousers, black rescue boots, frozen with a black radio near her mouth in her left hand; on the right the same original Thai man, early forties, lean build, gaunt tired face, light stubble, short wet black hair, wet beige long-sleeve work shirt, dark brown trousers, worn gray canvas shoe on the right foot only, left foot bare, sitting on a wooden bench, head turned toward her with a quiet regretful look; weak amber floor light, empty black staircase opening between them, premium hand-drawn 2D cinematic horror anime, original mature character design, traditional 2D animation aesthetics, clean controlled dark line art, detailed hand-painted backgrounds, cinematic cel shading, deep atmospheric shadows, grounded Thai architecture, muted blue-gray and dark green palette, restrained emergency red highlights, subtle warm skin tones, dramatic rim lighting, painted atmospheric fog, controlled film grain, layered 2D environments, consistent anatomy, consistent character identity, mature psychological survival horror, high-quality cinematic composition, limited but intentional anime animation, 16:9 framing, no photorealistic skin, no plastic CGI appearance, no childish comedy proportions, no watermark, no random text. STYLE_CODE KHONUDON_SCP_2D_V1.
```
MOTION PROMPT:
```text
Maintain the exact same character identity, face, hairstyle, outfit, props and proportions as the reference image. Restrained realistic anime acting. No facial redesign, no unwanted morphing, no duplicated limbs, no background warping, no new objects.

Nobody moves at first. The man slowly turns his head to look at her. Her eyes shift to him and stop.

Camera: Locked frame.
Duration: 4.5 seconds.
STYLE_CODE KHONUDON_SCP_2D_V1.
```
NEGATIVE PROMPT:
```text
angry face, talking, figure on the stairs, sudden movement, photorealistic, 3d render, plastic skin, chibi, childish face, comedy deformation, oversaturated colors, extra fingers, extra limbs, duplicated characters, changing face, changing hairstyle, changing clothing, inconsistent anatomy, deformed hands, floating props, incorrect object placement, random letters, watermark, low quality, blurry face, excessive motion blur, camera distortion, unwanted morphing, identity change, uncontrolled flickering, background warping, rubber-like movement, broken perspective.
```

---

## EP01_SC08_SH06: เสียงหายใจจากวิทยุ

| หัวข้อ | รายละเอียด |
|---|---|
| **SCENE** | SC08: ประกาศฉุกเฉิน |
| **TIME** | 06:28.5-06:35.5 |
| **TARGET DURATION** | 7.0 วินาที |
| **AUDIO ID** | SC08_N01_001#2 |
| **SCRIPT** | เสียงหายใจจากวิทยุ |
| **NARRATION** | ผู้บรรยาย: แล้วก็ไม่มีคำตอบกลับมา มีแค่เสียงหายใจเบา ๆ จากวิทยุ |
| **DIALOGUE** | ไม่มี |
| **EMOTION** | ใกล้เกินไป |
| **CHARACTER ID** | ไม่มี |
| **COSTUME STATE** | ไม่มี |
| **PROP ID** | P002_RADIO |
| **PROP POSITION** | วิทยุเต็มกรอบ ปุ่มหมุนอยู่ที่เปิด |
| **ENVIRONMENT ID** | E005 |
| **CREATURE LEVEL** | L0 (เสียง) |
| **ASSET TYPE** | REUSE_CROP |
| **REFERENCE ASSET** | EP01_SC08_SH01_KEY |
| **SHOT SIZE** | ECU |
| **CAMERA ANGLE** | เหมือน SH01 |
| **CAMERA MOVEMENT** | C02 Slow Push-In 6% |
| **COMPOSITION** | รูลำโพงเต็มภาพ ไฟเขียวอยู่จุดตัดสามขวาบน |
| **CHARACTER POSITION** | ไม่มี |
| **CHARACTER ACTION** | ไฟเขียวหรี่และสว่างตามลมหายใจ |
| **ACTING BEATS** | ต้น: เสียงซ่าเบาจนเหมือนเงียบ · กลาง: ลมหายใจเข้าหนึ่งครั้ง ไฟเขียวหรี่ตาม · ท้าย: ลมหายใจหยุด เหมือนกำลังฟังกลับ |
| **BODY LANGUAGE** | ไม่มี |
| **FACE EXPRESSION** | ไม่เห็น |
| **EYE DIRECTION** | ไม่มี |
| **LIP SYNC** | ไม่มี |
| **LIGHTING** | เขียวจุดเดียวกับขอบอำพัน |
| **COLOR** | ดำ เขียว |
| **VFX** | V004 |
| **SFX** | HOR_BREATH_01 กรองเสียงวิทยุ |
| **MUSIC** | MUS_SILENCE_01 |
| **AMBIENCE** | AMB_ROOM_01 ลดเหลือหนึ่งในสี่ |
| **MIX PRIORITY** | N01 > HOR_BREATH_01 > ห้อง |
| **CUT IN** | T01 |
| **CUT OUT** | T09 Sound Bridge |
| **MOTION METHOD** | ตัดต่อเอง: ครอป + ปรับความสว่างไฟ (0 เครดิตวิดีโอ) |
| **CONTINUITY CHECK** | ลมหายใจหยุดพร้อมเสียงผู้บรรยายจบ ไม่ใช่ก่อน |
| **PURPOSE** | เปลี่ยนวิทยุจากทางรอดเป็นหู |

IMAGE PROMPT:
```text
extreme close-up of the speaker holes of a black two-way radio in darkness, a small green status light glowing at the upper right, faint amber edge light, fine scratches and tiny water drops on the casing, premium hand-drawn 2D cinematic horror anime, original mature character design, traditional 2D animation aesthetics, clean controlled dark line art, detailed hand-painted backgrounds, cinematic cel shading, deep atmospheric shadows, grounded Thai architecture, muted blue-gray and dark green palette, restrained emergency red highlights, subtle warm skin tones, dramatic rim lighting, painted atmospheric fog, controlled film grain, layered 2D environments, consistent anatomy, consistent character identity, mature psychological survival horror, high-quality cinematic composition, limited but intentional anime animation, 16:9 framing, no photorealistic skin, no plastic CGI appearance, no childish comedy proportions, no watermark, no random text. STYLE_CODE KHONUDON_SCP_2D_V1.
```
MOTION PROMPT:
```text
Maintain the exact same character identity, face, hairstyle, outfit, props and proportions as the reference image. Restrained realistic anime acting. No facial redesign, no unwanted morphing, no duplicated limbs, no background warping, no new objects.

The green light slowly dims and brightens like a breath, then stays dim.

Camera: Slow push-in, six percent.
Duration: 7.0 seconds.
STYLE_CODE KHONUDON_SCP_2D_V1.
```
NEGATIVE PROMPT:
```text
eye inside the speaker, fingers, blood, readable text, photorealistic, 3d render, plastic skin, chibi, childish face, comedy deformation, oversaturated colors, extra fingers, extra limbs, duplicated characters, changing face, changing hairstyle, changing clothing, inconsistent anatomy, deformed hands, floating props, incorrect object placement, random letters, watermark, low quality, blurry face, excessive motion blur, camera distortion, unwanted morphing, identity change, uncontrolled flickering, background warping, rubber-like movement, broken perspective.
```

---

## EP01_SC08_SH07: ประตูที่ว่างอยู่

| หัวข้อ | รายละเอียด |
|---|---|
| **SCENE** | SC08: ประกาศฉุกเฉิน |
| **TIME** | 06:35.5-06:37.0 |
| **TARGET DURATION** | 1.5 วินาที |
| **AUDIO ID** | ไม่มีเสียงพูด |
| **SCRIPT** | ประตูที่ว่างอยู่ |
| **NARRATION** | ไม่มี |
| **DIALOGUE** | ไม่มี |
| **EMOTION** | มันรู้แล้วว่าอยู่ไหน |
| **CHARACTER ID** | ไม่มี |
| **COSTUME STATE** | ไม่มี |
| **PROP ID** | ไม่มี |
| **PROP POSITION** | ไม่มี |
| **ENVIRONMENT ID** | E005 ฝั่งประตูถนน |
| **CREATURE LEVEL** | L0 (เสียง) |
| **ASSET TYPE** | REUSE_CROP |
| **REFERENCE ASSET** | BG_E005 ครอปครึ่งซ้าย |
| **SHOT SIZE** | WS |
| **CAMERA ANGLE** | จากลึกในโถงมองออกประตู |
| **CAMERA MOVEMENT** | C01 Static |
| **COMPOSITION** | ช่องประตูกลางภาพ ล้อมด้วยดำ |
| **CHARACTER POSITION** | ไม่มีคน |
| **CHARACTER ACTION** | ไม่มีอะไรขยับ |
| **ACTING BEATS** | ต้น: แดงกะพริบ ประตูว่าง · กลาง: มืด เสียงครูดใกล้กว่าใน SC07 · ท้าย: แดงกลับมา ประตูยังว่าง เสียงหยุด |
| **BODY LANGUAGE** | ไม่มี |
| **FACE EXPRESSION** | ไม่เห็น |
| **EYE DIRECTION** | ไม่มี |
| **LIP SYNC** | ไม่มี |
| **LIGHTING** | แดงจางกะพริบ ขอบประตูยังเห็นตอนมืด |
| **COLOR** | ดำ แดง น้ำเงินเทา |
| **VFX** | V001 ไกล, V005 |
| **SFX** | HOR_SCRAPE_01 หนึ่งครั้ง ใกล้ แล้วหยุดกลางจังหวะ |
| **MUSIC** | ไม่มี |
| **AMBIENCE** | AMB_ROOM_01 + ฝนไกล |
| **MIX PRIORITY** | HOR_SCRAPE_01 > ฝน |
| **CUT IN** | T09 |
| **CUT OUT** | T01 |
| **MOTION METHOD** | ตัดต่อเอง: ครอปฉากแม่ + ไฟแดง (0 เครดิตวิดีโอ) |
| **CONTINUITY CHECK** | ห้ามมีเงาในประตู แม้แค่เฟรมเดียว; ทำให้คนดูเฝ้าประตู แล้ว SC09 มาจากบันได |
| **PURPOSE** | หลอกให้มองผิดทาง ก่อนเสียงจากบันได |

IMAGE PROMPT:
```text
view from deep inside a dark old lobby toward an empty street doorway, faint pulsing red light and thin rain outside, worn terrazzo floor with a soft reflection, deep readable shadows around the door frame, nobody present, premium hand-drawn 2D cinematic horror anime, original mature character design, traditional 2D animation aesthetics, clean controlled dark line art, detailed hand-painted backgrounds, cinematic cel shading, deep atmospheric shadows, grounded Thai architecture, muted blue-gray and dark green palette, restrained emergency red highlights, subtle warm skin tones, dramatic rim lighting, painted atmospheric fog, controlled film grain, layered 2D environments, consistent anatomy, consistent character identity, mature psychological survival horror, high-quality cinematic composition, limited but intentional anime animation, 16:9 framing, no photorealistic skin, no plastic CGI appearance, no childish comedy proportions, no watermark, no random text. STYLE_CODE KHONUDON_SCP_2D_V1.
```
MOTION PROMPT:
```text
Maintain the exact same character identity, face, hairstyle, outfit, props and proportions as the reference image. Restrained realistic anime acting. No facial redesign, no unwanted morphing, no duplicated limbs, no background warping, no new objects.

Only the red light outside fades out and in, and rain falls. The doorway stays empty.

Camera: Static.
Duration: 1.5 seconds.
STYLE_CODE KHONUDON_SCP_2D_V1.
```
NEGATIVE PROMPT:
```text
figure in the doorway, hand on the door frame, eyes, shadow of a creature, photorealistic, 3d render, plastic skin, chibi, childish face, comedy deformation, oversaturated colors, extra fingers, extra limbs, duplicated characters, changing face, changing hairstyle, changing clothing, inconsistent anatomy, deformed hands, floating props, incorrect object placement, random letters, watermark, low quality, blurry face, excessive motion blur, camera distortion, unwanted morphing, identity change, uncontrolled flickering, background warping, rubber-like movement, broken perspective.
```

---

## EP01_SC08_SH08: เขาพูดตามก่อนเสียงจบ

| หัวข้อ | รายละเอียด |
|---|---|
| **SCENE** | SC08: ประกาศฉุกเฉิน |
| **TIME** | 06:37.0-06:40.0 |
| **TARGET DURATION** | 3.0 วินาที |
| **AUDIO ID** | SC08_V05_001 |
| **SCRIPT** | เขาพูดตามก่อนเสียงจบ |
| **NARRATION** | ไม่มี |
| **DIALOGUE** | เสียงปริศนา: อย่ามองลงมา |
| **EMOTION** | เย็นวาบ |
| **CHARACTER ID** | C06_INJURED, C02_MEEN (ไหล่ มือซ้าย) |
| **COSTUME STATE** | มีน 1 · C06 4 + ผ้าพันข้อเท้าซ้าย |
| **PROP ID** | P002_RADIO |
| **PROP POSITION** | วิทยุในมือซ้ายมีน หน้ากล้อง |
| **ENVIRONMENT ID** | E005 หน้าม้านั่ง |
| **CREATURE LEVEL** | L0 (เสียงจากวิทยุ) |
| **ASSET TYPE** | NEW |
| **REFERENCE ASSET** | C06_TURNAROUND + C06_EXPRESSION + P002_RADIO + C02_TURNAROUND (ด้านหลัง) |
| **SHOT SIZE** | MCU |
| **CAMERA ANGLE** | ข้ามไหล่มีน |
| **CAMERA MOVEMENT** | C12 Rack Focus วิทยุไปหาปากคนเจ็บ |
| **COMPOSITION** | วิทยุใหญ่เบลอขอบขวาล่าง หน้าเขาซ้ายบน |
| **CHARACTER POSITION** | เขานั่ง เธอยืนหันหลังให้กล้อง |
| **CHARACTER ACTION** | เขาขยับปากไม่มีเสียง |
| **ACTING BEATS** | ต้น: โฟกัสวิทยุ เสียงเริ่ม · กลาง: โฟกัสเลื่อนไปหน้าเขา ริมฝีปากขยับไปก่อนแล้ว · ท้าย: ปากเขาปิดก่อนพยางค์สุดท้ายดัง |
| **BODY LANGUAGE** | ตัวนิ่ง มือกำขากางเกง |
| **FACE EXPRESSION** | ไม่ใช่คนถูกสิง แต่เป็นคนจำได้ |
| **EYE DIRECTION** | จ้องพื้น น้ำตาคลอ |
| **LIP SYNC** | มี: ขยับไร้เสียง นำ V05 ประมาณ 0.4 วินาที |
| **LIGHTING** | เขียวจากวิทยุแตะหน้าเขา อำพันจากพื้น |
| **COLOR** | เขียวหม่น อำพัน ดำ |
| **VFX** | V004 |
| **SFX** | ซ่าหยุดก่อนเสียงพูด |
| **MUSIC** | MUS_SILENCE_01 |
| **AMBIENCE** | เงียบสนิทครึ่งวินาทีก่อนเสียง |
| **MIX PRIORITY** | V05 (กรองเสียงวิทยุ) เดี่ยว |
| **CUT IN** | T01 |
| **CUT OUT** | T05 Reaction Cut |
| **MOTION METHOD** | AI Motion ระดับ 4 หรือ Layer ปาก 4 รูป + เบลอสองชั้น |
| **CONTINUITY CHECK** | ปากต้องนำเสียง ห้ามตรงกัน; มีนมองวิทยุ จึงไม่เห็นปากเขา; เสียงเดิมจาก SC01 ไม่ต้องอัดใหม่ |
| **PURPOSE** | เบาะแสใหญ่ที่สุดของตอนว่าเขารู้จักเจ้าของเสียง |

IMAGE PROMPT:
```text
over-the-shoulder medium close-up in a dark lobby, foreground right a blurred black two-way radio with a green light held in a woman's left hand, wet muted red jacket shoulder at the edge, beyond it in focus the same original Thai man, early forties, lean build, gaunt tired face, light stubble, short wet black hair, wet beige long-sleeve work shirt, dark brown trousers, worn gray canvas shoe on the right foot only, left foot bare, sitting on a bench, lips slightly parted as if silently repeating words, wet eyes fixed on the floor, grief and recognition, soft green and amber light on his face, premium hand-drawn 2D cinematic horror anime, original mature character design, traditional 2D animation aesthetics, clean controlled dark line art, detailed hand-painted backgrounds, cinematic cel shading, deep atmospheric shadows, grounded Thai architecture, muted blue-gray and dark green palette, restrained emergency red highlights, subtle warm skin tones, dramatic rim lighting, painted atmospheric fog, controlled film grain, layered 2D environments, consistent anatomy, consistent character identity, mature psychological survival horror, high-quality cinematic composition, limited but intentional anime animation, 16:9 framing, no photorealistic skin, no plastic CGI appearance, no childish comedy proportions, no watermark, no random text. STYLE_CODE KHONUDON_SCP_2D_V1.
```
MOTION PROMPT:
```text
Maintain the exact same character identity, face, hairstyle, outfit, props and proportions as the reference image. Restrained realistic anime acting. No facial redesign, no unwanted morphing, no duplicated limbs, no background warping, no new objects.

Focus shifts from the radio to the man's face. His lips silently form a short sentence and close. Only his mouth and eyes move, very slightly.

Camera: Locked frame with one slow rack focus.
Duration: 3.0 seconds.
STYLE_CODE KHONUDON_SCP_2D_V1.
```
NEGATIVE PROMPT:
```text
possessed eyes, evil grin, open screaming mouth, black tears, creature, radio in her right hand, photorealistic, 3d render, plastic skin, chibi, childish face, comedy deformation, oversaturated colors, extra fingers, extra limbs, duplicated characters, changing face, changing hairstyle, changing clothing, inconsistent anatomy, deformed hands, floating props, incorrect object placement, random letters, watermark, low quality, blurry face, excessive motion blur, camera distortion, unwanted morphing, identity change, uncontrolled flickering, background warping, rubber-like movement, broken perspective.
```

---

## EP01_SC08_SH09: ปิดวิทยุเดี๋ยวนี้

| หัวข้อ | รายละเอียด |
|---|---|
| **SCENE** | SC08: ประกาศฉุกเฉิน |
| **TIME** | 06:40.0-06:43.5 |
| **TARGET DURATION** | 3.5 วินาที |
| **AUDIO ID** | SC08_V02_002 |
| **SCRIPT** | ปิดวิทยุเดี๋ยวนี้ |
| **NARRATION** | ไม่มี |
| **DIALOGUE** | มีน: ปิดมัน... ปิดวิทยุเดี๋ยวนี้ |
| **EMOTION** | ความกลัวหลุดออกมา |
| **CHARACTER ID** | C02_MEEN |
| **COSTUME STATE** | STATE 1 + เข่าเปื้อน |
| **PROP ID** | P001_FLASHLIGHT, P002_RADIO |
| **PROP POSITION** | มือซ้ายยื่นวิทยุออกห่างตัว ไฟฉายมือขวาต่ำ |
| **ENVIRONMENT ID** | E005 |
| **CREATURE LEVEL** | L0 |
| **ASSET TYPE** | REUSE_CROP |
| **REFERENCE ASSET** | EP01_SC08_SH04_KEY + C02_EXPRESSION (กลัว) + C02_MOUTH |
| **SHOT SIZE** | CU |
| **CAMERA ANGLE** | เหมือน SH04 |
| **CAMERA MOVEMENT** | C16 สั่นเบา |
| **COMPOSITION** | กรอบเดิมของ SH04 ความหวังหายไปจากหน้าเดิม |
| **CHARACTER POSITION** | ครึ่งซ้าย |
| **CHARACTER ACTION** | ยื่นวิทยุไปทางคนเจ็บ |
| **ACTING BEATS** | ต้น: จำเสียงได้ หน้าซีด · กลาง: กระซิบคำแรก · ท้าย: กระซิบอีกครั้งเหมือนสั่ง แต่มือเธอเองไม่ขยับ |
| **BODY LANGUAGE** | แขนแข็ง ถอยครึ่งก้าว |
| **FACE EXPRESSION** | กลัว ตาไม่กะพริบ |
| **EYE DIRECTION** | วิทยุ |
| **LIP SYNC** | มี: V02 |
| **LIGHTING** | เขียวถอยออกจากหน้าเมื่อวิทยุห่างไป |
| **COLOR** | ผิวซีด ดำ |
| **VFX** | V004 |
| **SFX** | EMO_BREATH_02 |
| **MUSIC** | MUS_DRONE_01 เข้า |
| **AMBIENCE** | AMB_ROOM_01 |
| **MIX PRIORITY** | V02 > ลมหายใจ > ดนตรี |
| **CUT IN** | T05 |
| **CUT OUT** | T04 Match Cut จากมือไปมือ |
| **MOTION METHOD** | ตัดต่อเอง: ครอป + ปากจาก C02_MOUTH (0 เครดิตวิดีโอ) |
| **CONTINUITY CHECK** | เธอขอให้คนเจ็บปิด เพราะมือขวาถือไฟฉาย; เธอจำเสียงใต้รถได้ |
| **PURPOSE** | กู้ชีพที่คุมสติได้ตลอดเสียการควบคุมครั้งแรก |

IMAGE PROMPT:
```text
close-up three-quarter front view of the same original Thai adult woman paramedic, 26 years old, practical athletic build, oval face, warm light-tan skin, dark brown eyes with subtle tiredness underneath, black hair in a low ponytail, muted red emergency medical jacket, dark gray trousers, black rescue boots, damp hair strands, pale frightened expression, whispering, holding a black two-way radio away from herself in her left hand toward the right side of the frame, weak amber light from below, dark lobby behind, premium hand-drawn 2D cinematic horror anime, original mature character design, traditional 2D animation aesthetics, clean controlled dark line art, detailed hand-painted backgrounds, cinematic cel shading, deep atmospheric shadows, grounded Thai architecture, muted blue-gray and dark green palette, restrained emergency red highlights, subtle warm skin tones, dramatic rim lighting, painted atmospheric fog, controlled film grain, layered 2D environments, consistent anatomy, consistent character identity, mature psychological survival horror, high-quality cinematic composition, limited but intentional anime animation, 16:9 framing, no photorealistic skin, no plastic CGI appearance, no childish comedy proportions, no watermark, no random text. STYLE_CODE KHONUDON_SCP_2D_V1.
```
MOTION PROMPT:
```text
Maintain the exact same character identity, face, hairstyle, outfit, props and proportions as the reference image. Restrained realistic anime acting. No facial redesign, no unwanted morphing, no duplicated limbs, no background warping, no new objects.

She whispers with small natural mouth movement, eyes locked on the radio, arm stiff, moving back slightly.

Camera: Very light nervous shake.
Duration: 3.5 seconds.
STYLE_CODE KHONUDON_SCP_2D_V1.
```
NEGATIVE PROMPT:
```text
screaming, throwing the radio, crying, looking at the camera, photorealistic, 3d render, plastic skin, chibi, childish face, comedy deformation, oversaturated colors, extra fingers, extra limbs, duplicated characters, changing face, changing hairstyle, changing clothing, inconsistent anatomy, deformed hands, floating props, incorrect object placement, random letters, watermark, low quality, blurry face, excessive motion blur, camera distortion, unwanted morphing, identity change, uncontrolled flickering, background warping, rubber-like movement, broken perspective.
```

---

## EP01_SC08_SH10: ยังไม่ทันแตะปุ่ม

| หัวข้อ | รายละเอียด |
|---|---|
| **SCENE** | SC08: ประกาศฉุกเฉิน |
| **TIME** | 06:43.5-06:48.5 |
| **TARGET DURATION** | 5.0 วินาที |
| **AUDIO ID** | SC08_N01_002#1 |
| **SCRIPT** | ยังไม่ทันแตะปุ่ม |
| **NARRATION** | ผู้บรรยาย: คนเจ็บเอื้อมมือไป แต่ยังไม่ทันแตะปุ่ม วิทยุก็ดับเอง |
| **DIALOGUE** | ไม่มี |
| **EMOTION** | ผิดเหตุผล |
| **CHARACTER ID** | C06_INJURED (มือ), C02_MEEN (มือซ้าย) |
| **COSTUME STATE** | มีน 1 · C06 4 |
| **PROP ID** | P002_RADIO |
| **PROP POSITION** | วิทยุในมือซ้ายมีน ปุ่มหมุนหันขึ้น จุดขาวอยู่ที่เปิด |
| **ENVIRONMENT ID** | E005 |
| **CREATURE LEVEL** | L0 |
| **ASSET TYPE** | NEW |
| **REFERENCE ASSET** | P002_RADIO + C06_TURNAROUND (มือ) + C02_TURNAROUND (แขนเสื้อ) |
| **SHOT SIZE** | CU |
| **CAMERA ANGLE** | ด้านข้าง ระดับมือ |
| **CAMERA MOVEMENT** | C20 Locked Frame |
| **COMPOSITION** | มือเขาเข้าจากขวา มือเธอจากซ้าย ช่องว่างระหว่างนิ้วกับปุ่มอยู่กลางภาพ |
| **CHARACTER POSITION** | เห็นแค่มือ |
| **CHARACTER ACTION** | เอื้อม แล้วหยุด |
| **ACTING BEATS** | ต้น: มือเขาเลื่อนเข้ามา · กลาง: นิ้วค้างห่างปุ่มหนึ่งข้อนิ้ว · ท้าย: ไฟเขียวดับเอง สองมือค้างในมืด |
| **BODY LANGUAGE** | นิ้วเขาสั่น |
| **FACE EXPRESSION** | ไม่เห็น |
| **EYE DIRECTION** | ไม่มี |
| **LIP SYNC** | ไม่มี |
| **LIGHTING** | เขียวจากวิทยุเป็นแสงหลัก พอดับเหลือขอบอำพัน |
| **COLOR** | เขียว แล้วดำอำพัน |
| **VFX** | V020 เฉพาะจุดไฟเขียว |
| **SFX** | TEC_POWER_01 เล็กมาก แล้วเงียบ |
| **MUSIC** | MUS_DRONE_01 หยุดพร้อมไฟ |
| **AMBIENCE** | AMB_ROOM_01 กลับมาเต็ม |
| **MIX PRIORITY** | N01 > เสียงดับ > ห้อง |
| **CUT IN** | T04 |
| **CUT OUT** | T01 |
| **MOTION METHOD** | AI Motion ระดับ 3 หรือเลื่อน Layer มือเข้า |
| **CONTINUITY CHECK** | นิ้วห้ามแตะปุ่ม; ปุ่มยังอยู่ที่เปิดตอนไฟดับ; มือขวาของเขาเข้ามาจากขวาภาพ |
| **PURPOSE** | ให้หลักฐานในภาพเดียวว่าไม่มีใครปิดมัน |

IMAGE PROMPT:
```text
close-up side view of two hands in the dark, on the left a woman's left hand in a wet muted red jacket cuff holding a black two-way radio with a glowing green light and a top rotary knob with one white dot, on the right a man's trembling hand in a wet beige sleeve reaching toward the knob, fingertips stopping a small gap away, green light on the fingers, weak amber edge light, premium hand-drawn 2D cinematic horror anime, original mature character design, traditional 2D animation aesthetics, clean controlled dark line art, detailed hand-painted backgrounds, cinematic cel shading, deep atmospheric shadows, grounded Thai architecture, muted blue-gray and dark green palette, restrained emergency red highlights, subtle warm skin tones, dramatic rim lighting, painted atmospheric fog, controlled film grain, layered 2D environments, consistent anatomy, consistent character identity, mature psychological survival horror, high-quality cinematic composition, limited but intentional anime animation, 16:9 framing, no photorealistic skin, no plastic CGI appearance, no childish comedy proportions, no watermark, no random text. STYLE_CODE KHONUDON_SCP_2D_V1.
```
MOTION PROMPT:
```text
Maintain the exact same character identity, face, hairstyle, outfit, props and proportions as the reference image. Restrained realistic anime acting. No facial redesign, no unwanted morphing, no duplicated limbs, no background warping, no new objects.

The man's hand reaches in from the right and stops just before touching the knob. The green light goes out by itself. Both hands stay frozen.

Camera: Locked frame.
Duration: 5.0 seconds.
STYLE_CODE KHONUDON_SCP_2D_V1.
```
NEGATIVE PROMPT:
```text
fingers touching the radio, extra fingers, fused hands, letters on the knob, sparks, photorealistic, 3d render, plastic skin, chibi, childish face, comedy deformation, oversaturated colors, extra fingers, extra limbs, duplicated characters, changing face, changing hairstyle, changing clothing, inconsistent anatomy, deformed hands, floating props, incorrect object placement, random letters, watermark, low quality, blurry face, excessive motion blur, camera distortion, unwanted morphing, identity change, uncontrolled flickering, background warping, rubber-like movement, broken perspective.
```

---

## EP01_SC08_SH11: บิดสวิตช์ปิดอีกรอบ

| หัวข้อ | รายละเอียด |
|---|---|
| **SCENE** | SC08: ประกาศฉุกเฉิน |
| **TIME** | 06:48.5-06:54.0 |
| **TARGET DURATION** | 5.5 วินาที |
| **AUDIO ID** | SC08_N01_002#2 |
| **SCRIPT** | บิดสวิตช์ปิดอีกรอบ |
| **NARRATION** | ผู้บรรยาย: มีนบิดสวิตช์ไปที่ปิดซ้ำอีกรอบ เพื่อความแน่ใจ |
| **DIALOGUE** | ไม่มี |
| **EMOTION** | หาความแน่ใจจากของชิ้นเล็ก |
| **CHARACTER ID** | C02_MEEN (มือซ้าย) |
| **COSTUME STATE** | STATE 1 |
| **PROP ID** | P002_RADIO |
| **PROP POSITION** | ปุ่มหมุนจากเปิดไปสุดทางปิด จุดขาวเลื่อนชัดเจน ไฟเขียวดับ |
| **ENVIRONMENT ID** | E005 |
| **CREATURE LEVEL** | L0 |
| **ASSET TYPE** | REUSE_CROP |
| **REFERENCE ASSET** | EP01_SC08_SH10_KEY ครอปปุ่ม + Layer นิ้วโป้งมีน |
| **SHOT SIZE** | ECU |
| **CAMERA ANGLE** | เฉียงบน |
| **CAMERA MOVEMENT** | C20 Locked Frame |
| **COMPOSITION** | ปุ่มกลางภาพ จุดขาวอ่านง่ายบนมือถือ |
| **CHARACTER POSITION** | เห็นแค่นิ้ว |
| **CHARACTER ACTION** | หมุนปุ่มไปที่ปิด |
| **ACTING BEATS** | ต้น: นิ้วโป้งแตะปุ่ม · กลาง: หมุนจนได้ยินเสียงแกร๊ก · ท้าย: ดันซ้ำทั้งที่สุดแล้ว |
| **BODY LANGUAGE** | กดแรงเกินจำเป็น |
| **FACE EXPRESSION** | ไม่เห็น |
| **EYE DIRECTION** | ไม่มี |
| **LIP SYNC** | ไม่มี |
| **LIGHTING** | อำพันอ่อนจากล่าง |
| **COLOR** | ดำ อำพัน ขาวจุดเดียว |
| **VFX** | V004 |
| **SFX** | แกร๊กหนึ่งครั้ง ดังและแห้ง |
| **MUSIC** | ไม่มี |
| **AMBIENCE** | AMB_ROOM_01 |
| **MIX PRIORITY** | N01 > แกร๊ก > ห้อง |
| **CUT IN** | T01 |
| **CUT OUT** | T01 |
| **MOTION METHOD** | ตัดต่อเอง: หมุน Layer ปุ่ม + Layer นิ้ว (0 เครดิตวิดีโอ) |
| **CONTINUITY CHECK** | จุดขาวชี้ปิดตั้งแต่ช็อตนี้ SC10 ต้องเห็นตำแหน่งเดียวกันตอนมันดังอีก; ใส่ตัว OFF ในโปรแกรมตัดต่อได้ถ้าคนดูงง |
| **PURPOSE** | วางหลักฐานให้ SC10 น่ากลัว |

IMAGE PROMPT:
```text
extreme close-up from slightly above of a black two-way radio's top rotary knob with one white dot, a woman's left thumb turning it all the way to the end stop, status light dark, weak amber edge light, small scratches, no letters, premium hand-drawn 2D cinematic horror anime, original mature character design, traditional 2D animation aesthetics, clean controlled dark line art, detailed hand-painted backgrounds, cinematic cel shading, deep atmospheric shadows, grounded Thai architecture, muted blue-gray and dark green palette, restrained emergency red highlights, subtle warm skin tones, dramatic rim lighting, painted atmospheric fog, controlled film grain, layered 2D environments, consistent anatomy, consistent character identity, mature psychological survival horror, high-quality cinematic composition, limited but intentional anime animation, 16:9 framing, no photorealistic skin, no plastic CGI appearance, no childish comedy proportions, no watermark, no random text. STYLE_CODE KHONUDON_SCP_2D_V1.
```
MOTION PROMPT:
```text
Maintain the exact same character identity, face, hairstyle, outfit, props and proportions as the reference image. Restrained realistic anime acting. No facial redesign, no unwanted morphing, no duplicated limbs, no background warping, no new objects.

The thumb turns the knob until it stops, then presses it once more against the stop. The status light stays dark.

Camera: Locked frame.
Duration: 5.5 seconds.
STYLE_CODE KHONUDON_SCP_2D_V1.
```
NEGATIVE PROMPT:
```text
green light on, readable letters, two hands, broken knob, photorealistic, 3d render, plastic skin, chibi, childish face, comedy deformation, oversaturated colors, extra fingers, extra limbs, duplicated characters, changing face, changing hairstyle, changing clothing, inconsistent anatomy, deformed hands, floating props, incorrect object placement, random letters, watermark, low quality, blurry face, excessive motion blur, camera distortion, unwanted morphing, identity change, uncontrolled flickering, background warping, rubber-like movement, broken perspective.
```

---

## EP01_SC08_SH12: เงียบ แล้วมีเสียงจากอีกทาง

| หัวข้อ | รายละเอียด |
|---|---|
| **SCENE** | SC08: ประกาศฉุกเฉิน |
| **TIME** | 06:54.0-06:56.0 |
| **TARGET DURATION** | 2.0 วินาที |
| **AUDIO ID** | ไม่มีเสียงพูด |
| **SCRIPT** | เงียบ แล้วมีเสียงจากอีกทาง |
| **NARRATION** | ไม่มี |
| **DIALOGUE** | ไม่มี |
| **EMOTION** | คิดว่าจบแล้ว |
| **CHARACTER ID** | C02_MEEN, C06_INJURED |
| **COSTUME STATE** | มีน 1 + เข่าเปื้อน · C06 4 + ผ้าพันข้อเท้าซ้าย |
| **PROP ID** | P001_FLASHLIGHT, P002_RADIO |
| **PROP POSITION** | ไฟฉายมือขวาชี้พื้น วิทยุกลับไปคลิปอกซ้าย ไฟดับ |
| **ENVIRONMENT ID** | E005 |
| **CREATURE LEVEL** | L0 (เสียง) |
| **ASSET TYPE** | REUSE_BG |
| **REFERENCE ASSET** | EP01_SC07_SH13_KEY ไม่มีจุดไฟเขียว |
| **SHOT SIZE** | EWS |
| **CAMERA ANGLE** | เหมือน SC07_SH13 |
| **CAMERA MOVEMENT** | C20 Locked Frame |
| **COMPOSITION** | วงแสงเล็กกลางภาพ ประตูแดงจางซ้าย บันไดดำขวาหลัง |
| **CHARACTER POSITION** | เหมือน SC07_SH13 |
| **CHARACTER ACTION** | หันจากซ้ายไปขวา |
| **ACTING BEATS** | ต้น: ทั้งคู่หันไปทางประตูซ้าย · กลาง: เงียบเต็มหนึ่งวินาที · ท้าย: ก้าวแรกดังจากบันไดขวา หัวทั้งคู่หันตามไม่พร้อมกัน |
| **BODY LANGUAGE** | ชิดกันกว่าเดิม |
| **FACE EXPRESSION** | เห็นเป็นเงา |
| **EYE DIRECTION** | ประตู แล้วบันได |
| **LIP SYNC** | ไม่มี |
| **LIGHTING** | อำพันวงเล็ก แดงจาง ขอบบันไดพออ่านออก |
| **COLOR** | ดำ อำพัน แดงจาง |
| **VFX** | V004, V005 |
| **SFX** | FOL_STEP_05 เท้าเปล่าบนปูนหนึ่งก้าว ที่เฟรมท้าย |
| **MUSIC** | ไม่มี |
| **AMBIENCE** | AMB_ROOM_01 |
| **MIX PRIORITY** | ความเงียบ > ก้าว |
| **CUT IN** | T01 |
| **CUT OUT** | T02 J-Cut เสียงก้าวนำเข้า SC09 |
| **MOTION METHOD** | ตัดต่อเอง: Layer หัวสองคน (0 เครดิตวิดีโอ) |
| **CONTINUITY CHECK** | วิทยุปิดและไฟดับ; บันไดยังว่างในภาพนี้; ก้าวนี้คือก้าวแรกที่ผู้บรรยายนับใน SC09 |
| **PURPOSE** | เปลี่ยนทิศความกลัวจากประตูไปบันได |

IMAGE PROMPT:
```text
extreme wide view of a dark old lobby at night, one small weak amber circle of light on the terrazzo floor in the center, a woman with a low ponytail standing beside a man sitting on a wooden bench with a white bandage on his left ankle, both in shadow and looking toward the doorway on the left, faint red light there, black staircase opening barely readable at the back right, premium hand-drawn 2D cinematic horror anime, original mature character design, traditional 2D animation aesthetics, clean controlled dark line art, detailed hand-painted backgrounds, cinematic cel shading, deep atmospheric shadows, grounded Thai architecture, muted blue-gray and dark green palette, restrained emergency red highlights, subtle warm skin tones, dramatic rim lighting, painted atmospheric fog, controlled film grain, layered 2D environments, consistent anatomy, consistent character identity, mature psychological survival horror, high-quality cinematic composition, limited but intentional anime animation, 16:9 framing, no photorealistic skin, no plastic CGI appearance, no childish comedy proportions, no watermark, no random text. STYLE_CODE KHONUDON_SCP_2D_V1.
```
MOTION PROMPT:
```text
Maintain the exact same character identity, face, hairstyle, outfit, props and proportions as the reference image. Restrained realistic anime acting. No facial redesign, no unwanted morphing, no duplicated limbs, no background warping, no new objects.

They watch the doorway on the left, completely still. At the very end her head turns toward the staircase on the right, and his follows a moment later.

Camera: Locked frame.
Duration: 2.0 seconds.
STYLE_CODE KHONUDON_SCP_2D_V1.
```
NEGATIVE PROMPT:
```text
figure on the stairs, creature, green light, flashlight off, total black image, photorealistic, 3d render, plastic skin, chibi, childish face, comedy deformation, oversaturated colors, extra fingers, extra limbs, duplicated characters, changing face, changing hairstyle, changing clothing, inconsistent anatomy, deformed hands, floating props, incorrect object placement, random letters, watermark, low quality, blurry face, excessive motion blur, camera distortion, unwanted morphing, identity change, uncontrolled flickering, background warping, rubber-like movement, broken perspective.
```
