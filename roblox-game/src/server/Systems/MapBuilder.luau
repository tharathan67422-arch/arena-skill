--!strict
-- สร้างหมู่บ้านทั้งหมดด้วยโค้ด (วัดอยู่ที่จุด 0,0,0 พื้นอยู่ที่ Y = 0)
local Lighting = game:GetService("Lighting")
local ReplicatedStorage = game:GetService("ReplicatedStorage")

local Config = require(ReplicatedStorage.Shared.Config)

local MapBuilder = {}

export type BuiltMap = { talismanPoints: { Vector3 } }

local HALF = Config.Map.halfSize
local WOOD = Color3.fromRGB(104, 70, 44)
local DARK_WOOD = Color3.fromRGB(72, 47, 31)
local ROOF = Color3.fromRGB(122, 52, 36)
local GOLD = Color3.fromRGB(226, 176, 62)
local STONE = Color3.fromRGB(150, 146, 138)

type Look = {
	color: Color3,
	material: Enum.Material?,
	shape: Enum.PartType?,
	transparency: number?,
	ghostly: boolean?, -- เดินทะลุได้
}

local function finish(part: BasePart, cframe: CFrame, size: Vector3, look: Look, parent: Instance)
	part.Anchored = true
	part.TopSurface = Enum.SurfaceType.Smooth
	part.BottomSurface = Enum.SurfaceType.Smooth
	part.Size = size
	part.CFrame = cframe
	part.Color = look.color
	part.Material = look.material or Enum.Material.SmoothPlastic
	part.Transparency = look.transparency or 0
	part.CanCollide = not look.ghostly
	part.Parent = parent
end

local function block(parent: Instance, cframe: CFrame, size: Vector3, look: Look): Part
	local part = Instance.new("Part")
	if look.shape then
		part.Shape = look.shape
	end
	finish(part, cframe, size, look, parent)
	return part
end

-- ก้อนทรงรี (ใบไม้ ผ้า หิน) ใช้ SpecialMesh เพราะ Ball ยืดไม่ได้
local function blob(parent: Instance, cframe: CFrame, size: Vector3, look: Look): Part
	local part = block(parent, cframe, size, look)
	local mesh = Instance.new("SpecialMesh")
	mesh.MeshType = Enum.MeshType.Sphere
	mesh.Parent = part
	return part
end

-- แท่งกลมจาก a ไป b
local function rod(parent: Instance, a: Vector3, b: Vector3, width: number, look: Look): Part
	local direction = b - a
	local up = if math.abs(direction.Unit.Y) > 0.95 then Vector3.new(1, 0, 0) else Vector3.new(0, 1, 0)
	look.shape = Enum.PartType.Cylinder
	return block(
		parent,
		CFrame.lookAt(a:Lerp(b, 0.5), b, up) * CFrame.Angles(0, math.pi / 2, 0),
		Vector3.new(direction.Magnitude, width, width),
		look
	)
end

-- เสากลมแนวตั้ง
local function pole(parent: Instance, base: CFrame, height: number, width: number, look: Look): Part
	look.shape = Enum.PartType.Cylinder
	return block(
		parent,
		base * CFrame.new(0, height / 2, 0) * CFrame.Angles(0, 0, math.pi / 2),
		Vector3.new(height, width, width),
		look
	)
end

-- หลังคาจั่ว สันหลังคาขนานแกน X, base = กลางขอบล่าง
local function gable(
	parent: Instance,
	base: CFrame,
	length: number,
	width: number,
	height: number,
	look: Look
)
	for _, turn in { 0, math.pi } do
		local wedge = Instance.new("WedgePart")
		finish(
			wedge,
			base * CFrame.Angles(0, turn, 0) * CFrame.new(0, height / 2, -width / 4),
			Vector3.new(length, height, width / 2),
			look,
			parent
		)
	end
end

