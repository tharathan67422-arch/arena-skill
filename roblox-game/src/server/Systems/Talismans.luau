--!strict
-- ผ้ายันต์: วางบนแผนที่, เก็บ, ตกเมื่อตาย, ส่งที่แท่น — เซิร์ฟเวอร์วัดระยะเองทั้งหมด
local Players = game:GetService("Players")
local ReplicatedStorage = game:GetService("ReplicatedStorage")

local Config = require(ReplicatedStorage.Shared.Config)
local Rules = require(ReplicatedStorage.Shared.Util.Rules)
local Net = require(script.Parent.Net)
local PlayerData = require(script.Parent.PlayerData)

local Talismans = {}

local random = Random.new()
local points: { Vector3 } = {}
local carrying: { [Player]: number } = {}
local contributed: { [Player]: number } = {}
local deposited = 0
local active = false

local folder = Instance.new("Folder")
folder.Name = "Talismans"

local function spawnAt(position: Vector3)
	local part = Instance.new("Part")
	part.Name = "Talisman"
	part.Size = Vector3.new(1.4, 2.2, 0.1)
	part.Color = Color3.fromRGB(255, 214, 92)
	part.Material = Enum.Material.Neon
	part.Anchored = true
	part.CanCollide = false
	part.CanTouch = false
	part.CanQuery = false
	part.CFrame = CFrame.new(position + Vector3.new(0, 2.5, 0))

	local light = Instance.new("PointLight")
	light.Color = part.Color
	light.Range = 14
	light.Shadows = true
	light.Brightness = 1.6
	light.Parent = part

	part.Parent = folder
end

local function setCarrying(player: Player, amount: number)
	carrying[player] = amount
	player:SetAttribute("Carrying", amount)
end

local function rootOf(player: Player): BasePart?
	local character = player.Character
	local humanoid = character and character:FindFirstChildOfClass("Humanoid")
	if not character or not humanoid or humanoid.Health <= 0 then
		return nil
	end
	local root = character:FindFirstChild("HumanoidRootPart")
	return if root and root:IsA("BasePart") then root else nil
end
Talismans.rootOf = rootOf

local function tryPickup(player: Player, root: BasePart)
	local held = carrying[player] or 0
	local capacity = Rules.bagSize(PlayerData.level(player, "Bag"))
	for _, child in folder:GetChildren() do
		if held >= capacity then
			return
		end
		local talisman = child :: BasePart
		if (talisman.Position - root.Position).Magnitude <= Config.Player.pickupRadius then
			held += 1
			local position = talisman.Position
			talisman:Destroy()
			setCarrying(player, held)
			Net.effect(player, "Pickup", position)
		end
	end
end

local function tryDeposit(player: Player, root: BasePart)
	local held = carrying[player] or 0
	if held == 0 then
		return
	end
	local flat = Vector3.new(root.Position.X, 0, root.Position.Z)
	if flat.Magnitude > Config.Map.altarRadius then
		return
	end
	setCarrying(player, 0)
	contributed[player] = (contributed[player] or 0) + held
	deposited += held
	PlayerData.addCoins(player, held * Config.Rewards.perDeposit)
	workspace:SetAttribute("Deposited", deposited)
	Net.effectAll("Deposit", root.Position)
	Net.noticeAll(`{player.DisplayName} ถวายผ้ายันต์ {held} ผืน`, "good")
end

function Talismans.dropAll(player: Player, position: Vector3)
	local held = carrying[player] or 0
	if held == 0 then
		return
	end
	setCarrying(player, 0)
	if not active then
		return
	end
	local limit = Config.Map.halfSize - 5
	for index = 1, held do
		local angle = index / held * math.pi * 2
		spawnAt(
			Vector3.new(
				math.clamp(position.X + math.cos(angle) * 4, -limit, limit),
				math.max(position.Y - 3, 0),
				math.clamp(position.Z + math.sin(angle) * 4, -limit, limit)
			)
		)
	end
end

function Talismans.begin(count: number)
	Talismans.finish()
	active = true
	local pool = table.clone(points)
	for _ = 1, math.min(count, #pool) do
		spawnAt(table.remove(pool, random:NextInteger(1, #pool)) :: Vector3)
	end
end

function Talismans.finish()
	active = false
	deposited = 0
	table.clear(contributed)
	folder:ClearAllChildren()
	workspace:SetAttribute("Deposited", 0)
	for _, player in Players:GetPlayers() do
		setCarrying(player, 0)
	end
end

function Talismans.depositedCount(): number
	return deposited
end

function Talismans.hasContributed(player: Player): boolean
	return (contributed[player] or 0) > 0
end

function Talismans.init(talismanPoints: { Vector3 })
	points = talismanPoints
	folder.Parent = workspace
	Players.PlayerRemoving:Connect(function(player)
		local root = rootOf(player)
		-- ออกกลางคันต้องไม่ทำให้ผ้ายันต์หายไปจากรอบ
		Talismans.dropAll(player, if root then root.Position else points[1])
		carrying[player] = nil
		contributed[player] = nil
	end)
end

function Talismans.start()
	task.spawn(function()
		while true do
			task.wait(0.1)
			if active then
				for _, player in Players:GetPlayers() do
					local root = rootOf(player)
					if root then
						tryPickup(player, root)
						tryDeposit(player, root)
					end
				end
			end
		end
	end)
end

return Talismans
