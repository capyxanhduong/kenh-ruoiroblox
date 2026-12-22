--!nonstrict
-- Thư viện 21 nhân vật Ruồi Roblox: khung R6 chunky, nhựa mịn, da #FFE0B2,
-- gắn sẵn FaceRig2D (36 biểu cảm) và ActionsR6 (20 động tác).
--
--   local ruoi = CastLibrary.spawn("ruoi", { position = Vector3.new(0, 0, 0), rotationY = 180, face = "tu_tin" })
--   CastLibrary.spawn("nam_05", { shirtColor = "#A7F3D0", accessories = { "apron", "glasses_square" } })
--
-- Nhân vật quay mặt về -Z khi rotationY = 0. position là điểm dưới chân.

local FaceRig2D = require(script.Parent.FaceRig2D)
local HairLibrary = require(script.Parent.HairLibrary)

local CastLibrary = {}

local V = Vector3.new
local SKIN = "#FFE0B2"
local HEAD = V(1.45, 1.3, 1.3)

local function def(name, age, hair, hairColor, outfit, acc, extra)
	local d = { name = name, age = age, hair = hair, hairColor = hairColor, scale = 1, accessories = acc, face = 25 }
	for k, v in outfit do
		d[k] = v
	end
	for k, v in extra or {} do
		d[k] = v
	end
	return d
end

local function o(shirt, shirt2, pants, shoes, sole)
	return { shirtColor = shirt, accentColor = shirt2, pantsColor = pants, shoeColor = shoes, soleColor = sole or "#E5E7EB" }
end

CastLibrary.ORDER = { "ruoi" }
for _, prefix in { "nam_", "nu_" } do
	for i = 1, 10 do
		table.insert(CastLibrary.ORDER, string.format("%s%02d", prefix, i))
	end
end