local function glow(part: Instance, range: number, brightness: number, color: Color3)
	local light = Instance.new("PointLight")
	light.Range = range
	light.Brightness = brightness
	light.Color = color
	light.Shadows = true
	light.Parent = part
end

local function folderIn(parent: Instance, name: string): Folder
	local folder = Instance.new("Folder")
	folder.Name = name
	folder.Parent = parent
	return folder
end

local FLAME = Color3.fromRGB(255, 164, 72)

local function flicker(part: Instance, size: number)
	local fire = Instance.new("ParticleEmitter")
	fire.Texture = "rbxasset://textures/particles/fire_main.dds"
	fire.Color = ColorSequence.new(Color3.fromRGB(255, 190, 90), Color3.fromRGB(220, 60, 20))
	fire.LightEmission = 0.9
	fire.Size = NumberSequence.new(size, 0)
	fire.Transparency = NumberSequence.new(0.2, 1)
	fire.Lifetime = NumberRange.new(0.4, 0.8)
	fire.Speed = NumberRange.new(2, 3.5)
	fire.Rate = 14
	fire.Parent = part
end

local function torch(parent: Instance, x: number, z: number)
	local base = Vector3.new(x, 0, z)
	rod(parent, base, base + Vector3.new(0, 7, 0), 0.5, { color = DARK_WOOD, material = Enum.Material.Wood })
	for index = 0, 2 do
		local angle = index * math.pi * 2 / 3
		local out = Vector3.new(math.cos(angle), 0, math.sin(angle))
		rod(
			parent,
			base + out * 1.6,
			base + Vector3.new(0, 3.4, 0),
			0.3,
			{ color = DARK_WOOD, material = Enum.Material.Wood }
		)
	end
	pole(
		parent,
		CFrame.new(x, 6.7, z),
		0.7,
		1.3,
		{ color = Color3.fromRGB(52, 48, 46), material = Enum.Material.Metal }
	)
	local flame = block(parent, CFrame.new(x, 7.9, z), Vector3.new(0.9, 0.9, 0.9), {
		color = FLAME,
		material = Enum.Material.Neon,
		shape = Enum.PartType.Ball,
		ghostly = true,
	})
	flame.CastShadow = false
	flicker(flame, 1.8)
	glow(flame, 30, 2, FLAME)
end

local function buildGround(parent: Instance)
	-- พื้นหลักเป็น Terrain เพื่อให้มีหญ้าและรับเงาสวย ขนาดลงตัวกับช่อง 4 studs ผิวจึงอยู่ที่ Y = 0
	local terrain = workspace.Terrain
	local span = math.ceil((HALF * 2 + 40) / 8) * 8
	terrain:FillBlock(CFrame.new(0, -6, 0), Vector3.new(span, 12, span), Enum.Material.Grass)
	terrain:FillBlock(CFrame.new(0, -2, 0), Vector3.new(16, 4, HALF * 2), Enum.Material.Ground)
	terrain:FillBlock(CFrame.new(0, -2, 0), Vector3.new(HALF * 2, 4, 16), Enum.Material.Ground)
	terrain.WaterColor = Color3.fromRGB(18, 34, 38)
	terrain.WaterReflectance = 1
	terrain.WaterTransparency = 0.55
	terrain.WaterWaveSize = 0.05
	terrain.WaterWaveSpeed = 4
	-- พื้นสำรองกันตกโลก
	block(parent, CFrame.new(0, -14, 0), Vector3.new(span, 4, span), { color = Color3.fromRGB(60, 50, 40) })
	-- กำแพงล่องหน + รั้วไผ่รอบหมู่บ้าน
	for index = 0, 3 do
		local side = CFrame.Angles(0, index * math.pi / 2, 0)
		block(parent, side * CFrame.new(0, 40, HALF + 2), Vector3.new(HALF * 2 + 8, 80, 2), {
			color = STONE,
			transparency = 1,
		})
		for _, y in { 2, 4.5 } do
			block(parent, side * CFrame.new(0, y, HALF), Vector3.new(HALF * 2, 0.5, 0.5), {
				color = Color3.fromRGB(150, 130, 78),
				material = Enum.Material.Wood,
			})
		end
		for offset = -HALF, HALF, 14 do
			block(parent, side * CFrame.new(offset, 3, HALF), Vector3.new(0.8, 6, 0.8), {
				color = Color3.fromRGB(140, 120, 70),
				material = Enum.Material.Wood,
			})
		end
	end
