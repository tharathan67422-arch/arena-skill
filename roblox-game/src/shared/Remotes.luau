--!strict
-- รายชื่อ RemoteEvent ทั้งหมด (เซิร์ฟเวอร์เป็นคนสร้าง)
--   BuyUpgrade  ไคลเอนต์ -> เซิร์ฟเวอร์ (upgradeId: string)
--   UseWater    ไคลเอนต์ -> เซิร์ฟเวอร์ ()
--   Notice      เซิร์ฟเวอร์ -> ไคลเอนต์ (text: string, kind: NoticeKind)
--   Effect      เซิร์ฟเวอร์ -> ไคลเอนต์ (kind: EffectKind, position: Vector3?)
export type RemoteName = "BuyUpgrade" | "UseWater" | "Notice" | "Effect"

local names: { RemoteName } = { "BuyUpgrade", "UseWater", "Notice", "Effect" }

return {
	FOLDER = "Remotes",
	NAMES = names,
}
