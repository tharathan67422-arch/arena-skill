--!strict
-- ปั้นผีด้วยโค้ด: โครงกระดูก (bones) + ชิ้นเนื้อทรงรี (pieces) + ท่าทางตามเวลา (pose)
-- ตัวผีหันหน้าไปทาง -Z, จุดอ้างอิงคือ root ที่เซิร์ฟเวอร์ขยับ
local Types = require(game:GetService("ReplicatedStorage").Shared.Types)

export type Kind = "Ellipsoid" | "Ball" | "Block" | "Cylinder"

export type Piece = {
	bone: number,
	kind: Kind,
	size: Vector3,
	color: Color3,
	offset: CFrame,
	neon: boolean?,
	material: Enum.Material?,
	reflectance: number?,
	light: number?, -- ระยะแสง
	lightShadows: boolean?,
	smoke: Color3?,
	hidden: boolean?, -- มองไม่เห็น ใช้เป็นที่วางแสง
}

export type Bone = { name: string, parent: number, rest: CFrame }

export type Pose = { [string]: CFrame }

export type Rig = {
	bones: { Bone },
	index: { [string]: number },
	pieces: { Piece },
	pose: (time: number, chasing: boolean) -> Pose,
}

type Extra = {
	neon: boolean?,
	material: Enum.Material?,
	reflectance: number?,
	light: number?,
	lightShadows: boolean?,
	smoke: Color3?,
	hidden: boolean?, -- มองไม่เห็น ใช้เป็นที่วางแสง
}

local V3 = Vector3.new
local CF = CFrame.new
local ANGLES = CFrame.Angles
local rgb = Color3.fromRGB
local sin, cos = math.sin, math.cos

local HAIR = rgb(13, 11, 13)
local VOID = rgb(9, 5, 6)
local TOOTH = rgb(186, 170, 128)
local GOLD = rgb(214, 160, 58)

local function newRig(): Rig
	return {
		bones = {},
		index = {},
		pieces = {},
		pose = function()
			return {}
		end,
	}
end

local function bone(rig: Rig, name: string, parent: string?, rest: CFrame)
	table.insert(rig.bones, { name = name, parent = if parent then rig.index[parent] else 0, rest = rest })
	rig.index[name] = #rig.bones
end

local function add(
	rig: Rig,
	boneName: string,
	kind: Kind,
	size: Vector3,
	color: Color3,
	offset: CFrame,
	extra: Extra?
)
	local more: Extra = extra or {}
	table.insert(rig.pieces, {
		bone = rig.index[boneName],
		kind = kind,
		size = size,
		color = color,
		offset = offset,
		neon = more.neon,
		material = more.material,
		reflectance = more.reflectance,
		light = more.light,
		lightShadows = more.lightShadows,
		smoke = more.smoke,
		hidden = more.hidden,
	})
end

local function shade(color: Color3, amount: number): Color3
	return Color3.new(
		math.clamp(color.R * amount, 0, 1),
		math.clamp(color.G * amount, 0, 1),
		math.clamp(color.B * amount, 0, 1)
	)
end

-- เฟรมที่แกน Z วิ่งจาก a ไป b
local function along(a: Vector3, b: Vector3, t: number): CFrame
	local direction = (b - a).Unit
	local up = if math.abs(direction.Y) > 0.95 then V3(1, 0, 0) else V3(0, 1, 0)
	local at = a:Lerp(b, t)
	return CFrame.lookAt(at, at + direction, up)
end

-- แขนขา: ทรงรีเรียงต่อกัน รัศมีไล่จาก ra ไป rb
local function limb(
	rig: Rig,
	boneName: string,
	a: Vector3,
	b: Vector3,
	ra: number,
	rb: number,
	color: Color3,
	count: number,
	extra: Extra?
)
	local length = (b - a).Magnitude
	for index = 1, count do
		local t = (index - 0.5) / count
		local radius = ra + (rb - ra) * t
		add(
			rig,
			boneName,
			"Ellipsoid",
			V3(radius * 2, radius * 2, length / count * 2),
			shade(color, 0.94 + (index % 3) * 0.05),
			along(a, b, t),
			extra
		)
	end
end

type FaceLook = {
	skin: Color3,
	eye: Color3,
	eyeSize: number,
	scale: number,
	teeth: number, -- 0 = ปากปิดสนิท
	gaunt: number, -- ยิ่งมากแก้มยิ่งตอบ
	veins: Color3,
	bleeding: boolean,
}

