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
		local lamp = root:FindFirstChild("Lamp")
		local light = if lamp then lamp:FindFirstChildOfClass("SpotLight") else nil
		if not light then
			-- ไฟฉายอยู่หน้าอกนอกตัว ไม่งั้นตัวละครจะบังแสงของตัวเอง
			local holder = Instance.new("Part")
			holder.Name = "Lamp"
			holder.Size = Vector3.one * 0.3
			holder.Transparency = 1
			holder.CanCollide = false
			holder.CanTouch = false
			holder.CanQuery = false
			holder.CastShadow = false
			holder.Massless = true
			holder.CFrame = (root :: BasePart).CFrame
				* CFrame.new(0.4, 0.8, -1.9)
				* CFrame.Angles(-0.04, 0, 0)
			local weld = Instance.new("WeldConstraint")
			weld.Part0 = root :: BasePart
			weld.Part1 = holder
			weld.Parent = holder
			holder.Parent = root

			local created = Instance.new("SpotLight")
			created.Shadows = true
			created.Face = Enum.NormalId.Front
			created.Angle = 62
			created.Color = Color3.fromRGB(255, 240, 205)
			created.Parent = holder
			light = created
		end
		if light then
			local level = PlayerData.level(player, "Light")
			light.Range = 44 + level * 4
			light.Brightness = 4 + level * 1.2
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
