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
	pieces: { GhostModels.Piece },
	cframe: CFrame,
	phase: number,
	stunned: boolean,
}

local DANGER_RANGE = 45
local STUN_COLOR = Color3.fromRGB(120, 200, 255)

local GhostFX = {}

local visuals: { [Instance]: Visual } = {}

local folder = Instance.new("Folder")
folder.Name = "GhostVisuals"

local function attach(root: Instance)
	local kind = root:GetAttribute("Kind")
	local builder = if typeof(kind) == "string" then (GhostModels :: any)[kind] else nil
	if not builder or not root:IsA("BasePart") or visuals[root] then
		return
	end
	local pieces: { GhostModels.Piece } = builder()
	local model = Instance.new("Model")
	model.Name = kind :: string
	local parts: { BasePart } = {}
	for index, piece in pieces do
		local part = Instance.new("Part")
		part.Anchored = true
		part.CanCollide = false
		part.CanTouch = false
		part.CanQuery = false
		part.CastShadow = false
		part.Size = piece.size
		part.Color = piece.color
		part.Shape = piece.shape or Enum.PartType.Block
		part.Material = if piece.neon then Enum.Material.Neon else Enum.Material.SmoothPlastic
		part.Transparency = piece.transparency or 0
		if piece.light then
			local light = Instance.new("PointLight")
			light.Range = piece.light
			light.Brightness = 1.5
			light.Color = piece.color
			light.Parent = part
		end
		part.Parent = model
		parts[index] = part
	end
	model.Parent = folder
	visuals[root] = {
		root = root,
		model = model,
		parts = parts,
		pieces = pieces,
		cframe = root.CFrame,
		phase = math.random() * 10,
		stunned = false,
	}
end

local function detach(root: Instance)
	local visual = visuals[root]
	if visual then
		visuals[root] = nil
		visual.model:Destroy()
	end
end

local function setStunned(visual: Visual, stunned: boolean)
	visual.stunned = stunned
	for index, part in visual.parts do
		part.Color = if stunned then STUN_COLOR else visual.pieces[index].color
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

	RunService.RenderStepped:Connect(function(dt)
		local time = os.clock()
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

			local clock = if stunned
				then visual.phase
				else time * (if state == "Chase" then 2 else 1) + visual.phase
			local bob = if stunned then 0 else math.sin(time * 2 + visual.phase) * 0.4
			local base = visual.cframe * CFrame.new(0, bob, 0)
			for index, piece in visual.pieces do
				local target = base * piece.offset
				if piece.sway then
					target *= piece.sway(clock)
				end
				table.insert(parts, visual.parts[index])
				table.insert(cframes, target)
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
		for _, frame in vignette do
			frame.BackgroundTransparency = 1 - danger * 0.75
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
