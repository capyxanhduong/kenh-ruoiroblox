--!nonstrict
-- Dàn 21 nhân vật để duyệt. Trong Studio (Edit mode), dán vào Command Bar:
--   require(game.ReplicatedStorage.Shared.Showcase21Cast).run()      -- góc chính diện
--   require(game.ReplicatedStorage.Shared.Showcase21Cast).back()     -- sau lưng 10 nữ
--   require(game.ReplicatedStorage.Shared.Showcase21Cast).threeQuarter()
--   require(game.ReplicatedStorage.Shared.Showcase21Cast).front()
-- Command Bar nhớ module cũ: sau khi sửa code hãy đóng/mở lại place.

local ServerStorage = game:GetService("ServerStorage")

local CastLibrary = require(script.Parent.CastLibrary)
local HairLibrary = require(script.Parent.HairLibrary)
local CameraMoves = require(script.Parent.CameraMoves)

local Showcase = {}

local SPACING = 3.3
local ROWS = {
	{ name = "Hang_Ruoi", y = 13.6, ids = { "ruoi" } },
	{ name = "Hang_Nam", y = 6.8, ids = {} },
	{ name = "Hang_Nu", y = 0, ids = {} },
}
for i = 1, 10 do
	table.insert(ROWS[2].ids, string.format("nam_%02d", i))
	table.insert(ROWS[3].ids, string.format("nu_%02d", i))
end

local function label(plate: BasePart, face: Enum.NormalId, text: string)
	local gui = Instance.new("SurfaceGui")
	gui.Face = face
	gui.SizingMode = Enum.SurfaceGuiSizingMode.PixelsPerStud
	gui.PixelsPerStud = 100
	local t = Instance.new("TextLabel")
	t.BackgroundTransparency = 1
	t.Size = UDim2.fromScale(1, 1)
	t.Font = Enum.Font.GothamBold
	t.TextScaled = true
	t.TextColor3 = Color3.fromRGB(31, 41, 55)
	t.Text = text
	t.Parent = gui
	gui.Parent = plate
end

local function block(parent, size, pos, color)
	local p = Instance.new("Part")
	p.Anchored = true
	p.Size = size
	p.Position = pos
	p.Color = color
	p.Material = Enum.Material.SmoothPlastic
	p.Parent = parent
	return p
end

local function root()
	return workspace:FindFirstChild("Showcase21")
end

local function view(target: Vector3, yaw: number, distance: number, fov: number)
	local cam = workspace.CurrentCamera
	local pos = target + CFrame.Angles(0, math.rad(yaw), 0):VectorToWorldSpace(Vector3.new(0, 0.5, -distance))
	cam.CameraType = Enum.CameraType.Scriptable
	cam.FieldOfView = fov
	cam.CFrame = CFrame.lookAt(pos, target)
end

-- chỉ giữ lại các hàng cần chụp, phần còn lại cất vào ServerStorage
local function showOnly(only: string?)
	local f = assert(root(), "Gọi run() trước")
	local stash = ServerStorage:FindFirstChild("ShowcaseStash") or Instance.new("Folder")
	stash.Name = "ShowcaseStash"
	stash.Parent = ServerStorage
	for _, row in stash:GetChildren() do
		row.Parent = f
	end
	if only then
		for _, row in f:GetChildren() do
			if row:IsA("Folder") and row.Name ~= only then
				row.Parent = stash
			end
		end
	end
end

function Showcase.front()
	showOnly(nil)
	view(Vector3.new(0, 9.4, 0), 0, 62, 20)
end

function Showcase.back()
	showOnly("Hang_Nu")
	view(Vector3.new(0, 2.8, 0), 180, 62, 14)
end

function Showcase.threeQuarter()
	showOnly("Hang_Nu")
	view(Vector3.new(0, 2.8, 0), 35, 62, 14)
end

function Showcase.run()
	if root() then
		showOnly(nil)
		root():Destroy()
	end
	HairLibrary.precache()
	CameraMoves.applyLook()
	local f = Instance.new("Folder")
	f.Name = "Showcase21"
	f.Parent = workspace
	for _, row in ROWS do
		local rf = Instance.new("Folder")
		rf.Name = row.name
		rf.Parent = f
		for i, id in row.ids do
			-- camera nhìn về +Z nên x lớn nằm bên trái màn hình
			local x = ((#row.ids + 1) / 2 - i) * SPACING
			CastLibrary.spawn(id, { position = Vector3.new(x, row.y, 0), parent = rf })
			local plate = block(rf, Vector3.new(3.1, 0.8, 2.6), Vector3.new(x, row.y - 0.4, 0), Color3.fromRGB(255, 247, 224))
			local text = id .. " · " .. CastLibrary.CAST[id].name
			label(plate, Enum.NormalId.Front, text)
			label(plate, Enum.NormalId.Back, text)
		end
	end
	Showcase.front()
	print("[Showcase21] xong: " .. #CastLibrary.ORDER .. " nhân vật")
end

return Showcase