-- ใบหน้าหัวกะโหลกหุ้มหนัง: หัวสูงราว 2 หน่วยก่อนคูณ scale, ต้องมี bone "Head"; สร้าง bone "Jaw" ให้
local function face(rig: Rig, look: FaceLook)
	local s = look.scale
	local skin = look.skin
	local dark = shade(skin, 0.42)
	local bruise = skin:Lerp(rgb(70, 24, 40), 0.5)
	bone(rig, "Jaw", "Head", CF(0, -0.45 * s, 0.1 * s))

	local function e(
		boneName: string,
		x: number,
		y: number,
		z: number,
		sx: number,
		sy: number,
		sz: number,
		color: Color3,
		rotation: CFrame?,
		extra: Extra?
	)
		local offset = CF(x * s, y * s, z * s)
		if rotation then
			offset *= rotation
		end
		add(rig, boneName, "Ellipsoid", V3(sx * s, sy * s, sz * s), color, offset, extra)
	end

	e("Head", 0, 0.25, 0.1, 1.9, 1.95, 2.1, skin)
	e("Head", 0, 0.42, -0.35, 1.6, 1.2, 1.3, shade(skin, 1.05))
	e("Head", 0, -0.42, -0.5, 1.15, 0.9, 0.9, shade(skin, 0.95))
	for _, side in { -1, 1 } do
		-- โหนกคิ้วกดลงตรงกลาง ให้หน้าดูเคียดแค้น
		e(
			"Head",
			side * 0.42,
			0.27,
			-0.87,
			0.78,
			0.26,
			0.42,
			shade(skin, 0.98),
			ANGLES(0, side * -0.25, side * 0.32)
		)
		e("Head", side * 0.4, -0.02, -0.84, 0.6, 0.54, 0.44, VOID)
		e("Head", side * 0.42, -0.32, -0.8, 0.52, 0.2, 0.36, bruise)
		e(
			"Head",
			side * 0.6,
			-0.36,
			-0.56,
			0.6,
			0.32,
			0.8,
			shade(skin, 1.06),
			ANGLES(0, side * -0.4, side * 0.2)
		)
		e("Head", side * 0.56, -0.74, -0.38, 0.34, 0.6, 0.7, shade(skin, 1 - look.gaunt * 0.6))
		e("Head", side * 0.98, -0.08, 0.12, 0.18, 0.55, 0.36, shade(skin, 0.9), ANGLES(0, side * 0.35, 0))
		e("Head", side * 0.1, -0.42, -1.12, 0.1, 0.09, 0.12, VOID)
		add(
			rig,
			"Head",
			"Ball",
			Vector3.one * look.eyeSize * s,
			look.eye,
			CF(side * 0.38 * s, -0.02 * s, -1.0 * s),
			{ neon = true }
		)
		if look.bleeding then
			limb(
				rig,
				"Head",
				V3(side * 0.38, -0.2, -1.0) * s,
				V3(side * 0.46, -0.85, -0.82) * s,
				0.06 * s,
				0.025 * s,
				rgb(74, 6, 10),
				3,
				{ reflectance = 0.1 }
			)
		end
		-- เส้นเลือดบนหน้าผาก
		limb(
			rig,
			"Head",
			V3(side * 0.3, 0.42, -0.99) * s,
			V3(side * 0.55, 0.86, -0.72) * s,
			0.025 * s,
			0.015 * s,
			look.veins,
			2
		)
		limb(
			rig,
			"Head",
			V3(side * 0.75, 0.05, -0.75) * s,
			V3(side * 0.86, 0.5, -0.45) * s,
			0.025 * s,
			0.015 * s,
			look.veins,
			2
		)
		-- ขากรรไกร
		e("Jaw", side * 0.5, -0.38, -0.32, 0.34, 0.42, 1.0, shade(skin, 0.86), ANGLES(-0.25, side * 0.28, 0))
	end
	e("Head", 0, -0.1, -0.98, 0.2, 0.6, 0.3, shade(skin, 1.04), ANGLES(-0.18, 0, 0))
	e("Head", 0, -0.35, -1.07, 0.3, 0.2, 0.28, skin)
	e("Jaw", 0, -0.68, -0.78, 0.74, 0.36, 0.46, skin)
	e("Jaw", 0, -0.6, -0.3, 0.8, 0.3, 0.9, dark)

	if look.teeth > 0 then
		e("Head", 0, -0.82, -0.66, 0.84, 0.62, 0.56, VOID)
		e("Head", 0, -0.6, -0.9, 0.86, 0.14, 0.34, rgb(82, 16, 22))
		e("Jaw", 0, -0.5, -0.84, 0.78, 0.13, 0.32, rgb(82, 16, 22))
		for index = -4, 4 do
			local x = index * 0.092
			local z = -1.05 + x * x * 0.9
			local length = (if math.abs(index) == 2 then 0.36 else 0.2 + (index % 3) * 0.04) * look.teeth
			e("Head", x, -0.66 - length * 0.3, z, 0.1, length, 0.1, shade(TOOTH, 0.8 + (index % 2) * 0.2))
			e(
				"Jaw",
				x * 0.92,
				-0.45 + length * 0.2,
				z + 0.06,
				0.09,
				length * 0.85,
				0.09,
				shade(TOOTH, 0.72 + (index % 2) * 0.2)
			)
		end
	end
end

