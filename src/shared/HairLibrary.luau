--!nonstrict
-- Tóc của dàn Ruồi. Ưu tiên Hair Accessory trên catalog (HairLibrary.ASSETS), nạp sẵn bằng
-- HairLibrary.precache() trong Edit mode vào ReplicatedStorage.HairCache.
-- Kiểu nào chưa có ID (hoặc nạp lỗi) dùng tóc mesh nhiều lọn bầu dục dựng bằng mã, không dùng khối hộp.

local Players = game:GetService("Players")
local ReplicatedStorage = game:GetService("ReplicatedStorage")

local HairLibrary = {}

-- [tên kiểu] = asset ID Hair Accessory đã xem ảnh và duyệt
HairLibrary.ASSETS = {}
-- phóng cho vừa đầu chunky (đầu R6 chuẩn hẹp hơn)
HairLibrary.FIT = 1.18

local V = Vector3.new

local function lock(ctx, cf: CFrame, size: Vector3)
	local p = Instance.new("Part")
	p.Name = "HairLock"
	p.Size = size
	p.Color = ctx.color
	p.Material = Enum.Material.SmoothPlastic
	p.CanCollide = false
	p.Massless = true
	local mesh = Instance.new("SpecialMesh")
	mesh.MeshType = Enum.MeshType.Sphere
	mesh.Parent = p
	p.CFrame = ctx.head.CFrame * cf
	p.Parent = ctx.folder
	local w = Instance.new("Weld")
	w.Part0, w.Part1, w.C0 = ctx.head, p, cf
	w.Parent = p
	return p
end

local function ball(ctx, pos: Vector3, size: Vector3)
	return lock(ctx, CFrame.new(pos), size)
end

-- lọn dẹt nối 2 điểm, mặt dẹt quay ra ngoài đầu
local function strand(ctx, a: Vector3, b: Vector3, width: number, depth: number?)
	local dir = b - a
	local up = dir.Unit
	local mid = (a + b) / 2
	local n = mid - up * mid:Dot(up)
	n = if n.Magnitude < 1e-3 then up:Cross(Vector3.xAxis).Unit else n.Unit
	lock(ctx, CFrame.fromMatrix(mid, up:Cross(n), up, n), V(width, dir.Magnitude * 1.3, depth or width * 0.55))
end

-- đường cong Bezier chia đoạn, thon dần; wave = biên độ gợn sóng
local function curve(ctx, p0: Vector3, p1: Vector3, p2: Vector3, width: number, segments: number?, wave: number?, phase: number?)
	local n = segments or 4
	local prev = p0
	for i = 1, n do
		local t = i / n
		local p = p0 * (1 - t) ^ 2 + p1 * 2 * (1 - t) * t + p2 * t ^ 2
		if wave then
			local out = V(p.X, 0, p.Z)
			out = if out.Magnitude < 1e-3 then Vector3.zAxis else out.Unit
			p += out * math.sin(t * math.pi * 3 + (phase or 0)) * wave
		end
		strand(ctx, prev, p, width * (1 - 0.45 * t * t))
		prev = p
	end
end

local function cap(ctx, puff: number?)
	local k = puff or 1
	ball(ctx, V(0, 0.42, 0.14), V(1.66, 0.8, 1.46) * k)
	ball(ctx, V(0, 0.06, 0.34), V(1.6, 1.24, 0.9) * k)
end

-- mái: part = vị trí đường ngôi (-1..1), lift = đáy mái (trên lông mày)
local function bangs(ctx, part: number, lift: number?, count: number?)
	local n = count or 7
	for i = 0, n - 1 do
		local x = -0.62 + i * 1.24 / (n - 1)
		local from = V(part * 0.3 + x * 0.35, 0.72, -0.36)
		local tip = V(x * 1.08, (lift or 0.38) + math.abs(x - part * 0.3) * -0.06 + (i % 2) * 0.05, -0.7)
		curve(ctx, from, V(x, 0.72, -0.76), tip, 0.26, 3)
	end
end

local function sideLocks(ctx, yEnd: number, wave: number?)
	for _, s in { -1, 1 } do
		curve(ctx, V(s * 0.56, 0.6, -0.4), V(s * 0.88, 0.1, -0.56), V(s * 0.74, yEnd, -0.56), 0.26, 5, wave, s)
		curve(ctx, V(s * 0.66, 0.55, -0.18), V(s * 0.96, 0, -0.3), V(s * 0.84, yEnd - 0.1, -0.24), 0.32, 5, wave, s + 1)
	end
