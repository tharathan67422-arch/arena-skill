<!-- สร้างโดย tools/build.py: แก้ที่ tools/ep01_voice.py หรือ tools/ep01_shots.py แล้วรันใหม่ -->
# SC01: Cold Open: Shot-by-Shot

11 ช็อต · 54.0 วินาที · **ทุกเวลาเป็นค่าประเมินจากจำนวนตัวอักษร ยังไม่มีเสียงจริง**

- ภาพ AI ใหม่ 8 · ช็อตที่ใช้ภาพเดิม 2 · กราฟิกตัวอักษร 1
- ช็อตที่ใช้ AI Motion 5 · ช็อตที่ขยับในโปรแกรมตัดต่อ 6
- ถ้าเครื่องมือวิดีโอให้ความยาวตายตัว ให้สร้างยาวกว่าเป้าแล้วตัดออก ห้ามยืดภาพ
- ช็อตที่ใช้ภาพเดิมมี IMAGE PROMPT ไว้สำรองเท่านั้น ลองใช้ภาพเดิมก่อน

---

## EP01_SC01_SH01: กรุงเทพฯ ตอนกลางคืน ก่อนไฟดับหนึ่งอึดใจ

| หัวข้อ | รายละเอียด |
|---|---|
| **SCENE** | SC01: Cold Open |
| **TIME** | 00:00.0-00:06.5 |
| **TARGET DURATION** | 6.5 วินาที |
| **AUDIO ID** | SC01_N01_001#1 |
| **SCRIPT** | กรุงเทพฯ ตอนกลางคืน ก่อนไฟดับหนึ่งอึดใจ |
| **NARRATION** | ผู้บรรยาย: มึงลองคิดดูนะ... ถ้าคืนหนึ่ง มึงกำลังนั่งรถกลับบ้านตามปกติ |
| **DIALOGUE** | ไม่มี |
| **EMOTION** | ปกติ แต่มีลางบางอย่าง |
| **CHARACTER ID** | ไม่มี (คนเดินถนนเป็นจุดเล็ก) |
| **COSTUME STATE** | ไม่มี |
| **PROP ID** | ไม่มี |
| **PROP POSITION** | ไม่มีพร็อพหลัก |
| **ENVIRONMENT ID** | E001A: ถนนใหญ่กรุงเทพฯ 22:47 น. ฝนเบา |
| **CREATURE LEVEL** | L0 |
| **ASSET TYPE** | NEW |
| **REFERENCE ASSET** | ไม่มี: ภาพนี้เป็นภาพแม่ของ E001A |
| **SHOT SIZE** | EWS |
| **CAMERA ANGLE** | มุมสูงเล็กน้อย ระดับสะพานลอย |
| **CAMERA MOVEMENT** | C02 Slow Push-In 4% |
| **COMPOSITION** | ถนนเป็นเส้นนำสายตาเข้ากลางภาพ ตึกสูงสองข้าง เว้นท้องฟ้าหนึ่งในสามบนเป็น Negative Space |
| **CHARACTER POSITION** | ไม่มีตัวละครหลัก |
| **CHARACTER ACTION** | รถไหลช้า คนถือร่มเดินริมทาง |
| **BODY LANGUAGE** | ฝูงชนเดินปกติ |
| **FACE EXPRESSION** | ไม่เห็น |
| **EYE DIRECTION** | ไม่มี |
| **LIP SYNC** | ไม่มี |
| **LIGHTING** | ไฟถนนเหลืองอุ่น หน้าต่างตึก ไฟท้ายรถ |
| **COLOR** | น้ำเงินเทา + จุดเหลืองอุ่น |
| **VFX** | V001 ฝนเฉียงซ้ายบนไปขวาล่าง, V010, V015 |
| **SFX** | ไม่มี |
| **MUSIC** | ไม่มี ใช้เสียงเมืองแทน |
| **AMBIENCE** | AMB_CITY_01 + AMB_RAIN_01 |
| **MIX PRIORITY** | N01 > ฝน > เมือง |
| **CUT IN** | Fade in จากดำ เสียงฝนนำภาพ 1 วินาที (T02 J-Cut) |
| **CUT OUT** | T01 ตัดเข้ากรอบเดิมที่แคบลง |
| **MOTION METHOD** | ตัดต่อเอง: แยก 5 Layer + Parallax + ฝน overlay (ไม่ใช้เครดิตวิดีโอ) |
| **CONTINUITY CHECK** | ฝนเฉียงซ้ายบน→ขวาล่างตลอดตอน; ไฟทุกดวงยังติด; แยก Layer ไฟถนนเป็น 6 ช่วงเพื่อใช้ใน SH02 |
| **PURPOSE** | สร้างโลกปกติให้คนดูก่อนพรากไป |

IMAGE PROMPT:
```text
wide elevated view down a long multi-lane Bangkok avenue at night in light rain, grounded Thai shophouses and mid-rise concrete apartment towers on both sides, tangled overhead power cables, slow traffic with red tail lights, tiny pedestrians holding umbrellas, warm yellow street lamps receding in one long line, wet reflective asphalt, one third of the frame is empty night sky, foreground, midground and background clearly separated for parallax layers, premium hand-drawn 2D cinematic horror anime, original mature character design, traditional 2D animation aesthetics, clean controlled dark line art, detailed hand-painted backgrounds, cinematic cel shading, deep atmospheric shadows, grounded Thai architecture, muted blue-gray and dark green palette, restrained emergency red highlights, subtle warm skin tones, dramatic rim lighting, painted atmospheric fog, controlled film grain, layered 2D environments, consistent anatomy, consistent character identity, mature psychological survival horror, high-quality cinematic composition, limited but intentional anime animation, 16:9 framing, no photorealistic skin, no plastic CGI appearance, no childish comedy proportions, no watermark, no random text. STYLE_CODE KHONUDON_SCP_2D_V1.
```
MOTION PROMPT:
```text
Maintain the exact same character identity, face, hairstyle, outfit, props and proportions as the reference image. Restrained realistic anime acting. No facial redesign, no unwanted morphing, no duplicated limbs, no background warping, no new objects.

Rain falls steadily from upper left to lower right. Tail lights creep forward slowly. Street reflections shimmer gently. Buildings and lamps stay completely fixed.

Camera: Slow cinematic push-in, about four percent.
Duration: 6.5 seconds.
STYLE_CODE KHONUDON_SCP_2D_V1.
```
NEGATIVE PROMPT:
```text
famous landmarks, readable shop signs, daylight, empty street, photorealistic, 3d render, plastic skin, chibi, childish face, comedy deformation, oversaturated colors, extra fingers, extra limbs, duplicated characters, changing face, changing hairstyle, changing clothing, inconsistent anatomy, deformed hands, floating props, incorrect object placement, random letters, watermark, low quality, blurry face, excessive motion blur, camera distortion, unwanted morphing, identity change, uncontrolled flickering, background warping, rubber-like movement, broken perspective.
```

---

## EP01_SC01_SH02: ไฟดับไล่เป็นแนว

