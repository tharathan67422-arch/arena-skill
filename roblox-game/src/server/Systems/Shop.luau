--!strict
-- ร้านค้า: ไคลเอนต์ส่งแค่ชื่ออัปเกรด ราคาคิดที่เซิร์ฟเวอร์
local ReplicatedStorage = game:GetService("ReplicatedStorage")

local Config = require(ReplicatedStorage.Shared.Config)
local Rules = require(ReplicatedStorage.Shared.Util.Rules)
local Characters = require(script.Parent.Characters)
local Net = require(script.Parent.Net)
local PlayerData = require(script.Parent.PlayerData)

local Shop = {}

local function buy(player: Player, argument: unknown)
	if typeof(argument) ~= "string" or not (Config.Upgrades :: any)[argument] then
		return
	end
	local id = argument :: any
	if not PlayerData.get(player) then
		return
	end
	local cost = Rules.upgradeCost(id, PlayerData.level(player, id))
	if not cost then
		return
	end
	if not PlayerData.buyLevel(player, id, cost) then
		Net.notice(player, "เหรียญไม่พอ", "bad")
		return
	end
	Characters.applyUpgrades(player)
	Net.effect(player, "Buy")
	Net.notice(player, `อัปเกรด{(Config.Upgrades :: any)[id].displayName}แล้ว!`, "good")
end

function Shop.init()
	Net.on("BuyUpgrade", 4, 6, buy)
end

return Shop