end

local function buildTemple(parent: Instance)
	for tier = 0, 2 do
		block(parent, CFrame.new(0, tier + 0.5, 0), Vector3.new(46 - tier * 3, 1, 38 - tier * 3), {
			color = if tier == 2 then Color3.fromRGB(196, 186, 168) else STONE,
			material = Enum.Material.Slate,
		})
	end
	for _, x in { -17, -6, 6, 17 } do
		for _, z in { -13, 13 } do
			pole(parent, CFrame.new(x, 3, z), 14, 2, { color = Color3.fromRGB(150, 38, 34) })
			pole(parent, CFrame.new(x, 3, z), 1.5, 2.8, { color = GOLD, material = Enum.Material.Metal })
			pole(parent, CFrame.new(x, 15.5, z), 1.5, 2.8, { color = GOLD, material = Enum.Material.Metal })
		end
	end
	-- หลังคาซ้อนชั้น
	block(
		parent,
		CFrame.new(0, 17.5, 0),
		Vector3.new(44, 1, 34),
		{ color = GOLD, material = Enum.Material.Metal }
	)
	for tier = 0, 2 do
		local length = 44 - tier * 11
		gable(parent, CFrame.new(0, 18 + tier * 3.2, 0), length, 36 - tier * 7, 12 - tier * 0.5, {
			color = if tier % 2 == 0 then Color3.fromRGB(168, 62, 34) else Color3.fromRGB(38, 92, 62),
			material = Enum.Material.Slate,
		})
		for _, side in { -1, 1 } do
			-- ช่อฟ้า
			block(
				parent,
				CFrame.new(side * length / 2, 31.5 + tier * 2.7, 0) * CFrame.Angles(0, 0, -side * 0.4),
				Vector3.new(0.8, 5, 0.8),
				{ color = GOLD, material = Enum.Material.Metal }
			)
		end
	end
	-- โคมแขวน ทอดเงาเสาลงพื้นวัด
	for _, x in { -11.5, 11.5 } do
		for _, z in { -13, 13 } do
			rod(
				parent,
				Vector3.new(x, 17, z),
				Vector3.new(x, 13.6, z),
				0.12,
				{ color = DARK_WOOD, ghostly = true }
			)
			local lantern = blob(parent, CFrame.new(x, 12.6, z), Vector3.new(1.8, 2.2, 1.8), {
				color = Color3.fromRGB(255, 120, 60),
				material = Enum.Material.Neon,
				ghostly = true,
			})
			lantern.CastShadow = false
			glow(lantern, 26, 1.4, FLAME)
		end
	end
	-- ราวบันไดนาคสองข้างทางขึ้น
	for _, front in { -1, 1 } do
		for _, side in { -1, 1 } do
			local x = side * 5
			rod(parent, Vector3.new(x, 3.4, front * 15), Vector3.new(x, 0.7, front * 21), 1.2, {
				color = Color3.fromRGB(38, 92, 62),
			})
			rod(parent, Vector3.new(x, 0.7, front * 21), Vector3.new(x, 3.8, front * 22.4), 1.1, {
				color = Color3.fromRGB(38, 92, 62),
			})
			blob(
				parent,
				CFrame.new(x, 4.2, front * 22.9),
				Vector3.new(1.5, 1.5, 2.4),
				{ color = GOLD, material = Enum.Material.Metal }
			)
			rod(parent, Vector3.new(x, 4.6, front * 22.5), Vector3.new(x, 6.8, front * 21.9), 0.4, {
				color = GOLD,
				material = Enum.Material.Metal,
			})
		end
	end
	-- แท่นถวายผ้ายันต์
	for tier = 0, 2 do
		block(parent, CFrame.new(0, 3.4 + tier * 0.8, 0), Vector3.new(8 - tier * 2, 0.8, 8 - tier * 2), {
			color = if tier == 1 then Color3.fromRGB(150, 38, 34) else GOLD,
			material = Enum.Material.Metal,
		})
	end
	local orb = block(parent, CFrame.new(0, 8, 0), Vector3.new(2.4, 2.4, 2.4), {
		color = Color3.fromRGB(255, 220, 120),
		material = Enum.Material.Neon,
		shape = Enum.PartType.Ball,
		ghostly = true,
	})
	orb.Name = "AltarOrb"
	orb.CastShadow = false
	glow(orb, 45, 1.8, Color3.fromRGB(255, 206, 120))
	-- ลำแสงบอกทางกลับวัด
	local beam = pole(parent, CFrame.new(0, 40, 0), 220, 3, {
		color = Color3.fromRGB(255, 214, 120),
		material = Enum.Material.Neon,
		transparency = 0.75,
		ghostly = true,
	})
	beam.CastShadow = false

	for _, x in { -12, 12 } do
		for _, z in { -7, 7 } do
			local spawnLocation = Instance.new("SpawnLocation")
			finish(
				spawnLocation,
				CFrame.new(x, 3.05, z),
				Vector3.new(5, 0.1, 5),
				{ color = GOLD, transparency = 1 },
				parent
			)
			spawnLocation.Neutral = true
			spawnLocation.Duration = 0
		end
	end
	-- เทียนล้อมเขตปลอดภัย
	for index = 0, 31 do
		local angle = index / 32 * math.pi * 2
		local x, z = math.cos(angle) * Config.Map.safeRadius, math.sin(angle) * Config.Map.safeRadius
		pole(parent, CFrame.new(x, 0, z), 1.6, 0.6, { color = Color3.fromRGB(240, 226, 190), ghostly = true })
		local flame = block(parent, CFrame.new(x, 2, z), Vector3.new(0.6, 0.6, 0.6), {
			color = FLAME,
			material = Enum.Material.Neon,
			shape = Enum.PartType.Ball,
			ghostly = true,
		})
		if index % 4 == 0 then
			glow(flame, 16, 1, FLAME)
		end
	end