CastLibrary.CAST = {
	ruoi = def("Ruồi", 15, "messy_ahoge", "#1C1C20", o("#FACC15", "#111827", "#374151", "#F9FAFB", "#FACC15"), { "hoodie", "two_tone", "zipper", "glasses_round", "bag" }, { face = 1 }),

	nam_01 = def("Bạn thân", 15, "fluffy_brown", "#6B3E26", o("#4D6B45", "#F3E9CF", "#3B6EA5", "#F9FAFB"), { "bomber", "zipper" }, { face = 2 }),
	nam_02 = def("Mọt sách", 15, "side_part", "#17171B", o("#1E3A5F", "#F9FAFB", "#4B5563", "#3F2A1D"), { "v_neck", "glasses_square" }),
	nam_03 = def("Thể thao", 16, "spiky", "#1F1A17", o("#DC2626", "#F9FAFB", "#1F2937", "#DC2626"), { "stripes", "cap_backward" }, { face = 6 }),
	nam_04 = def("Giao hàng", 22, "short_brown", "#3B2417", o("#F97316", "#1D4ED8", "#374151", "#1F2937"), { "polo", "cap" }, { scale = 1.06 }),
	nam_05 = def("Chủ tiệm", 35, "neat_combed", "#2E1F16", o("#BFE0F5", "#8B5E3C", "#4B5563", "#5B3A24"), { "collar", "rolled_sleeves", "apron" }, { scale = 1.08, face = 27 }),
	nam_06 = def("Công tử", 25, "slick_back", "#111A2E", o("#1B2A4A", "#8B1E2D", "#16223C", "#111111"), { "suit", "tie" }, { scale = 1.1, face = 35 }),
	nam_07 = def("Ông bố", 42, "salt_pepper", "#4A4A4F", o("#A8956A", "#7C2D12", "#44403C", "#57341F"), { "jacket_open", "plaid" }, { scale = 1.08, face = 28 }),
	nam_08 = def("Bảo vệ", 38, "high_and_tight", "#17171B", o("#2F6FD6", "#1E3A8A", "#1F2A44", "#111111"), { "collar", "belt", "epaulettes" }, { scale = 1.1, face = 5 }),
	nam_09 = def("Chú to con", 45, "crew_cut", "#26211E", o("#9CA3AF", "#3B5B85", "#374151", "#3F2A1D"), { "jacket_open", "beard" }, { scale = 1.18, width = 1.15, face = 12 }),
	nam_10 = def("Ông lão", 68, "silver_elder", "#D8D8DE", o("#F5F5F4", "#C8AD85", "#57534E", "#4B2E1E"), { "vest", "collar", "mustache" }, { scale = 1.02, face = 28 }),

	nu_01 = def("Bạn gái", 15, "long_wavy", "#7A4A2E", o("#F6EBD3", "#FB7E6B", "#1F2A4D", "#F9FAFB", "#F9A8D4"), { "cardigan", "skirt", "flower_clip" }, { scale = 0.96, face = 27 }),
	nu_02 = def("Cá tính", 15, "bob_curl", "#141418", o("#C4B5FD", "#FBCFE8", "#6B7280", "#F9FAFB", "#C4B5FD"), { "hoodie", "wide_pants" }, { scale = 0.96, face = 1 }),
	nu_03 = def("Nữ sinh năng động", 15, "high_ponytail", "#A9713F", o("#FAFAF9", "#FDE68A", "#1F2A4D", "#F9FAFB"), { "vest", "collar", "skirt" }, { scale = 0.96, face = 25 }),
	nu_04 = def("Em gái nhỏ", 9, "twin_braids", "#4A2C1D", o("#FAFAF9", "#4F7CB5", "#4F7CB5", "#F472B6"), { "overalls" }, { scale = 0.76, face = 33 }),
	nu_05 = def("Dịu dàng", 16, "long_straight", "#151519", o("#FDF2F8", "#93C5FD", "#93C5FD", "#F9FAFB"), { "peter_pan", "long_skirt", "headband" }, { scale = 0.97, face = 28 }),
	nu_06 = def("Tiểu thư", 22, "big_curls", "#B07A47", o("#F9A8D4", "#FAFAF9", "#3F3F46", "#111111"), { "blazer", "skirt", "pearl_clip" }, { scale = 1.02, face = 35 }),
	nu_07 = def("Cô chủ tiệm", 24, "half_up", "#5A3322", o("#FAFAF9", "#A8BFA0", "#8C7A66", "#F9FAFB"), { "apron" }, { scale = 1.02, face = 27 }),
	nu_08 = def("Cô giáo", 28, "low_bun", "#3A241A", o("#FDF6E3", "#D6C7A8", "#2F3440", "#111111"), { "collar", "glasses_thin" }, { scale = 1.04, face = 25 }),
	nu_09 = def("Người mẹ", 40, "c_curl_shoulder", "#4B2E22", o("#D98E73", "#F3E9CF", "#4B5563", "#7C4A32"), { "cardigan", "apron" }, { scale = 1.02, face = 28 }),
	nu_10 = def("Bà ngoại", 65, "grandma_bun", "#D9D9E0", o("#BFD8C9", "#F5F5F4", "#6B5B73", "#57341F"), { "round_neck", "long_skirt" }, { scale = 0.94, face = 28 }),
}

local function color(c): Color3
	return if typeof(c) == "Color3" then c else Color3.fromHex(c)
end

local function part(parent, name, size, c, transparency)
	local p = Instance.new("Part")
	p.Name = name
	p.Size = size
	p.Color = color(c)
	p.Material = Enum.Material.SmoothPlastic
	p.TopSurface, p.BottomSurface = Enum.SurfaceType.Smooth, Enum.SurfaceType.Smooth
	p.Transparency = transparency or 0
	p.CanCollide = false
	p.Massless = true
	p.Parent = parent
	return p
end

local function weld(base: BasePart, p: BasePart, cf: CFrame)
	p.CFrame = base.CFrame * cf
	local w = Instance.new("Weld")
	w.Part0, w.Part1, w.C0 = base, p, cf
	w.Parent = p
	return p
end

-- chi tiết dán lên một limb, cf tính theo tâm limb
local function deco(limb, size, c, cf, shape)
	local p = part(limb.Parent, "Deco", size, c)
	if shape == "ball" then
		local m = Instance.new("SpecialMesh")
		m.MeshType = Enum.MeshType.Sphere
		m.Parent = p
	elseif shape then
		p.Shape = shape
	end
	return weld(limb, p, cf)