-- ผมยาว: ปอยรอบหัว แยกเป็น 3 กระดูก (ซ้าย ขวา หลัง) ให้แกว่งไม่พร้อมกัน
local function hair(rig: Rig, s: number, length: number, count: number, fringe: number)
	add(rig, "Head", "Ellipsoid", V3(2.12, 1.95, 2.15) * s, HAIR, CF(0, 0.45 * s, 0.3 * s))
	bone(rig, "HairL", "Head", CF(-0.9 * s, 0.4 * s, 0.3 * s))
	bone(rig, "HairR", "Head", CF(0.9 * s, 0.4 * s, 0.3 * s))
	bone(rig, "HairB", "Head", CF(0, 0.5 * s, 0.9 * s))
	for index = 1, count do
		local angle = math.rad(72 + (index - 1) / (count - 1) * 216) -- 0 = ด้านหน้า
		local x, z = sin(angle), -cos(angle)
		local name = if z > 0.55 then "HairB" elseif x < 0 then "HairL" else "HairR"
		local pivot = rig.bones[rig.index[name]].rest.Position
		local reach = length * (0.78 + (index * 7 % 5) * 0.09)
		local start = V3(x * 0.92, 0.45, z * 0.92 + 0.25) * s
		local middle = V3(x * 1.12, -reach * 0.5, z * 1.05 + 0.3) * s
		local tip = V3(x * (0.95 + (index % 3) * 0.12), -reach, z * 0.95 + 0.35) * s
		local tint = shade(HAIR, 0.8 + (index % 3) * 0.35)
		limb(rig, name, start - pivot, middle - pivot, 0.24 * s, 0.2 * s, tint, 2)
		limb(rig, name, middle - pivot, tip - pivot, 0.19 * s, 0.04 * s, tint, 2)
	end
	-- ปอยบาง ๆ พาดหน้า
	for index = 1, fringe do
		local side = if index % 2 == 0 then 1 else -1
		local x = side * (0.3 + index * 0.13)
		limb(
			rig,
			"Head",
			V3(x * 0.6, 1.15, -0.62) * s,
			V3(x * 1.05, 0.2, -1.12) * s,
			0.05 * s,
			0.04 * s,
			HAIR,
			2
		)
		limb(
			rig,
			"Head",
			V3(x * 1.05, 0.2, -1.12) * s,
			V3(x * 1.1, -0.9 - index * 0.12, -1.0) * s,
			0.04 * s,
			0.015 * s,
			HAIR,
			2
		)
	end
end

-- มือ: ฝ่ามือ + 5 นิ้ว 2 ข้อ + เล็บ ปลายนิ้วชี้ไปทาง -Y ของกระดูก, curl = ความงอ
local function hand(
	rig: Rig,
	boneName: string,
	side: number,
	s: number,
	skin: Color3,
	nail: Color3,
	nailLength: number,
	curl: number
)
	add(rig, boneName, "Ellipsoid", V3(0.75, 0.9, 0.34) * s, skin, CF(0, -0.4 * s, 0))
	for finger = 1, 5 do
		local thumb = finger == 5
		local x = if thumb then -side * 0.4 else (finger - 2.5) * 0.19
		local spread = if thumb then -side * 0.7 else (finger - 2.5) * 0.14
		local length = if thumb then 0.6 else 0.95 - math.abs(finger - 2.4) * 0.1
		local base = V3(x, if thumb then -0.3 else -0.75, 0) * s
		local knuckle = base + V3(sin(spread) * length * 0.5, -cos(spread) * length * 0.5, -curl * 0.12) * s
		local tip = knuckle + V3(sin(spread) * length * 0.35, -cos(spread) * length * 0.48, -curl * 0.35) * s
		limb(rig, boneName, base, knuckle, 0.1 * s, 0.08 * s, skin, 1)
		add(rig, boneName, "Ellipsoid", Vector3.one * 0.2 * s, shade(skin, 0.85), CF(knuckle))
		limb(rig, boneName, knuckle, tip, 0.08 * s, 0.06 * s, skin, 1)
		local claw = tip + V3(sin(spread) * 0.1, -nailLength * 0.8, -curl * nailLength * 0.7) * s
		limb(rig, boneName, tip, claw, 0.055 * s, 0.018 * s, nail, 2)
	end
end

