--!strict
-- รูปร่างผีแต่ละชนิด: รายการชิ้นส่วน + ฟังก์ชันขยับตามเวลา (จุดอ้างอิง = พื้นใต้ตัวผี หันหน้าไปทาง -Z)
local Types = require(game:GetService("ReplicatedStorage").Shared.Types)

export type Piece = {
	size: Vector3,
	color: Color3,
	offset: CFrame,
	shape: Enum.PartType?,
	neon: boolean?,
	transparency: number?,
	light: number?, -- ระยะแสง
	sway: ((time: number) -> CFrame)?,
}

local BALL = Enum.PartType.Ball
local PALE = Color3.fromRGB(206, 214, 196)
local HAIR = Color3.fromRGB(18, 14, 18)
local BLOOD = Color3.fromRGB(196, 28, 34)
local EYES = Color3.fromRGB(255, 70, 40)
local GOLD = Color3.fromRGB(232, 184, 74)
local SILK = Color3.fromRGB(150, 24, 60)

local function eyes(pieces: { Piece }, height: number, forward: number, gap: number, size: number)
	for _, side in { -1, 1 } do
		table.insert(pieces, {
			size = Vector3.one * size,
			color = EYES,
			offset = CFrame.new(side * gap, height, -forward),
			shape = BALL,
			neon = true,
		})
	end
end

-- กระสือ: หัวลอย + ไส้เรืองแสงแกว่ง
local function krasue(): { Piece }
	local pieces: { Piece } = {
		{ size = Vector3.one * 2.4, color = PALE, offset = CFrame.new(0, 0, 0), shape = BALL },
		{ size = Vector3.one * 2.8, color = HAIR, offset = CFrame.new(0, 0.35, 0.5), shape = BALL },
		{ size = Vector3.new(2.6, 3.6, 0.7), color = HAIR, offset = CFrame.new(0, -1.3, 1.1) },
		{ size = Vector3.new(0.9, 0.25, 0.3), color = BLOOD, offset = CFrame.new(0, -0.55, -1.05) },
	}
	eyes(pieces, 0.1, 1.05, 0.45, 0.4)
	for index = 1, 7 do
		local size = 1.3 - index * 0.12
		table.insert(pieces, {
			size = Vector3.one * size,
			color = if index % 2 == 0 then Color3.fromRGB(255, 96, 60) else BLOOD,
			offset = CFrame.new(0, -0.8 - index * 0.65, 0.2),
			shape = BALL,
			neon = true,
			light = if index == 3 then 20 else nil,
			sway = function(time)
				return CFrame.new(math.sin(time * 3 - index * 0.7) * index * 0.13, 0, index * 0.12)
			end,
		})
	end
	return pieces
end

-- เปรต: สูงเท่าต้นตาล แขนยาวถึงพื้น ปากเท่ารูเข็ม
local function pret(): { Piece }
	local skin = Color3.fromRGB(74, 70, 66)
	local pieces: { Piece } = {
		{ size = Vector3.new(2.6, 8, 1.8), color = skin, offset = CFrame.new(0, 17, 0) },
		{ size = Vector3.new(1, 3, 1), color = skin, offset = CFrame.new(0, 22, 0) },
		{ size = Vector3.one * 3, color = skin, offset = CFrame.new(0, 24.4, 0), shape = BALL },
		{ size = Vector3.new(3, 2, 2.8), color = HAIR, offset = CFrame.new(0, 25.4, 0.5) },
		{
			size = Vector3.one * 0.25,
			color = BLOOD,
			offset = CFrame.new(0, 23.7, -1.4),
			shape = BALL,
			neon = true,
		},
	}
	eyes(pieces, 24.7, 1.3, 0.6, 0.55)
	for index = 0, 3 do
		table.insert(pieces, {
			size = Vector3.new(2.9, 0.2, 2),
			color = PALE,
			offset = CFrame.new(0, 15.5 + index * 1.3, 0),
		})
	end
	for _, side in { -1, 1 } do
		table.insert(pieces, {
			size = Vector3.new(0.9, 14, 0.9),
			color = skin,
			offset = CFrame.new(side * 0.9, 20, 0),
			sway = function(time)
				return CFrame.new(side * 1.2, 0, 0)
					* CFrame.Angles(math.sin(time * 1.6) * side * 0.25, 0, 0)
					* CFrame.new(0, -7, 0)
			end,
		})
		table.insert(pieces, {
			size = Vector3.new(1, 13.5, 1),
			color = skin,
			offset = CFrame.new(side * 0.8, 13.5, 0),
			sway = function(time)
				return CFrame.Angles(math.sin(time * 1.6) * -side * 0.3, 0, 0) * CFrame.new(0, -6.7, 0)
			end,
		})
	end
	return pieces
