--!strict
export type GhostKind = "Krasue" | "Pret" | "NangRam"
export type UpgradeId = "Speed" | "Bag" | "Light" | "Water"
export type Phase = "Waiting" | "Intermission" | "Night" | "Won" | "Lost"
export type NoticeKind = "info" | "good" | "bad"
export type EffectKind = "Pickup" | "Deposit" | "Water" | "Hit" | "Buy"

export type GhostConfig = {
	displayName: string,
	speed: number,
	damage: number,
	detectRange: number,
	reach: number,
	hoverHeight: number,
	chaseSeconds: number, -- 0 = ไล่ไม่มีหยุด
	restSeconds: number,
}

export type UpgradeConfig = {
	displayName: string,
	description: string,
	icon: string,
	order: number,
	maxLevel: number,
	baseCost: number,
	costGrowth: number,
}

export type Levels = { [string]: number }

export type Profile = {
	version: number,
	coins: number,
	bestNight: number,
	levels: Levels,
}

return nil