end

-- บ้านใต้ถุนสูง หันหน้า (แกน -Z) ตาม at, คืนจุดบนพื้นบ้าน
local function buildHouse(parent: Instance, at: CFrame, lit: boolean): Vector3
	local model = Instance.new("Model")
	model.Name = "House"
	local wood: Look = { color = WOOD, material = Enum.Material.WoodPlanks }
	for _, x in { -9, 0, 9 } do
		for _, z in { -6, 6 } do
			block(model, at * CFrame.new(x, 3.5, z), Vector3.new(1.2, 9, 1.2), {
				color = DARK_WOOD,
				material = Enum.Material.Wood,
			})
		end
	end
	block(model, at * CFrame.new(0, 8.4, -1.5), Vector3.new(21, 0.8, 18), wood)
	-- ผนัง: หลัง ข้าง และหน้าเว้นประตูกว้าง 6
	block(model, at * CFrame.new(0, 13.3, 7), Vector3.new(20, 9, 0.6), wood)
	for _, side in { -1, 1 } do
		block(model, at * CFrame.new(side * 10, 13.3, 1), Vector3.new(0.6, 9, 12.6), wood)
		block(model, at * CFrame.new(side * 6.5, 13.3, -5), Vector3.new(7, 9, 0.6), wood)
	end
	block(model, at * CFrame.new(0, 17, -5), Vector3.new(6, 1.6, 0.6), wood)
	gable(model, at * CFrame.new(0, 17.8, 0), 25, 23, 8, { color = ROOF, material = Enum.Material.Slate })
	-- บันได 8 ขั้น ขั้นละ 1.1
	for index = 1, 8 do
		block(
			model,
			at * CFrame.new(0, index * 1.1 - 0.55, -10.5 - (8 - index) * 1.6 - 0.8),
			Vector3.new(6, 1.1, 1.6),
			wood
		)
	end
	-- ร่องไม้ฝา คานใต้ถุน และราวระเบียง ให้เงาตกเป็นริ้ว
	for index = -4, 4 do
		block(
			model,
			at * CFrame.new(index * 2.3, 13.3, 7.4),
			Vector3.new(0.3, 9, 0.3),
			{ color = DARK_WOOD, material = Enum.Material.Wood }
		)
		for _, side in { -1, 1 } do
			block(model, at * CFrame.new(side * 10.4, 13.3, 1 + index * 1.45), Vector3.new(0.3, 9, 0.3), {
				color = DARK_WOOD,
				material = Enum.Material.Wood,
			})
		end
	end
	for _, z in { -6, 6 } do
		block(
			model,
			at * CFrame.new(0, 7.6, z),
			Vector3.new(20, 0.8, 0.8),
			{ color = DARK_WOOD, material = Enum.Material.Wood }
		)
	end
	for _, side in { -1, 1 } do
		block(
			model,
			at * CFrame.new(side * 6.8, 11.4, -10.2),
			Vector3.new(7, 0.4, 0.4),
			{ color = DARK_WOOD, material = Enum.Material.Wood }
		)
		for index = 0, 4 do
			block(
				model,
				at * CFrame.new(side * (3.6 + index * 1.6), 10.1, -10.2),
				Vector3.new(0.3, 2.6, 0.3),
				{
					color = DARK_WOOD,
					material = Enum.Material.Wood,
				}
			)
		end
		-- กาแล ไขว้บนจั่ว
		block(
			model,
			at * CFrame.new(side * 12.4, 26, 0) * CFrame.Angles(0.5, 0, 0),
			Vector3.new(0.4, 5, 0.6),
			{ color = DARK_WOOD, material = Enum.Material.Wood }
		)
		block(
			model,
			at * CFrame.new(side * 12.4, 26, 0) * CFrame.Angles(-0.5, 0, 0),
			Vector3.new(0.4, 5, 0.6),
			{ color = DARK_WOOD, material = Enum.Material.Wood }
		)
	end
	-- โอ่งน้ำใต้ถุน
	blob(
		model,
		at * CFrame.new(-6, 1.6, 2),
		Vector3.new(3, 3.4, 3),
		{ color = Color3.fromRGB(96, 58, 40), material = Enum.Material.Slate }
	)
	if lit then
		rod(
			model,
			(at * CFrame.new(5, 18, -7.5)).Position,
			(at * CFrame.new(5, 15.6, -7.5)).Position,
			0.12,
			{ color = DARK_WOOD, ghostly = true }
		)
		local lantern = blob(model, at * CFrame.new(5, 14.8, -7.5), Vector3.new(1.4, 1.8, 1.4), {
			color = FLAME,
			material = Enum.Material.Neon,
			ghostly = true,
		})
		lantern.CastShadow = false
		glow(lantern, 30, 1.8, FLAME)
		-- แสงแดงริบหรี่ในบ้าน ลอดประตูออกมา
		local ember = block(model, at * CFrame.new(-6, 9.4, 4.5), Vector3.new(0.5, 0.8, 0.5), {
			color = Color3.fromRGB(255, 70, 40),
			material = Enum.Material.Neon,
			ghostly = true,
		})
		ember.CastShadow = false
		glow(ember, 18, 1.4, Color3.fromRGB(255, 70, 40))
	end
	model.Parent = parent
	return (at * CFrame.new(0, 8.8, 2)).Position
