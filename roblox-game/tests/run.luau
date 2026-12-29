-- ทดสอบเกมนอก Studio: lune run tests/run.luau <place.rbxlx> [ไฟล์ json สำหรับ dump ชิ้นส่วน]
-- โหลดไฟล์เกมจริง แล้วจำลองเฉพาะ API ที่มีแต่ในเอนจิน (signal, DataStore, Humanoid ฯลฯ)
local fs = require("@lune/fs")
local luau = require("@lune/luau")
local process = require("@lune/process")
local roblox = require("@lune/roblox")
local serde = require("@lune/serde")
local task = require("@lune/task")

local game = roblox.deserializePlace(fs.readFile(process.args[1]))
local workspace = game:GetService("Workspace")
local Players = game:GetService("Players")
local ReplicatedStorage = game:GetService("ReplicatedStorage")

-- error ใน thread ใดก็ตามต้องทำให้เทสต์ล้มทันที
local function guarded(fn)
	return function(...)
		local results = table.pack(xpcall(fn, function(err)
			return debug.traceback(tostring(err))
		end, ...))
		if not results[1] then
			print("FAIL: error ใน thread:", results[2])
			process.exit(1)
		end
		return table.unpack(results, 2, results.n)
	end
end

local function check(condition: any, message: string)
	if not condition then
		error(`FAIL: {message}`, 2)
	end
	print(`  ok  {message}`)
end

---------------------------------------------------------------- signals
local function newSignal()
	local signal = { handlers = {} }
	function signal:Connect(handler)
		self.handlers[handler] = true
		return {
			Disconnect = function()
				self.handlers[handler] = nil
			end,
		}
	end
	function signal:Once(handler)
		local connection
		connection = self:Connect(function(...)
			connection.Disconnect()
			handler(...)
		end)
		return connection
	end
	function signal:Wait()
		task.wait(0.05)
	end
	function signal:Fire(...)
		for handler in table.clone(self.handlers) do
			task.spawn(guarded(handler), ...)
		end
	end
	return signal
end

local signals = {}
local function signalOf(instance, name)
	-- userdata ของ lune ไม่คงที่ ใช้เป็น key ไม่ได้ ต้องเทียบด้วย ==
	for _, entry in signals do
		if entry.name == name and entry.instance == instance then
			return entry.signal
		end
	end
	local signal = newSignal()
	table.insert(signals, { instance = instance, name = name, signal = signal })
	return signal
end
local function event(class: string, name: string)
	roblox.implementProperty(class, name, function(instance)
		return signalOf(instance, name)
	end)
end
event("Players", "PlayerAdded")
event("Players", "PlayerRemoving")
event("RunService", "Heartbeat")
event("RunService", "RenderStepped")
event("Player", "CharacterAdded")
event("Humanoid", "Died")
event("RemoteEvent", "OnServerEvent")
event("RemoteEvent", "OnClientEvent")
event("Instance", "ChildAdded")
event("Instance", "ChildRemoved")
for _, name in { "Activated", "MouseButton1Down", "MouseButton1Up", "MouseLeave" } do
	event("GuiButton", name)
end
roblox.implementMethod("Instance", "GetAttributeChangedSignal", function(instance, name)
	return signalOf(instance, `attr:{name}`)
end)