end

local function at(x, y, z, rz)
	return CFrame.new(x, y, z) * CFrame.Angles(0, 0, math.rad(rz or 0))
end

local function motor(name, p0, p1, c0: Vector3, c1: Vector3)
	local m = Instance.new("Motor6D")
	m.Name = name
	m.Part0, m.Part1 = p0, p1
	m.C0, m.C1 = CFrame.new(c0), CFrame.new(c1)
	p1.CFrame = p0.CFrame * m.C0 * m.C1:Inverse()
	m.Parent = p0
end

local function roundedHead(head, skin)
	local w, h, d, r = HEAD.X, HEAD.Y, HEAD.Z, 0.2
	deco(head, V(w - 2 * r, h, d), skin, CFrame.identity)
	deco(head, V(w, h, d - 2 * r), skin, CFrame.identity)
	for _, x in { -1, 1 } do
		for _, z in { -1, 1 } do
			deco(head, V(h, 2 * r, 2 * r), skin, CFrame.new(x * (w / 2 - r), 0, z * (d / 2 - r)) * CFrame.Angles(0, 0, math.rad(90)), Enum.PartType.Cylinder)
		end
	end
end

local function ring(head, cx, cy, rx, ry, thick, c)
	for i = 0, 13 do
		local a, b = math.rad(i * 360 / 14), math.rad((i + 1) * 360 / 14)
		local p, q = Vector2.new(math.cos(a) * rx, math.sin(a) * ry), Vector2.new(math.cos(b) * rx, math.sin(b) * ry)
		local m, dv = (p + q) / 2, q - p
		deco(head, V(dv.Magnitude + thick / 2, thick, thick), c, at(cx + m.X, cy + m.Y, -HEAD.Z / 2 - 0.06, math.deg(math.atan2(dv.Y, dv.X))))
	end
end

local function glasses(head, kind)
	local ink = "#1F2937"
	for _, s in { -1, 1 } do
		local x, y = s * 0.29, 0.09
		if kind == "square" then
			for _, e in { { 0.44, 0.045, 0, 0.16 }, { 0.44, 0.045, 0, -0.16 }, { 0.045, 0.34, 0.2, 0 }, { 0.045, 0.34, -0.2, 0 } } do
				deco(head, V(e[1], e[2], 0.04), ink, at(x + e[3], y + e[4], -HEAD.Z / 2 - 0.06))
			end
		else
			local thin = kind == "thin"
			ring(head, x, y, 0.23, if thin then 0.17 else 0.23, if thin then 0.02 else 0.032, ink)
		end
		deco(head, V(0.035, 0.035, 0.75), ink, at(s * (HEAD.X / 2 + 0.02), 0.12, -0.3))
	end
	deco(head, V(0.14, 0.03, 0.03), ink, at(0, 0.15, -HEAD.Z / 2 - 0.06))
end

local function cap(head, c, backward)
	deco(head, V(1.7, 0.66, 1.58), c, at(0, 0.66, 0.06), "ball")
	deco(head, V(0.86, 0.09, 0.66), c, at(0, 0.6, if backward then 0.9 else -0.84))
end

-- Phụ kiện/kiểu áo quần. l = { torso, head, ra, la, rl, ll }, d = định nghĩa
local ACC = {}

ACC.hoodie = function(l, d)
	deco(l.torso, V(1.5, 0.34, 1.2), d.shirtColor, at(0, 1.02, 0.02), "ball")
	deco(l.torso, V(1.25, 0.85, 0.5), d.shirtColor, at(0, 0.66, 0.6), "ball")
	for _, s in { -1, 1 } do
		deco(l.torso, V(0.05, 0.6, 0.05), "#F9FAFB", at(s * 0.22, 0.52, -0.55))
	end
