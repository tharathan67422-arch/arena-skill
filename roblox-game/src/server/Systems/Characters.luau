--!strict
-- เกิดใหม่, ความเร็ว, ไฟฉาย
local Players = game:GetService("Players")
local ReplicatedStorage = game:GetService("ReplicatedStorage")

local Config = require(ReplicatedStorage.Shared.Config)
local Rules = require(ReplicatedStorage.Shared.Util.Rules)
local PlayerData = require(script.Parent.PlayerData)
local Talismans = require(script.Parent.Talismans)

local Characters = {}

function Characters.applyUpgrades(player: Player)
	local character = player.Character
	if not character then
		return
	end
	local humanoid = character:FindFirstChildOfClass("Humanoid")
	if humanoid then
		humanoid.WalkSpeed = Rules.walkSpeed(PlayerData.level(player, "Speed"))
	end
	local root = character:FindFirstChild("HumanoidRootPart")
	if root then
		local light = root:FindFirstChild("Flashlight") :: SpotLight?
		if not light then
			local created = Instance.new("SpotLight")
			created.Name = "Flashlight"
			created.Face = Enum.NormalId.Front
			created.Angle = 75
			created.Color = Color3.fromRGB(255, 240, 205)
			created.Parent = root
			light = created
		end
		if light then
			local level = PlayerData.level(player, "Light")
			light.Range = 36 + level * 6
			light.Brightness = 2.5 + level * 0.8
		end
	end
end

local function onCharacter(player: Player, character: Model)
	local humanoid = character:WaitForChild("Humanoid", 10)
	local root = character:WaitForChild("HumanoidRootPart", 10)
	if not humanoid or not humanoid:IsA("Humanoid") or not root or not root:IsA("BasePart") then
		return
	end
	Characters.applyUpgrades(player)

	humanoid.Died:Once(function()
		Talismans.dropAll(player, root.Position)
		task.wait(Config.Player.respawnSeconds)
		if player.Parent == Players and player.Character == character then
			player:LoadCharacter()
		end
	end)
end

function Characters.init()
	PlayerData.onLoaded(function(player)
		player.CharacterAdded:Connect(function(character)
			onCharacter(player, character)
		end)
		player:LoadCharacter()
	end)
end

return Characters