---------------------------------------------------------------- engine methods
local method = roblox.implementMethod
method("Instance", "WaitForChild", function(instance, name)
	for _ = 1, 100 do
		local child = instance:FindFirstChild(name)
		if child then
			return child
		end
		task.wait(0.01)
	end
	error(`WaitForChild หมดเวลา: {name}`)
end)
local clockStart = os.clock()
method("Workspace", "GetServerTimeNow", function()
	return 1000 + os.clock() - clockStart
end)
local bulkMoves = 0
method("Workspace", "BulkMoveTo", function(_, parts, cframes)
	bulkMoves += 1
	assert(#parts == #cframes)
	for index, part in parts do
		part.CFrame = cframes[index]
	end
end)
local fills = {}
for _, name in { "FillBlock", "FillCylinder" } do
	method("Terrain", name, function(_, cframe, ...)
		local arguments = { ... }
		table.insert(fills, {
			at = { cframe.X, cframe.Y, cframe.Z },
			size = if name == "FillBlock"
				then { arguments[1].X, arguments[1].Y, arguments[1].Z }
				else { arguments[2] * 2, arguments[1], arguments[2] * 2 },
			round = name == "FillCylinder",
			material = arguments[#arguments].Name,
		})
	end)
end
method("HttpService", "GenerateGUID", function()
	return "server-A"
end)
method("RunService", "IsStudio", function()
	return false
end)
local currentPlayers = {}
method("Players", "GetPlayers", function()
	return table.clone(currentPlayers)
end)
local notices = {}
method("RemoteEvent", "FireClient", function(remote, player, ...)
	table.insert(notices, { ... })
	signalOf(remote, "OnClientEvent"):Fire(...)
end)
method("RemoteEvent", "FireAllClients", function(remote, ...)
	table.insert(notices, { ... })
	signalOf(remote, "OnClientEvent"):Fire(...)
end)
method("TweenService", "Create", function(_, instance, _info, goal)
	return {
		Completed = newSignal(),
		Play = function(self)
			for name, value in goal do
				instance[name] = value
			end
			self.Completed:Fire()
		end,
	}
end)
method("ContextActionService", "BindAction", function() end)
method("Sound", "Play", function() end)
method("Humanoid", "TakeDamage", function(humanoid, amount)
	humanoid.Health = math.max(humanoid.Health - amount, 0)
	if humanoid.Health <= 0 then
		signalOf(humanoid, "Died"):Fire()
	end
end)
local closers = {}
method("DataModel", "BindToClose", function(_, callback)
	table.insert(closers, callback)
end)

local saved = {}
local failNext = 0
local dataStore = {}
function dataStore:UpdateAsync(key, transform)
	if failNext > 0 then
		failNext -= 1
		error("จำลอง DataStore ล่ม")
	end
	local current = if saved[key] then serde.decode("json", saved[key]) else nil
	local result = transform(current)
	if result ~= nil then
		saved[key] = serde.encode("json", result)
	end
	return result
end
method("DataStoreService", "GetDataStore", function()
	return dataStore
end)

-- ตัวผู้เล่นเป็นตารางธรรมดา เพราะ lune สร้าง Player ที่มี UserId/Character ไม่ได้ครบ
local function newPlayer(name: string, id: number)
	local attributes = {}
	local children = {}
	local player = {
		DisplayName = name,
		UserId = id,
		Parent = Players,
		Character = nil :: any,
		CharacterAdded = newSignal(),
		kicked = false,
	}
	function player:SetAttribute(key, value)
		attributes[key] = value
	end
	function player:GetAttribute(key)
		return attributes[key]
	end
	function player:GetAttributeChangedSignal()
		return newSignal()
	end
	function player:FindFirstChild(key)
		return children[key]
	end
	function player:Kick()
		self.kicked = true
	end
	function player:LoadCharacter()
		if self.Character then
			self.Character:Destroy()
		end
		local character = roblox.Instance.new("Model")
		local root = roblox.Instance.new("Part")
		root.Name = "HumanoidRootPart"
		root.CFrame = roblox.CFrame.new(20, 3, 0)
		root.Parent = character
		local humanoid = roblox.Instance.new("Humanoid")
		humanoid.MaxHealth = 100
		humanoid.Health = 100
		humanoid.Parent = character
		character.Parent = workspace
		self.Character = character
		self.CharacterAdded:Fire(character)
	end
	player.children = children
	return player
end
local function join(player)
	table.insert(currentPlayers, player)
	Players.PlayerAdded:Fire(player)
end
local function leave(player)
	table.remove(currentPlayers, table.find(currentPlayers, player))
	Players.PlayerRemoving:Fire(player)
	player.Parent = nil
end

---------------------------------------------------------------- module loader
local FakeRandom = {}
FakeRandom.new = function(seed: number?)
	local state = seed or 7
	local function unit()
		state = (state * 1103515245 + 12345) % 2147483648
		return state / 2147483648
	end
	return {
		NextNumber = function(_, low, high)
			return (low or 0) + unit() * ((high or 1) - (low or 0))
		end,
		NextInteger = function(_, low, high)
			return low + math.floor(unit() * (high - low + 1))
		end,
	}
end

local cache = {}
local environment
local function load(module)
	local path = module:GetFullName()
	if cache[path] == nil then
		local globals = table.clone(environment)
		globals.script = module
		-- lune อ่าน BasePart.Position ไม่ได้ (มีแต่ CFrame) จึงแปลงเฉพาะตอนทดสอบ
		local source = module.Source
		for _, name in { "root", "Root", "talisman" } do
			source = source:gsub(`{name}%.Position`, `{name}.CFrame.Position`)
		end
		source = source:gsub("Players%.LocalPlayer", "LocalPlayer")
		local run = luau.load(source, {
			debugName = path,
			environment = globals,
			injectGlobals = false,
		})
		cache[path] = { run() }
	end
	return cache[path][1]
end

-- Instance.new ที่รับ Parent เป็นผู้เล่นจำลองได้ (leaderstats, PlayerGui)
local InstanceApi = { new = roblox.Instance.new }
environment = {
	game = game,
	workspace = workspace,
	require = load,
	task = {
		wait = task.wait,
		spawn = function(fn, ...)
			return task.spawn(guarded(fn), ...)
		end,
		delay = function(seconds, fn, ...)
			return task.delay(seconds, guarded(fn), ...)
		end,
	},
	Random = FakeRandom,
	Instance = InstanceApi,
	typeof = roblox.typeof or typeof,
	warn = function(...)
		print("  warn", ...)
	end,
}
for _, name in
	{
		"Vector3",
		"Vector2",
		"CFrame",
		"Color3",
		"Enum",
		"UDim",
		"UDim2",
		"NumberSequence",
		"NumberSequenceKeypoint",
		"ColorSequence",
		"NumberRange",
	}
do
	environment[name] = (roblox :: any)[name]
end
-- CFrame.lookAt ของ lune 0.10 คืนเมทริกซ์กลับด้าน จึงคำนวณเองให้ตรงกับเอนจิน
environment.CFrame = setmetatable({
	lookAt = function(at, target, up)
		local back = (at - target).Unit
		local right = (up or roblox.Vector3.new(0, 1, 0)):Cross(back).Unit
		return roblox.CFrame.fromMatrix(at, right, back:Cross(right), back)
	end,
}, {
	__index = function(_, key)
		return (roblox.CFrame :: any)[key]
	end,
})
-- TweenInfo ไม่มีใน lune
environment.TweenInfo = {
	new = function()
		return {}
	end,
}
for _, name in
	{
		"math",
		"table",
		"string",
		"os",
		"pcall",
		"error",
		"assert",
		"print",
		"select",
		"setmetatable",
		"tostring",
		"tonumber",
		"type",
		"next",
		"pairs",
		"ipairs",
	}
do
	environment[name] = ({
		math = math,
		table = table,
		string = string,
		os = os,
		pcall = pcall,
		error = error,
		assert = assert,
		print = print,
		select = select,
		setmetatable = setmetatable,
		tostring = tostring,
		tonumber = tonumber,
		type = type,
		next = next,
		pairs = pairs,
		ipairs = ipairs,
	} :: any)[name]
end

---------------------------------------------------------------- สูตร
guarded(function()
	print("Rules")
	local Shared = ReplicatedStorage.Shared
	local Config = load(Shared.Config)
	local Rules = load(Shared.Util.Rules)
	check(
		Rules.quota(1, 1) == 6 and Rules.quota(99, 9) == 24,
		"เป้าผ้ายันต์มีเพดาน"
	)
	check(
		Rules.quota(99, 9) + Config.Round.extraTalismans <= Config.Map.freePoints,
		"จุดวางพอสำหรับเป้าสูงสุด"
	)
	for id, upgrade in Config.Upgrades do
		local last = 0
		for level = 0, upgrade.maxLevel - 1 do
			local cost = Rules.upgradeCost(id, level)
			assert(cost > last, id)
			last = cost
		end
		check(
			Rules.upgradeCost(id, upgrade.maxLevel) == nil,
			`{id} ราคาเพิ่มทุกขั้นและมีขั้นสูงสุด`
		)
	end
	check(
		Rules.waterCooldown(Config.Upgrades.Water.maxLevel) > Config.Water.stunSeconds,
		"น้ำมนต์สะกดผีถาวรไม่ได้"
	)

	---------------------------------------------------------------- เซิร์ฟเวอร์จริง
	print("Server")
	-- ให้คนที่กำลังพักมีเวลาพอทดสอบ แต่ไม่ต้องรอนาน
	Config.Round.intermissionSeconds = 0.5
	Config.Round.nightSeconds = 6
	Config.Round.resultSeconds = 0.5
	Config.Player.respawnSeconds = 0.3

	local server = game:GetService("ServerScriptService").Server
	load(server)
	local Systems = server.Systems
	local PlayerData = load(Systems.PlayerData)
	local Talismans = load(Systems.Talismans)
	local Ghosts = load(Systems.Ghosts)

	local map = workspace.Map
	check(#map.Houses:GetChildren() >= 8, `มีบ้าน {#map.Houses:GetChildren()} หลัง`)
	check(#map:GetDescendants() < 4000, `แผนที่ {#map:GetDescendants()} ชิ้น`)

	local heartbeat = game:GetService("RunService").Heartbeat
	local beating = true
	task.spawn(function()
		while beating do
			heartbeat:Fire(1 / 30)
			task.wait(1 / 30)
		end
	end)

	local function until_(message, predicate, timeout: number?)
		local deadline = os.clock() + (timeout or 8)
		while not predicate() do
			if os.clock() > deadline then
				error(`FAIL (หมดเวลา): {message}`, 2)
			end
			task.wait(0.02)
		end
		print(`  ok  {message}`)
	end

	local remotes = ReplicatedStorage.Remotes
	local function fire(name, player, argument)
		remotes:FindFirstChild(name).OnServerEvent:Fire(player, argument)
		task.wait(0.05)
	end
	local function moveTo(player, position)
		player.Character.HumanoidRootPart.CFrame = roblox.CFrame.new(position)
	end
	local function phaseIs(phase)
		return function()
			return workspace:GetAttribute("Phase") == phase
		end
	end

	-- leaderstats ปลอม: ให้ FindFirstChild คืนตัวที่สร้างไว้
	local realNew = InstanceApi.new
	InstanceApi.new = function(class)
		if class == "Folder" then
			local stats = {}
			local fake = { Name = "" }
			function fake:FindFirstChild(name)
				return stats[name]
			end
			return setmetatable({ add = stats }, {
				__index = fake,
				__newindex = function(self, key, value)
					if key == "Parent" then
						value.children[fake.Name] = self
					else
						(fake :: any)[key] = value
					end
				end,
			})
		elseif class == "IntValue" then
			local values = { Name = "", Value = 0 }
			return setmetatable({}, {
				__index = values,
				__newindex = function(self, key, value)
					if key == "Parent" then
						value.add[values.Name] = self
					else
						(values :: any)[key] = value
					end
				end,
			})
		end
		return realNew(class)
	end

	local alice = newPlayer("อลิซ", 1)
	failNext = 1
	join(alice)
	until_(
		"โหลดข้อมูลได้แม้ DataStore ล่มครั้งแรก",
		function()
			return PlayerData.get(alice) ~= nil and alice.Character ~= nil
		end
	)
	until_("เริ่มกลางคืน", phaseIs("Night"))
	local quota = workspace:GetAttribute("Quota")
	local folder = workspace.Talismans
	check(
		#folder:GetChildren() == quota + Config.Round.extraTalismans,
		"วางผ้ายันต์ครบ"
	)
	check(
		#workspace.Ghosts:GetChildren() == Rules.ghostCounts(1).Krasue,
		"ผีเกิดตามจำนวน"
	)

	-- เอาผีออกก่อน เพื่อทดสอบการเก็บอย่างเดียว
	Ghosts.finish()
	for index = 1, 4 do
		local talisman = folder:GetChildren()[1]
		if talisman then
			moveTo(alice, talisman.CFrame.Position)
			task.wait(0.15)
		end
	end
	check(
		alice:GetAttribute("Carrying") == 3,
		"ถือได้ไม่เกินขนาดย่าม"
	)
	local before = #folder:GetChildren()
	alice.Character.Humanoid:TakeDamage(999)
	task.wait(0.05)
	check(
		alice:GetAttribute("Carrying") == 0 and #folder:GetChildren() == before + 3,
		"ตายแล้วผ้ายันต์ตกคืนครบ"
	)
	until_("เกิดใหม่ที่วัด", function()
		return alice.Character.Humanoid.Health == 100
	end)

	while workspace:GetAttribute("Phase") == "Night" and Talismans.depositedCount() < quota do
		for _ = 1, 3 do
			local talisman = folder:GetChildren()[1]
			moveTo(alice, talisman.CFrame.Position)
			task.wait(0.12)
		end
		moveTo(alice, roblox.Vector3.new(0, 5, 0))
		task.wait(0.15)
	end
	until_("ถวายครบแล้วชนะ", phaseIs("Won"), 2)
	local coins = PlayerData.get(alice).coins
	check(
		coins >= quota * 10 + Rules.winReward(1, true),
		`ได้เหรียญถูกต้อง ({coins})`
	)
	check(PlayerData.get(alice).bestNight == 1, "บันทึกคืนสูงสุด")

	fire("BuyUpgrade", alice, "Speed")
	check(PlayerData.level(alice, "Speed") == 1, "ซื้ออัปเกรดได้")
	check(
		PlayerData.get(alice).coins == coins - Rules.upgradeCost("Speed", 0),
		"หักเหรียญตามราคาเซิร์ฟเวอร์"
	)
	check(
		alice.Character.Humanoid.WalkSpeed == Rules.walkSpeed(1),
		"ความเร็วเพิ่มจริง"
	)
	local snapshot = serde.encode("json", PlayerData.get(alice))
	for _, bad in { 5, "ไม่มีจริง", {}, 0 / 0 } do
		fire("BuyUpgrade", alice, bad)
	end
	fire("BuyUpgrade", alice, nil)
	check(
		serde.encode("json", PlayerData.get(alice)) == snapshot,
		"ข้อมูลปลอมจากไคลเอนต์ไม่มีผล"
	)

	print("Ghosts")
	until_("คืนที่ 2 เริ่ม", function()
		return workspace:GetAttribute("Night") == 2 and workspace:GetAttribute("Phase") == "Night"
	end)
	check(
		#workspace.Ghosts:GetChildren() == Rules.ghostCounts(2).Krasue + Rules.ghostCounts(2).Pret,
		"คืนที่ 2 มีเปรตเพิ่ม"
	)
	local ghost = workspace.Ghosts:GetChildren()[1]
	moveTo(alice, ghost.CFrame.Position + roblox.Vector3.new(6, 0, 0))
	until_("ผีไล่และทำดาเมจ", function()
		return alice.Character.Humanoid.Health < 100
	end, 3)
	alice.Character.Humanoid.Health = 100
	moveTo(alice, ghost.CFrame.Position + roblox.Vector3.new(4, 0, 0))
	fire("UseWater", alice)
	until_("น้ำมนต์สะกดผี", function()
		return ghost:GetAttribute("State") == "Stunned"
	end, 1)
	local readyAt = alice:GetAttribute("WaterReadyAt")
	fire("UseWater", alice)
	check(
		alice:GetAttribute("WaterReadyAt") == readyAt,
		"น้ำมนต์ติดคูลดาวน์"
	)
	moveTo(alice, roblox.Vector3.new(20, 3, 0))
	alice.Character.Humanoid.Health = 100
	until_("หมดเวลาแล้วแพ้", phaseIs("Lost"), 8)
	check(alice.Character.Humanoid.Health == 100, "ในเขตวัดไม่โดนผี")
	until_("แพ้แล้วกลับคืนที่ 1", function()
		return workspace:GetAttribute("Night") == 1
	end, 3)

	---------------------------------------------------------------- ไคลเอนต์จริง
	print("Client")
	local gui = roblox.Instance.new("Folder")
	gui.Name = "PlayerGui"
	gui.Parent = workspace
	function alice:WaitForChild()
		return gui
	end
	environment.LocalPlayer = alice
	local serverNew = InstanceApi.new
	InstanceApi.new = roblox.Instance.new
	load(game:GetService("StarterPlayer").StarterPlayerScripts.Client)
	local GhostFX = workspace.GhostVisuals
	Ghosts.begin(5)
	for _, root in workspace.Ghosts:GetChildren() do
		workspace.Ghosts.ChildAdded:Fire(root)
	end
	-- สี่เฟรม เพราะผีที่อยู่ไกลอัปเดตทุก 4 เฟรม
	for _ = 1, 4 do
		game:GetService("RunService").RenderStepped:Fire(1 / 60)
	end
	task.wait(0.05)
	-- วัดจากกล้องเหมือนที่ GhostFX ทำ: ใกล้ต้องเห็น ไกลเกินระยะต้องซ่อน
	local eye = workspace.CurrentCamera.CFrame.Position
	local near = 0
	for _, root in workspace.Ghosts:GetChildren() do
		if (root.CFrame.Position - eye).Magnitude < 190 then
			near += 1
		end
	end
	check(
		near > 0 and #GhostFX:GetChildren() == near,
		`วาดเฉพาะผีในระยะมองเห็น ({near} ตน)`
	)
	Ghosts.stunAround(roblox.Vector3.new(), 999, 5)
	task.wait(0.15)
	game:GetService("RunService").RenderStepped:Fire(1 / 60)
	check(true, "เปลี่ยนสีผีตอนโดนน้ำมนต์ไม่ error")
	check(bulkMoves > 0, "ขยับตัวผีได้")
	check(
		gui:FindFirstChild("HUD") and gui:FindFirstChild("Shop"),
		"สร้าง HUD และร้านค้า"
	)
	for _, kind in { "Pickup", "Deposit", "Water", "Hit", "Buy" } do
		remotes.Effect.OnClientEvent:Fire(kind, roblox.Vector3.new(0, 5, 0))
	end
	task.wait(0.05)
	check(true, "เอฟเฟกต์ทุกแบบไม่ error")

	if process.args[2] then
		local parts = {}
		local function dump(container, group)
			for _, part in container:GetDescendants() do
				if part:IsA("BasePart") and part.Transparency < 1 then
					table.insert(parts, {
						group = group,
						ellipsoid = part:FindFirstChildOfClass("SpecialMesh") ~= nil,
						light = if part:FindFirstChildOfClass("PointLight")
							then {
								part:FindFirstChildOfClass("PointLight").Range,
								part:FindFirstChildOfClass("PointLight").Brightness,
							}
							else nil,
						wedge = part.ClassName == "WedgePart",
						shape = if part.ClassName == "Part" then part.Shape.Name else "Block",
						size = { part.Size.X, part.Size.Y, part.Size.Z },
						cf = { part.CFrame:GetComponents() },
						color = { part.Color.R, part.Color.G, part.Color.B },
						neon = part.Material.Name == "Neon",
						alpha = 1 - part.Transparency,
					})
				end
			end
		end
		dump(map, "map")
		-- ผีแต่ละชนิด ท่าปกติและท่าไล่ วางที่จุดศูนย์กลาง
		for kind, builder in
			load(game:GetService("StarterPlayer").StarterPlayerScripts.Client.Controllers.GhostModels)
		do
			local rig = builder()
			for _, mode in { "idle", "chase" } do
				local pose = rig.pose(2.2, mode == "chase")
				local world = {}
				for index, bone in rig.bones do
					local base = if bone.parent == 0 then roblox.CFrame.new() else world[bone.parent]
					world[index] = base * bone.rest * (pose[bone.name] or roblox.CFrame.new())
				end
				for _, piece in rig.pieces do
					table.insert(parts, {
						group = `{kind}_{mode}`,
						wedge = false,
						ellipsoid = piece.kind == "Ellipsoid",
						shape = piece.kind,
						size = { piece.size.X, piece.size.Y, piece.size.Z },
						cf = { (world[piece.bone] * piece.offset):GetComponents() },
						color = { piece.color.R, piece.color.G, piece.color.B },
						neon = piece.neon == true,
						alpha = 1,
						light = if piece.light then { piece.light, 2 } else nil,
						shine = piece.reflectance or 0,
					})
				end
			end
		end
		fs.writeFile(process.args[2], serde.encode("json", { parts = parts, fills = fills }))
	end

	---------------------------------------------------------------- การเซฟ
	print("Save")
	InstanceApi.new = serverNew
	local expected = PlayerData.get(alice).coins
	leave(alice)
	task.wait(0.1)
	local record = serde.decode("json", saved["player_1"])
	check(
		record.data.coins == expected and record.data.levels.Speed == 1,
		"ออกเกมแล้วเซฟครบ"
	)
	check(record.lock == nil, "ปล่อยล็อกหลังเซฟ")

	saved["player_2"] = serde.encode("json", {
		data = { coins = 777, levels = {} },
		lock = { server = "server-B", time = os.time() },
	})
	local bob = newPlayer("บ๊อบ", 2)
	join(bob)
	task.wait(0.5)
	check(
		PlayerData.get(bob) == nil and bob.Character == nil,
		"เซิร์ฟเวอร์อื่นถือข้อมูลอยู่ ไม่ให้เล่นด้วยข้อมูลเปล่า"
	)
	local other = serde.decode("json", saved["player_2"])
	other.lock = nil
	saved["player_2"] = serde.encode("json", other)
	until_(
		"พอปล่อยล็อกแล้วโหลดของเดิมได้",
		function()
			local profile = PlayerData.get(bob)
			return profile and profile.coins == 777
		end
	)
	for _, close in closers do
		close()
	end
	check(
		serde.decode("json", saved["player_2"]).lock == nil,
		"ปิดเซิร์ฟเวอร์แล้วเซฟและปล่อยล็อก"
	)

	beating = false
	print("ผ่านทั้งหมด")
	process.exit(0)
end)()
