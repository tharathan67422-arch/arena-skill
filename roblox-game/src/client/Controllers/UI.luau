--!strict
-- ชิ้นส่วน UI ที่ใช้ร่วมกัน
local Players = game:GetService("Players")
local TweenService = game:GetService("TweenService")

local UI = {}

UI.COLORS = {
	panel = Color3.fromRGB(24, 20, 34),
	card = Color3.fromRGB(40, 34, 54),
	gold = Color3.fromRGB(255, 206, 96),
	text = Color3.fromRGB(246, 238, 222),
	muted = Color3.fromRGB(172, 162, 184),
	good = Color3.fromRGB(128, 226, 150),
	bad = Color3.fromRGB(255, 108, 100),
	water = Color3.fromRGB(96, 190, 255),
	disabled = Color3.fromRGB(84, 78, 98),
}

UI.FAST = TweenInfo.new(0.15, Enum.EasingStyle.Quad)
UI.BOUNCY = TweenInfo.new(0.3, Enum.EasingStyle.Back, Enum.EasingDirection.Out)

function UI.screen(name: string, order: number): ScreenGui
	local gui = Instance.new("ScreenGui")
	gui.Name = name
	gui.ResetOnSpawn = false
	gui.DisplayOrder = order
	gui.ZIndexBehavior = Enum.ZIndexBehavior.Sibling
	gui.Parent = Players.LocalPlayer:WaitForChild("PlayerGui")
	return gui
end

function UI.round(target: GuiObject, scale: number)
	local corner = Instance.new("UICorner")
	corner.CornerRadius = UDim.new(scale, 0)
	corner.Parent = target
end

function UI.frame(parent: Instance, position: UDim2, size: UDim2, color: Color3, transparency: number): Frame
	local frame = Instance.new("Frame")
	frame.Position = position
	frame.Size = size
	frame.BackgroundColor3 = color
	frame.BackgroundTransparency = transparency
	frame.BorderSizePixel = 0
	frame.Parent = parent
	return frame
end

-- target เป็น TextLabel หรือ TextButton
local function styleText(target: any, text: string, maxSize: number)
	target.Text = text
	target.TextColor3 = UI.COLORS.text
	target.Font = Enum.Font.GothamBold
	target.TextScaled = true
	local limit = Instance.new("UITextSizeConstraint")
	limit.MaxTextSize = maxSize
	limit.MinTextSize = 8
	limit.Parent = target
end

function UI.label(parent: Instance, position: UDim2, size: UDim2, text: string, maxSize: number): TextLabel
	local label = Instance.new("TextLabel")
	label.Position = position
	label.Size = size
	label.BackgroundTransparency = 1
	styleText(label, text, maxSize)
	label.Parent = parent
	return label
end

function UI.button(parent: Instance, position: UDim2, size: UDim2, text: string, maxSize: number): TextButton
	local button = Instance.new("TextButton")
	button.Position = position
	button.Size = size
	button.BackgroundColor3 = UI.COLORS.card
	button.BorderSizePixel = 0
	styleText(button, text, maxSize)
	button.Parent = parent

	local scale = Instance.new("UIScale")
	scale.Parent = button
	button.MouseButton1Down:Connect(function()
		TweenService:Create(scale, UI.FAST, { Scale = 0.92 }):Play()
	end)
	local function restore()
		TweenService:Create(scale, UI.BOUNCY, { Scale = 1 }):Play()
	end
	button.MouseButton1Up:Connect(restore)
	button.MouseLeave:Connect(restore)
	return button
end

return UI