end

local function buildTree(parent: Instance, random: Random, x: number, z: number)
	local height = random:NextNumber(13, 21)
	local base = Vector3.new(x, -0.5, z)
	local bark: Look = { color = DARK_WOOD, material = Enum.Material.Wood }
	local lean = Vector3.new(random:NextNumber(-2, 2), 0, random:NextNumber(-2, 2))
	local fork = base + Vector3.new(0, height * 0.55, 0) + lean * 0.4
	local top = base + Vector3.new(0, height, 0) + lean
	rod(parent, base, fork, 2, bark)
	rod(parent, fork - Vector3.new(0, 0.4, 0), top, 1.6, bark)
	local turn = random:NextNumber(0, 6)
	for index = 0, 3 do
		local angle = turn + index * math.pi / 2
		local out = Vector3.new(math.cos(angle), 0, math.sin(angle))
		rod(
			parent,
			base + Vector3.new(0, 2.2, 0),
			base + out * 2.8,
			0.9,
			{ color = DARK_WOOD, material = Enum.Material.Wood, ghostly = true }
		)
	end
	local dead = random:NextNumber() < 0.4
	for index = 0, 4 do
		local angle = turn + 0.5 + index * 1.26
		local out = Vector3.new(math.cos(angle), 0, math.sin(angle))
		local start = fork:Lerp(top, index / 5)
		local elbow = start + out * 3.4 + Vector3.new(0, 2.2, 0)
		local tip = elbow + out * 2.2 + Vector3.new(0, if index % 2 == 0 then 3.4 else 1, 0)
		local branch: Look = { color = DARK_WOOD, material = Enum.Material.Wood, ghostly = true }
		rod(parent, start, elbow, 0.75, branch)
		rod(parent, elbow, tip, 0.45, branch)
		if dead then
			-- กิ่งเล็กเหมือนนิ้วมือ
			local across = Vector3.new(-out.Z, 0, out.X)
			rod(parent, elbow, elbow + across * 2.4 + Vector3.new(0, 1.8, 0), 0.25, branch)
			rod(parent, tip, tip + across * -1.6 + Vector3.new(0, 1.4, 0), 0.2, branch)
		else
			local size = random:NextNumber(6, 8.5)
			blob(
				parent,
				CFrame.new(tip) * CFrame.Angles(0, angle, 0),
				Vector3.new(size, size * 0.6, size * 1.15),
				{
					color = Color3.fromRGB(30, random:NextInteger(50, 70), 32),
					material = Enum.Material.LeafyGrass,
					ghostly = true,
				}
			)
		end
	end
	if not dead then
		blob(parent, CFrame.new(top + Vector3.new(0, 1.5, 0)), Vector3.new(9, 6, 9), {
			color = Color3.fromRGB(34, 64, 34),
			material = Enum.Material.LeafyGrass,
			ghostly = true,
		})
	elseif random:NextNumber() < 0.5 then
		-- ผ้าสามสีผูกโคนต้น
		for index, color in
			{ Color3.fromRGB(190, 40, 60), Color3.fromRGB(220, 180, 60), Color3.fromRGB(50, 120, 90) }
		do
			pole(
				parent,
				CFrame.new(x + lean.X * 0.1, 3 + index * 0.5, z + lean.Z * 0.1),
				0.45,
				2.5,
				{ color = color, material = Enum.Material.Fabric }
			)
		end
	end
