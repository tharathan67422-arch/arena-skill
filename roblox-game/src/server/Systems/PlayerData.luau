--!strict
-- โหลด/เซฟข้อมูลผู้เล่น: UpdateAsync + retry + session lock + autosave + BindToClose
local DataStoreService = game:GetService("DataStoreService")
local HttpService = game:GetService("HttpService")
local Players = game:GetService("Players")
local ReplicatedStorage = game:GetService("ReplicatedStorage")
local RunService = game:GetService("RunService")

local Config = require(ReplicatedStorage.Shared.Config)
local Types = require(ReplicatedStorage.Shared.Types)

type Profile = Types.Profile
type Session = { profile: Profile, saving: boolean }

local STORE_NAME = "PlayerData_v1"
local VERSION = 1
local AUTOSAVE_SECONDS = 60
local LOCK_STALE_SECONDS = 180
local LOAD_ATTEMPTS = 5

-- ไม่ใช้ JobId เพราะใน Studio เป็นค่าว่าง
local SERVER_ID = HttpService:GenerateGUID(false)

local PlayerData = {}

local sessions: { [Player]: Session } = {}
local loadedCallbacks: { (Player) -> () } = {}
local store: DataStore? = nil
local closing = false

local function keyFor(player: Player): string
	return `player_{player.UserId}`
end

local function newProfile(): Profile
	return { version = VERSION, coins = 0, bestNight = 0, levels = {} }
end

local function readNumber(value: unknown, default: number): number
	if typeof(value) == "number" and value == value and value >= 0 then
		return math.floor(value)
	end
	return default
end

local function decode(saved: any): Profile
	local profile = newProfile()
	if typeof(saved) ~= "table" then
		return profile
	end
	profile.coins = readNumber(saved.coins, 0)
	profile.bestNight = readNumber(saved.bestNight, 0)
	if typeof(saved.levels) == "table" then
		for id, upgrade in Config.Upgrades do
			profile.levels[id] = math.min(readNumber(saved.levels[id], 0), upgrade.maxLevel)
		end
	end
	return profile
end

-- คืน profile ถ้าจองสำเร็จ, nil ถ้าโหลดไม่ได้หรือเซิร์ฟเวอร์อื่นยังถืออยู่
local function claim(dataStore: DataStore, player: Player): Profile?
	for attempt = 1, LOAD_ATTEMPTS do
		local claimed: Profile? = nil
		local ok, err = pcall(function()
			dataStore:UpdateAsync(keyFor(player), function(current: any)
				claimed = nil
				local record = if typeof(current) == "table" then current else {}
				local lock = record.lock
				if
					typeof(lock) == "table"
					and lock.server ~= SERVER_ID
					and os.time() - readNumber(lock.time, 0) < LOCK_STALE_SECONDS
				then
					return nil
				end
				record.lock = { server = SERVER_ID, time = os.time() }
				claimed = decode(record.data)
				return record
			end)
		end)
		if ok and claimed then
			return claimed
		end
		if not ok then
			warn(
				`[PlayerData] โหลดครั้งที่ {attempt} ไม่สำเร็จ: {err}`
			)
		end
		if attempt < LOAD_ATTEMPTS then
			task.wait(2 ^ attempt)
			if player.Parent ~= Players then
				return nil
			end
		end
	end
	return nil
end

local function write(player: Player, profile: Profile, release: boolean)
	local dataStore = store
	if not dataStore then
		return
	end
	for attempt = 1, 4 do
		local ok, err = pcall(function()
			dataStore:UpdateAsync(keyFor(player), function(current: any)
				local record = if typeof(current) == "table" then current else {}
				local lock = record.lock
				if typeof(lock) == "table" and lock.server ~= SERVER_ID then
					return nil -- เซิร์ฟเวอร์อื่นรับช่วงไปแล้ว ห้ามเขียนทับ
				end
				record.data = {
					version = profile.version,
					coins = profile.coins,
					bestNight = profile.bestNight,
					levels = table.clone(profile.levels),
				}
				record.lock = if release then nil else { server = SERVER_ID, time = os.time() }
				return record
			end)
		end)
		if ok then
			return
		end
		warn(`[PlayerData] เซฟครั้งที่ {attempt} ไม่สำเร็จ: {err}`)
		if attempt < 4 then
			task.wait(2 ^ (attempt - 1))
		end
	end
end