| หัวข้อ | รายละเอียด |
|---|---|
| **SCENE** | SC01: Cold Open |
| **TIME** | 00:06.5-00:11.0 |
| **TARGET DURATION** | 4.5 วินาที |
| **AUDIO ID** | SC01_N01_001#2 |
| **SCRIPT** | ไฟดับไล่เป็นแนว |
| **NARRATION** | ผู้บรรยาย: แล้วไฟทั้งถนน... ก็ดับพร้อมกัน |
| **DIALOGUE** | ไม่มี |
| **EMOTION** | สะดุด งุนงง |
| **CHARACTER ID** | ไม่มี |
| **COSTUME STATE** | ไม่มี |
| **PROP ID** | ไม่มี |
| **PROP POSITION** | ไม่มี |
| **ENVIRONMENT ID** | E001A |
| **CREATURE LEVEL** | L0 |
| **ASSET TYPE** | REUSE_LIGHT + REUSE_CROP |
| **REFERENCE ASSET** | EP01_SC01_SH01_BG |
| **SHOT SIZE** | WS |
| **CAMERA ANGLE** | เดียวกับ SH01 |
| **CAMERA MOVEMENT** | C20 Locked Frame |
| **COMPOSITION** | ครอป SH01 ที่ 120% ให้แนวเสาไฟอยู่กลางภาพ |
| **CHARACTER POSITION** | ไม่มี |
| **CHARACTER ACTION** | ไฟดับทีละช่วงจากไกลเข้ามาหากล้อง 6 จังหวะ แล้วตึกดับพร้อมกัน |
| **BODY LANGUAGE** | ไม่มี |
| **FACE EXPRESSION** | ไม่เห็น |
| **EYE DIRECTION** | ไม่มี |
| **LIP SYNC** | ไม่มี |
| **LIGHTING** | จากเหลืองอุ่นเหลือไฟหน้ารถกับแสงฟ้าจาง ต้องยังเห็นขอบตึก |
| **COLOR** | เหลืองอุ่น → น้ำเงินเทาเข้ม |
| **VFX** | V020 Blackout แบบไล่ช่วง, V001 |
| **SFX** | TEC_POWER_01 หกจังหวะ ดังขึ้นตามระยะ |
| **MUSIC** | ไม่มี |
| **AMBIENCE** | AMB_CITY_01 หายไปพร้อมไฟดวงสุดท้าย เหลือ AMB_RAIN_01 |
| **MIX PRIORITY** | N01 > TEC_POWER_01 > ฝน |
| **CUT IN** | T01 Hard Cut |
| **CUT OUT** | T11 Silence Cut หลังไฟดวงสุดท้าย 0.5 วินาที |
| **MOTION METHOD** | ตัดต่อเอง: ปิด Layer ไฟทีละช่วง ใช้ Prompt เฉพาะเมื่อแยก Layer ไม่สำเร็จ |
| **CONTINUITY CHECK** | ตำแหน่งตึกและรถต้องทับกับ SH01 สนิท; ทิศทางดับ ไกล→ใกล้ เหมือนที่จะเกิดใน SC05 |
| **PURPOSE** | เหตุการณ์หลักของเรื่อง และสอนคนดูว่าความมืดมีทิศทาง |

IMAGE PROMPT:
```text
the same Bangkok avenue from the same elevated camera position during a city-wide blackout, every street lamp and window is dark, only scattered car headlights and faint cloud glow define the building edges, wet asphalt, silhouettes of towers still readable, light rain, premium hand-drawn 2D cinematic horror anime, original mature character design, traditional 2D animation aesthetics, clean controlled dark line art, detailed hand-painted backgrounds, cinematic cel shading, deep atmospheric shadows, grounded Thai architecture, muted blue-gray and dark green palette, restrained emergency red highlights, subtle warm skin tones, dramatic rim lighting, painted atmospheric fog, controlled film grain, layered 2D environments, consistent anatomy, consistent character identity, mature psychological survival horror, high-quality cinematic composition, limited but intentional anime animation, 16:9 framing, no photorealistic skin, no plastic CGI appearance, no childish comedy proportions, no watermark, no random text. STYLE_CODE KHONUDON_SCP_2D_V1.
```
MOTION PROMPT:
```text
Maintain the exact same character identity, face, hairstyle, outfit, props and proportions as the reference image. Restrained realistic anime acting. No facial redesign, no unwanted morphing, no duplicated limbs, no background warping, no new objects.

Street lamps switch off one section at a time from the far distance toward the camera, then all building windows go dark together. Rain continues in the same direction. No object moves or changes shape.

Camera: Locked frame.
Duration: 4.5 seconds.
STYLE_CODE KHONUDON_SCP_2D_V1.
```
NEGATIVE PROMPT:
```text
lightning, explosion, fire, total black image, photorealistic, 3d render, plastic skin, chibi, childish face, comedy deformation, oversaturated colors, extra fingers, extra limbs, duplicated characters, changing face, changing hairstyle, changing clothing, inconsistent anatomy, deformed hands, floating props, incorrect object placement, random letters, watermark, low quality, blurry face, excessive motion blur, camera distortion, unwanted morphing, identity change, uncontrolled flickering, background warping, rubber-like movement, broken perspective.
```

---

## EP01_SC01_SH03: รถทุกคันหยุด

| หัวข้อ | รายละเอียด |
|---|---|
| **SCENE** | SC01: Cold Open |
| **TIME** | 00:11.0-00:15.5 |
| **TARGET DURATION** | 4.5 วินาที |
| **AUDIO ID** | SC01_N01_001#3 |
| **SCRIPT** | รถทุกคันหยุด |
| **NARRATION** | ผู้บรรยาย: รถทุกคันหยุด โทรศัพท์ไม่มีสัญญาณ |
| **DIALOGUE** | ไม่มี |
| **EMOTION** | อึดอัด |
| **CHARACTER ID** | ไม่มี |
| **COSTUME STATE** | ไม่มี |
| **PROP ID** | ไม่มี |
| **PROP POSITION** | ไม่มี |
| **ENVIRONMENT ID** | E001A ระดับพื้นถนน |
| **CREATURE LEVEL** | L0 |
| **ASSET TYPE** | NEW |
| **REFERENCE ASSET** | EP01_SC01_SH01_BG (คุมสไตล์ตึก) |
| **SHOT SIZE** | WS |
| **CAMERA ANGLE** | Low Angle ระดับกันชน |
| **CAMERA MOVEMENT** | C01 Static |
| **COMPOSITION** | กันชนรถกินมุมซ้ายล่าง แถวรถนิ่งทอดไปกลางภาพ ตึกมืดกดลงมาด้านบน |
| **CHARACTER POSITION** | เงาคนขับลงจากรถไกล ๆ ฝั่งขวา |
| **CHARACTER ACTION** | ไฟหน้ารถหรี่ลงแล้วดับทีละคัน มีคนหนึ่งเปิดประตูลงมา |
| **BODY LANGUAGE** | ชะงัก มองซ้ายขวา |
| **FACE EXPRESSION** | เป็นเงา |
| **EYE DIRECTION** | ไม่เห็น |
| **LIP SYNC** | ไม่มี |
| **LIGHTING** | ไฟหน้ารถที่กำลังหมดแรง ส่องละอองฝน |
| **COLOR** | น้ำเงินเทา |
| **VFX** | V001, V002 หมอกต่ำ, V010 |
| **SFX** | TEC_ENGINE_01 ซ้อนหลายคันไม่พร้อมกัน |
| **MUSIC** | MUS_DRONE_01 เข้าเบามาก |
| **AMBIENCE** | AMB_CITY_02 + AMB_RAIN_01 |
| **MIX PRIORITY** | N01 > เครื่องยนต์ดับ > ฝน |
| **CUT IN** | T01 |
| **CUT OUT** | T05 Reaction Cut ไปฝูงชน |
| **MOTION METHOD** | ตัดต่อเอง: Mask ไฟหน้า + หมอก (ไม่ใช้เครดิตวิดีโอ) |
| **CONTINUITY CHECK** | ฝนทิศเดิม; รถไม่มีโลโก้และป้ายทะเบียนอ่านไม่ออก; ไม่มีรถพยาบาลในภาพ เพราะอยู่คนละถนน |
| **PURPOSE** | ยืนยันว่าไม่ใช่ไฟดับธรรมดา เพราะรถก็หยุดด้วย |