end

local function buildChedi(parent: Instance, x: number, z: number, scale: number)
	local look: Look = { color = Color3.fromRGB(176, 170, 156), material = Enum.Material.Concrete }
	local y = 0
	for index, width in { 6, 4.8, 3.6, 2.4, 1.4, 0.7 } do
		local height = (if index <= 3 then 1.2 else 2) * scale
		block(
			parent,
			CFrame.new(x, y + height / 2, z),
			Vector3.new(width * scale, height, width * scale),
			look
		)
		y += height
	end
end

local function buildSpiritHouse(parent: Instance, x: number, z: number)
	pole(parent, CFrame.new(x, 0, z), 5, 0.9, { color = STONE, material = Enum.Material.Concrete })
	block(parent, CFrame.new(x, 5.2, z), Vector3.new(4, 0.4, 4), { color = GOLD })
	block(parent, CFrame.new(x, 6.6, z), Vector3.new(2.4, 2.4, 2.4), { color = Color3.fromRGB(150, 38, 34) })
	gable(parent, CFrame.new(x, 7.8, z), 3.6, 3.8, 2.4, { color = GOLD })
	local candle = block(parent, CFrame.new(x, 5.8, z - 1.6), Vector3.new(0.4, 0.8, 0.4), {
		color = Color3.fromRGB(255, 70, 50),
		material = Enum.Material.Neon,
		ghostly = true,
	})
	glow(candle, 14, 1, Color3.fromRGB(255, 80, 60))