end
ACC.two_tone = function(l, d)
	deco(l.torso, V(2.02, 0.9, 1.02), d.accentColor, at(0, -0.55, 0))
	for _, z in { -0.515, 0.515 } do
		for _, s in { -1, 1 } do
			deco(l.torso, V(1.08, 0.24, 0.02), d.shirtColor, at(s * 0.49, -0.14, z, s * 18))
		end
	end
	for _, arm in { l.ra, l.la } do
		deco(arm, V(1.02, 1.15, 1.02), d.accentColor, at(0, -0.29, 0))
		deco(arm, V(1.04, 0.14, 1.04), "#0B0F19", at(0, -0.68, 0))
	end
end
ACC.zipper = function(l)
	deco(l.torso, V(0.07, 1.75, 0.03), "#C9CED6", at(0, -0.1, -0.53))
	deco(l.torso, V(0.13, 0.24, 0.04), "#9CA3AF", at(0, 0.55, -0.55))
end
ACC.bag = function(l)
	local ink = "#15181F"
	deco(l.torso, V(0.14, 2.6, 0.05), ink, at(0, 0, -0.57, -45))
	deco(l.torso, V(0.14, 2.6, 0.05), ink, at(0, 0, 0.57, 45))
	deco(l.torso, V(0.62, 0.72, 0.36), ink, at(-0.95, -1.0, -0.62))
	deco(l.torso, V(0.46, 0.05, 0.03), "#6B7280", at(-0.95, -0.82, -0.81))
end
ACC.bomber = function(l, d)
	deco(l.torso, V(2.03, 0.22, 1.03), d.accentColor, at(0, -0.89, 0))
	deco(l.torso, V(1.1, 0.16, 1.06), d.accentColor, at(0, 0.95, 0))
	for _, arm in { l.ra, l.la } do
		deco(arm, V(1.03, 0.2, 1.03), d.accentColor, at(0, -0.74, 0))
	end
end
ACC.v_neck = function(l, d)
	for _, s in { -1, 1 } do
		deco(l.torso, V(0.18, 0.62, 0.03), d.accentColor, at(s * 0.18, 0.74, -0.515, -s * 32))
	end
end
ACC.collar = function(l)
	for _, s in { -1, 1 } do
		deco(l.torso, V(0.5, 0.2, 0.08), "#FFFFFF", at(s * 0.27, 0.9, -0.52, -s * 24))
	end
	for i = 0, 3 do
		deco(l.torso, V(0.08, 0.08, 0.04), "#9CA3AF", at(0, 0.5 - i * 0.35, -0.52), "ball")
	end
end
ACC.peter_pan = function(l)
	for _, s in { -1, 1 } do
		deco(l.torso, V(0.62, 0.34, 0.1), "#FFFFFF", at(s * 0.28, 0.82, -0.51), "ball")
	end
end
ACC.round_neck = function(l, d)
	deco(l.torso, V(1.0, 0.2, 1.04), d.accentColor, at(0, 0.94, 0))
end
ACC.polo = function(l, d)
	ACC.collar(l)
	deco(l.torso, V(2.02, 0.4, 1.02), d.accentColor, at(0, 0.3, 0))
end
ACC.stripes = function(l, d)
	for _, arm in { l.ra, l.la } do
		deco(arm, V(1.02, 0.14, 1.02), d.accentColor, at(0, 0.4, 0))
		deco(arm, V(1.02, 0.14, 1.02), d.accentColor, at(0, 0.14, 0))
	end
	deco(l.torso, V(2.02, 0.28, 1.02), d.accentColor, at(0, 0.2, 0))
end
ACC.rolled_sleeves = function(l, d)
	for _, arm in { l.ra, l.la } do
		deco(arm, V(1.01, 0.75, 1.01), SKIN, at(0, -0.49, 0))
		deco(arm, V(1.1, 0.2, 1.1), d.shirtColor, at(0, -0.08, 0))
	end
