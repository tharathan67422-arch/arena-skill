--!strict
-- สูตรล้วน ๆ ไม่แตะ Instance จึงทดสอบนอก Studio ได้
local Shared = script.Parent.Parent
local Config = require(Shared.Config)
local Types = require(Shared.Types)

local Rules = {}

function Rules.quota(night: number, playerCount: number): number
	return math.min(6 + (night - 1) * 2 + (math.max(playerCount, 1) - 1) * 2, 24)
end

function Rules.ghostCounts(night: number): { [Types.GhostKind]: number }
	return {
		Krasue = math.min(2 + math.floor(night / 2), 6),
		Pret = if night < 2 then 0 else math.min(1 + math.floor((night - 2) / 3), 3),
		NangRam = if night < 3 then 0 else math.min(1 + math.floor((night - 3) / 2), 5),
	}
end

function Rules.ghostSpeedScale(night: number): number
	return math.min(1 + (night - 1) * 0.04, 1.4)
end

-- ราคาอัปเกรดจาก level ปัจจุบันไปขั้นถัดไป, nil = เต็มแล้ว
function Rules.upgradeCost(id: Types.UpgradeId, level: number): number?
	local upgrade = Config.Upgrades[id]
	if level >= upgrade.maxLevel then
		return nil
	end
	return math.floor(upgrade.baseCost * upgrade.costGrowth ^ level / 5 + 0.5) * 5
end

function Rules.walkSpeed(level: number): number
	return Config.Player.baseWalkSpeed + level * Config.Player.walkSpeedPerLevel
end

function Rules.bagSize(level: number): number
	return Config.Player.baseBag + level
end

function Rules.waterCooldown(level: number): number
	return Config.Water.baseCooldown - level * Config.Water.cooldownPerLevel
end

function Rules.winReward(night: number, contributed: boolean): number
	local full = Config.Rewards.winBase + night * Config.Rewards.winPerNight
	return if contributed then full else math.floor(full / 2)
end

return Rules