IMAGE PROMPT:
```text
low angle from bumper height on a wet Bangkok avenue during a blackout, a long queue of stopped generic cars with fading headlights, dark towers looming above, one distant silhouetted driver standing beside an open car door on the right side of frame, low mist over the road, light rain visible in the headlight beams, premium hand-drawn 2D cinematic horror anime, original mature character design, traditional 2D animation aesthetics, clean controlled dark line art, detailed hand-painted backgrounds, cinematic cel shading, deep atmospheric shadows, grounded Thai architecture, muted blue-gray and dark green palette, restrained emergency red highlights, subtle warm skin tones, dramatic rim lighting, painted atmospheric fog, controlled film grain, layered 2D environments, consistent anatomy, consistent character identity, mature psychological survival horror, high-quality cinematic composition, limited but intentional anime animation, 16:9 framing, no photorealistic skin, no plastic CGI appearance, no childish comedy proportions, no watermark, no random text. STYLE_CODE KHONUDON_SCP_2D_V1.
```
MOTION PROMPT:
```text
Maintain the exact same character identity, face, hairstyle, outfit, props and proportions as the reference image. Restrained realistic anime acting. No facial redesign, no unwanted morphing, no duplicated limbs, no background warping, no new objects.

Headlights dim and go out one car at a time. Low mist drifts slowly. The distant silhouette turns its head once. All vehicles stay perfectly still.

Camera: Static.
Duration: 4.5 seconds.
STYLE_CODE KHONUDON_SCP_2D_V1.
```
NEGATIVE PROMPT:
```text
car brand logos, readable license plates, crash, moving cars, photorealistic, 3d render, plastic skin, chibi, childish face, comedy deformation, oversaturated colors, extra fingers, extra limbs, duplicated characters, changing face, changing hairstyle, changing clothing, inconsistent anatomy, deformed hands, floating props, incorrect object placement, random letters, watermark, low quality, blurry face, excessive motion blur, camera distortion, unwanted morphing, identity change, uncontrolled flickering, background warping, rubber-like movement, broken perspective.
```

---

## EP01_SC01_SH04: ฝูงชนเงยหน้ามองตึก

| หัวข้อ | รายละเอียด |
|---|---|
| **SCENE** | SC01: Cold Open |
| **TIME** | 00:15.5-00:21.0 |
| **TARGET DURATION** | 5.5 วินาที |
| **AUDIO ID** | SC01_N01_002#1 |
| **SCRIPT** | ฝูงชนเงยหน้ามองตึก |
| **NARRATION** | ผู้บรรยาย: คนที่ยืนอยู่ข้างหน้ามึง ค่อย ๆ เงยหน้า มองขึ้นไปบนตึก |
| **DIALOGUE** | ไม่มี |
| **EMOTION** | สงสัย เริ่มขนลุก |
| **CHARACTER ID** | คนกรุงเทพฯ 5 คน (ตัวประกอบ) |
| **COSTUME STATE** | STATE 1 เปียก |
| **PROP ID** | P003 รุ่นตัวประกอบ (มือถือของคนหนึ่ง) |
| **PROP POSITION** | ชายคนกลางถือมือถือจอมืดในมือขวา |
| **ENVIRONMENT ID** | E001A ทางเท้า |
| **CREATURE LEVEL** | L1 (ไม่เห็นในภาพ เห็นแค่ปฏิกิริยา) |
| **ASSET TYPE** | NEW |
| **REFERENCE ASSET** | EP01_SC01_SH03_KEY (แสง) |
| **SHOT SIZE** | MS |
| **CAMERA ANGLE** | ระดับสายตา ด้านหน้า 3/4 |
| **CAMERA MOVEMENT** | C11 Slow Zoom 6% |
| **COMPOSITION** | ห้าคนเรียงเหลื่อม ทุกคนเงยไปจุดเดียวกันนอกกรอบขวาบน เว้นที่ว่างด้านขวาบน |
| **CHARACTER POSITION** | กลุ่มอยู่ครึ่งซ้ายของภาพ |
| **CHARACTER ACTION** | คนกลางเงยก่อน คนอื่นเงยตามไม่พร้อมกัน |
| **BODY LANGUAGE** | มือค้าง ร่มเอียงลงช้า ๆ |
| **FACE EXPRESSION** | ปากเผยอเล็กน้อย ยังไม่กลัว แต่ไม่เข้าใจ |
| **EYE DIRECTION** | ขวาบนนอกกรอบ |
| **LIP SYNC** | ไม่มี |
| **LIGHTING** | แสงฟ้าจางจากบน Rim light เย็นตามขอบผม |
| **COLOR** | น้ำเงินเทา ผิวอุ่นเล็กน้อย |
| **VFX** | V001, V012 ไอหายใจบาง |
| **SFX** | FOL_CLOTH_01, HOR_DISTANT_01 เบาจนไม่แน่ใจ |
| **MUSIC** | MUS_DRONE_01 |
| **AMBIENCE** | AMB_RAIN_01 |
| **MIX PRIORITY** | N01 > HOR_DISTANT_01 > ฝน |
| **CUT IN** | T05 |
| **CUT OUT** | T06 Cut on Action ตอนคนกลางก้าวถอย |
| **MOTION METHOD** | AI Motion ระดับ 3 หรือแยก Layer หัว 3 คนแล้วหมุนเล็กน้อย |
| **CONTINUITY CHECK** | ทุกคนมองจุดเดียวกัน; ไม่เฉลยว่าเห็นอะไร; ปูเงาที่สูงขึ้นบนกำแพงใน SC09 |
| **PURPOSE** | ปฏิกิริยามาก่อนคำตอบ (T12 Delayed Reveal) |

IMAGE PROMPT:
```text
medium shot of five ordinary Thai adults of different ages standing on a wet Bangkok sidewalk during a blackout, all looking up toward the same unseen point beyond the upper right of frame, the man in the center holds a phone with a dark screen in his right hand, one umbrella tilting down, mouths slightly open in confusion, cold rim light on wet hair, empty dark space in the upper right, premium hand-drawn 2D cinematic horror anime, original mature character design, traditional 2D animation aesthetics, clean controlled dark line art, detailed hand-painted backgrounds, cinematic cel shading, deep atmospheric shadows, grounded Thai architecture, muted blue-gray and dark green palette, restrained emergency red highlights, subtle warm skin tones, dramatic rim lighting, painted atmospheric fog, controlled film grain, layered 2D environments, consistent anatomy, consistent character identity, mature psychological survival horror, high-quality cinematic composition, limited but intentional anime animation, 16:9 framing, no photorealistic skin, no plastic CGI appearance, no childish comedy proportions, no watermark, no random text. STYLE_CODE KHONUDON_SCP_2D_V1.
```
MOTION PROMPT:
```text
Maintain the exact same character identity, face, hairstyle, outfit, props and proportions as the reference image. Restrained realistic anime acting. No facial redesign, no unwanted morphing, no duplicated limbs, no background warping, no new objects.

The man in the center raises his chin first. The others follow one after another, not in unison. The umbrella lowers slightly. At the end he takes half a step back.

Camera: Slow zoom in, six percent.
Duration: 5.5 seconds.
STYLE_CODE KHONUDON_SCP_2D_V1.
```
NEGATIVE PROMPT:
```text
visible creature, screaming faces, identical faces, looking at the camera, photorealistic, 3d render, plastic skin, chibi, childish face, comedy deformation, oversaturated colors, extra fingers, extra limbs, duplicated characters, changing face, changing hairstyle, changing clothing, inconsistent anatomy, deformed hands, floating props, incorrect object placement, random letters, watermark, low quality, blurry face, excessive motion blur, camera distortion, unwanted morphing, identity change, uncontrolled flickering, background warping, rubber-like movement, broken perspective.
```