end

-- màn tóc sau + hai bên; flare > 0 xoè đuôi, < 0 cụp vào gáy
local function curtain(ctx, yEnd: number, flare: number, wave: number?, width: number?)
	for i = -5, 5 do
		local a = math.rad(i * 22)
		local s, c = math.sin(a), math.cos(a)
		local stagger = (i % 2) * 0.14
		curve(ctx, V(s * 0.5, 0.66, c * 0.5 + 0.1), V(s * 1.06, 0.05, c * 0.98 + 0.05),
			V(s * (0.82 + flare), yEnd + stagger, c * (0.74 + flare) + 0.05), width or 0.4, 5, wave, i)
	end
end

local function tufts(ctx, height: number)
	for i = -3, 3 do
		local x = i * 0.21
		curve(ctx, V(x * 0.5, 0.62, 0.15), V(x, 0.82 + height, -0.05), V(x * 1.35, 0.72 + height * 0.5, -0.45), 0.24, 3)
		curve(ctx, V(x * 0.5, 0.62, 0.2), V(x * 1.1, 0.82 + height, 0.6), V(x * 1.4, 0.45, 0.9), 0.28, 3)
	end
end

local function nape(ctx, yEnd: number)
	for i = -3, 3 do
		local a = math.rad(i * 30)
		curve(ctx, V(math.sin(a) * 0.55, 0.45, math.cos(a) * 0.62), V(math.sin(a) * 0.86, 0, math.cos(a) * 0.84),
			V(math.sin(a) * 0.68, yEnd, math.cos(a) * 0.64), 0.3, 3)
	end
end

