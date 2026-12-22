--!nonstrict
-- 20 động tác R6 "có hồn": có thở, có nhún, đầu trễ nhịp so với thân.
-- Quy ước góc (độ): tay/chân x+ = đưa ra trước/lên; tay phải z+ = dang ra, tay trái z- = dang ra;
-- đầu/thân x- = cúi.

local RunService = game:GetService("RunService")

local ActionsR6 = {}

local JOINTS = { root = "RootJoint", neck = "Neck", rs = "Right Shoulder", ls = "Left Shoulder", rh = "Right Hip", lh = "Left Hip" }

local sin, cos, abs, min, max = math.sin, math.cos, math.abs, math.min, math.max

local function A(x, y, z, px, py, pz)
	return CFrame.new(px or 0, py or 0, pz or 0) * CFrame.Angles(math.rad(x or 0), math.rad(y or 0), math.rad(z or 0))
end

-- nảy vào tư thế có quá đà nhẹ
local function pop(t, d)
	local x = min(t / (d or 0.28), 1) - 1
	return 1 + 2.70158 * x * x * x + 1.70158 * x * x
end

local ACTIONS = {
	idle = function(t)
		return { root = A(0, sin(t * 0.9) * 3, 0, 0, sin(t * 2.2) * 0.03, 0), neck = A(sin(t * 2.2 - 0.5) * 2, sin(t * 0.7) * 6, 0),
			rs = A(sin(t * 2.2) * 2, 0, 4 + sin(t * 2.2) * 2), ls = A(sin(t * 2.2) * 2, 0, -4 - sin(t * 2.2) * 2) }
	end,
	talk = function(t)
		return { root = A(-3, sin(t * 2) * 5, 0, 0, abs(sin(t * 4)) * 0.04, 0), neck = A(sin(t * 9) * 4, sin(t * 2.3) * 9, sin(t * 3) * 4),
			rs = A(45 + sin(t * 6) * 18, 0, 12 + sin(t * 3) * 8), ls = A(10 + sin(t * 4 + 1) * 8, 0, -8) }
	end,
	wave = function(t)
		local k = pop(t)
		return { root = A(0, 0, -4 * k), neck = A(4, 0, 8 * k), rs = A(10, 0, (150 + sin(t * 11) * 22) * k), ls = A(0, 0, -8) }
	end,
	point = function(t)
		local k = pop(t, 0.22)
		return { root = A(-8 * k, 10 * k, 0, 0, 0, -0.15 * k), neck = A(-2, -8 * k, 0), rs = A(92 * k, 0, -6 * k),
			ls = A(-18 * k, 0, -14 * k), rh = A(-8 * k), lh = A(10 * k) }
	end,
	walk = function(t)
		local s = sin(t * 7)
		return { root = A(-3, s * 4, 0, 0, abs(cos(t * 7)) * 0.08, 0), neck = A(sin(t * 14) * 2, -s * 4, 0),
			rs = A(-s * 35, 0, 5), ls = A(s * 35, 0, -5), rh = A(s * 32), lh = A(-s * 32) }
	end,
	run = function(t)
		local s = sin(t * 11)
		return { root = A(-16, s * 7, 0, 0, abs(cos(t * 11)) * 0.22, 0), neck = A(10, -s * 6, 0),
			rs = A(-s * 75 + 10, 0, 10), ls = A(s * 75 + 10, 0, -10), rh = A(s * 58), lh = A(-s * 58) }
	end,
	jump_joy = function(t)
		local h = abs(sin(t * 5.5))
		return { root = A(4 * h, 0, 0, 0, h * 0.9 - 0.08, 0), neck = A(14 * h, 0, sin(t * 5.5) * 8),
			rs = A(15, 0, 100 + h * 62), ls = A(15, 0, -100 - h * 62), rh = A(h * 18, 0, h * 14), lh = A(-h * 12, 0, -h * 14) }
	end,
	facepalm = function(t)
		local k = pop(t, 0.35)
		return { root = A(-9 * k, 0, 0), neck = A(-20 * k, sin(t * 3) * 7 * k, 0), rs = A(128 * k, 0, -34 * k), ls = A(-4, 0, -6) }
	end,
	think = function(t)
		local k = pop(t)
		return { root = A(0, 8 * k, -3 * k), neck = A(10 * k, -12 * k + sin(t * 1.4) * 5, 12 * k),
			rs = A(95 * k + sin(t * 5) * 3, 0, -42 * k), ls = A(38 * k, 0, 40 * k) }
	end,
	shrug = function(t)
		local k = pop(t, 0.25)
		return { root = A(0, 0, 0, 0, 0.08 * k, 0), neck = A(-4, 0, 14 * k),
			rs = A(25 * k, 0, 48 * k, 0, 0.18 * k, 0), ls = A(25 * k, 0, -48 * k, 0, 0.18 * k, 0) }
	end,
	arms_crossed = function(t)
		local k = pop(t)
		return { root = A(3 * k, sin(t * 1.3) * 3, 0, 0, sin(t * 2.2) * 0.025, 0), neck = A(5 * k, sin(t * 0.8) * 7, -5 * k),
			rs = A(58 * k, 0, -52 * k), ls = A(46 * k, 0, 52 * k) }
	end,
	hands_hips = function(t)
		local k = pop(t)
		return { root = A(5 * k, sin(t * 1.5) * 5, 0, 0, sin(t * 2.4) * 0.03, 0), neck = A(8 * k, sin(t * 1.1) * 8, 0),
			rs = A(-28 * k, 0, 34 * k), ls = A(-28 * k, 0, -34 * k), rh = A(0, 0, 6 * k), lh = A(0, 0, -6 * k) }
	end,
	recoil = function(t)
		local k = pop(t, 0.16)
		local shake = sin(t * 34) * max(0, 1 - t * 1.6) * 5
		return { root = A(16 * k, 0, shake, 0, 0.12 * k, 0.55 * k), neck = A(14 * k, shake, 0),
			rs = A(105 * k, 0, 42 * k), ls = A(105 * k, 0, -42 * k), rh = A(22 * k), lh = A(-14 * k) }
	end,
	cry = function(t)
		local sob = abs(sin(t * 7))
		return { root = A(-10 - sob * 4, 0, sin(t * 3.5) * 3), neck = A(-18 + sob * 6, sin(t * 3.5) * 8, 0),
			rs = A(118 + sin(t * 9) * 10, 0, -30), ls = A(118 + cos(t * 9) * 10, 0, 30) }
	end,
	laugh = function(t)
		local h = abs(sin(t * 10))
		return { root = A(8 - h * 12, sin(t * 3) * 8, 0, 0, h * 0.1, 0), neck = A(20 - h * 10, 0, sin(t * 5) * 8),
			rs = A(62 + h * 10, 0, -46), ls = A(20 + h * 20, 0, -34) }
	end,
	stomp = function(t)
		local c = sin(t * 8)
		local lift = max(0, c)
		return { root = A(-12, c * 6, 0, 0, -abs(min(0, c)) * 0.12, 0), neck = A(-8, sin(t * 24) * 4, 0),
			rs = A(-12 + c * 10, 0, 26), ls = A(-12 - c * 10, 0, -26), rh = A(lift * 46) }
	end,
	nod = function(t)
		return { neck = A(-abs(sin(t * 7)) * 22, 0, 0), root = A(-abs(sin(t * 7)) * 4, 0, 0),
			rs = A(sin(t * 2.2) * 3, 0, 5), ls = A(sin(t * 2.2) * 3, 0, -5) }
	end,
	shake_head = function(t)
		return { neck = A(-4, sin(t * 10) * 30, 0), root = A(0, -sin(t * 10 - 0.6) * 7, 0),
			rs = A(12, 0, 10), ls = A(12, 0, -10) }
	end,
	sneak = function(t)
		local s = sin(t * 4)
		return { root = A(-24, s * 5, 0, 0, -0.18 + abs(cos(t * 4)) * 0.1, 0), neck = A(18, sin(t * 2) * 32, 0),
			rs = A(72 + s * 9, 0, -10), ls = A(72 - s * 9, 0, 10), rh = A(24 + s * 26), lh = A(24 - s * 26) }
	end,
	victory = function(t)
		local k = pop(t, 0.2)
		local pump = sin(max(0, t - 0.2) * 9)
		return { root = A(7 * k, -10 * k, 0, 0, abs(pump) * 0.14, 0), neck = A(16 * k, 0, -6 * k),
			rs = A(30, 0, (158 + pump * 14) * k), ls = A(62 * k, 0, 18 * k), lh = A(-6 * k, 0, -10 * k), rh = A(0, 0, 10 * k) }
	end,
}

ActionsR6.ACTIONS = ACTIONS

-- Đặt tư thế tại thời điểm t (giây). Dùng C0 nên chạy được cả trong Edit mode.
function ActionsR6.pose(model: Model, name: string, t: number)
	local action = assert(ACTIONS[name], "Không có động tác: " .. tostring(name))
	local offsets = action(t)
	local scale = model:GetScale()
	for key, motorName in JOINTS do
		local motor = model:FindFirstChild(motorName, true)
		if motor then
			local base = motor:GetAttribute("BaseC0")
			local o = offsets[key] or CFrame.identity
			motor.C0 = base * (o.Rotation + o.Position * scale)
		end
	end
end

-- Chạy liên tục; trả về hàm dừng
function ActionsR6.play(model: Model, name: string, speed: number?)
	local signal = if RunService:IsClient() then RunService.RenderStepped else RunService.Heartbeat
	local t = 0
	local conn = signal:Connect(function(dt)
		t += dt * (speed or 1)
		ActionsR6.pose(model, name, t)
	end)
	return function()
		conn:Disconnect()
	end
end

return ActionsR6