---

## EP01_SC01_SH05: คนเริ่มวิ่ง

| หัวข้อ | รายละเอียด |
|---|---|
| **SCENE** | SC01: Cold Open |
| **TIME** | 00:21.0-00:24.5 |
| **TARGET DURATION** | 3.5 วินาที |
| **AUDIO ID** | SC01_N01_002#2 |
| **SCRIPT** | คนเริ่มวิ่ง |
| **NARRATION** | ผู้บรรยาย: แล้วอยู่ดี ๆ เขาก็เริ่มวิ่ง |
| **DIALOGUE** | ไม่มี |
| **EMOTION** | ตื่นตระหนก |
| **CHARACTER ID** | ฝูงชน (ตัวประกอบ) |
| **COSTUME STATE** | STATE 1 เปียก |
| **PROP ID** | ไม่มี |
| **PROP POSITION** | ร่มตกบนพื้นกลางภาพ |
| **ENVIRONMENT ID** | E001A |
| **CREATURE LEVEL** | L1 (ไม่เห็นในภาพ) |
| **ASSET TYPE** | NEW |
| **REFERENCE ASSET** | EP01_SC01_SH04_KEY |
| **SHOT SIZE** | MWS |
| **CAMERA ANGLE** | ระดับเอว ด้านข้าง |
| **CAMERA MOVEMENT** | C09 Side Tracking + C16 สั่นเบา |
| **COMPOSITION** | คนวิ่งขวา→ซ้าย เงาเสาไฟผ่านหน้ากล้องเป็นจังหวะ |
| **CHARACTER POSITION** | กลุ่มคนอยู่กลางภาพ เว้นทางด้านซ้าย |
| **CHARACTER ACTION** | วิ่งหนี เหยียบน้ำ ร่มตก |
| **BODY LANGUAGE** | ลำตัวโน้มหน้า มีน้ำหนักเท้าจริง |
| **FACE EXPRESSION** | เบลอเป็นเงา ไม่เน้นใคร |
| **EYE DIRECTION** | มองซ้ายตามทิศวิ่ง มีหนึ่งคนหันมองหลัง |
| **LIP SYNC** | ไม่มี |
| **LIGHTING** | แสงฟ้าเย็นจากหลัง คนเป็น Silhouette ครึ่งตัว |
| **COLOR** | น้ำเงินเทา |
| **VFX** | V001, V017 น้ำกระเซ็น |
| **SFX** | FOL_STEP_02 หลายชั้น |
| **MUSIC** | MUS_DRONE_01 ดันขึ้น |
| **AMBIENCE** | AMB_RAIN_01 |
| **MIX PRIORITY** | N01 > ฝีเท้า > ดนตรี |
| **CUT IN** | T06 |
| **CUT OUT** | T07 Smash Cut ฝีเท้าขาดกลางจังหวะ |
| **MOTION METHOD** | AI Motion ระดับ 5: ช็อตเดียวใน SC01 ที่คุ้มเครดิตเต็ม |
| **CONTINUITY CHECK** | ทิศวิ่งขวา→ซ้าย ตรงข้ามกับทิศที่รถพยาบาลเข้าถนน (ซ้าย→ขวา) เพื่อสื่อว่ามีนกำลังไปทางที่คนอื่นหนี |
| **PURPOSE** | เพิ่มแรงกดดัน ให้จังหวะเร็วก่อนตัดเงียบ |

IMAGE PROMPT:
```text
side view at waist height of a crowd of Thai adults running from right to left along a wet Bangkok avenue during a blackout, half silhouetted against cold blue backlight, water splashing under their shoes, an abandoned umbrella on the ground in the center, one person glancing back over the shoulder, dark lamp posts in the foreground for parallax, premium hand-drawn 2D cinematic horror anime, original mature character design, traditional 2D animation aesthetics, clean controlled dark line art, detailed hand-painted backgrounds, cinematic cel shading, deep atmospheric shadows, grounded Thai architecture, muted blue-gray and dark green palette, restrained emergency red highlights, subtle warm skin tones, dramatic rim lighting, painted atmospheric fog, controlled film grain, layered 2D environments, consistent anatomy, consistent character identity, mature psychological survival horror, high-quality cinematic composition, limited but intentional anime animation, 16:9 framing, no photorealistic skin, no plastic CGI appearance, no childish comedy proportions, no watermark, no random text. STYLE_CODE KHONUDON_SCP_2D_V1.
```
MOTION PROMPT:
```text
Maintain the exact same character identity, face, hairstyle, outfit, props and proportions as the reference image. Restrained realistic anime acting. No facial redesign, no unwanted morphing, no duplicated limbs, no background warping, no new objects.

The crowd runs from right to left with natural body weight, on an eight-frame anime run cycle held on twos. Water splashes on each step. One person looks back once.

Camera: Side tracking matching the runners, very slight handheld shake.
Duration: 3.5 seconds.
STYLE_CODE KHONUDON_SCP_2D_V1.
```
NEGATIVE PROMPT:
```text
visible creature, trampling, injury, people running in different directions, merged legs, photorealistic, 3d render, plastic skin, chibi, childish face, comedy deformation, oversaturated colors, extra fingers, extra limbs, duplicated characters, changing face, changing hairstyle, changing clothing, inconsistent anatomy, deformed hands, floating props, incorrect object placement, random letters, watermark, low quality, blurry face, excessive motion blur, camera distortion, unwanted morphing, identity change, uncontrolled flickering, background warping, rubber-like movement, broken perspective.
```

---

## EP01_SC01_SH06: รถพยาบาลจอดตายบนถนนสายเก่า

