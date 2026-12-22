--!nonstrict
-- 10 kiểu lia máy + look màu tươi kiểu Ghibli.
-- move(u, ctx) -> CFrame, FieldOfView; u chạy 0..1 trong shot. Không kiểu nào đứng yên.
-- ctx: head (Vector3), yaw (CFrame chỉ xoay Y của nhân vật; trước mặt là -Z), other (Vector3?)

local Lighting = game:GetService("Lighting")

local CameraMoves = {}

local V = Vector3.new

local function lerp(a, b, t)
	return a + (b - a) * t
end
local function smooth(t)
	return t * t * (3 - 2 * t)
end
local function out(t)
	return 1 - (1 - t) ^ 3
end

local function world(ctx, offset: Vector3): Vector3
	return ctx.head + ctx.yaw:VectorToWorldSpace(offset)
end

-- camera quay quanh đầu: góc azimuth (độ, 0 = chính diện), khoảng cách, độ cao
local function orbit(ctx, azimuth, dist, height, aimY): CFrame
	local a = math.rad(azimuth)
	return CFrame.lookAt(world(ctx, V(math.sin(a) * dist, height, -math.cos(a) * dist)), ctx.head + V(0, aimY or -0.4, 0))
end

CameraMoves.MOVES = {
	top_down = function(u, ctx)
		return orbit(ctx, lerp(-25, 20, u), lerp(5.5, 4.5, u), lerp(10, 8.5, u), -1), 42
	end,
	three_quarter = function(u, ctx)
		return orbit(ctx, lerp(46, 28, u), lerp(11.5, 10, u), 0.8, -0.8), 38
	end,
	flycam = function(u, ctx)
		local k = smooth(u)
		return orbit(ctx, lerp(-70, 35, k), lerp(24, 12, k), lerp(9, 1.5, k), -0.8), 45
	end,
	zoom_in = function(u, ctx)
		return orbit(ctx, lerp(8, 2, u), lerp(11, 6, out(u)), 0.2, -0.2), 36
	end,
	zoom_out_reveal = function(u, ctx)
		local k = out(u)
		return orbit(ctx, lerp(0, -18, u), lerp(4.5, 19, k), lerp(0, 4, k), lerp(0, -1.8, k)), 40
	end,
	speed_ramp = function(u, ctx)
		-- nhanh, chậm lại ở giữa, rồi vụt đi
		local k = u + math.sin(u * 2 * math.pi) * 0.14
		return orbit(ctx, lerp(-55, 55, k), lerp(12, 8, k), 0.5, -0.6), lerp(48, 34, math.sin(u * math.pi))
	end,
	over_back = function(u, ctx)
		return orbit(ctx, lerp(168, 196, u), lerp(9, 11, u), lerp(1, 3, smooth(u)), -0.3), 46
	end,
	ots = function(u, ctx)
		local other = ctx.other or world(ctx, V(0, 0, -7))
		local toSubject = (ctx.head - other) * V(1, 0, 1)
		local dir = toSubject.Unit
		local right = dir:Cross(Vector3.yAxis)
		local pos = other - dir * lerp(4.6, 3.8, u) + right * lerp(2.3, 2.0, u) + V(0, 0.7, 0)
		return CFrame.lookAt(pos, ctx.head + V(0, -0.3, 0)), 34
	end,
	dutch_tilt = function(u, ctx)
		return orbit(ctx, lerp(-30, -14, u), lerp(9, 7, u), -1.6, -0.3) * CFrame.Angles(0, 0, math.rad(lerp(10, 17, u))), 40
	end,
	whip_pan = function(u, ctx)
		local swing = (1 - out(math.min(u / 0.28, 1))) * 75
		return orbit(ctx, lerp(-4, 6, u), lerp(10, 9, u), 0.3, -0.5) * CFrame.Angles(0, math.rad(swing), 0), 40
	end,
}

function CameraMoves.get(name: string)
	return assert(CameraMoves.MOVES[name], "Không có kiểu lia: " .. tostring(name))
end

function CameraMoves.applyLook()
	Lighting.ClockTime = 14
	Lighting.Brightness = 2
	Lighting.Ambient = Color3.fromRGB(150, 146, 140)
	Lighting.OutdoorAmbient = Color3.fromRGB(170, 176, 190)
	Lighting.EnvironmentDiffuseScale = 0.4
	Lighting.EnvironmentSpecularScale = 0.2
	Lighting.GlobalShadows = true
	local cc = Lighting:FindFirstChild("RuoiColor") or Instance.new("ColorCorrectionEffect")
	cc.Name = "RuoiColor"
	cc.Saturation = 0.18
	cc.Contrast = 0.05
	cc.TintColor = Color3.fromRGB(255, 250, 240)
	cc.Parent = Lighting
end

return CameraMoves