local STYLES = {
	-- nam
	messy_ahoge = function(ctx) -- Ruồi: rối tỉa + chỏm mái
		cap(ctx); tufts(ctx, 0.2); nape(ctx, -0.42); bangs(ctx, 0.1, 0.34, 7)
		for _, s in { -1, 1 } do
			curve(ctx, V(s * 0.6, 0.5, -0.2), V(s * 0.98, 0.15, -0.4), V(s * 0.86, -0.35, -0.42), 0.24, 3)
			curve(ctx, V(s * 0.6, 0.55, 0.2), V(s * 1.05, 0.35, 0.25), V(s * 0.98, -0.12, 0.4), 0.28, 3)
		end
		curve(ctx, V(0, 0.8, 0.05), V(0.02, 1.28, -0.05), V(0.28, 1.13, -0.12), 0.11, 4)
	end,
	fluffy_brown = function(ctx)
		cap(ctx, 1.05); tufts(ctx, 0.12); nape(ctx, -0.4); bangs(ctx, -0.6, 0.38, 6)
	end,
	side_part = function(ctx)
		cap(ctx); nape(ctx, -0.3); bangs(ctx, 0.9, 0.42, 6)
	end,
	spiky = function(ctx)
		cap(ctx, 0.97)
		for i = -3, 3 do
			for j = -1, (if ctx.hat then -1 else 2) do
				local from = V(i * 0.2, 0.68, j * 0.28)
				strand(ctx, from, from + V(i * 0.07, 0.42 - math.abs(i) * 0.04, -0.12 + j * 0.05), 0.2, 0.2)
			end
		end
	end,
	short_brown = function(ctx)
		cap(ctx, 0.98); nape(ctx, -0.3); bangs(ctx, 0, 0.5, 5)
	end,
	neat_combed = function(ctx)
		cap(ctx)
		for i = -3, 3 do
			curve(ctx, V(i * 0.2 + 0.1, 0.55, -0.58), V(i * 0.23, 1.0, -0.2), V(i * 0.2, 0.6, 0.6), 0.27, 4)
		end
	end,
	slick_back = function(ctx)
		cap(ctx)
		for i = -3, 3 do
			curve(ctx, V(i * 0.19, 0.58, -0.58), V(i * 0.22, 1.14, -0.25), V(i * 0.22, 0.2, 0.9), 0.25, 5)
		end
	end,
	salt_pepper = function(ctx)
		cap(ctx, 0.98); nape(ctx, -0.25); bangs(ctx, -0.95, 0.52, 5)
		for _, s in { -1, 1 } do
			ball(ctx, V(s * 0.72, 0.1, 0.05), V(0.14, 0.5, 0.55))
		end
	end,
	high_and_tight = function(ctx)
		ball(ctx, V(0, 0.5, 0.1), V(1.5, 0.56, 1.36))
		ball(ctx, V(0, 0.14, 0.3), V(1.48, 0.96, 0.86))
	end,
	crew_cut = function(ctx)
		ball(ctx, V(0, 0.45, 0.12), V(1.52, 0.56, 1.4))
		ball(ctx, V(0, 0.12, 0.3), V(1.48, 0.94, 0.86))
	end,
	silver_elder = function(ctx)
		cap(ctx, 0.97)
		for i = -3, 3 do
			curve(ctx, V(i * 0.2 - 0.15, 0.55, -0.56), V(i * 0.23 + 0.1, 0.95, -0.15), V(i * 0.22, 0.35, 0.75), 0.24, 4)
		end
	end,
	-- nữ: 10 kiểu khác nhau, có mái, tầng và độ phồng
	long_wavy = function(ctx) -- nu_01
		cap(ctx, 1.06); curtain(ctx, -1.75, 0.1, 0.11); sideLocks(ctx, -1.35, 0.09); bangs(ctx, 0, 0.38, 9)
	end,
	bob_curl = function(ctx) -- nu_02
		cap(ctx, 1.07); curtain(ctx, -0.62, -0.16, nil, 0.46); sideLocks(ctx, -0.6); bangs(ctx, 0, 0.37, 9)
	end,
	high_ponytail = function(ctx) -- nu_03
		cap(ctx, 1.02); bangs(ctx, 0.2, 0.4, 6); sideLocks(ctx, -0.55, 0.04)
		ball(ctx, V(0, 0.72, 0.78), V(0.46, 0.4, 0.4))
		for i = -2, 2 do
			curve(ctx, V(i * 0.06, 0.74, 0.82), V(i * 0.3, 1.2, 1.55), V(i * 0.22, -1.15 + math.abs(i) * 0.18, 1.15), 0.38, 6, 0.06, i)
		end
	end,
	twin_braids = function(ctx) -- nu_04
		cap(ctx, 1.04); bangs(ctx, 0, 0.39, 8); nape(ctx, -0.2)
		for _, s in { -1, 1 } do
			for i = 0, 6 do
				ball(ctx, V(s * (0.76 + i * 0.035) + (i % 2) * 0.07 * s, -0.08 - i * 0.2, -0.02 - i * 0.03), V(0.36 - i * 0.022, 0.3, 0.34 - i * 0.022))
			end
			ball(ctx, V(s * 0.99, -1.48, -0.21), V(0.3, 0.1, 0.3)).Color = Color3.fromRGB(244, 114, 182)
			curve(ctx, V(s * 1.0, -1.5, -0.21), V(s * 1.05, -1.7, -0.22), V(s * 0.98, -1.85, -0.25), 0.2, 2)
		end
	end,
	long_straight = function(ctx) -- nu_05
		cap(ctx, 1.04); curtain(ctx, -2.1, -0.06); sideLocks(ctx, -1.6); bangs(ctx, 0, 0.36, 10)
	end,
	big_curls = function(ctx) -- nu_06
		cap(ctx, 1.12); curtain(ctx, -1.45, 0.24, 0.2, 0.44); sideLocks(ctx, -1.15, 0.15); bangs(ctx, -0.8, 0.42, 7)
	end,
	half_up = function(ctx) -- nu_07
		cap(ctx, 1.05); curtain(ctx, -1.25, 0.04, 0.05); sideLocks(ctx, -0.9, 0.05); bangs(ctx, 0.4, 0.4, 7)
		ball(ctx, V(0, 0.55, 0.88), V(0.56, 0.48, 0.44))
		curve(ctx, V(0, 0.55, 0.98), V(0, 0.2, 1.35), V(0, -0.45, 1.12), 0.4, 4)
	end,
	low_bun = function(ctx) -- nu_08
		cap(ctx, 1.02); nape(ctx, -0.35); bangs(ctx, 0.75, 0.42, 6); sideLocks(ctx, -0.55, 0.06)
		ball(ctx, V(0, -0.36, 0.86), V(0.78, 0.6, 0.56))
		for i = 0, 5 do
			local a = math.rad(i * 60)
			strand(ctx, V(math.cos(a) * 0.3, -0.36 + math.sin(a) * 0.24, 1.04), V(math.cos(a + 1.3) * 0.3, -0.36 + math.sin(a + 1.3) * 0.24, 1.04), 0.19)
		end
	end,
	c_curl_shoulder = function(ctx) -- nu_09
		cap(ctx, 1.06); curtain(ctx, -0.95, -0.24, nil, 0.46); sideLocks(ctx, -0.82); bangs(ctx, -0.55, 0.43, 6)
	end,
	grandma_bun = function(ctx) -- nu_10
		cap(ctx, 1.04); nape(ctx, -0.3); bangs(ctx, 0, 0.46, 6); sideLocks(ctx, -0.3, 0.05)
		ball(ctx, V(0, 0.38, 0.88), V(0.72, 0.68, 0.56))
		ball(ctx, V(0, 0.38, 1.12), V(0.4, 0.38, 0.22))
	end,
}
HairLibrary.STYLES = STYLES

