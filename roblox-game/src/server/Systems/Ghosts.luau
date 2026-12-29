--!strict
-- สมองผี: เซิร์ฟเวอร์ขยับจุดล่องหน ไคลเอนต์เป็นคนวาดตัวผี (ดู client/Controllers/GhostFX)
local Players = game:GetService("Players")
local ReplicatedStorage = game:GetService("ReplicatedStorage")
local RunService = game:GetService("RunService")

local Config = require(ReplicatedStorage.Shared.Config)
local Rules = require(ReplicatedStorage.Shared.Util.Rules)
local Types = require(ReplicatedStorage.Shared.Types)
local Net = require(script.Parent.Net)
local Talismans = require(script.Parent.Talismans)

type Ghost = {
	kind: Types.GhostKind,
	config: Types.GhostConfig,
	root: Part,
	position: Vector3, -- ระดับพื้น (Y = 0)
	facing: Vector3,
	wanderTo: Vector3,
	stunnedUntil: number,
	chaseUntil: number,
	restUntil: number,
}

local TICK = 1 / 15
local VERTICAL_REACH = 14 -- ถึงคนที่หลบบนบ้านใต้ถุนสูงด้วย

local Ghosts = {}

local random = Random.new()
local ghosts: { Ghost } = {}
local lastHit: { [Player]: number } = {}
local speedScale = 1

local folder = Instance.new("Folder")
folder.Name = "Ghosts"

local function flatten(position: Vector3): Vector3
	return Vector3.new(position.X, 0, position.Z)
end

local function randomPoint(minRadius: number): Vector3
	local angle = random:NextNumber(0, math.pi * 2)
	local radius = random:NextNumber(minRadius, Config.Map.halfSize - 20)
	return Vector3.new(math.cos(angle) * radius, 0, math.sin(angle) * radius)
end

local function spawnGhost(kind: Types.GhostKind)
	local config = Config.Ghosts[kind]
	local position = randomPoint(110)
	local root = Instance.new("Part")
	root.Name = "Ghost"
	root.Size = Vector3.one
	root.Transparency = 1
	root.Anchored = true
	root.CanCollide = false
	root.CanTouch = false
	root.CanQuery = false
	root.CFrame = CFrame.new(position)
	root:SetAttribute("Kind", kind)
	root:SetAttribute("State", "Wander")
	root.Parent = folder
	table.insert(ghosts, {
		kind = kind,
		config = config,
		root = root,
		position = position,
		facing = Vector3.new(0, 0, -1),
		wanderTo = randomPoint(Config.Map.safeRadius + 15),
		stunnedUntil = 0,
		chaseUntil = 0,
		restUntil = 0,
	})
end

local function nearestTarget(ghost: Ghost, targets: { [Player]: BasePart }): (Player?, number)
	local best: Player? = nil
	local bestDistance = ghost.config.detectRange
	for player, root in targets do
		local distance = (flatten(root.Position) - ghost.position).Magnitude
		if distance <= bestDistance then
			best = player
			bestDistance = distance
		end
	end
	return best, bestDistance
end

local function moveToward(ghost: Ghost, goal: Vector3, speed: number, dt: number)
	local offset = goal - ghost.position
	if offset.Magnitude < 0.1 then
		return
	end
	ghost.facing = offset.Unit
	local position = ghost.position + offset.Unit * math.min(speed * dt, offset.Magnitude)
	-- เขตวัด: ดันออกไปที่ขอบเสมอ
	local limit = Config.Map.safeRadius + 2
	if position.Magnitude < limit then
		position = if position.Magnitude > 0.01 then position.Unit * limit else Vector3.new(limit, 0, 0)
	end
	ghost.position = position
end

local function hit(ghost: Ghost, player: Player, now: number)
	if now - (lastHit[player] or 0) < Config.Player.hitCooldown then
		return
	end
	local character = player.Character
	local humanoid = character and character:FindFirstChildOfClass("Humanoid")
	if not humanoid then
		return
	end
	lastHit[player] = now
	humanoid:TakeDamage(ghost.config.damage)
	Net.effect(player, "Hit", ghost.position)
	if humanoid.Health <= 0 then
		Net.noticeAll(
			`{player.DisplayName} โดน{ghost.config.displayName}หลอกจนสิ้นสติ!`,
			"bad"
		)
	end
end

local function think(ghost: Ghost, targets: { [Player]: BasePart }, now: number, dt: number): string
	if now < ghost.stunnedUntil then
		return "Stunned"
	end
	local config = ghost.config
	local speed = config.speed * speedScale
	local bursts = config.chaseSeconds > 0

	if bursts then
		if ghost.chaseUntil > 0 and now >= ghost.chaseUntil then
			ghost.chaseUntil = 0
			ghost.restUntil = now + config.restSeconds
		end
		if now < ghost.restUntil then
			return "Rest"
		end
	end

	local player, distance = nearestTarget(ghost, targets)
	if player then
		if bursts and ghost.chaseUntil == 0 then
			ghost.chaseUntil = now + config.chaseSeconds
		end
		local root = targets[player]
		moveToward(ghost, flatten(root.Position), speed, dt)
		if distance <= config.reach and root.Position.Y < VERTICAL_REACH then
			hit(ghost, player, now)
		end
		return "Chase"
	end

	if (ghost.wanderTo - ghost.position).Magnitude < 4 then
		ghost.wanderTo = randomPoint(Config.Map.safeRadius + 15)
	end
	moveToward(ghost, ghost.wanderTo, speed * (if bursts then 0.15 else 0.5), dt)
	return "Wander"
end

local function step(dt: number)
	local now = os.clock()
	local targets: { [Player]: BasePart } = {}
	for _, player in Players:GetPlayers() do
		local root = Talismans.rootOf(player)
		if root and flatten(root.Position).Magnitude > Config.Map.safeRadius then
			targets[player] = root
		end
	end
	for _, ghost in ghosts do
		local state = think(ghost, targets, now, dt)
		if ghost.root:GetAttribute("State") ~= state then
			ghost.root:SetAttribute("State", state)
		end
		local position = ghost.position + Vector3.new(0, ghost.config.hoverHeight, 0)
		ghost.root.CFrame = CFrame.lookAt(position, position + ghost.facing)
	end
end

function Ghosts.begin(night: number)
	Ghosts.finish()
	speedScale = Rules.ghostSpeedScale(night)
	for kind, count in Rules.ghostCounts(night) do
		for _ = 1, count do
			spawnGhost(kind :: any)
		end
	end
end

function Ghosts.finish()
	table.clear(ghosts)
	folder:ClearAllChildren()
end

function Ghosts.stunAround(center: Vector3, radius: number, seconds: number): number
	local count = 0
	local stunnedUntil = os.clock() + seconds
	for _, ghost in ghosts do
		if (ghost.position - flatten(center)).Magnitude <= radius then
			ghost.stunnedUntil = stunnedUntil
			ghost.chaseUntil = 0
			count += 1
		end
	end
	return count
end

function Ghosts.init()
	folder.Parent = workspace
	Players.PlayerRemoving:Connect(function(player)
		lastHit[player] = nil
	end)
end

function Ghosts.start()
	local elapsed = 0
	RunService.Heartbeat:Connect(function(dt)
		elapsed += dt
		if elapsed >= TICK then
			if #ghosts > 0 then
				step(math.min(elapsed, 0.25))
			end
			elapsed = 0
		end
	end)
end

return Ghosts