end
ACC.apron = function(l, d)
	deco(l.torso, V(1.3, 1.1, 0.07), d.accentColor, at(0, -0.02, -0.57))
	deco(l.torso, V(1.8, 0.85, 0.09), d.accentColor, at(0, -0.93, -0.6))
	deco(l.torso, V(0.9, 0.42, 0.04), d.shirtColor, at(0, -0.98, -0.66))
	for _, s in { -1, 1 } do
		deco(l.torso, V(0.11, 0.75, 0.05), d.accentColor, at(s * 0.52, 0.72, -0.54, s * 8))
	end
end
ACC.suit = function(l, d)
	deco(l.torso, V(0.72, 1.3, 0.03), "#F9FAFB", at(0, 0.35, -0.515))
	for _, s in { -1, 1 } do
		deco(l.torso, V(0.26, 1.15, 0.06), d.shirtColor, at(s * 0.42, 0.4, -0.54, -s * 18))
	end
end
ACC.tie = function(l, d)
	deco(l.torso, V(0.24, 0.2, 0.08), d.accentColor, at(0, 0.82, -0.57))
	deco(l.torso, V(0.2, 1.0, 0.05), d.accentColor, at(0, 0.22, -0.56))
end
ACC.jacket_open = function(l, d)
	for _, s in { -1, 1 } do
		deco(l.torso, V(0.68, 2.02, 1.06), d.accentColor, at(s * 0.69, 0, 0))
	end
	for _, arm in { l.ra, l.la } do
		deco(arm, V(1.04, 1.4, 1.04), d.accentColor, at(0, 0.3, 0))
	end
end
ACC.plaid = function(l)
	for _, y in { -0.6, -0.1, 0.4 } do
		deco(l.torso, V(0.68, 0.05, 0.02), "#F5E6C8", at(0, y, -0.515))
	end
	for _, x in { -0.18, 0.18 } do
		deco(l.torso, V(0.05, 2, 0.02), "#F5E6C8", at(x, 0, -0.518))
	end
end
ACC.belt = function(l)
	deco(l.torso, V(2.05, 0.26, 1.05), "#111111", at(0, -0.86, 0))
	deco(l.torso, V(0.36, 0.24, 0.05), "#D4AF37", at(0, -0.86, -0.54))
end
ACC.epaulettes = function(l, d)
	for _, arm in { l.ra, l.la } do
		deco(arm, V(0.8, 0.09, 0.5), d.accentColor, at(0, 0.89, 0))
	end
	deco(l.torso, V(0.3, 0.34, 0.04), "#D4AF37", at(-0.55, 0.45, -0.52), "ball")
end
ACC.vest = function(l, d)
	for _, s in { -1, 1 } do
		deco(l.torso, V(0.74, 1.8, 1.05), d.accentColor, at(s * 0.65, -0.12, 0))
	end
	deco(l.torso, V(2.04, 0.8, 1.05), d.accentColor, at(0, -0.62, 0))
end
ACC.cardigan = function(l, d)
	-- thân áo khoác màu shirtColor, lộ áo trong accentColor ở giữa
	deco(l.torso, V(0.62, 2.0, 0.03), d.accentColor, at(0, 0, -0.515))
	for i = 0, 2 do
		deco(l.torso, V(0.09, 0.09, 0.05), "#8B5E3C", at(0.4, 0.1 - i * 0.36, -0.53), "ball")
	end
end
ACC.blazer = function(l, d)
	deco(l.torso, V(0.6, 1.2, 0.03), d.accentColor, at(0, 0.4, -0.515))
	for _, s in { -1, 1 } do
		deco(l.torso, V(0.22, 1.0, 0.06), d.shirtColor, at(s * 0.36, 0.45, -0.54, -s * 18))
	end
end
local function skirt(l, d, length)
	local c = d.pantsColor
	deco(l.torso, V(2.12, 0.3, 1.14), c, at(0, -0.95, 0))
	for i = 1, 3 do
		local h = length / 3
		deco(l.torso, V(2.12 + i * 0.14, h + 0.04, 1.14 + i * 0.12), c, at(0, -1.05 - (i - 0.5) * h, 0))
	end
	for i = -3, 3 do
		deco(l.torso, V(0.04, length * 0.7, 0.02), "#FFFFFF", at(i * 0.3, -1.05 - length * 0.62, -(1.14 + 0.36) / 2 - 0.005)).Transparency = 0.7
	end
