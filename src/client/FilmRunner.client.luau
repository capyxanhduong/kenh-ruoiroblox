--!nonstrict
-- Chạy Cutlist khi Play. Bật OBS quay trước, rồi bấm P: chớp xanh #00FF00 (mốc sync) rồi diễn.

local Players = game:GetService("Players")
local ReplicatedStorage = game:GetService("ReplicatedStorage")
local RunService = game:GetService("RunService")
local StarterGui = game:GetService("StarterGui")
local UserInputService = game:GetService("UserInputService")

local Shared = ReplicatedStorage:WaitForChild("Shared")
local CastLibrary = require(Shared:WaitForChild("CastLibrary"))
local FaceRig2D = require(Shared:WaitForChild("FaceRig2D"))
local ActionsR6 = require(Shared:WaitForChild("ActionsR6"))
local CameraMoves = require(Shared:WaitForChild("CameraMoves"))

local EPISODE = "Cutlist_Tap00" -- đổi tên khi quay tập khác
local START_KEY = Enum.KeyCode.P

local player = Players.LocalPlayer
local camera = workspace.CurrentCamera
local running = false

local function screen(color: Color3, transparency: number, text: string?)
	local gui = Instance.new("ScreenGui")
	gui.IgnoreGuiInset = true
	gui.DisplayOrder = 100
	local f = Instance.new("TextLabel")
	f.Size = UDim2.fromScale(1, 1)
	f.BackgroundColor3 = color
	f.BackgroundTransparency = transparency
	f.Text = text or ""
	f.TextSize = 24
	f.Font = Enum.Font.GothamBold
	f.Parent = gui
	gui.Parent = player:WaitForChild("PlayerGui")
	return gui
end

local function setStage()
	local old = workspace:FindFirstChild("Showcase21")
	if old then
		old:Destroy() -- chỉ xoá bản phía client
	end
	local stage = workspace:FindFirstChild("FilmStage") or Instance.new("Folder")
	stage.Name = "FilmStage"
	stage:ClearAllChildren()
	stage.Parent = workspace
	local floor = Instance.new("Part")
	floor.Anchored = true
	floor.Size = Vector3.new(120, 1, 120)
	floor.Position = Vector3.new(0, -0.5, 0)
	floor.Color = Color3.fromRGB(150, 200, 120)
	floor.Material = Enum.Material.SmoothPlastic
	floor.Parent = stage
	return stage
end

local function play()
	running = true
	local cutlist = require(Shared:WaitForChild(EPISODE))
	CameraMoves.applyLook()
	local stage = setStage()
	local actors = {}
	for id, opts in cutlist.cast do
		local o = table.clone(opts)
		o.parent = stage
		-- khoá là tên diễn viên; opts.cast cho phép 2 vai dùng chung 1 mẫu
		o.name = id
		actors[id] = { model = CastLibrary.spawn(opts.cast or id, o), action = "idle", t = 0 }
	end
	local character = player.Character
	if character then
		character:PivotTo(CFrame.new(0, 500, 0))
		if character.PrimaryPart then
			character.PrimaryPart.Anchored = true
		end
	end
	StarterGui:SetCoreGuiEnabled(Enum.CoreGuiType.All, false)
	UserInputService.MouseIconEnabled = false
	camera.CameraType = Enum.CameraType.Scriptable

	local flash = screen(Color3.fromHex("#00FF00"), 0)
	task.wait(0.5)
	flash:Destroy()

	local index, elapsed = 0, 0
	local shot
	local function nextShot()
		index += 1
		shot = cutlist.shots[index]
		if not shot then
			return false
		end
		if shot.dur < 1.4 or shot.dur > 1.8 then
			warn(`[FilmRunner] shot {index} dài {shot.dur}s, ngoài khoảng 1.4–1.8s`)
		end
		for id, face in shot.face or {} do
			FaceRig2D.set(actors[id].model, face)
		end
		for id, action in shot.action or {} do
			actors[id].action, actors[id].t = action, 0
		end
		return true
	end
	nextShot()

	local conn
	conn = RunService.RenderStepped:Connect(function(dt)
		elapsed += dt
		while elapsed >= shot.dur do
			elapsed -= shot.dur
			if not nextShot() then
				conn:Disconnect()
				running = false
				StarterGui:SetCoreGuiEnabled(Enum.CoreGuiType.All, true)
				UserInputService.MouseIconEnabled = true
				return
			end
		end
		for _, a in actors do
			a.t += dt
			ActionsR6.pose(a.model, a.action, a.t)
		end
		local subject = actors[shot.subject].model
		local look = subject.PrimaryPart.CFrame.LookVector
		local ctx = {
			head = subject.Head.Position,
			yaw = CFrame.lookAt(Vector3.zero, Vector3.new(look.X, 0, look.Z)),
			other = shot.other and actors[shot.other].model.Head.Position,
		}
		local cf, fov = CameraMoves.get(shot.move)(elapsed / shot.dur, ctx)
		camera.CFrame, camera.FieldOfView = cf, fov
	end)
end

local hint = screen(Color3.new(), 1, "Bấm P để quay (" .. EPISODE .. ")")

UserInputService.InputBegan:Connect(function(input, processed)
	if processed or running or input.KeyCode ~= START_KEY then
		return
	end
	hint:Destroy()
	play()
end)