| หัวข้อ | รายละเอียด |
|---|---|
| **SCENE** | SC01: Cold Open |
| **TIME** | 00:24.5-00:31.0 |
| **TARGET DURATION** | 6.5 วินาที |
| **AUDIO ID** | SC01_N01_002#3 |
| **SCRIPT** | รถพยาบาลจอดตายบนถนนสายเก่า |
| **NARRATION** | ผู้บรรยาย: แต่ไม่มีใครบอกมึงเลยว่า... พวกเขากำลังหนีอะไร |
| **DIALOGUE** | ไม่มี |
| **EMOTION** | โดดเดี่ยว |
| **CHARACTER ID** | C02_MEEN (เงาเล็กข้างรถ) |
| **COSTUME STATE** | STATE 1 เปียก |
| **PROP ID** | P008_AMBULANCE |
| **PROP POSITION** | รถหันหน้าไปขวา เห็นข้างขวาของรถ (ฝั่งคนขับ) ไฟฉุกเฉินยังกะพริบอ่อน |
| **ENVIRONMENT ID** | E001B: ถนนสายเก่า |
| **CREATURE LEVEL** | L0 |
| **ASSET TYPE** | NEW |
| **REFERENCE ASSET** | P008_MASTER + BG_E001B |
| **SHOT SIZE** | WS |
| **CAMERA ANGLE** | ระดับสายตา |
| **CAMERA MOVEMENT** | C08 Tracking ช้า กล้องเคลื่อนซ้าย→ขวา รถจอดนิ่ง |
| **COMPOSITION** | รถเล็กอยู่หนึ่งในสามซ้าย ความมืดกินสองในสามขวา |
| **CHARACTER POSITION** | เงามีนยืนฝั่งทางเท้าหลังรถ เห็นช่วงไหล่ขึ้นไป |
| **CHARACTER ACTION** | ยืนนิ่ง ลำแสงไฟฉายอยู่ต่ำ |
| **BODY LANGUAGE** | ไหล่เกร็ง |
| **FACE EXPRESSION** | ไม่เห็น |
| **EYE DIRECTION** | ก้มลงพื้น |
| **LIP SYNC** | ไม่มี |
| **LIGHTING** | ไฟฉุกเฉินแดงจากแบตเตอรี่รถ กะพริบทุก 2 วินาที |
| **COLOR** | น้ำเงินเทา + แดงจุดเดียว |
| **VFX** | V001, V005, V019 |
| **SFX** | TEC_RADIO_01 เบา |
| **MUSIC** | ตัด MUS_DRONE_01 หลังคำว่า หนีอะไร |
| **AMBIENCE** | AMB_RAIN_01 |
| **MIX PRIORITY** | N01 > วิทยุซ่า > ฝน |
| **CUT IN** | T07 จากฝีเท้าสู่ความเงียบ |
| **CUT OUT** | T10 Insert Cut |
| **MOTION METHOD** | ตัดต่อเอง: Parallax 4 Layer + Mask ไฟแดง |
| **CONTINUITY CHECK** | รถหันขวาเสมอ; ข้างที่เห็นคือฝั่งคนขับ (พวงมาลัยขวา); เครื่องดับแต่ไฟฉุกเฉินใช้แบตเตอรี่ จึงยังติดได้ |
| **PURPOSE** | ย่อจากทั้งเมืองลงมาที่คนคนเดียว |

IMAGE PROMPT:
```text
wide shot of a stopped white Thai ambulance van with a muted red stripe on a narrow old Bangkok street during a blackout, vehicle faces right with its right side visible, small red roof beacon glowing weakly, aged shophouses with closed metal shutters behind it, a small silhouette of a woman with a low ponytail standing on the far sidewalk side holding a low flashlight beam, two thirds of the frame on the right is dark empty road, light rain, premium hand-drawn 2D cinematic horror anime, original mature character design, traditional 2D animation aesthetics, clean controlled dark line art, detailed hand-painted backgrounds, cinematic cel shading, deep atmospheric shadows, grounded Thai architecture, muted blue-gray and dark green palette, restrained emergency red highlights, subtle warm skin tones, dramatic rim lighting, painted atmospheric fog, controlled film grain, layered 2D environments, consistent anatomy, consistent character identity, mature psychological survival horror, high-quality cinematic composition, limited but intentional anime animation, 16:9 framing, no photorealistic skin, no plastic CGI appearance, no childish comedy proportions, no watermark, no random text. STYLE_CODE KHONUDON_SCP_2D_V1.
```
MOTION PROMPT:
```text
Maintain the exact same character identity, face, hairstyle, outfit, props and proportions as the reference image. Restrained realistic anime acting. No facial redesign, no unwanted morphing, no duplicated limbs, no background warping, no new objects.

The red beacon pulses softly every two seconds and its reflection pulses on the wet road. Rain continues. The ambulance and the woman stay still.

Camera: Very slow lateral drift from left to right.
Duration: 6.5 seconds.
STYLE_CODE KHONUDON_SCP_2D_V1.
```
NEGATIVE PROMPT:
```text
readable text on the ambulance, hospital logo, moving ambulance, bright street lights, creature, photorealistic, 3d render, plastic skin, chibi, childish face, comedy deformation, oversaturated colors, extra fingers, extra limbs, duplicated characters, changing face, changing hairstyle, changing clothing, inconsistent anatomy, deformed hands, floating props, incorrect object placement, random letters, watermark, low quality, blurry face, excessive motion blur, camera distortion, unwanted morphing, identity change, uncontrolled flickering, background warping, rubber-like movement, broken perspective.
```

---

## EP01_SC01_SH07: มือมีนกำไฟฉาย

| หัวข้อ | รายละเอียด |
|---|---|
| **SCENE** | SC01: Cold Open |
| **TIME** | 00:31.0-00:33.5 |
| **TARGET DURATION** | 2.5 วินาที |
| **AUDIO ID** | ไม่มีเสียงพูด |
| **SCRIPT** | มือมีนกำไฟฉาย |
| **NARRATION** | ไม่มี |
| **DIALOGUE** | ไม่มี |
| **EMOTION** | เกร็ง |
| **CHARACTER ID** | C02_MEEN (มือ) |
| **COSTUME STATE** | STATE 1 เปียก |
| **PROP ID** | P001_FLASHLIGHT |
| **PROP POSITION** | มือขวา |
| **ENVIRONMENT ID** | E001B ข้างรถฝั่งทางเท้า |
| **CREATURE LEVEL** | L0 |
| **ASSET TYPE** | NEW |
| **REFERENCE ASSET** | P001_MASTER + C02_TURNAROUND |
| **SHOT SIZE** | ECU / INSERT |
| **CAMERA ANGLE** | ระดับมือ ด้านข้าง |
| **CAMERA MOVEMENT** | C01 Static |
| **COMPOSITION** | มือและไฟฉายเต็มสองในสามซ้าย ลำแสงพุ่งลงขวาล่าง |
| **CHARACTER POSITION** | มือขวาเข้าจากซ้าย |
| **CHARACTER ACTION** | นิ้วกำแน่นขึ้น นิ้วโป้งกดสวิตช์ แสงติด |
| **BODY LANGUAGE** | เส้นเอ็นหลังมือตึง หยดน้ำไหลจากข้อนิ้ว |
| **FACE EXPRESSION** | ไม่เห็น |
| **EYE DIRECTION** | ไม่มี |
| **LIP SYNC** | ไม่มี |
| **LIGHTING** | ลำแสงไฟฉายขาวอมเหลือง + แดงสะท้อนด้านหลัง |
| **COLOR** | ดำ น้ำเงินเทา เหลืองอ่อน |
| **VFX** | V004, V001 |
| **SFX** | PRP_FLASH_01, EMO_BREATH_01 |
| **MUSIC** | MUS_SILENCE_01 |
| **AMBIENCE** | AMB_RAIN_01 |
| **MIX PRIORITY** | PRP_FLASH_01 > ลมหายใจ > ฝน |
| **CUT IN** | T10 |
| **CUT OUT** | T04 Match Cut ตามลำแสงลงพื้น |
| **MOTION METHOD** | AI Motion ระดับ 3 |
| **CONTINUITY CHECK** | มือขวาถือไฟฉายตลอด EP01; แบตต้นตอน 52% |
| **PURPOSE** | ผูกคนดูกับมีน และแนะนำ P001 |