end

-- นางรำ: ชฎาทอง สไบแดง แขนตั้งวงรำช้า ๆ
local function nangRam(): { Piece }
	local pieces: { Piece } = {
		{ size = Vector3.new(2.4, 3.4, 2), color = SILK, offset = CFrame.new(0, 1.8, 0) },
		{ size = Vector3.new(2.5, 0.4, 2.1), color = GOLD, offset = CFrame.new(0, 0.5, 0) },
		{ size = Vector3.new(2.5, 0.5, 2.1), color = GOLD, offset = CFrame.new(0, 3.5, 0) },
		{ size = Vector3.new(1.9, 2.2, 1.1), color = SILK, offset = CFrame.new(0, 4.8, 0) },
		{ size = Vector3.new(2.3, 0.4, 1.3), color = GOLD, offset = CFrame.new(0, 5.9, 0) },
		{ size = Vector3.one * 1.5, color = PALE, offset = CFrame.new(0, 6.9, 0), shape = BALL },
		{ size = Vector3.new(1.4, 3.4, 0.5), color = HAIR, offset = CFrame.new(0, 5.8, 0.75) },
		{ size = Vector3.new(0.5, 0.15, 0.2), color = BLOOD, offset = CFrame.new(0, 6.5, -0.7) },
	}
	eyes(pieces, 7, 0.62, 0.3, 0.28)
	for index, width in { 1.7, 1.3, 0.9, 0.5, 0.25 } do
		table.insert(pieces, {
			size = Vector3.new(width, 0.55, width),
			color = GOLD,
			offset = CFrame.new(0, 7.3 + index * 0.5, 0),
			neon = index == 5,
			light = if index == 5 then 14 else nil,
		})
	end
	for _, side in { -1, 1 } do
		local function arm(time: number): CFrame
			return CFrame.Angles(0, 0, side * (0.25 + math.sin(time * 1.3 + side) * 0.35))
		end
		table.insert(pieces, {
			size = Vector3.new(2.2, 0.5, 0.5),
			color = PALE,
			offset = CFrame.new(side * 0.9, 5.6, 0),
			sway = function(time)
				return arm(time) * CFrame.new(side * 1.1, 0, 0)
			end,
		})
		table.insert(pieces, {
			size = Vector3.new(0.45, 1.9, 0.45),
			color = PALE,
			offset = CFrame.new(side * 0.9, 5.6, 0),
			sway = function(time)
				return arm(time) * CFrame.new(side * 2.1, 0.8, 0)
			end,
		})
		table.insert(pieces, {
			size = Vector3.new(0.9, 0.25, 0.4),
			color = GOLD,
			offset = CFrame.new(side * 0.9, 5.6, 0),
			sway = function(time)
				return arm(time)
					* CFrame.new(side * 2.4, 1.8, 0)
					* CFrame.Angles(0, 0, side * math.sin(time * 2.6) * 0.5)
			end,
		})
	end
	return pieces
end

local builders: { [Types.GhostKind]: () -> { Piece } } = {
	Krasue = krasue,
	Pret = pret,
	NangRam = nangRam,
}

return builders
