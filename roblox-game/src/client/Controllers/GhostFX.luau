--!strict
-- วาดตัวผีตามจุดล่องหนที่เซิร์ฟเวอร์ขยับ + จอแดง/เสียงหัวใจเมื่อผีเข้าใกล้
local Players = game:GetService("Players")
local RunService = game:GetService("RunService")
local SoundService = game:GetService("SoundService")

local GhostModels = require(script.Parent.GhostModels)
local UI = require(script.Parent.UI)

type Visual = {
	root: BasePart,
	model: Model,
	parts: { BasePart },
	rig: GhostModels.Rig,
	cframe: CFrame,
	clock: number,
	stunned: boolean,
	visible: boolean,
	slot: number, -- กระจายงานไม่ให้ทุกตนขยับเฟรมเดียวกัน
}

-- ผีหนึ่งตนมี 200-400 ชิ้น ตนที่ไกลจึงขยับถี่น้อยลง และซ่อนเมื่อหมอกบังแล้ว
local HIDE_RANGE = 190
local FULL_RATE_RANGE = 60
local FAR_RANGE = 120
local DANGER_RANGE = 45
local STUN_COLOR = Color3.fromRGB(120, 200, 255)

local GhostFX = {}

local visuals: { [Instance]: Visual } = {}

local folder = Instance.new("Folder")
folder.Name = "GhostVisuals"

local function buildPart(piece: GhostModels.Piece): BasePart
	local part = Instance.new("Part")
	part.Anchored = true
	part.CanCollide = false
	part.CanTouch = false
	part.CanQuery = false
	-- ชิ้นเรืองแสงไม่บังแสงของตัวเอง ที่เหลือทอดเงาทั้งหมด
	part.CastShadow = not piece.neon
	part.TopSurface = Enum.SurfaceType.Smooth
	part.BottomSurface = Enum.SurfaceType.Smooth
	part.Size = piece.size
	part.Color = piece.color
	part.Material = if piece.neon then Enum.Material.Neon else piece.material or Enum.Material.SmoothPlastic
	part.Reflectance = piece.reflectance or 0
	part.Transparency = if piece.hidden then 1 else 0
	if piece.kind == "Ellipsoid" then
		local mesh = Instance.new("SpecialMesh")
		mesh.MeshType = Enum.MeshType.Sphere
		mesh.Parent = part
	elseif piece.kind == "Ball" then
		part.Shape = Enum.PartType.Ball
	elseif piece.kind == "Cylinder" then
		part.Shape = Enum.PartType.Cylinder
	end
	if piece.light then
		local light = Instance.new("PointLight")
		light.Range = piece.light
		light.Brightness = 2
		light.Color = piece.color
		light.Shadows = piece.lightShadows == true
		light.Parent = part
	end
	if piece.smoke then
		local smoke = Instance.new("ParticleEmitter")
		smoke.Texture = "rbxasset://textures/particles/smoke_main.dds"
		smoke.Color = ColorSequence.new(piece.smoke)
		smoke.Transparency = NumberSequence.new(0.9, 1)
		smoke.Size = NumberSequence.new(1.5, 4)
		smoke.Lifetime = NumberRange.new(1.5, 2.5)
		smoke.Rate = 6
		smoke.Speed = NumberRange.new(0.3, 1)
		smoke.SpreadAngle = Vector2.new(180, 180)
		smoke.LightInfluence = 0.4
		smoke.Parent = part
	end
	return part
end

local function attach(root: Instance)
	local kind = root:GetAttribute("Kind")
	local builder = if typeof(kind) == "string" then (GhostModels :: any)[kind] else nil
	if not builder or not root:IsA("BasePart") or visuals[root] then
		return
	end
	local rig: GhostModels.Rig = builder()
	local model = Instance.new("Model")
	model.Name = kind :: string
	local parts: { BasePart } = {}
	for index, piece in rig.pieces do
		local part = buildPart(piece)
		part.Parent = model
		parts[index] = part
	end
	model.Parent = folder
	visuals[root] = {
		root = root,
		model = model,
		parts = parts,
		rig = rig,
		cframe = root.CFrame,
		clock = math.random() * 10,
		stunned = false,
		visible = true,
		slot = math.random(0, 3),
	}
end

local function detach(root: Instance)
	local visual = visuals[root]
	if visual then
		visuals[root] = nil
		visual.model:Destroy()
	end
end

