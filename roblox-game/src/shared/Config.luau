--!strict
-- ตัวเลขปรับสมดุลเกมทั้งหมดอยู่ไฟล์นี้ แก้ที่นี่ที่เดียว
local Types = require(script.Parent.Types)

local ghosts: { [Types.GhostKind]: Types.GhostConfig } = {
	-- กระสือ: ลอยเร็วปานกลาง ตามไม่เลิก
	Krasue = {
		displayName = "กระสือ",
		speed = 13,
		damage = 30,
		detectRange = 55,
		reach = 5,
		hoverHeight = 6,
		chaseSeconds = 0,
		restSeconds = 0,
	},
	-- เปรต: ช้าแต่มองเห็นไกลและตีแรง
	Pret = {
		displayName = "เปรต",
		speed = 9,
		damage = 60,
		detectRange = 110,
		reach = 8,
		hoverHeight = 0,
		chaseSeconds = 0,
		restSeconds = 0,
	},
	-- นางรำ: รำอยู่กับที่ พอเข้าใกล้จะพุ่งใส่เร็วมากช่วงสั้น ๆ แล้วหยุดพัก
	NangRam = {
		displayName = "ผีนางรำ",
		speed = 22,
		damage = 45,
		detectRange = 38,
		reach = 5,
		hoverHeight = 0,
		chaseSeconds = 3.5,
		restSeconds = 4,
	},
}

local upgrades: { [Types.UpgradeId]: Types.UpgradeConfig } = {
	Speed = {
		displayName = "ตีนผี",
		description = "วิ่งเร็วขึ้น",
		icon = "👟",
		order = 1,
		maxLevel = 5,
		baseCost = 60,
		costGrowth = 1.7,
	},
	Bag = {
		displayName = "ย่ามใหญ่",
		description = "ถือผ้ายันต์ได้มากขึ้น",
		icon = "🎒",
		order = 2,
		maxLevel = 5,
		baseCost = 80,
		costGrowth = 1.8,
	},
	Light = {
		displayName = "ไฟฉาย",
		description = "ส่องได้ไกลและสว่างขึ้น",
		icon = "🔦",
		order = 3,
		maxLevel = 4,
		baseCost = 50,
		costGrowth = 1.6,
	},
	Water = {
		displayName = "น้ำมนต์",
		description = "ใช้น้ำมนต์ได้ถี่ขึ้น",
		icon = "💧",
		order = 4,
		maxLevel = 5,
		baseCost = 70,
		costGrowth = 1.7,
	},
}

return {
	Round = {
		intermissionSeconds = 20,
		nightSeconds = 180,
		resultSeconds = 8,
		extraTalismans = 4,
	},
	Map = {
		halfSize = 210,
		safeRadius = 40, -- ผีเข้าเขตวัดไม่ได้
		altarRadius = 10,
		freePoints = 28,
		seed = 1689,
	},
	Rewards = {
		perDeposit = 10,
		winBase = 40,
		winPerNight = 15,
	},
	Player = {
		baseWalkSpeed = 16,
		walkSpeedPerLevel = 1.5,
		baseBag = 3,
		pickupRadius = 6,
		respawnSeconds = 4,
		hitCooldown = 1.2,
	},
	Water = {
		radius = 28,
		stunSeconds = 4,
		baseCooldown = 25,
		cooldownPerLevel = 3,
	},
	Ghosts = ghosts,
	Upgrades = upgrades,
}