-- กระสือ ------------------------------------------------------------------
local function krasue(): Rig
	local rig = newRig()
	local skin = rgb(178, 176, 150)
	local s = 1.35
	bone(rig, "Head", nil, CF(0, 0, 0))
	face(rig, {
		skin = skin,
		eye = rgb(255, 52, 20),
		eyeSize = 0.24,
		scale = s,
		teeth = 1.25,
		gaunt = 0.7,
		veins = rgb(92, 28, 44),
		bleeding = true,
	})
	hair(rig, s, 3.1, 17, 4)

	-- ลิ้นยาว
	limb(
		rig,
		"Jaw",
		V3(0, -0.6, -1.0),
		V3(0.1, -1.0, -1.55),
		0.2,
		0.17,
		rgb(130, 24, 36),
		2,
		{ reflectance = 0.12 }
	)
	limb(
		rig,
		"Jaw",
		V3(0.1, -1.0, -1.55),
		V3(0.2, -1.9, -1.6),
		0.17,
		0.05,
		rgb(130, 24, 36),
		3,
		{ reflectance = 0.12 }
	)

	-- คอขาดรุ่งริ่ง
	bone(rig, "Neck", "Head", CF(0, -1.25, 0.35))
	add(rig, "Neck", "Ellipsoid", V3(1.15, 1.3, 1.15), shade(skin, 0.7), CF(0, 0, 0))
	for index = 1, 8 do
		local angle = index / 8 * math.pi * 2
		local top = V3(cos(angle) * 0.45, -0.35, sin(angle) * 0.45)
		limb(
			rig,
			"Neck",
			top,
			top * 1.1 + V3(0, -0.5 - (index % 3) * 0.22, 0),
			0.13,
			0.03,
			rgb(112, 26, 28),
			2
		)
	end

	-- กระดูกสันหลัง 5 ท่อน เป็นแกนให้ไส้แกว่งตาม
	local flesh = rgb(150, 22, 26)
	local glow = rgb(255, 74, 34)
	for index = 1, 5 do
		local parent = if index == 1 then "Neck" else `Gut{index - 1}`
		bone(rig, `Gut{index}`, parent, CF(0, -0.72, 0.04))
		local size = 0.6 - index * 0.06
		add(rig, `Gut{index}`, "Ellipsoid", V3(size, 0.5, size), rgb(196, 178, 138), CF(0, 0, 0.2))
		add(
			rig,
			`Gut{index}`,
			"Ellipsoid",
			V3(size * 2, 0.14, size * 0.6),
			rgb(168, 148, 110),
			CF(0, 0, 0.22)
		)
		-- ขดไส้พันรอบแกน
		for loop = 0, 4 do
			local a0 = loop / 5 * math.pi * 2 + index
			local a1 = a0 + math.pi * 0.5
			local width = 0.62 - index * 0.06
			limb(
				rig,
				`Gut{index}`,
				V3(cos(a0) * width, 0.2 - loop * 0.13, sin(a0) * width - 0.15),
				V3(cos(a1) * width, 0.08 - loop * 0.13, sin(a1) * width - 0.15),
				0.17,
				0.15,
				if loop % 2 == 0 then flesh else rgb(186, 62, 52),
				1,
				{ reflectance = 0.14 }
			)
		end
	end
	-- หัวใจกับตับเรืองแสง แสงจากหัวใจทำให้เงาในฉากไหวตามตัวมัน
	bone(rig, "Heart", "Gut1", CF(-0.15, -0.1, -0.5))
	add(rig, "Heart", "Ball", Vector3.one * 0.62, glow, CF(0, 0, 0), {
		neon = true,
		light = 26,
		lightShadows = true,
		smoke = rgb(255, 90, 40),
	})
	add(rig, "Heart", "Ball", Vector3.one * 0.42, glow, CF(0.22, 0.28, 0.05), { neon = true })
	add(
		rig,
		"Gut2",
		"Ellipsoid",
		V3(0.8, 1.2, 0.5),
		rgb(120, 22, 34),
		CF(-0.55, 0.1, 0.1) * ANGLES(0, 0, 0.25),
		{ reflectance = 0.14 }
	)
	add(
		rig,
		"Gut2",
		"Ellipsoid",
		V3(0.7, 1.1, 0.5),
		rgb(132, 28, 38),
		CF(0.55, 0.15, 0.1) * ANGLES(0, 0, -0.25),
		{ reflectance = 0.14 }
	)
	add(rig, "Gut4", "Ball", Vector3.one * 0.34, glow, CF(0.1, 0, -0.55), { neon = true })
	-- ปลายไส้ห้อย
	for index = 1, 4 do
		local angle = index * 1.7
		limb(
			rig,
			"Gut5",
			V3(cos(angle) * 0.25, -0.2, sin(angle) * 0.25),
			V3(cos(angle) * 0.45, -1.5 - (index % 3) * 0.5, sin(angle) * 0.45 + 0.3),
			0.13,
			0.03,
			flesh,
			4,
			{ reflectance = 0.14 }
		)
	end

	rig.pose = function(time, chasing)
		local jaw = if chasing then 0.42 + sin(time * 9) * 0.12 else 0.14 + sin(time * 1.3) * 0.06
		local pose: Pose = {
			Head = ANGLES(
				if chasing then -0.12 else sin(time * 0.9) * 0.08,
				sin(time * 0.7) * 0.18,
				sin(time * 1.1) * 0.13
			),
			Jaw = ANGLES(-jaw, 0, 0),
			HairL = ANGLES(0.12 + sin(time * 1.7) * 0.08, 0, -0.06 + sin(time * 1.3) * 0.07),
			HairR = ANGLES(0.12 + sin(time * 1.6 + 1) * 0.08, 0, 0.06 + sin(time * 1.4 + 2) * 0.07),
			HairB = ANGLES((if chasing then 0.5 else 0.16) + sin(time * 1.5 + 2) * 0.1, 0, sin(time) * 0.06),
			Heart = CF(0, 0, -math.max(sin(time * 5), 0) * 0.08),
		}
		for index = 1, 5 do
			pose[`Gut{index}`] = ANGLES(
				(if chasing then 0.16 else 0.04) + sin(time * 2 - index * 0.7) * 0.1,
				0,
				sin(time * 1.6 - index * 0.8) * 0.15
			)
		end
		return pose
	end
	return rig
end