end
ACC.skirt = function(l, d)
	skirt(l, d, 0.9)
	for _, leg in { l.rl, l.ll } do
		leg.Color = color(SKIN)
		deco(leg, V(1.02, 0.6, 1.02), "#FFFFFF", at(0, -0.45, 0))
	end
end
ACC.long_skirt = function(l, d)
	skirt(l, d, 1.6)
	for _, leg in { l.rl, l.ll } do
		leg.Color = color(SKIN)
	end
end
ACC.wide_pants = function(l, d)
	for _, leg in { l.rl, l.ll } do
		deco(leg, V(1.04, 0.9, 1.18), d.pantsColor, at(0, -0.3, 0))
	end
end
ACC.overalls = function(l, d)
	deco(l.torso, V(1.3, 0.9, 0.06), d.pantsColor, at(0, -0.05, -0.53))
	deco(l.torso, V(2.03, 0.65, 1.03), d.pantsColor, at(0, -0.7, 0))
	for _, s in { -1, 1 } do
		deco(l.torso, V(0.2, 0.75, 0.05), d.pantsColor, at(s * 0.55, 0.68, -0.53))
		deco(l.torso, V(0.16, 0.16, 0.06), "#FACC15", at(s * 0.52, 0.32, -0.57), "ball")
	end
end
ACC.glasses_round = function(l) glasses(l.head, "round") end
ACC.glasses_square = function(l) glasses(l.head, "square") end
ACC.glasses_thin = function(l) glasses(l.head, "thin") end
ACC.cap = function(l, d) cap(l.head, d.accentColor, false) end
ACC.cap_backward = function(l, d) cap(l.head, d.accentColor, true) end
ACC.beard = function(l, d)
	deco(l.head, V(1.3, 0.36, 0.4), d.hairColor, at(0, -0.56, -0.5), "ball")
	for _, s in { -1, 1 } do
		deco(l.head, V(0.18, 0.8, 0.42), d.hairColor, at(s * 0.66, -0.28, -0.4), "ball")
	end
end
ACC.mustache = function(l, d)
	for _, s in { -1, 1 } do
		deco(l.head, V(0.34, 0.11, 0.1), d.hairColor, at(s * 0.15, -0.2, -0.69, -s * 16), "ball")
	end
end
ACC.flower_clip = function(l)
	for i = 0, 4 do
		local a = math.rad(i * 72)
		deco(l.head, V(0.15, 0.15, 0.08), "#FBCFE8", at(0.68 + math.cos(a) * 0.1, 0.5 + math.sin(a) * 0.1, -0.68), "ball")
	end
	deco(l.head, V(0.11, 0.11, 0.1), "#FDE68A", at(0.68, 0.5, -0.71), "ball")
end
ACC.pearl_clip = function(l)
	for i = 0, 3 do
		deco(l.head, V(0.12, 0.12, 0.12), "#FFF7ED", at(-0.72 - i * 0.02, 0.55 - i * 0.12, -0.62), "ball")
	end
end
ACC.headband = function(l)
	for i = -6, 6 do
		local a = math.rad(i * 12)
		deco(l.head, V(0.22, 0.09, 0.13), "#F472B6", CFrame.new(math.sin(a) * 0.87, 0.04 + math.cos(a) * 0.87, -0.12) * CFrame.Angles(0, 0, -a))
	end
end
CastLibrary.ACCESSORIES = ACC