end

local function buildRiceField(parent: Instance, x: number, z: number)
	block(parent, CFrame.new(x, 0.05, z), Vector3.new(44, 0.3, 34), {
		color = Color3.fromRGB(70, 60, 44),
		material = Enum.Material.Mud,
	})
	for row = -4, 4 do
		block(parent, CFrame.new(x, 1.3, z + row * 3.6), Vector3.new(42, 2.4, 0.8), {
			color = Color3.fromRGB(158, 148, 70),
			material = Enum.Material.Grass,
			ghostly = true,
		})
	end
end

-- บึงน้ำตื้น น้ำสะท้อนแสงคบเพลิงกับพระจันทร์
local function buildPond(parent: Instance, random: Random, x: number, z: number)
	local cx, cz = math.floor(x / 4) * 4, math.floor(z / 4) * 4
	workspace.Terrain:FillCylinder(CFrame.new(cx, -2, cz), 4, 18, Enum.Material.Mud)
	workspace.Terrain:FillCylinder(CFrame.new(cx, -2, cz), 4, 14, Enum.Material.Water)
	for index = 1, 14 do
		local angle = index * 0.45
		local radius = random:NextNumber(14.5, 17)
		local at = Vector3.new(cx + math.cos(angle) * radius, -0.5, cz + math.sin(angle) * radius)
		rod(parent, at, at + Vector3.new(random:NextNumber(-0.6, 0.6), random:NextNumber(3, 5.5), 0), 0.18, {
			color = Color3.fromRGB(92, 102, 52),
			ghostly = true,
		})
	end
	for _ = 1, 6 do
		local angle, radius = random:NextNumber(0, 6.28), random:NextNumber(3, 11)
		blob(
			parent,
			CFrame.new(cx + math.cos(angle) * radius, 0.05, cz + math.sin(angle) * radius),
			Vector3.new(2.4, 0.16, 2.2),
			{
				color = Color3.fromRGB(44, 84, 46),
				ghostly = true,
			}
		)
	end
end

-- หมอกเรี่ยดิน
local function buildMist(parent: Instance, x: number, z: number)
	local source = block(parent, CFrame.new(x, 1, z), Vector3.new(50, 1, 50), {
		color = STONE,
		transparency = 1,
		ghostly = true,
	})
	source.CastShadow = false
	source.CanQuery = false
	local mist = Instance.new("ParticleEmitter")
	mist.Texture = "rbxasset://textures/particles/smoke_main.dds"
	mist.Color = ColorSequence.new(Color3.fromRGB(150, 165, 200))
	mist.Size = NumberSequence.new(10, 18)
	mist.Transparency = NumberSequence.new({
		NumberSequenceKeypoint.new(0, 1),
		NumberSequenceKeypoint.new(0.5, 0.9),
		NumberSequenceKeypoint.new(1, 1),
	})
	mist.Lifetime = NumberRange.new(8, 12)
	mist.Speed = NumberRange.new(0.2, 0.8)
	mist.SpreadAngle = Vector2.new(80, 80)
	mist.RotSpeed = NumberRange.new(-6, 6)
	mist.LightInfluence = 1
	mist.Rate = 2
	mist.Parent = source