IMAGE PROMPT:
```text
extreme close-up of an adult woman's right hand gripping an old compact dark gray metal flashlight with scratched edges and a worn rubber grip, thumb on the small side power switch, wet skin with water drops on the knuckles, cuff of a muted red jacket, beam pointing down to the lower right, faint red reflection in the dark background, premium hand-drawn 2D cinematic horror anime, original mature character design, traditional 2D animation aesthetics, clean controlled dark line art, detailed hand-painted backgrounds, cinematic cel shading, deep atmospheric shadows, grounded Thai architecture, muted blue-gray and dark green palette, restrained emergency red highlights, subtle warm skin tones, dramatic rim lighting, painted atmospheric fog, controlled film grain, layered 2D environments, consistent anatomy, consistent character identity, mature psychological survival horror, high-quality cinematic composition, limited but intentional anime animation, 16:9 framing, no photorealistic skin, no plastic CGI appearance, no childish comedy proportions, no watermark, no random text. STYLE_CODE KHONUDON_SCP_2D_V1.
```
MOTION PROMPT:
```text
Maintain the exact same character identity, face, hairstyle, outfit, props and proportions as the reference image. Restrained realistic anime acting. No facial redesign, no unwanted morphing, no duplicated limbs, no background warping, no new objects.

The fingers tighten slightly around the grip. The thumb presses the switch and the beam turns on. One water drop slides off a knuckle. The flashlight keeps its exact shape.

Camera: Static.
Duration: 2.5 seconds.
STYLE_CODE KHONUDON_SCP_2D_V1.
```
NEGATIVE PROMPT:
```text
left hand, extra fingers, modern tactical flashlight, painted nails, photorealistic, 3d render, plastic skin, chibi, childish face, comedy deformation, oversaturated colors, extra fingers, extra limbs, duplicated characters, changing face, changing hairstyle, changing clothing, inconsistent anatomy, deformed hands, floating props, incorrect object placement, random letters, watermark, low quality, blurry face, excessive motion blur, camera distortion, unwanted morphing, identity change, uncontrolled flickering, background warping, rubber-like movement, broken perspective.
```

---

## EP01_SC01_SH08: เงาใต้รถ

| หัวข้อ | รายละเอียด |
|---|---|
| **SCENE** | SC01: Cold Open |
| **TIME** | 00:33.5-00:38.0 |
| **TARGET DURATION** | 4.5 วินาที |
| **AUDIO ID** | SC01_V02_001 |
| **SCRIPT** | เงาใต้รถ |
| **NARRATION** | ไม่มี |
| **DIALOGUE** | มีน: ใครอยู่ใต้รถคะ? |
| **EMOTION** | สงสัย พยายามไม่ตื่นตระหนก |
| **CHARACTER ID** | C02_MEEN (เสียงนอกจอ) |
| **COSTUME STATE** | STATE 1 เปียก |
| **PROP ID** | P001_FLASHLIGHT, P008_AMBULANCE |
| **PROP POSITION** | ไฟฉายอยู่นอกกรอบซ้าย ในมือขวามีน แสงแตะแค่ขอบเงา |
| **ENVIRONMENT ID** | E004: ใต้รถพยาบาล |
| **CREATURE LEVEL** | L2 |
| **ASSET TYPE** | NEW |
| **REFERENCE ASSET** | S01_PARTIAL_HAND + P008_MASTER |
| **SHOT SIZE** | Low Ground Close Shot |
| **CAMERA ANGLE** | ติดพื้น ฝั่งทางเท้า |
| **CAMERA MOVEMENT** | C02 Slow Push-In 5% |
| **COMPOSITION** | ใต้ท้องรถดำกินเกือบทั้งภาพ รูปคล้ายมือลึกเข้าไปเยื้องขวา อ่านออกแต่ไม่ชัด |
| **CHARACTER POSITION** | ไม่มีตัวละครในกรอบ |
| **CHARACTER ACTION** | รูปในเงาขยับครั้งเดียวหลังมีนพูดจบ 0.8 วินาที |
| **BODY LANGUAGE** | นิ่งผิดธรรมชาติ |
| **FACE EXPRESSION** | ไม่เห็น |
| **EYE DIRECTION** | ไม่มี |
| **LIP SYNC** | ไม่มี (เสียงนอกจอ) |
| **LIGHTING** | แดงกะพริบสะท้อนพื้น + ขอบลำแสงไฟฉาย |
| **COLOR** | ดำ + แดงบางเส้น |
| **VFX** | V001, V017, V019, V007 |
| **SFX** | HOR_SCRAPE_01 หนึ่งครั้งก่อนมีนพูด |
| **MUSIC** | MUS_SILENCE_01 |
| **AMBIENCE** | AMB_RAIN_01 ใต้รถอู้เล็กน้อย |
| **MIX PRIORITY** | V02 > HOR_SCRAPE_01 > ฝน |
| **CUT IN** | T04 |
| **CUT OUT** | T05 ไปหน้ามีน |
| **MOTION METHOD** | AI Motion ระดับ 3 หรือเลื่อน Layer เงา 1 ครั้ง |
| **CONTINUITY CHECK** | ใช้ภาพนี้ซ้ำใน SC06; เงาอยู่ลึก ห้ามพ้นขอบรถ; กล้องอยู่ฝั่งทางเท้า หน้ารถจึงอยู่ซ้าย ล้อหลังอยู่ขวาภาพ |
| **PURPOSE** | ทำให้คนดูเห็นก่อนมีน โดยไม่เฉลย |

IMAGE PROMPT:
```text
ground-level view beside a stopped ambulance on a wet Bangkok street at night, the dark space beneath the vehicle dominates the frame, one rear tire on the right edge, only a faint elongated hand-like silhouette visible deep in the shadow slightly right of center, the edge of a flashlight beam touches the wet asphalt from the left, soft red emergency reflection, rain ripples, premium hand-drawn 2D cinematic horror anime, original mature character design, traditional 2D animation aesthetics, clean controlled dark line art, detailed hand-painted backgrounds, cinematic cel shading, deep atmospheric shadows, grounded Thai architecture, muted blue-gray and dark green palette, restrained emergency red highlights, subtle warm skin tones, dramatic rim lighting, painted atmospheric fog, controlled film grain, layered 2D environments, consistent anatomy, consistent character identity, mature psychological survival horror, high-quality cinematic composition, limited but intentional anime animation, 16:9 framing, no photorealistic skin, no plastic CGI appearance, no childish comedy proportions, no watermark, no random text. STYLE_CODE KHONUDON_SCP_2D_V1.
```
MOTION PROMPT:
```text
Maintain the exact same character identity, face, hairstyle, outfit, props and proportions as the reference image. Restrained realistic anime acting. No facial redesign, no unwanted morphing, no duplicated limbs, no background warping, no new objects.

Rain ripples gently across the asphalt. The red reflection pulses slowly. The elongated silhouette shifts once, very slightly, then becomes completely still. The ambulance does not move.

Camera: Slow push toward the dark space, five percent.
Duration: 4.5 seconds.
STYLE_CODE KHONUDON_SCP_2D_V1.
```
NEGATIVE PROMPT:
```text
full creature reveal, creature face, glowing eyes, claws, creature leaving the shadow, photorealistic, 3d render, plastic skin, chibi, childish face, comedy deformation, oversaturated colors, extra fingers, extra limbs, duplicated characters, changing face, changing hairstyle, changing clothing, inconsistent anatomy, deformed hands, floating props, incorrect object placement, random letters, watermark, low quality, blurry face, excessive motion blur, camera distortion, unwanted morphing, identity change, uncontrolled flickering, background warping, rubber-like movement, broken perspective.
```