-- คำนวณกระดูกจากโคนไปปลาย แล้ววางชิ้นเนื้อตามกระดูกของมัน
local function animate(
	visual: Visual,
	base: CFrame,
	chasing: boolean,
	parts: { BasePart },
	cframes: { CFrame }
)
	local rig = visual.rig
	local pose = rig.pose(visual.clock, chasing)
	local world: { CFrame } = table.create(#rig.bones)
	for index, bone in rig.bones do
		local cframe = (if bone.parent == 0 then base else world[bone.parent]) * bone.rest
		local turn = pose[bone.name]
		world[index] = if turn then cframe * turn else cframe
	end
	for index, piece in rig.pieces do
		table.insert(parts, visual.parts[index])
		table.insert(cframes, world[piece.bone] * piece.offset)
	end
end

local function setStunned(visual: Visual, stunned: boolean)
	visual.stunned = stunned
	for index, part in visual.parts do
		part.Color = if stunned then STUN_COLOR else visual.rig.pieces[index].color
	end
end

local function buildVignette(): { Frame }
	local gui = UI.screen("Danger", 0)
	gui.IgnoreGuiInset = true
	local red = Color3.fromRGB(150, 0, 10)
	local edges: { { any } } = {
		{ UDim2.fromScale(0, 0), UDim2.fromScale(0.22, 1), 0 },
		{ UDim2.fromScale(0.78, 0), UDim2.fromScale(0.22, 1), 180 },
		{ UDim2.fromScale(0, 0), UDim2.fromScale(1, 0.25), 90 },
		{ UDim2.fromScale(0, 0.75), UDim2.fromScale(1, 0.25), 270 },
	}
	local frames: { Frame } = {}
	for _, edge in edges do
		local frame = UI.frame(gui, edge[1], edge[2], red, 1)
		local gradient = Instance.new("UIGradient")
		gradient.Rotation = edge[3]
		gradient.Transparency = NumberSequence.new(0, 1)
		gradient.Parent = frame
		table.insert(frames, frame)
	end
	return frames
end

function GhostFX.start()
	folder.Parent = workspace
	local ghosts = workspace:WaitForChild("Ghosts")
	ghosts.ChildAdded:Connect(attach)
	ghosts.ChildRemoved:Connect(detach)
	for _, root in ghosts:GetChildren() do
		attach(root)
	end

	local vignette = buildVignette()
	local heartbeat = Instance.new("Sound")
	heartbeat.Name = "Heartbeat"
	heartbeat.SoundId = "rbxasset://sounds/bass.wav"
	heartbeat.Volume = 0
	heartbeat.Parent = SoundService

	local nextBeat = 0
	local danger = 0
	local frame = 0

	RunService.RenderStepped:Connect(function(dt: number)
		frame += 1
		local time = os.clock()
		local camera = workspace.CurrentCamera
		local eye = if camera then camera.CFrame.Position else nil
		local character = Players.LocalPlayer.Character
		local myRoot = character and character:FindFirstChild("HumanoidRootPart") :: BasePart?
		local nearest = math.huge
		local alpha = 1 - math.exp(-10 * dt)

		local parts: { BasePart } = {}
		local cframes: { CFrame } = {}
		for root, visual in visuals do
			local state = root:GetAttribute("State")
			local stunned = state == "Stunned"
			if stunned ~= visual.stunned then
				setStunned(visual, stunned)
			end
			visual.cframe = visual.cframe:Lerp(visual.root.CFrame, alpha)

			local chasing = state == "Chase"
			if not stunned then
				visual.clock += dt
			end
			local distance = if eye then (visual.cframe.Position - eye).Magnitude else 0
			local visible = distance < HIDE_RANGE
			if visible ~= visual.visible then
				visual.visible = visible
				visual.model.Parent = if visible then folder else nil
			end
			local interval = if distance < FULL_RATE_RANGE then 1 elseif distance < FAR_RANGE then 2 else 4
			if visible and (frame + visual.slot) % interval == 0 then
				local bob = if root:GetAttribute("Kind") == "Krasue"
					then math.sin(visual.clock * 1.8) * 0.5
					else 0
				animate(visual, visual.cframe * CFrame.new(0, bob, 0), chasing, parts, cframes)
			end
			if myRoot and not stunned then
				local offset = visual.cframe.Position - myRoot.Position
				nearest = math.min(nearest, Vector3.new(offset.X, 0, offset.Z).Magnitude)
			end
		end
		if #parts > 0 then
			workspace:BulkMoveTo(parts, cframes, Enum.BulkMoveMode.FireCFrameChanged)
		end

		danger += (math.clamp(1 - nearest / DANGER_RANGE, 0, 1) - danger) * math.min(dt * 5, 1)
		for _, edge in vignette do
			edge.BackgroundTransparency = 1 - danger * 0.75
		end
		if danger > 0.05 and time >= nextBeat then
			nextBeat = time + 1.1 - danger * 0.75
			heartbeat.Volume = 0.3 + danger
			heartbeat.PlaybackSpeed = 0.6
			heartbeat:Play()
		end
	end)
end

return GhostFX
