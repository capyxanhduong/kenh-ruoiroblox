--!nonstrict
-- 36 biểu cảm 2D của kênh Ruồi. Bảng mã khớp 100% cast_library/bang-36-bieu-cam.md
-- và atlas assets/ruoi_36_faces_6x6.png (đọc theo hàng, 6x6, ô 170px).

local FaceRig2D = {}

-- DÁN ID ảnh atlas sau khi upload trong Studio (Asset Manager > Import), dạng "rbxassetid://123".
-- Để trống thì dùng mặt vẽ tạm bằng Frame (chỉ để duyệt tóc và trang phục).
FaceRig2D.ATLAS_ID = ""
FaceRig2D.CELL = 170

-- { tên gọi trong Cutlist, mắt, miệng } (mắt/miệng chỉ dùng cho mặt vẽ tạm)
FaceRig2D.FACES = {
	{ "tu_tin", "half", "smile" }, { "cuoi_hip", "happy", "open" }, { "ngac_nhien", "wide", "o" },
	{ "hoang_so", "wide", "open" }, { "chan_nan", "half", "flat" }, { "cuoi_gian", "half", "grin" },
	{ "gian_quat", "angry", "open" }, { "meu", "sad", "frown" }, { "nghi_ngo", "half", "frown" },
	{ "cuoi_tru", "open", "grin" }, { "choang_vang", "wide", "open" }, { "nghien_rang", "angry", "grin" },
	{ "bat_luc", "half", "flat" }, { "xanh_mat", "wide", "open" }, { "cuoi_ac", "angry", "grin" },
	{ "khoc_suoi", "closed", "open" }, { "phong_ma", "closed", "o" }, { "soc_nang", "wide", "open" },
	{ "bieu_moi", "half", "frown" }, { "long_lanh", "sad", "frown" }, { "dau_don", "closed", "grin" },
	{ "nhay_mat", "wink", "grin" }, { "ngo_ngac", "wide", "o" }, { "cuoi_sac", "happy", "open" },
	{ "vui_tuoi", "open", "open" }, { "o_bat_ngo", "wide", "o" }, { "rang_ro", "open", "open" },
	{ "binh_yen", "closed", "smile" }, { "liec_kho_chiu", "half", "frown" }, { "nhiu_mat", "open", "frown" },
	{ "do_mat", "sad", "smile" }, { "cuoi_ra_nuoc_mat", "happy", "open" }, { "mat_sao", "wide", "open" },
	{ "nhan_nho", "closed", "frown" }, { "dac_y", "half", "smile" }, { "ngap", "half", "o" },
}

function FaceRig2D.code(face): number
	if type(face) == "number" then
		assert(face >= 1 and face <= 36, "Mã biểu cảm phải trong 1..36")
		return face
	end
	for i, f in FaceRig2D.FACES do
		if f[1] == face then
			return i
		end
	end
	error("Không có biểu cảm: " .. tostring(face))
end

local INK = Color3.fromRGB(17, 17, 17)

local function blob(parent, x, y, w, h, color, round, rot)
	local f = Instance.new("Frame")
	f.AnchorPoint = Vector2.new(0.5, 0.5)
	f.Position = UDim2.fromScale(x, y)
	f.Size = UDim2.fromScale(w, h)
	f.BackgroundColor3 = color or INK
	f.BorderSizePixel = 0
	f.Rotation = rot or 0
	if round ~= false then
		local c = Instance.new("UICorner")
		c.CornerRadius = UDim.new(1, 0)
		c.Parent = f
	end
	f.Parent = parent
	return f
end

local function drawFallback(holder: Frame, code: number)
	local eyes, mouth = FaceRig2D.FACES[code][2], FaceRig2D.FACES[code][3]
	local brow = if eyes == "angry" then 18 elseif eyes == "sad" then -16 else 0
	for side, x in { [-1] = 0.3, [1] = 0.7 } do
		blob(holder, x, 0.26, 0.2, 0.035, INK, true, -side * brow)
		if eyes == "closed" or eyes == "happy" or (eyes == "wink" and side == -1) then
			blob(holder, x, 0.43, 0.17, 0.035)
		else
			local h = if eyes == "half" then 0.1 elseif eyes == "wide" then 0.23 else 0.18
			blob(holder, x, 0.43, 0.18, h, Color3.new(1, 1, 1))
			local p = if eyes == "wide" then 0.06 else 0.1
			local pupil = blob(holder, x, 0.44, p, math.min(p, h))
			blob(pupil, 0.3, 0.3, 0.3, 0.3, Color3.new(1, 1, 1))
		end
	end
	if mouth == "open" or mouth == "o" then
		blob(holder, 0.5, 0.73, if mouth == "o" then 0.13 else 0.32, 0.17, Color3.fromRGB(110, 40, 45))
	elseif mouth == "grin" then
		blob(holder, 0.5, 0.72, 0.34, 0.1, INK)
		blob(holder, 0.5, 0.715, 0.29, 0.065, Color3.new(1, 1, 1))
	elseif mouth == "flat" then
		blob(holder, 0.5, 0.72, 0.24, 0.028)
	else
		local d = if mouth == "smile" then 1 else -1
		blob(holder, 0.5, 0.73, 0.18, 0.028)
		blob(holder, 0.38, 0.73 - d * 0.018, 0.09, 0.028, INK, true, d * 25)
		blob(holder, 0.62, 0.73 - d * 0.018, 0.09, 0.028, INK, true, -d * 25)
	end
end

local function render(gui: SurfaceGui, code: number)
	gui:ClearAllChildren()
	if FaceRig2D.ATLAS_ID ~= "" then
		local img = Instance.new("ImageLabel")
		img.BackgroundTransparency = 1
		img.Size = UDim2.fromScale(1, 1)
		img.Image = FaceRig2D.ATLAS_ID
		img.ImageRectSize = Vector2.new(FaceRig2D.CELL, FaceRig2D.CELL)
		img.ImageRectOffset = Vector2.new((code - 1) % 6, (code - 1) // 6) * FaceRig2D.CELL
		img.Parent = gui
	else
		local holder = Instance.new("Frame")
		holder.BackgroundTransparency = 1
		holder.Size = UDim2.fromScale(1, 1)
		holder.Parent = gui
		drawFallback(holder, code)
	end
end

-- plate: Part trong suốt đặt ngay trước đầu (CastLibrary tạo sẵn)
function FaceRig2D.attach(plate: BasePart, face)
	local gui = Instance.new("SurfaceGui")
	gui.Name = "FaceGui"
	gui.Face = Enum.NormalId.Front
	gui.SizingMode = Enum.SurfaceGuiSizingMode.PixelsPerStud
	gui.PixelsPerStud = 200
	gui.LightInfluence = 0.85
	gui.Parent = plate
	render(gui, FaceRig2D.code(face or 1))
end

function FaceRig2D.set(model: Model, face)
	local gui = model:FindFirstChild("FaceGui", true)
	assert(gui, "Nhân vật chưa gắn FaceRig2D: " .. model.Name)
	local code = FaceRig2D.code(face)
	if model:GetAttribute("Face") ~= code then
		model:SetAttribute("Face", code)
		render(gui :: SurfaceGui, code)
	end
end

return FaceRig2D