---

## EP01_SC01_SH09: หน้ามีนรอคำตอบ

| หัวข้อ | รายละเอียด |
|---|---|
| **SCENE** | SC01: Cold Open |
| **TIME** | 00:38.0-00:41.0 |
| **TARGET DURATION** | 3.0 วินาที |
| **AUDIO ID** | ไม่มีเสียงพูด |
| **SCRIPT** | หน้ามีนรอคำตอบ |
| **NARRATION** | ไม่มี |
| **DIALOGUE** | ไม่มี |
| **EMOTION** | กลัวแต่ยังคุมได้ |
| **CHARACTER ID** | C02_MEEN |
| **COSTUME STATE** | STATE 1 เปียก |
| **PROP ID** | P001_FLASHLIGHT |
| **PROP POSITION** | มือขวา นอกกรอบล่าง แสงสะท้อนขึ้นคาง |
| **ENVIRONMENT ID** | E001B ข้างรถ |
| **CREATURE LEVEL** | L0 |
| **ASSET TYPE** | NEW |
| **REFERENCE ASSET** | C02_TURNAROUND + C02_EXPRESSION (กังวล) |
| **SHOT SIZE** | CU |
| **CAMERA ANGLE** | ต่ำกว่าสายตาเล็กน้อย |
| **CAMERA MOVEMENT** | C02 Slow Push-In 5% |
| **COMPOSITION** | หน้าอยู่หนึ่งในสามซ้าย หันขวา ด้านหลังมืดโล่ง |
| **CHARACTER POSITION** | ยืนข้างรถ ก้มมองลงขวา |
| **CHARACTER ACTION** | กลั้นหายใจ กะพริบตาหนึ่งครั้ง ตาเลื่อนลง |
| **BODY LANGUAGE** | ไหล่ยกนิดเดียวแล้วค้าง |
| **FACE EXPRESSION** | กังวล ปากเม้ม |
| **EYE DIRECTION** | ลงขวา ไปใต้รถ |
| **LIP SYNC** | ไม่มี |
| **LIGHTING** | ไฟฉายสะท้อนพื้นขึ้นใต้คาง + Rim แดงจากขวาทุก 2 วินาที |
| **COLOR** | น้ำเงินเทา ผิวอุ่น แดงบาง |
| **VFX** | V001, V012 |
| **SFX** | EMO_BREATH_02 หนึ่งครั้งแล้วกลั้น |
| **MUSIC** | MUS_SILENCE_01 |
| **AMBIENCE** | AMB_RAIN_01 ลดลง 6 dB ช้า ๆ |
| **MIX PRIORITY** | ลมหายใจ > ฝน |
| **CUT IN** | T05 |
| **CUT OUT** | T11 Silence Cut ฝนหาย |
| **MOTION METHOD** | AI Motion ระดับ 3 |
| **CONTINUITY CHECK** | ผมหางม้าต่ำ; เปียก STATE 1; มองลงขวาเพราะรถอยู่ขวาของเธอ |
| **PURPOSE** | ให้คนดูรอคำตอบพร้อมกับเธอ |

IMAGE PROMPT:
```text
close-up of the same original Thai adult woman paramedic, 26 years old, practical athletic build, oval face, warm light-tan skin, dark brown eyes with subtle tiredness underneath, black hair in a low ponytail, muted red emergency medical jacket, dark gray trousers, black rescue boots, hair and jacket wet from rain, face on the left third turned toward the right, looking down at something below frame right, lips pressed together, restrained fear, soft bounced flashlight glow under the chin, thin red rim light from the right, dark empty street behind her, premium hand-drawn 2D cinematic horror anime, original mature character design, traditional 2D animation aesthetics, clean controlled dark line art, detailed hand-painted backgrounds, cinematic cel shading, deep atmospheric shadows, grounded Thai architecture, muted blue-gray and dark green palette, restrained emergency red highlights, subtle warm skin tones, dramatic rim lighting, painted atmospheric fog, controlled film grain, layered 2D environments, consistent anatomy, consistent character identity, mature psychological survival horror, high-quality cinematic composition, limited but intentional anime animation, 16:9 framing, no photorealistic skin, no plastic CGI appearance, no childish comedy proportions, no watermark, no random text. STYLE_CODE KHONUDON_SCP_2D_V1.
```
MOTION PROMPT:
```text
Maintain the exact same character identity, face, hairstyle, outfit, props and proportions as the reference image. Restrained realistic anime acting. No facial redesign, no unwanted morphing, no duplicated limbs, no background warping, no new objects.

She holds her breath. Her pupils move slowly downward. One subtle blink. Her shoulders rise slightly and stay still.

Camera: Slow push-in, five percent.
Duration: 3.0 seconds.
STYLE_CODE KHONUDON_SCP_2D_V1.
```
NEGATIVE PROMPT:
```text
screaming, open mouth, tears, loose hair, makeup, different jacket color, photorealistic, 3d render, plastic skin, chibi, childish face, comedy deformation, oversaturated colors, extra fingers, extra limbs, duplicated characters, changing face, changing hairstyle, changing clothing, inconsistent anatomy, deformed hands, floating props, incorrect object placement, random letters, watermark, low quality, blurry face, excessive motion blur, camera distortion, unwanted morphing, identity change, uncontrolled flickering, background warping, rubber-like movement, broken perspective.
```

---

## EP01_SC01_SH10: ความมืดตอบกลับ

| หัวข้อ | รายละเอียด |
|---|---|
| **SCENE** | SC01: Cold Open |
| **TIME** | 00:41.0-00:46.0 |
| **TARGET DURATION** | 5.0 วินาที |
| **AUDIO ID** | SC01_V05_001#1, SC01_V05_001#2 |
| **SCRIPT** | ความมืดตอบกลับ |
| **NARRATION** | ไม่มี |
| **DIALOGUE** | เสียงปริศนา: พี่ครับ... / เสียงปริศนา: อย่ามองลงมา |
| **EMOTION** | ขนลุก |
| **CHARACTER ID** | S01 (เสียง) |
| **COSTUME STATE** | ไม่มี |
| **PROP ID** | P008_AMBULANCE |
| **PROP POSITION** | ขอบล่างของรถอยู่บนสุดของภาพ |
| **ENVIRONMENT ID** | E004 |
| **CREATURE LEVEL** | L0-L1 |
| **ASSET TYPE** | REUSE_CROP + REUSE_SHADOW |
| **REFERENCE ASSET** | EP01_SC01_SH08_KEY |
| **SHOT SIZE** | ECU ของความมืด |
| **CAMERA ANGLE** | ติดพื้น |
| **CAMERA MOVEMENT** | C20 Locked Frame |
| **COMPOSITION** | ครอป SH08 ที่ 170% ลดแสง จนรูปมือไม่อยู่ที่เดิมแล้ว |
| **CHARACTER POSITION** | ไม่มี |
| **CHARACTER ACTION** | ไม่มีอะไรขยับ |
| **BODY LANGUAGE** | ไม่มี |
| **FACE EXPRESSION** | ไม่เห็น |
| **EYE DIRECTION** | ไม่มี |
| **LIP SYNC** | ไม่มี |
| **LIGHTING** | แดงจาง ๆ ขอบล่าง |
| **COLOR** | ดำ 85% ยังเห็นเนื้อพื้นถนนเพื่อจอมือถือ |
| **VFX** | V015, V016 |
| **SFX** | HOR_SILENCE_01 |
| **MUSIC** | MUS_SILENCE_01 |
| **AMBIENCE** | ตัดฝนทั้งหมด |
| **MIX PRIORITY** | V05 เท่านั้น ท่อนแรกอยู่กลาง ท่อนสองแพนไปซ้ายชิดหู |
| **CUT IN** | T11 |
| **CUT OUT** | T01 ตัดดำ |
| **MOTION METHOD** | ตัดต่อเอง: ครอป + ลบ Layer มือ (0 เครดิต) |
| **CONTINUITY CHECK** | รูปมือจาก SH08 ต้องหายไป: ให้คนดูที่สังเกตรู้เอง |
| **PURPOSE** | ความกลัวจากสิ่งที่ไม่เห็น และเสียงที่อยู่ผิดตำแหน่ง |

