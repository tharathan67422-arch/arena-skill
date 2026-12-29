--!strict
-- น้ำมนต์: ทำให้ผีรอบตัวหยุดนิ่ง เซิร์ฟเวอร์เป็นคนคุมคูลดาวน์
local Players = game:GetService("Players")
local ReplicatedStorage = game:GetService("ReplicatedStorage")

local Config = require(ReplicatedStorage.Shared.Config)
local Rules = require(ReplicatedStorage.Shared.Util.Rules)
local Ghosts = require(script.Parent.Ghosts)
local Net = require(script.Parent.Net)
local PlayerData = require(script.Parent.PlayerData)
local Talismans = require(script.Parent.Talismans)

local HolyWater = {}

local readyAt: { [Player]: number } = {}

local function use(player: Player)
	local root = Talismans.rootOf(player)
	local now = workspace:GetServerTimeNow()
	if not root or workspace:GetAttribute("Phase") ~= "Night" or now < (readyAt[player] or 0) then
		return
	end
	local cooldown = Rules.waterCooldown(PlayerData.level(player, "Water"))
	readyAt[player] = now + cooldown
	player:SetAttribute("WaterCooldown", cooldown)
	player:SetAttribute("WaterReadyAt", now + cooldown)

	local count = Ghosts.stunAround(root.Position, Config.Water.radius, Config.Water.stunSeconds)
	Net.effectAll("Water", root.Position)
	if count > 0 then
		Net.notice(player, `น้ำมนต์สะกดผีได้ {count} ตน!`, "good")
	end
end

function HolyWater.init()
	Net.on("UseWater", 2, 3, use)
	Players.PlayerRemoving:Connect(function(player)
		readyAt[player] = nil
	end)
end

return HolyWater