-- เปรต --------------------------------------------------------------------
local function pret(): Rig
	local rig = newRig()
	local skin = rgb(104, 94, 80)
	local bony = rgb(142, 130, 108)
	bone(rig, "Hips", nil, CF(0, 12.2, 0))
	bone(rig, "Spine", "Hips", CF(0, 0.6, 0) * ANGLES(-0.16, 0, 0))
	bone(rig, "Chest", "Spine", CF(0, 4, 0) * ANGLES(-0.22, 0, 0))
	bone(rig, "Neck", "Chest", CF(0, 4, 0.1) * ANGLES(-0.3, 0, 0))
	bone(rig, "Head", "Neck", CF(0, 3.2, -0.2) * ANGLES(0.45, 0, 0))

	-- สะโพกและผ้าขาด
	add(rig, "Hips", "Ellipsoid", V3(2.7, 1.8, 1.7), skin, CF(0, 0, 0))
	for _, side in { -1, 1 } do
		add(
			rig,
			"Hips",
			"Ellipsoid",
			V3(0.7, 1.4, 0.9),
			bony,
			CF(side * 1.05, 0.35, -0.3) * ANGLES(0, 0, side * 0.35)
		)
	end
	for index = 1, 14 do
		local angle = index / 14 * math.pi * 2
		local top = V3(cos(angle) * 1.25, 0.1, sin(angle) * 0.85)
		limb(
			rig,
			"Hips",
			top,
			V3(top.X * 1.15, -2 - (index * 5 % 4) * 0.55, top.Z * 1.2),
			0.36,
			0.1,
			shade(rgb(66, 52, 40), 0.75 + (index % 3) * 0.2),
			3,
			{ material = Enum.Material.Fabric }
		)
	end

	-- ท้องกิ่ว กระดูกสันหลังนูน
	limb(rig, "Spine", V3(0, -0.3, 0.1), V3(0, 4.3, 0.1), 0.85, 0.75, skin, 4)
	for index = 0, 4 do
		add(rig, "Spine", "Ellipsoid", V3(0.4, 0.55, 0.5), bony, CF(0, index * 0.9, 0.85))
		add(rig, "Chest", "Ellipsoid", V3(0.42, 0.55, 0.55), bony, CF(0, index * 0.85, 1.02))
	end
	-- อกกับซี่โครง
	add(rig, "Chest", "Ellipsoid", V3(2.7, 5.2, 1.9), shade(skin, 0.62), CF(0, 1.7, 0))
	add(rig, "Chest", "Ellipsoid", V3(0.36, 3, 0.4), bony, CF(0, 2, -0.95))
	for index = 0, 5 do
		local y = 0.1 + index * 0.6
		local wide = 1.1 + sin((index + 1) / 7 * math.pi) * 0.4
		for _, side in { -1, 1 } do
			limb(
				rig,
				"Chest",
				V3(side * 0.15, y + 0.35, -1.0),
				V3(side * wide * 0.8, y, -0.85),
				0.14,
				0.15,
				bony,
				2
			)
			limb(
				rig,
				"Chest",
				V3(side * wide * 0.8, y, -0.85),
				V3(side * wide * 1.08, y + 0.15, 0.1),
				0.15,
				0.13,
				bony,
				2
			)
			limb(
				rig,
				"Chest",
				V3(side * wide * 1.08, y + 0.15, 0.1),
				V3(side * 0.3, y + 0.5, 0.95),
				0.13,
				0.11,
				bony,
				2
			)
		end
	end
	for _, side in { -1, 1 } do
		-- ไหปลาร้าและหัวไหล่
		limb(rig, "Chest", V3(side * 0.2, 3.9, -0.75), V3(side * 1.75, 4.0, -0.2), 0.16, 0.2, bony, 2)
		add(rig, "Chest", "Ellipsoid", V3(1.15, 1.05, 1.1), skin, CF(side * 1.75, 3.75, 0))
		add(
			rig,
			"Chest",
			"Ellipsoid",
			V3(1.2, 1.9, 0.4),
			bony,
			CF(side * 0.85, 2.7, 0.95) * ANGLES(0, side * 0.3, 0)
		)

		local name = if side < 0 then "L" else "R"
		bone(rig, `Arm{name}`, "Chest", CF(side * 1.85, 3.7, 0))
		limb(rig, `Arm{name}`, V3(0, 0, 0), V3(0, -6.4, 0), 0.42, 0.3, skin, 4)
		add(rig, `Arm{name}`, "Ellipsoid", V3(0.85, 1, 0.85), bony, CF(0, -6.5, 0.08))
		bone(rig, `Fore{name}`, `Arm{name}`, CF(0, -6.5, 0))
		limb(rig, `Fore{name}`, V3(0, 0, 0), V3(0, -6, 0), 0.36, 0.22, skin, 4)
		limb(
			rig,
			`Fore{name}`,
			V3(side * 0.12, -0.5, -0.25),
			V3(0, -5.4, -0.2),
			0.07,
			0.05,
			rgb(58, 44, 52),
			4
		)
		bone(rig, `Hand{name}`, `Fore{name}`, CF(0, -6, 0))
		hand(rig, `Hand{name}`, side, 2.1, shade(skin, 0.88), rgb(34, 26, 22), 0.5, 1)

		bone(rig, `Leg{name}`, "Hips", CF(side * 0.85, -0.3, 0))
		limb(rig, `Leg{name}`, V3(0, 0, 0), V3(0, -5.8, 0), 0.62, 0.36, skin, 4)
		add(rig, `Leg{name}`, "Ellipsoid", V3(1.05, 1.25, 1.1), bony, CF(0, -5.9, -0.08))
		bone(rig, `Shin{name}`, `Leg{name}`, CF(0, -5.9, 0))
		limb(rig, `Shin{name}`, V3(0, 0, 0), V3(0, -5.6, 0), 0.42, 0.26, skin, 4)
		limb(rig, `Shin{name}`, V3(0, -0.5, -0.32), V3(0, -5, -0.2), 0.13, 0.1, bony, 3)
		add(rig, `Shin{name}`, "Ellipsoid", V3(0.95, 0.6, 2.4), shade(skin, 0.85), CF(0, -5.75, -0.7))
		for toe = -2, 2 do
			limb(
				rig,
				`Shin{name}`,
				V3(toe * 0.18, -5.8, -1.6),
				V3(toe * 0.24, -5.85, -2.2),
				0.13,
				0.05,
				shade(skin, 0.75),
				2
			)
		end
	end

	-- คอยาว เส้นเอ็นปูด
	limb(rig, "Neck", V3(0, -0.4, 0), V3(0, 3, -0.15), 0.5, 0.38, skin, 4)
	for _, side in { -1, 1 } do
		limb(rig, "Neck", V3(side * 0.42, -0.2, -0.3), V3(side * 0.25, 3, -0.35), 0.1, 0.07, bony, 3)
	end

	face(rig, {
		skin = skin,
		eye = rgb(255, 214, 130),
		eyeSize = 0.17,
		scale = 1.35,
		teeth = 0,
		gaunt = 0.95,
		veins = rgb(52, 34, 40),
		bleeding = false,
	})
	-- ปากเท่ารูเข็มตามตำนาน
	add(rig, "Head", "Ellipsoid", V3(0.95, 0.7, 0.6), shade(skin, 0.9), CF(0, -1.05, -1.02))
	add(rig, "Head", "Ellipsoid", V3(0.24, 0.3, 0.2), VOID, CF(0, -1.05, -1.28))
	for index = 1, 8 do
		local angle = index / 8 * math.pi * 2
		local around = V3(cos(angle), sin(angle), 0)
		limb(
			rig,
			"Head",
			V3(0, -1.05, -1.3) + around * 0.13,
			V3(0, -1.05, -1.12) + around * 0.4,
			0.03,
			0.02,
			rgb(44, 30, 28),
			1
		)
	end
	hair(rig, 1.35, 2.6, 11, 2)
	-- แสงจาง ๆ จากดวงตา ส่องให้เห็นหน้าในความมืด
	add(
		rig,
		"Head",
		"Ball",
		Vector3.one * 0.12,
		rgb(255, 200, 120),
		CF(0, 0.6, -2.4),
		{ neon = true, light = 12, hidden = true }
	)

	rig.pose = function(time, chasing)
		local stride = if chasing then 1.5 else 1.1
		local swing = sin(time * stride)
		local pose: Pose = {
			Hips = CF(0, math.abs(cos(time * stride)) * 0.35 - 0.35, 0) * ANGLES(0, swing * 0.08, 0),
			Spine = ANGLES(sin(time * 0.8) * 0.03, swing * -0.06, swing * 0.05),
			Neck = ANGLES(sin(time * 0.6) * 0.08, sin(time * 0.45) * 0.3, 0),
			Head = ANGLES(0, sin(time * 0.45) * 0.25, sin(time * 0.7) * 0.22),
			HairL = ANGLES(-0.1, 0, sin(time) * 0.05),
			HairR = ANGLES(-0.1, 0, sin(time + 1) * 0.05),
			HairB = ANGLES(-0.05 + sin(time * 0.9) * 0.05, 0, 0),
		}
		for _, side in { -1, 1 } do
			local name = if side < 0 then "L" else "R"
			pose[`Leg{name}`] = ANGLES(swing * side * 0.36, 0, 0)
			pose[`Shin{name}`] = ANGLES(-0.12 - math.max(-swing * side, 0) * 0.45, 0, 0)
			if chasing then
				-- ยื่นมือคว้า
				pose[`Arm{name}`] = ANGLES(1.15 + sin(time * 2 + side) * 0.12, 0, side * -0.05)
				pose[`Fore{name}`] = ANGLES(0.4 + sin(time * 2.4 + side) * 0.15, 0, 0)
				pose[`Hand{name}`] = ANGLES(-0.5 + sin(time * 5 + side) * 0.2, 0, 0)
			else
				pose[`Arm{name}`] = ANGLES(0.3 - swing * side * 0.22, 0, side * 0.07)
				pose[`Fore{name}`] = ANGLES(0.32, 0, side * -0.05)
				pose[`Hand{name}`] = ANGLES(0.15 + sin(time + side) * 0.1, 0, 0)
			end
		end
		return pose
	end
	return rig