-- ค่าที่ไคลเอนต์ใช้แสดงผล ส่งผ่าน Attribute (เซิร์ฟเวอร์ไม่เคยอ่านกลับ)
local function publish(player: Player, profile: Profile)
	player:SetAttribute("Coins", profile.coins)
	for id in Config.Upgrades do
		player:SetAttribute(`Level{id}`, profile.levels[id] or 0)
	end
	local stats = player:FindFirstChild("leaderstats")
	if stats then
		(stats:FindFirstChild("เหรียญ") :: IntValue).Value = profile.coins;
		(stats:FindFirstChild("คืนสูงสุด") :: IntValue).Value = profile.bestNight
	end
end

local function createLeaderstats(player: Player)
	local stats = Instance.new("Folder")
	stats.Name = "leaderstats"
	for _, name in { "เหรียญ", "คืนสูงสุด" } do
		local value = Instance.new("IntValue")
		value.Name = name
		value.Parent = stats
	end
	stats.Parent = player
end

local function onPlayerAdded(player: Player)
	local profile: Profile?
	if store then
		profile = claim(store, player)
	else
		profile = newProfile()
	end

	if not profile then
		-- ห้ามปล่อยให้เล่นด้วยข้อมูลเปล่า ไม่งั้นจะเซฟทับของจริง
		if player.Parent == Players then
			player:Kick(
				"โหลดข้อมูลไม่สำเร็จ กรุณาเข้าเกมใหม่อีกครั้งในสักครู่"
			)
		end
		return
	end
	if player.Parent ~= Players or closing then
		write(player, profile, true)
		return
	end

	sessions[player] = { profile = profile, saving = false }
	createLeaderstats(player)
	publish(player, profile)
	for _, callback in loadedCallbacks do
		task.spawn(callback, player)
	end

	while true do
		task.wait(AUTOSAVE_SECONDS + player.UserId % 10)
		local session = sessions[player]
		if not session then
			return
		end
		session.saving = true
		write(player, session.profile, false)
		session.saving = false
	end
end

local function release(player: Player)
	local session = sessions[player]
	if not session then
		return
	end
	sessions[player] = nil
	-- รอ autosave ที่ค้างอยู่ก่อน ไม่งั้นมันอาจจองล็อกกลับหลังเราปล่อย
	while session.saving do
		task.wait(0.1)
	end
	write(player, session.profile, true)
end

function PlayerData.get(player: Player): Profile?
	local session = sessions[player]
	return if session then session.profile else nil
end

function PlayerData.level(player: Player, id: Types.UpgradeId): number
	local profile = PlayerData.get(player)
	return if profile then profile.levels[id] or 0 else 0
end

function PlayerData.addCoins(player: Player, amount: number)
	local profile = PlayerData.get(player)
	if profile then
		profile.coins += amount
		publish(player, profile)
	end
end

function PlayerData.recordNight(player: Player, night: number)
	local profile = PlayerData.get(player)
	if profile and night > profile.bestNight then
		profile.bestNight = night
		publish(player, profile)
	end
end

-- หักเงินและเพิ่มเลเวลในขั้นตอนเดียว ไม่มี yield คั่น
function PlayerData.buyLevel(player: Player, id: Types.UpgradeId, cost: number): boolean
	local profile = PlayerData.get(player)
	if not profile or profile.coins < cost then
		return false
	end
	profile.coins -= cost
	profile.levels[id] = (profile.levels[id] or 0) + 1
	publish(player, profile)
	return true
end

function PlayerData.onLoaded(callback: (Player) -> ())
	table.insert(loadedCallbacks, callback)
end

function PlayerData.start()
	local ok, result = pcall(function()
		return DataStoreService:GetDataStore(STORE_NAME)
	end)
	if ok and RunService:IsStudio() then
		-- ใน Studio ถ้าไม่ได้เปิด API access จะอ่านไม่ได้ ให้เล่นแบบไม่เซฟแทน
		ok, result = pcall(function()
			local dataStore = result :: DataStore
			dataStore:GetAsync("studio_probe")
			return dataStore
		end)
	end
	if ok then
		store = result :: DataStore
	elseif RunService:IsStudio() then
		warn(
			"[PlayerData] Studio ใช้ DataStore ไม่ได้ รอบนี้เล่นได้ปกติแต่จะไม่เซฟ"
		)
	else
		error(`[PlayerData] เปิด DataStore ไม่ได้: {result}`)
	end

	Players.PlayerAdded:Connect(onPlayerAdded)
	Players.PlayerRemoving:Connect(release)
	for _, player in Players:GetPlayers() do
		task.spawn(onPlayerAdded, player)
	end

	game:BindToClose(function()
		closing = true
		local pending = 0
		for player in table.clone(sessions) do
			pending += 1
			task.spawn(function()
				release(player)
				pending -= 1
			end)
		end
		local deadline = os.clock() + 25
		while pending > 0 and os.clock() < deadline do
			task.wait(0.1)
		end
	end)
end

return PlayerData
