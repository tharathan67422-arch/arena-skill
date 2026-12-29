--!strict
-- จุดเริ่มต้นฝั่งเซิร์ฟเวอร์: init ทุกระบบให้ครบก่อน แล้วค่อย start
local Systems = script.Systems

local MapBuilder = require(Systems.MapBuilder)
local Characters = require(Systems.Characters)
local Ghosts = require(Systems.Ghosts)
local HolyWater = require(Systems.HolyWater)
local PlayerData = require(Systems.PlayerData)
local Round = require(Systems.Round)
local Shop = require(Systems.Shop)
local Talismans = require(Systems.Talismans)

local map = MapBuilder.build(workspace)

Talismans.init(map.talismanPoints)
Ghosts.init()
Characters.init()
Shop.init()
HolyWater.init()

PlayerData.start()
Talismans.start()
Ghosts.start()
Round.start()
