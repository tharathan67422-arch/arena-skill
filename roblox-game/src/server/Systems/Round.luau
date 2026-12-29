--!strict
-- วงจรเกม: พัก -> กลางคืน -> ผลลัพธ์ (ชนะ = คืนถัดไปยากขึ้น, แพ้ = เริ่มคืนที่ 1 ใหม่)
local Lighting = game:GetService("Lighting")
local Players = game:GetService("Players")
local ReplicatedStorage = game:GetService("ReplicatedStorage")
local TweenService = game:GetService("TweenService")

local Config = require(ReplicatedStorage.Shared.Config)
local Rules = require(ReplicatedStorage.Shared.Util.Rules)
local Types = require(ReplicatedStorage.Shared.Types)
local Ghosts = require(script.Parent.Ghosts)
local Net = require(script.Parent.Net)
local PlayerData = require(script.Parent.PlayerData)
local Talismans = require(script.Parent.Talismans)

local Round = {}

local SKY_INFO = TweenInfo.new(4, Enum.EasingStyle.Sine)
local DUSK = {
	ClockTime = 17.8,
	Brightness = 2.2,
	Ambient = Color3.fromRGB(70, 56, 62),
	OutdoorAmbient = Color3.fromRGB(112, 90, 96),
	ExposureCompensation = 0,
}
local NIGHT = {
	ClockTime = 22.4,
	-- แสงจันทร์แรงพอให้เห็นเงา แต่แสงรอบข้างต่ำเพื่อให้เงาดำสนิท
	Brightness = 1.6,
	Ambient = Color3.fromRGB(14, 16, 26),
	OutdoorAmbient = Color3.fromRGB(28, 34, 54),
	ExposureCompensation = 0.15,
}

local night = 1

local function setPhase(phase: Types.Phase, seconds: number)
	workspace:SetAttribute("Night", night)
	workspace:SetAttribute("EndsAt", workspace:GetServerTimeNow() + seconds)
	workspace:SetAttribute("Phase", phase)
end

local function setSky(goal: { [string]: any })
	TweenService:Create(Lighting, SKY_INFO, goal):Play()
end

local function playNight(): boolean
	local quota = Rules.quota(night, #Players:GetPlayers())
	workspace:SetAttribute("Quota", quota)
	Talismans.begin(quota + Config.Round.extraTalismans)
	Ghosts.begin(night)
	setSky(NIGHT)
	setPhase("Night", Config.Round.nightSeconds)
	Net.noticeAll(
		`คืนที่ {night} — หาผ้ายันต์ {quota} ผืนมาถวายที่วัดก่อนฟ้าสาง`,
		"info"
	)

	local deadline = os.clock() + Config.Round.nightSeconds
	while os.clock() < deadline do
		task.wait(0.2)
		local playerCount = #Players:GetPlayers()
		if playerCount == 0 then
			return false
		end
		-- มีคนออกกลางคัน เป้าลดตามคนที่เหลือ (คนเข้าเพิ่มไม่ทำให้เป้าสูงขึ้น)
		local adjusted = math.min(quota, Rules.quota(night, playerCount))
		if adjusted ~= quota then
			quota = adjusted
			workspace:SetAttribute("Quota", quota)
		end
		if Talismans.depositedCount() >= quota then
			return true
		end
	end
	return false
end

local function finishNight(won: boolean)
	if won then
		for _, player in Players:GetPlayers() do
			local reward = Rules.winReward(night, Talismans.hasContributed(player))
			PlayerData.addCoins(player, reward)
			PlayerData.recordNight(player, night)
			Net.notice(
				player,
				`รอดคืนที่ {night}! ได้ {reward} เหรียญ`,
				"good"
			)
		end
	else
		Net.noticeAll(
			`ผ้ายันต์ไม่ครบ หมู่บ้านถูกผียึดในคืนที่ {night}...`,
			"bad"
		)
	end
	Ghosts.finish()
	Talismans.finish()
	setSky(DUSK)
	setPhase(if won then "Won" else "Lost", Config.Round.resultSeconds)
	task.wait(Config.Round.resultSeconds)
	night = if won then night + 1 else 1
end

function Round.start()
	task.spawn(function()
		while true do
			if #Players:GetPlayers() == 0 then
				night = 1
				setPhase("Waiting", 0)
				while #Players:GetPlayers() == 0 do
					task.wait(0.5)
				end
			end
			setSky(DUSK)
			setPhase("Intermission", Config.Round.intermissionSeconds)
			task.wait(Config.Round.intermissionSeconds)
			if #Players:GetPlayers() > 0 then
				finishNight(playNight())
			end
		end
	end)
end

return Round
