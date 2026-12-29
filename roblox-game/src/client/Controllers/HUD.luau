--!strict
-- แถบสถานะ, เวลา, ผ้ายันต์ที่ถือ, ปุ่มน้ำมนต์, ข้อความแจ้งเตือน
local ContextActionService = game:GetService("ContextActionService")
local Players = game:GetService("Players")
local ReplicatedStorage = game:GetService("ReplicatedStorage")
local TweenService = game:GetService("TweenService")

local Remotes = require(ReplicatedStorage.Shared.Remotes)
local Rules = require(ReplicatedStorage.Shared.Util.Rules)
local UI = require(script.Parent.UI)

local player = Players.LocalPlayer

local HUD = {}

local function numberOf(source: Instance, name: string): number
	local value = source:GetAttribute(name)
	return if typeof(value) == "number" then value else 0
end

local function setText(label: any, text: string)
	if label.Text ~= text then
		label.Text = text
	end
end

local function phaseText(phase: unknown, night: number): (string, string)
	if phase == "Night" then
		return `🌙 คืนที่ {night}`,
			"เก็บผ้ายันต์ แล้วนำกลับมาถวายที่วัด (ตามลำแสงสีทอง)"
	elseif phase == "Intermission" then
		return `🌅 ใกล้ค่ำ — คืนที่ {night}`,
			"เตรียมตัว! ซื้ออัปเกรดในร้านได้ตอนนี้"
	elseif phase == "Won" then
		return "✨ รอดแล้ว!",
			"คืนถัดไปผีจะดุกว่าเดิม"
	elseif phase == "Lost" then
		return "💀 ไม่รอด...",
			"กลับไปเริ่มคืนที่ 1 ใหม่"
	end
	return "กำลังเตรียมหมู่บ้าน...", ""
end

local function buildNotices(gui: ScreenGui)
	local list = UI.frame(gui, UDim2.fromScale(0.25, 0.23), UDim2.fromScale(0.5, 0.25), UI.COLORS.panel, 1)
	local layout = Instance.new("UIListLayout")
	layout.HorizontalAlignment = Enum.HorizontalAlignment.Center
	layout.SortOrder = Enum.SortOrder.LayoutOrder
	layout.Padding = UDim.new(0.03, 0)
	layout.Parent = list

	local colors = { info = UI.COLORS.gold, good = UI.COLORS.good, bad = UI.COLORS.bad }
	local active: { TextLabel } = {}
	local order = 0

	local notice = ReplicatedStorage:WaitForChild(Remotes.FOLDER):WaitForChild("Notice") :: RemoteEvent
	notice.OnClientEvent:Connect(function(text: string, kind: string)
		if #active >= 4 then
			local oldest = table.remove(active, 1)
			if oldest then
				oldest:Destroy()
			end
		end
		order += 1
		local label = UI.label(list, UDim2.new(), UDim2.fromScale(1, 0.21), text, 24)
		label.LayoutOrder = order
		label.TextColor3 = colors[kind] or UI.COLORS.text
		label.TextStrokeTransparency = 0.4
		table.insert(active, label)
		task.delay(4, function()
			local index = table.find(active, label)
			if not index then
				return
			end
			local fade = TweenService:Create(label, TweenInfo.new(0.5), {
				TextTransparency = 1,
				TextStrokeTransparency = 1,
			})
			fade:Play()
			fade.Completed:Wait()
			index = table.find(active, label)
			if index then
				table.remove(active, index)
				label:Destroy()
			end
		end)
	end)
end