end

-- ผีนางรำ -----------------------------------------------------------------
local function nangRam(): Rig
	local rig = newRig()
	local skin = rgb(198, 200, 192)
	local silk = rgb(84, 10, 26)
	local green = rgb(22, 66, 52)
	local metal: Extra = { material = Enum.Material.Metal, reflectance = 0.25 }
	local cloth: Extra = { material = Enum.Material.Fabric }
	bone(rig, "Hips", nil, CF(0, 4.3, 0))
	bone(rig, "Chest", "Hips", CF(0, 1, 0))
	bone(rig, "Neck", "Chest", CF(0, 1.75, 0))
	bone(rig, "Head", "Neck", CF(0, 1.35, -0.1))

	-- ผ้านุ่งยาว ไล่ทรงด้วยวงรีซ้อน + กลีบและชายขาด
	for index = 0, 6 do
		local t = index / 6
		add(
			rig,
			"Hips",
			"Ellipsoid",
			V3(1.75 + t * 0.75, 1.5, 1.4 + t * 0.7),
			shade(silk, 0.9 + (index % 2) * 0.16),
			CF(0, -0.1 - t * 2.9, 0),
			cloth
		)
	end
	for index = 1, 18 do
		local angle = index / 18 * math.pi * 2
		local x, z = cos(angle), sin(angle)
		limb(
			rig,
			"Hips",
			V3(x * 0.86, 0, z * 0.7),
			V3(x * 1.3, -3.7 - (index * 7 % 5) * 0.13, z * 1.12),
			0.16,
			0.12,
			if index % 6 == 0 then shade(GOLD, 0.6) else shade(silk, 0.7 + (index % 2) * 0.35),
			4,
			cloth
		)
	end
	-- จีบหน้านางกับเข็มขัดทอง
	for index = -1, 1 do
		limb(
			rig,
			"Hips",
			V3(index * 0.17, 0.1, -0.78),
			V3(index * 0.24, -3.7, -1.2),
			0.1,
			0.12,
			shade(GOLD, 0.85 + index * 0.12),
			4,
			metal
		)
	end
	add(rig, "Hips", "Ellipsoid", V3(1.95, 0.42, 1.6), GOLD, CF(0, 0.35, 0), metal)
	add(rig, "Hips", "Ellipsoid", V3(0.6, 0.6, 0.3), shade(GOLD, 1.2), CF(0, 0.35, -0.82), metal)
	add(rig, "Hips", "Ball", Vector3.one * 0.2, rgb(255, 30, 40), CF(0, 0.35, -0.98), { neon = true })

	-- ลำตัว สไบเขียว กรองคอทอง
	add(rig, "Chest", "Ellipsoid", V3(1.45, 1.9, 1.1), silk, CF(0, 0, 0), cloth)
	add(rig, "Chest", "Ellipsoid", V3(1.8, 1.7, 1.2), silk, CF(0, 0.85, 0), cloth)
	limb(rig, "Chest", V3(0.75, 1.5, -0.25), V3(-0.6, -0.5, -0.5), 0.24, 0.24, green, 5, cloth)
	limb(rig, "Chest", V3(0.75, 1.5, 0.3), V3(0.95, -3.2, 1.1), 0.26, 0.12, green, 6, cloth)
	for index = 0, 12 do
		local angle = index / 13 * math.pi * 2
		add(
			rig,
			"Chest",
			"Ellipsoid",
			V3(0.34, 0.5, 0.16),
			shade(GOLD, 0.85 + (index % 2) * 0.3),
			CF(sin(angle) * 0.66, 1.42, -cos(angle) * 0.5) * ANGLES(0, -angle, 0) * ANGLES(0.5, 0, 0),
			metal
		)
	end
	-- คอหักเอียง
	limb(rig, "Neck", V3(0, -0.25, 0), V3(0, 0.75, -0.05), 0.3, 0.27, shade(skin, 0.9), 2)
	add(rig, "Neck", "Ellipsoid", V3(0.62, 0.16, 0.6), rgb(84, 26, 44), CF(0, 0.3, 0))

	face(rig, {
		skin = skin,
		eye = rgb(255, 255, 240),
		eyeSize = 0.13,
		scale = 0.82,
		teeth = 1.1,
		gaunt = 0.55,
		veins = rgb(70, 60, 92),
		bleeding = true,
	})
	hair(rig, 0.82, 4.6, 15, 4)

	-- ชฎา: วงกระบัง ชั้นลดหลั่น ยอดแหลม กรรเจียก
	for index = -4, 4 do
		local angle = index * 0.32
		add(
			rig,
			"Head",
			"Ellipsoid",
			V3(0.3, 0.75 - math.abs(index) * 0.05, 0.12),
			shade(GOLD, 0.9 + (index % 2) * 0.25),
			CF(sin(angle) * 0.84, 0.98, 0.12 - cos(angle) * 0.9) * ANGLES(0, -angle, 0) * ANGLES(0.12, 0, 0),
			metal
		)
	end
	local y = 1.05
	for index, width in { 1.75, 1.6, 1.35, 1.1, 0.86, 0.64, 0.46, 0.32 } do
		add(
			rig,
			"Head",
			"Ellipsoid",
			V3(width, 0.42, width),
			shade(GOLD, 0.8 + (index % 2) * 0.3),
			CF(0, y, 0.2),
			metal
		)
		y += 0.24
	end
	limb(rig, "Head", V3(0, y - 0.1, 0.2), V3(0, y + 1.5, 0.3), 0.13, 0.02, GOLD, 4, metal)
	for _, side in { -1, 1 } do
		limb(rig, "Head", V3(side * 0.86, 0.1, -0.1), V3(side * 1.2, 1.25, 0.1), 0.2, 0.03, GOLD, 3, metal)
		add(
			rig,
			"Head",
			"Ball",
			Vector3.one * 0.13,
			rgb(255, 30, 40),
			CF(side * 0.9, 0.25, -0.28),
			{ neon = true }
		)
		limb(
			rig,
			"Head",
			V3(side * 0.85, -0.25, 0),
			V3(side * 0.9, -1.1, 0),
			0.05,
			0.09,
			rgb(226, 220, 200),
			3
		)

		local name = if side < 0 then "L" else "R"
		-- อินทรธนู
		limb(rig, "Chest", V3(side * 0.75, 1.35, 0), V3(side * 1.4, 1.75, 0), 0.26, 0.04, GOLD, 3, metal)
		bone(rig, `Arm{name}`, "Chest", CF(side * 0.88, 1.2, 0))
		add(rig, `Arm{name}`, "Ellipsoid", V3(0.55, 0.6, 0.55), skin, CF(0, 0, 0))
		limb(rig, `Arm{name}`, V3(0, 0, 0), V3(0, -1.65, 0), 0.23, 0.18, skin, 3)
		add(rig, `Arm{name}`, "Ellipsoid", V3(0.56, 0.24, 0.56), GOLD, CF(0, -0.75, 0), metal)
		bone(rig, `Fore{name}`, `Arm{name}`, CF(0, -1.65, 0))
		limb(rig, `Fore{name}`, V3(0, 0, 0), V3(0, -1.5, 0), 0.18, 0.13, skin, 3)
		for ring = 0, 2 do
			add(
				rig,
				`Fore{name}`,
				"Ellipsoid",
				V3(0.4, 0.13, 0.4),
				shade(GOLD, 0.85 + ring * 0.15),
				CF(0, -1.12 - ring * 0.14, 0),
				metal
			)
		end
		bone(rig, `Hand{name}`, `Fore{name}`, CF(0, -1.5, 0))
		hand(rig, `Hand{name}`, side, 0.75, skin, GOLD, 1.0, -0.8) -- เล็บฟ้อนยาวงอนไปหลังมือ
	end
	-- แสงเย็นส่องหน้าจากด้านล่าง
	add(rig, "Chest", "Ball", Vector3.one * 0.1, rgb(150, 190, 255), CF(0, 1.3, -1.9), {
		neon = true,
		light = 9,
		hidden = true,
		smoke = rgb(120, 140, 190),
	})

	rig.pose = function(time, chasing)
		local twitch = if sin(time * 1.9) > 0.93 then sin(time * 46) * 0.16 else 0
		local pose: Pose = {
			HairL = ANGLES(0.05, 0, -0.03 + sin(time * 1.2) * 0.04),
			HairR = ANGLES(0.05, 0, 0.03 + sin(time * 1.2 + 1) * 0.04),
			HairB = ANGLES((if chasing then 0.45 else 0.08) + sin(time * 1.4) * 0.05, 0, 0),
		}
		if chasing then
			-- พุ่งใส่ มือคว้า ปากอ้า หัวสั่น
			pose.Hips = CF(0, 0.3, 0) * ANGLES(-0.28, 0, sin(time * 5) * 0.06)
			pose.Chest = ANGLES(-0.25, sin(time * 5) * 0.12, 0)
			pose.Neck = ANGLES(0.2, 0, 0.35)
			pose.Head = ANGLES(0.2 + sin(time * 21) * 0.06, sin(time * 17) * 0.12, 0.3)
			pose.Jaw = ANGLES(-0.62, 0, 0)
			for _, side in { -1, 1 } do
				local name = if side < 0 then "L" else "R"
				pose[`Arm{name}`] = ANGLES(1.75 + sin(time * 6 + side) * 0.15, 0, side * 0.15)
				pose[`Fore{name}`] = ANGLES(0.25 + sin(time * 7 + side) * 0.2, 0, 0)
				pose[`Hand{name}`] = ANGLES(0.3, 0, 0)
			end
			return pose
		end
		-- ตั้งวงรำ: แขนกาง ศอกงอ มือตั้งขึ้น
		local sway = sin(time * 0.8)
		pose.Hips = CF(sway * 0.18, math.abs(sway) * -0.12, 0) * ANGLES(0, sway * 0.22, sway * 0.07)
		pose.Chest = ANGLES(0, sway * 0.12, -sway * 0.13)
		pose.Neck = ANGLES(0, 0, 0.3)
		pose.Head = ANGLES(0.05, twitch, 0.32 + sway * 0.12 + twitch)
		pose.Jaw = ANGLES(-0.1 - math.max(sin(time * 0.5), 0) * 0.12, 0, 0)
		for _, side in { -1, 1 } do
			local name = if side < 0 then "L" else "R"
			local lift = sin(time * 0.8 + side * 1.1) * 0.35
			pose[`Arm{name}`] = ANGLES(0.35, 0, side * (1.35 + lift))
			pose[`Fore{name}`] = ANGLES(0.15, 0, side * (1.25 - lift * 0.7))
			pose[`Hand{name}`] = ANGLES(0, side * 0.6, side * (-0.75 + sin(time * 1.6 + side) * 0.3))
		end
		return pose
	end
	return rig
end

local builders: { [Types.GhostKind]: () -> Rig } = {
	Krasue = krasue,
	Pret = pret,
	NangRam = nangRam,
}

return builders
