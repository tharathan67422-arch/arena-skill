--!strict
-- สร้าง RemoteEvent และจำกัดความถี่การยิงของผู้เล่นแต่ละคน
local Players = game:GetService("Players")
local ReplicatedStorage = game:GetService("ReplicatedStorage")

local Remotes = require(ReplicatedStorage.Shared.Remotes)
local Types = require(ReplicatedStorage.Shared.Types)

type Bucket = { tokens: number, last: number }

local Net = {}

local events: { [string]: RemoteEvent } = {}
local buckets: { [Player]: { [string]: Bucket } } = {}

local folder = Instance.new("Folder")
folder.Name = Remotes.FOLDER
for _, name in Remotes.NAMES do
	local event = Instance.new("RemoteEvent")
	event.Name = name
	event.Parent = folder
	events[name] = event
end
folder.Parent = ReplicatedStorage

local function allow(player: Player, key: string, ratePerSecond: number, burst: number): boolean
	local now = os.clock()
	local mine = buckets[player]
	if not mine then
		if player.Parent ~= Players then
			return false
		end
		mine = {}
		buckets[player] = mine
	end
	local bucket = mine[key]
	if not bucket then
		bucket = { tokens = burst, last = now }
		mine[key] = bucket
	end
	bucket.tokens = math.min(burst, bucket.tokens + (now - bucket.last) * ratePerSecond)
	bucket.last = now
	if bucket.tokens < 1 then
		return false
	end
	bucket.tokens -= 1
	return true
end

function Net.on(
	name: Remotes.RemoteName,
	ratePerSecond: number,
	burst: number,
	handler: (Player, unknown) -> ()
)
	events[name].OnServerEvent:Connect(function(player: Player, argument: unknown)
		if allow(player, name, ratePerSecond, burst) then
			handler(player, argument)
		end
	end)
end

function Net.notice(player: Player, text: string, kind: Types.NoticeKind)
	events.Notice:FireClient(player, text, kind)
end

function Net.noticeAll(text: string, kind: Types.NoticeKind)
	events.Notice:FireAllClients(text, kind)
end

function Net.effect(player: Player, kind: Types.EffectKind, position: Vector3?)
	events.Effect:FireClient(player, kind, position)
end

function Net.effectAll(kind: Types.EffectKind, position: Vector3?)
	events.Effect:FireAllClients(kind, position)
end

Players.PlayerRemoving:Connect(function(player)
	buckets[player] = nil
end)

return Net