function HUD.start()
	local gui = UI.screen("HUD", 1)

	local top = UI.frame(gui, UDim2.fromScale(0.5, 0.02), UDim2.fromScale(0.46, 0.18), UI.COLORS.panel, 0.25)
	top.AnchorPoint = Vector2.new(0.5, 0)
	UI.round(top, 0.15)
	local limit = Instance.new("UISizeConstraint")
	limit.MaxSize = Vector2.new(560, 150)
	limit.Parent = top
	local title = UI.label(top, UDim2.fromScale(0.04, 0.06), UDim2.fromScale(0.62, 0.32), "", 28)
	title.TextXAlignment = Enum.TextXAlignment.Left
	local timer = UI.label(top, UDim2.fromScale(0.68, 0.06), UDim2.fromScale(0.28, 0.32), "", 28)
	timer.TextXAlignment = Enum.TextXAlignment.Right
	local hint = UI.label(top, UDim2.fromScale(0.04, 0.4), UDim2.fromScale(0.92, 0.2), "", 17)
	hint.TextColor3 = UI.COLORS.muted
	local bar = UI.frame(top, UDim2.fromScale(0.04, 0.67), UDim2.fromScale(0.92, 0.24), UI.COLORS.card, 0)
	UI.round(bar, 0.5)
	local fill = UI.frame(bar, UDim2.new(), UDim2.fromScale(0, 1), UI.COLORS.gold, 0.25)
	UI.round(fill, 0.5)
	local progress = UI.label(bar, UDim2.new(), UDim2.fromScale(1, 1), "", 18)

	local stats =
		UI.frame(gui, UDim2.fromScale(0.02, 0.4), UDim2.fromScale(0.17, 0.14), UI.COLORS.panel, 0.25)
	UI.round(stats, 0.15)
	local bag = UI.label(stats, UDim2.fromScale(0.08, 0.08), UDim2.fromScale(0.84, 0.4), "", 24)
	local coins = UI.label(stats, UDim2.fromScale(0.08, 0.52), UDim2.fromScale(0.84, 0.4), "", 24)
	coins.TextColor3 = UI.COLORS.gold

	-- วางเหนือปุ่มกระโดดของมือถือ
	local water = UI.button(gui, UDim2.fromScale(0.98, 0.54), UDim2.fromScale(0.13, 0.13), "", 20)
	water.AnchorPoint = Vector2.new(1, 1)
	UI.round(water, 0.25)

	local function refreshBar()
		local quota = numberOf(workspace, "Quota")
		local deposited = numberOf(workspace, "Deposited")
		local isNight = workspace:GetAttribute("Phase") == "Night"
		bar.Visible = isNight
		progress.Text = `ถวายแล้ว {deposited} / {quota} ผืน`
		TweenService:Create(fill, UI.BOUNCY, {
			Size = UDim2.fromScale(if quota > 0 then math.min(deposited / quota, 1) else 0, 1),
		}):Play()
	end
	local function refreshPhase()
		title.Text, hint.Text = phaseText(workspace:GetAttribute("Phase"), numberOf(workspace, "Night"))
		refreshBar()
	end
	local function refreshStats()
		local held, size = numberOf(player, "Carrying"), Rules.bagSize(numberOf(player, "LevelBag"))
		bag.Text = `📜 {held}/{size}{if held >= size then " เต็ม!" else ""}`
		bag.TextColor3 = if held >= size then UI.COLORS.bad else UI.COLORS.text
		coins.Text = `🪙 {numberOf(player, "Coins")}`
	end
	for _, name in { "Phase", "Night" } do
		workspace:GetAttributeChangedSignal(name):Connect(refreshPhase)
	end
	for _, name in { "Quota", "Deposited" } do
		workspace:GetAttributeChangedSignal(name):Connect(refreshBar)
	end
	for _, name in { "Carrying", "Coins", "LevelBag" } do
		player:GetAttributeChangedSignal(name):Connect(refreshStats)
	end
	refreshPhase()
	refreshStats()
	buildNotices(gui)

	local useWater = ReplicatedStorage:WaitForChild(Remotes.FOLDER):WaitForChild("UseWater") :: RemoteEvent
	water.Activated:Connect(function()
		useWater:FireServer()
	end)
	ContextActionService:BindAction("UseWater", function(_, state)
		if state == Enum.UserInputState.Begin then
			useWater:FireServer()
		end
		return Enum.ContextActionResult.Pass
	end, false, Enum.KeyCode.Q, Enum.KeyCode.ButtonX)

	task.spawn(function()
		while true do
			local now = workspace:GetServerTimeNow()
			local phase = workspace:GetAttribute("Phase")
			local left = math.max(math.ceil(numberOf(workspace, "EndsAt") - now), 0)
			setText(timer, `{left // 60}:{string.format("%02d", left % 60)}`)
			timer.TextColor3 = if phase == "Night" and left <= 30 then UI.COLORS.bad else UI.COLORS.text

			local wait = math.ceil(numberOf(player, "WaterReadyAt") - now)
			local ready = wait <= 0 and phase == "Night"
			setText(water, if wait > 0 then `💧 {wait}` else "💧 น้ำมนต์ [Q]")
			water.BackgroundColor3 = if ready then UI.COLORS.water else UI.COLORS.disabled
			task.wait(0.1)
		end
	end)
end

return HUD