end

local function setupAtmosphere()
	local atmosphere = Instance.new("Atmosphere")
	atmosphere.Density = 0.38
	atmosphere.Haze = 1.6
	atmosphere.Color = Color3.fromRGB(120, 126, 150)
	atmosphere.Decay = Color3.fromRGB(60, 58, 80)
	atmosphere.Parent = Lighting
	local bloom = Instance.new("BloomEffect")
	bloom.Intensity = 0.5
	bloom.Size = 20
	bloom.Threshold = 1.2
	bloom.Parent = Lighting
	local grading = Instance.new("ColorCorrectionEffect")
	grading.Contrast = 0.14
	grading.Saturation = -0.12
	grading.TintColor = Color3.fromRGB(232, 238, 255)
	grading.Parent = Lighting
end

function MapBuilder.build(parent: Instance): BuiltMap
	local random = Random.new(Config.Map.seed)
	local map = folderIn(parent, "Map")
	local talismanPoints: { Vector3 } = {}
	local occupied: { { x: number, z: number, radius: number } } = {}

	local function isFree(x: number, z: number, radius: number): boolean
		if math.abs(x) < 7 + radius or math.abs(z) < 7 + radius then
			return false -- ถนน
		end
		if math.sqrt(x * x + z * z) < Config.Map.safeRadius + 6 + radius then
			return false
		end
		for _, spot in occupied do
			if math.sqrt((x - spot.x) ^ 2 + (z - spot.z) ^ 2) < spot.radius + radius then
				return false
			end
		end
		return true
	end

	-- สุ่มหาที่ว่าง ลองจำกัดครั้งเพื่อไม่ให้ค้าง
	local function place(count: number, radius: number, builder: (x: number, z: number, index: number) -> ())
		local limit = HALF - 8 - radius
		for index = 1, count do
			for _ = 1, 60 do
				local x, z = random:NextNumber(-limit, limit), random:NextNumber(-limit, limit)
				if isFree(x, z, radius) then
					table.insert(occupied, { x = x, z = z, radius = radius })
					builder(x, z, index)
					break
				end
			end
		end
	end

	setupAtmosphere()
	buildGround(folderIn(map, "Ground"))
	buildTemple(folderIn(map, "Temple"))

	local torches = folderIn(map, "Torches")
	for distance = 62, HALF - 10, 34 do
		for _, sign in { -1, 1 } do
			torch(torches, 8, sign * distance)
			torch(torches, sign * distance, 8)
		end
	end

	local houses = folderIn(map, "Houses")
	place(12, 24, function(x, z, index)
		-- หันหน้าเข้าหาวัด
		local at = CFrame.lookAt(Vector3.new(x, 0, z), Vector3.zero)
		table.insert(talismanPoints, buildHouse(houses, at, index % 2 == 0))
	end)

	local scenery = folderIn(map, "Scenery")
	place(4, 28, function(x, z)
		buildRiceField(scenery, x, z)
	end)
	place(3, 20, function(x, z)
		buildPond(scenery, random, x, z)
	end)
	place(9, 6, function(x, z)
		buildChedi(scenery, x, z, random:NextNumber(0.8, 1.5))
	end)
	place(6, 4, function(x, z)
		buildSpiritHouse(scenery, x, z)
	end)
	place(Config.Map.freePoints, 5, function(x, z)
		table.insert(talismanPoints, Vector3.new(x, 0, z))
	end)
	place(70, 5, function(x, z)
		buildTree(scenery, random, x, z)
	end)

	local mist = folderIn(map, "Mist")
	for _, x in { -150, -75, 75, 150 } do
		for _, z in { -150, -75, 75, 150 } do
			buildMist(mist, x, z)
		end
	end

	return { talismanPoints = talismanPoints }
end

return MapBuilder
