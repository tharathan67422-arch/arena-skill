--!strict
-- เสียงและเอฟเฟกต์ตอนเก็บ/ถวาย/ใช้น้ำมนต์/โดนผี + หมุนผ้ายันต์
local Players = game:GetService("Players")
local ReplicatedStorage = game:GetService("ReplicatedStorage")
local RunService = game:GetService("RunService")
local SoundService = game:GetService("SoundService")
local TweenService = game:GetService("TweenService")

local Config = require(ReplicatedStorage.Shared.Config)
local Remotes = require(ReplicatedStorage.Shared.Remotes)
local UI = require(script.Parent.UI)

local GOLD = UI.COLORS.gold

local Effects = {}

-- ใช้เสียงที่ติดมากับ Roblox ทั้งหมด จึงไม่ต้องอัปโหลดไฟล์
local function makeSound(id: string, volume: number, speed: number): Sound
	local sound = Instance.new("Sound")
	sound.SoundId = `rbxasset://sounds/{id}`
	sound.Volume = volume
	sound.PlaybackSpeed = speed
	sound.Parent = SoundService
	return sound
end

local function ring(position: Vector3, radius: number, color: Color3)
	local part = Instance.new("Part")
	part.Shape = Enum.PartType.Ball
	part.Anchored = true
	part.CanCollide = false
	part.CanTouch = false
	part.CanQuery = false
	part.CastShadow = false
	part.Material = Enum.Material.ForceField
	part.Color = color
	part.Size = Vector3.one
	part.Position = position
	part.Parent = workspace
	local tween = TweenService:Create(part, TweenInfo.new(0.7, Enum.EasingStyle.Quad), {
		Size = Vector3.one * radius * 2,
		Transparency = 1,
	})
	tween.Completed:Once(function()
		part:Destroy()
	end)
	tween:Play()
end

local function label(talisman: Instance)
	if not talisman:IsA("BasePart") then
		return
	end
	local billboard = Instance.new("BillboardGui")
	billboard.Size = UDim2.fromOffset(110, 26)
	billboard.StudsOffset = Vector3.new(0, 2.4, 0)
	billboard.MaxDistance = 80
	billboard.AlwaysOnTop = true
	billboard.Parent = talisman
	UI.label(billboard, UDim2.new(), UDim2.fromScale(1, 1), "ผ้ายันต์", 18).TextColor3 = GOLD
end

function Effects.start()
	local pickup = makeSound("electronicpingshort.wav", 0.6, 1.3)
	local deposit = makeSound("electronicpingshort.wav", 0.8, 0.7)
	local water = makeSound("impact_water.mp3", 0.9, 1)
	local hurt = makeSound("bass.wav", 1.5, 1.4)
	local buy = makeSound("electronicpingshort.wav", 0.7, 1.7)

	local flashGui = UI.screen("Flash", 5)
	flashGui.IgnoreGuiInset = true
	local flash = UI.frame(flashGui, UDim2.new(), UDim2.fromScale(1, 1), Color3.fromRGB(190, 0, 0), 1)

	local handlers: { [string]: (Vector3?) -> () } = {
		Pickup = function(position)
			pickup:Play()
			if position then
				ring(position, 4, GOLD)
			end
		end,
		Deposit = function(position)
			deposit:Play()
			if position then
				ring(position, 14, GOLD)
			end
		end,
		Water = function(position)
			water:Play()
			if position then
				ring(position, Config.Water.radius, UI.COLORS.water)
			end
		end,
		Hit = function()
			hurt:Play()
			flash.BackgroundTransparency = 0.45
			TweenService:Create(flash, TweenInfo.new(0.5), { BackgroundTransparency = 1 }):Play()
		end,
		Buy = function()
			buy:Play()
		end,
	}
	local effect = ReplicatedStorage:WaitForChild(Remotes.FOLDER):WaitForChild("Effect") :: RemoteEvent
	effect.OnClientEvent:Connect(function(kind: string, position: Vector3?)
		local handler = handlers[kind]
		if handler then
			handler(position)
		end
	end)

	local talismans = workspace:WaitForChild("Talismans")
	talismans.ChildAdded:Connect(label)
	for _, talisman in talismans:GetChildren() do
		label(talisman)
	end
	RunService.RenderStepped:Connect(function(dt: number)
		for _, talisman in talismans:GetChildren() do
			local part = talisman :: BasePart
			part.CFrame *= CFrame.Angles(0, dt * 1.5, 0)
		end
	end)

	-- กล้องไม่ซูมไกลเกินไปจนหมดความน่ากลัว
	Players.LocalPlayer.CameraMaxZoomDistance = 40
end

return Effects