IMAGE PROMPT:
```text
extreme close view into the darkness beneath an ambulance, only wet asphalt texture and a very faint red reflection along the bottom edge are visible, the elongated silhouette is no longer there, overwhelming empty black space, quiet and still, premium hand-drawn 2D cinematic horror anime, original mature character design, traditional 2D animation aesthetics, clean controlled dark line art, detailed hand-painted backgrounds, cinematic cel shading, deep atmospheric shadows, grounded Thai architecture, muted blue-gray and dark green palette, restrained emergency red highlights, subtle warm skin tones, dramatic rim lighting, painted atmospheric fog, controlled film grain, layered 2D environments, consistent anatomy, consistent character identity, mature psychological survival horror, high-quality cinematic composition, limited but intentional anime animation, 16:9 framing, no photorealistic skin, no plastic CGI appearance, no childish comedy proportions, no watermark, no random text. STYLE_CODE KHONUDON_SCP_2D_V1.
```
MOTION PROMPT:
```text
Maintain the exact same character identity, face, hairstyle, outfit, props and proportions as the reference image. Restrained realistic anime acting. No facial redesign, no unwanted morphing, no duplicated limbs, no background warping, no new objects.

Nothing moves except one faint pulse of red light on the wet ground.

Camera: Locked frame.
Duration: 5.0 seconds.
STYLE_CODE KHONUDON_SCP_2D_V1.
```
NEGATIVE PROMPT:
```text
eyes in the dark, face, hand, creature, pure black frame, photorealistic, 3d render, plastic skin, chibi, childish face, comedy deformation, oversaturated colors, extra fingers, extra limbs, duplicated characters, changing face, changing hairstyle, changing clothing, inconsistent anatomy, deformed hands, floating props, incorrect object placement, random letters, watermark, low quality, blurry face, excessive motion blur, camera distortion, unwanted morphing, identity change, uncontrolled flickering, background warping, rubber-like movement, broken perspective.
```

---

## EP01_SC01_SH11: ตัดดำและชื่อเรื่อง

| หัวข้อ | รายละเอียด |
|---|---|
| **SCENE** | SC01: Cold Open |
| **TIME** | 00:46.0-00:54.0 |
| **TARGET DURATION** | 8.0 วินาที |
| **AUDIO ID** | SC01_N01_003 |
| **SCRIPT** | ตัดดำและชื่อเรื่อง |
| **NARRATION** | ผู้บรรยาย: และนั่นคือคืนแรก... ที่กรุงเทพฯ หยุดหายใจ |
| **DIALOGUE** | ไม่มี |
| **EMOTION** | หนักแน่น นิ่ง |
| **CHARACTER ID** | ไม่มี |
| **COSTUME STATE** | ไม่มี |
| **PROP ID** | ไม่มี |
| **PROP POSITION** | ไม่มี |
| **ENVIRONMENT ID** | จอดำ |
| **CREATURE LEVEL** | L0 |
| **ASSET TYPE** | NEW (กราฟิกตัวอักษร ไม่ใช้ AI) |
| **REFERENCE ASSET** | ไม่มี |
| **SHOT SIZE** | Title Card |
| **CAMERA ANGLE** | ไม่มี |
| **CAMERA MOVEMENT** | C20 Locked Frame |
| **COMPOSITION** | ดำล้วนตลอดบทพูด แล้วขึ้นชื่อกลางภาพ: SCP THAILAND / EP.01 กรุงเทพฯ คืนที่ไฟดับ |
| **CHARACTER POSITION** | ไม่มี |
| **CHARACTER ACTION** | ตัวอักษรติดแบบไฟกะพริบสองครั้งแล้วนิ่ง |
| **BODY LANGUAGE** | ไม่มี |
| **FACE EXPRESSION** | ไม่มี |
| **EYE DIRECTION** | ไม่มี |
| **LIP SYNC** | ไม่มี |
| **LIGHTING** | ไม่มี |
| **COLOR** | ดำ + ตัวอักษรขาวหม่น + เลข 01 แดง |
| **VFX** | V006, V015 |
| **SFX** | TRN_IMPACT_01 ตอนชื่อขึ้น |
| **MUSIC** | MUS_MYSTERY_01 หางเสียง 2 วินาที |
| **AMBIENCE** | ไม่มี |
| **MIX PRIORITY** | N01 > TRN_IMPACT_01 |
| **CUT IN** | T01 |
| **CUT OUT** | T02 J-Cut เสียงแตรรถของ SC02 มาก่อนภาพ |
| **MOTION METHOD** | ตัดต่อเอง: พิมพ์ตัวอักษรในโปรแกรมตัดต่อ ห้ามให้ AI วาดตัวไทย |
| **CONTINUITY CHECK** | ใช้ฟอนต์เดียวกันทุกตอน และเลือกฟอนต์ที่มีสิทธิ์เชิงพาณิชย์ |
| **PURPOSE** | ปิด Hook และพักหายใจ |

IMAGE PROMPT:
```text
plain near-black painted background with very subtle film grain and a faint dark blue-gray vignette, empty center area reserved for a title added later in editing, premium hand-drawn 2D cinematic horror anime, original mature character design, traditional 2D animation aesthetics, clean controlled dark line art, detailed hand-painted backgrounds, cinematic cel shading, deep atmospheric shadows, grounded Thai architecture, muted blue-gray and dark green palette, restrained emergency red highlights, subtle warm skin tones, dramatic rim lighting, painted atmospheric fog, controlled film grain, layered 2D environments, consistent anatomy, consistent character identity, mature psychological survival horror, high-quality cinematic composition, limited but intentional anime animation, 16:9 framing, no photorealistic skin, no plastic CGI appearance, no childish comedy proportions, no watermark, no random text. STYLE_CODE KHONUDON_SCP_2D_V1.
```
MOTION PROMPT:
```text
Maintain the exact same character identity, face, hairstyle, outfit, props and proportions as the reference image. Restrained realistic anime acting. No facial redesign, no unwanted morphing, no duplicated limbs, no background warping, no new objects.

Only subtle film grain moves.

Camera: Locked frame.
Duration: 8.0 seconds.
STYLE_CODE KHONUDON_SCP_2D_V1.
```
NEGATIVE PROMPT:
```text
letters, numbers, logo, characters, photorealistic, 3d render, plastic skin, chibi, childish face, comedy deformation, oversaturated colors, extra fingers, extra limbs, duplicated characters, changing face, changing hairstyle, changing clothing, inconsistent anatomy, deformed hands, floating props, incorrect object placement, random letters, watermark, low quality, blurry face, excessive motion blur, camera distortion, unwanted morphing, identity change, uncontrolled flickering, background warping, rubber-like movement, broken perspective.
```