local function cacheFolder()
	local f = ReplicatedStorage:FindFirstChild("HairCache")
	if not f and game:GetService("RunService"):IsServer() then
		f = Instance.new("Folder")
		f.Name = "HairCache"
		f.Parent = ReplicatedStorage
	end
	return f
end

local function download(assetId: number): Accessory?
	local ok, result = pcall(function()
		local desc = Instance.new("HumanoidDescription")
		desc.HairAccessory = tostring(assetId)
		local model = Players:CreateHumanoidModelFromDescriptionAsync(desc, Enum.HumanoidRigType.R6)
		local acc = model:FindFirstChildOfClass("Accessory")
		if acc then
			acc.Parent = nil
		end
		model:Destroy()
		return acc
	end)
	if not ok then
		warn("[HairLibrary] không nạp được " .. assetId .. ": " .. tostring(result))
		return nil
	end
	return result
end

-- chạy 1 lần trong Edit mode (command bar) để lưu tóc catalog vào file place
function HairLibrary.precache()
	local folder = cacheFolder()
	for style, id in HairLibrary.ASSETS do
		local old = folder:FindFirstChild(style)
		if old and old:GetAttribute("AssetId") == id then
			continue
		end
		if old then
			old:Destroy()
		end
		local acc = download(id)
		if acc then
			acc.Name = style
			acc:SetAttribute("AssetId", id)
			acc.Parent = folder
		end
	end
end

local function attachAccessory(source: Accessory, head: BasePart, folder: Instance): boolean
	local acc = source:Clone()
	local handle = acc:FindFirstChild("Handle")
	if not handle then
		acc:Destroy()
		return false
	end
	for _, d in handle:GetDescendants() do
		if d:IsA("JointInstance") or d:IsA("WeldConstraint") then
			d:Destroy()
		end
	end
	local fit = HairLibrary.FIT
	local att = handle:FindFirstChildOfClass("Attachment")
	local attCF = if att then att.CFrame else CFrame.new(0, head.Size.Y / 2, 0)
	attCF = attCF.Rotation + attCF.Position * fit
	local mesh = handle:FindFirstChildOfClass("SpecialMesh")
	if mesh then
		mesh.Scale *= fit
		mesh.Offset *= fit
	else
		handle.Size *= fit
	end
	handle.Anchored, handle.CanCollide, handle.Massless = false, false, true
	local c0 = CFrame.new(0, head.Size.Y / 2, 0) * attCF:Inverse()
	handle.CFrame = head.CFrame * c0
	local weld = Instance.new("Weld")
	weld.Part0, weld.Part1, weld.C0 = head, handle, c0
	weld.Parent = handle
	acc.Name = "Hair"
	acc.Parent = folder
	return true
end

function HairLibrary.apply(model: Model, head: BasePart, style: string, color: Color3, hat: boolean?)
	local folder = Instance.new("Folder")
	folder.Name = "HairFolder"
	folder.Parent = model
	local cache = cacheFolder()
	local cached = cache and cache:FindFirstChild(style)
	if cached and HairLibrary.ASSETS[style] and attachAccessory(cached, head, folder) then
		return
	end
	local build = assert(STYLES[style], "Không có kiểu tóc: " .. tostring(style))
	build({ head = head, folder = folder, color = color, hat = hat })
end

return HairLibrary
