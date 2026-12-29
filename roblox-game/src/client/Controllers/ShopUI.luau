--!strict
local ContextActionService = game:GetService("ContextActionService")
local Players = game:GetService("Players")
local ReplicatedStorage = game:GetService("ReplicatedStorage")
local TweenService = game:GetService("TweenService")

local Config = require(ReplicatedStorage.Shared.Config)
local Remotes = require(ReplicatedStorage.Shared.Remotes)
local Rules = require(ReplicatedStorage.Shared.Util.Rules)
local Types = require(ReplicatedStorage.Shared.Types)
local UI = require(script.Parent.UI)

local player = Players.LocalPlayer

local ShopUI = {}

local function numberOf(name: string): number
	local value = player:GetAttribute(name)
	return if typeof(value) == "number" then value else 0
end

local function addCard(list: Instance, id: Types.UpgradeId, buyRemote: RemoteEvent): () -> ()
	local upgrade = Config.Upgrades[id]
	local card = UI.frame(list, UDim2.new(), UDim2.fromScale(1, 0.225), UI.COLORS.card, 0)
	card.LayoutOrder = upgrade.order
	UI.round(card, 0.15)
	UI.label(card, UDim2.fromScale(0.01, 0.15), UDim2.fromScale(0.13, 0.7), upgrade.icon, 40)
	local name = UI.label(card, UDim2.fromScale(0.16, 0.1), UDim2.fromScale(0.5, 0.42), "", 22)
	name.TextXAlignment = Enum.TextXAlignment.Left
	local about =
		UI.label(card, UDim2.fromScale(0.16, 0.54), UDim2.fromScale(0.5, 0.34), upgrade.description, 16)
	about.TextXAlignment = Enum.TextXAlignment.Left
	about.TextColor3 = UI.COLORS.muted
	local buy = UI.button(card, UDim2.fromScale(0.69, 0.18), UDim2.fromScale(0.28, 0.64), "", 20)
	UI.round(buy, 0.25)
	buy.Activated:Connect(function()
		buyRemote:FireServer(id)
	end)

	return function()
		local level = numberOf(`Level{id}`)
		local cost = Rules.upgradeCost(id, level)
		name.Text = `{upgrade.displayName}  {level}/{upgrade.maxLevel}`
		buy.Text = if cost then `🪙 {cost}` else "เต็มแล้ว"
		local affordable = cost ~= nil and numberOf("Coins") >= cost
		buy.BackgroundColor3 = if affordable then UI.COLORS.gold else UI.COLORS.disabled
		buy.TextColor3 = if affordable then UI.COLORS.panel else UI.COLORS.muted
	end
end

function ShopUI.start()
	local gui = UI.screen("Shop", 2)
	local buyRemote = ReplicatedStorage:WaitForChild(Remotes.FOLDER):WaitForChild("BuyUpgrade") :: RemoteEvent

	local toggle = UI.button(
		gui,
		UDim2.fromScale(0.02, 0.28),
		UDim2.fromScale(0.17, 0.1),
		"🛒 ร้านค้า [B]",
		22
	)
	UI.round(toggle, 0.25)

	local panel = UI.frame(gui, UDim2.fromScale(0.5, 0.5), UDim2.fromScale(0.6, 0.72), UI.COLORS.panel, 0.05)
	panel.AnchorPoint = Vector2.new(0.5, 0.5)
	panel.Visible = false
	UI.round(panel, 0.05)
	local limit = Instance.new("UISizeConstraint")
	limit.MaxSize = Vector2.new(620, 540)
	limit.Parent = panel
	local scale = Instance.new("UIScale")
	scale.Parent = panel

	UI.label(
		panel,
		UDim2.fromScale(0.05, 0.03),
		UDim2.fromScale(0.7, 0.11),
		"ร้านของขลัง",
		32
	).TextXAlignment =
		Enum.TextXAlignment.Left
	local close = UI.button(panel, UDim2.fromScale(0.87, 0.03), UDim2.fromScale(0.1, 0.11), "✕", 26)
	UI.round(close, 0.25)

	local list = UI.frame(panel, UDim2.fromScale(0.04, 0.17), UDim2.fromScale(0.92, 0.8), UI.COLORS.panel, 1)
	local layout = Instance.new("UIListLayout")
	layout.SortOrder = Enum.SortOrder.LayoutOrder
	layout.Padding = UDim.new(0.03, 0)
	layout.Parent = list

	local refreshers: { () -> () } = {}
	for id in Config.Upgrades do
		local refresh = addCard(list, id :: any, buyRemote)
		table.insert(refreshers, refresh)
		player:GetAttributeChangedSignal(`Level{id}`):Connect(refresh)
	end
	local function refreshAll()
		for _, refresh in refreshers do
			refresh()
		end
	end
	player:GetAttributeChangedSignal("Coins"):Connect(refreshAll)
	refreshAll()

	local function setOpen(open: boolean)
		panel.Visible = open
		if open then
			scale.Scale = 0.7
			TweenService:Create(scale, UI.BOUNCY, { Scale = 1 }):Play()
		end
	end
	toggle.Activated:Connect(function()
		setOpen(not panel.Visible)
	end)
	close.Activated:Connect(function()
		setOpen(false)
	end)
	ContextActionService:BindAction("ToggleShop", function(_, state)
		if state == Enum.UserInputState.Begin then
			setOpen(not panel.Visible)
		end
		return Enum.ContextActionResult.Pass
	end, false, Enum.KeyCode.B, Enum.KeyCode.ButtonY)
end

return ShopUI