-- options: shirtColor, accentColor, pantsColor, shoeColor, hair, hairColor, accessories (thay cả danh sách),
-- extraAccessories (cộng thêm), face (1..36 hoặc tên), scale, position, rotationY, name, parent
function CastLibrary.spawn(id: string, options)
	options = options or {}
	local base = assert(CastLibrary.CAST[id], "Không có nhân vật: " .. tostring(id))
	local d = table.clone(base)
	for k, v in options do
		d[k] = v
	end
	d.name = base.name

	local model = Instance.new("Model")
	model.Name = options.name or id
	model:SetAttribute("CastId", id)

	local width = d.width or 1
	local root = part(model, "HumanoidRootPart", V(2, 2, 1), "#FFFFFF", 1)
	root.Anchored = true
	root.CFrame = CFrame.new(0, 3, 0)
	model.PrimaryPart = root

	local torso = part(model, "Torso", V(2, 2, 1), d.shirtColor)
	local head = part(model, "Head", HEAD, SKIN, 1)
	local ra = part(model, "Right Arm", V(1, 2, 1), d.shirtColor)
	local la = part(model, "Left Arm", V(1, 2, 1), d.shirtColor)
	local rl = part(model, "Right Leg", V(1, 2, 1), d.pantsColor)
	local ll = part(model, "Left Leg", V(1, 2, 1), d.pantsColor)
	if width ~= 1 then
		torso.Size = V(2 * width, 2, width)
	end

	motor("RootJoint", root, torso, Vector3.zero, Vector3.zero)
	motor("Neck", torso, head, V(0, 1, 0), V(0, -HEAD.Y / 2, 0))
	motor("Right Shoulder", torso, ra, V(width + 0.5, 0.5, 0), V(0, 0.5, 0))
	motor("Left Shoulder", torso, la, V(-width - 0.5, 0.5, 0), V(0, 0.5, 0))
	motor("Right Hip", torso, rl, V(0.5, -1, 0), V(0, 1, 0))
	motor("Left Hip", torso, ll, V(-0.5, -1, 0), V(0, 1, 0))

	-- tay, giay: canh tay 1.7 + ban tay 0.34, khop vai giu nguyen
	for arm, shoulderName in { [ra] = "Right Shoulder", [la] = "Left Shoulder" } do
		arm.Size = V(1, 1.7, 1)
		local shoulder = torso:FindFirstChild(shoulderName)
		shoulder.C1 = CFrame.new(0, 0.35, 0)
		arm.CFrame = torso.CFrame * shoulder.C0 * shoulder.C1:Inverse()
		deco(arm, V(0.98, 0.34, 0.98), SKIN, at(0, -1.0, 0))
	end
	for _, leg in { rl, ll } do
		deco(leg, V(1.06, 0.36, 1.18), d.shoeColor, at(0, -0.76, -0.07))
		deco(leg, V(1.02, 0.22, 0.4), d.shoeColor, at(0, -0.82, -0.62), "ball")
		deco(leg, V(1.08, 0.12, 1.24), d.soleColor, at(0, -0.94, -0.08))
		for i = 0, 2 do
			deco(leg, V(0.5, 0.04, 0.05), "#D1D5DB", at(0, -0.62 - i * 0.08, -0.66 - i * 0.01))
		end
	end

	roundedHead(head, SKIN)
	local plate = part(model, "FacePlate", V(1.26, 1.26, 0.02), SKIN, 1)
	weld(head, plate, CFrame.new(0, -0.02, -HEAD.Z / 2 - 0.015))
	FaceRig2D.attach(plate, d.face)
	model:SetAttribute("Face", FaceRig2D.code(d.face))

	local limbs = { torso = torso, head = head, ra = ra, la = la, rl = rl, ll = ll }
	local list = table.clone(d.accessories)
	for _, a in options.extraAccessories or {} do
		table.insert(list, a)
	end
	for _, a in list do
		local fn = assert(ACC[a], "Không có phụ kiện: " .. tostring(a))
		fn(limbs, d)
	end

	HairLibrary.apply(model, head, d.hair, color(d.hairColor), table.find(list, "cap") ~= nil or table.find(list, "cap_backward") ~= nil)

	if d.scale ~= 1 then
		model:ScaleTo(d.scale)
	end
	for _, m in model:GetDescendants() do
		if m:IsA("Motor6D") then
			m:SetAttribute("BaseC0", m.C0)
		end
	end

	local pos = d.position or Vector3.zero
	model:PivotTo(CFrame.new(pos + V(0, 3 * d.scale, 0)) * CFrame.Angles(0, math.rad(d.rotationY or 0), 0))
	model.Parent = options.parent or workspace
	return model
end

return CastLibrary
