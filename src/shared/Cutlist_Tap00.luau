-- Tập 00: cảnh thử 15 giây (đủ 10 kiểu lia). Tập mới: chép file này thành Cutlist_<Tap>.luau.
-- Mỗi shot 1.4–1.8 giây. face/action đặt theo actor, giữ nguyên tới khi shot sau đổi.

return {
	cast = {
		ruoi = { position = Vector3.new(0, 0, 0), rotationY = 0 },
		nam_01 = { position = Vector3.new(4.5, 0, -4), rotationY = 130 },
		nu_01 = { position = Vector3.new(-4.5, 0, -4), rotationY = -130 },
	},
	shots = {
		{ dur = 1.5, move = "flycam", subject = "ruoi", face = { ruoi = "tu_tin", nam_01 = "vui_tuoi", nu_01 = "vui_tuoi" }, action = { ruoi = "idle", nam_01 = "idle", nu_01 = "idle" } },
		{ dur = 1.4, move = "whip_pan", subject = "nam_01", face = { nam_01 = "soc_nang" }, action = { nam_01 = "recoil" } },
		{ dur = 1.5, move = "ots", subject = "ruoi", other = "nam_01", face = { ruoi = "nghi_ngo" }, action = { ruoi = "think", nam_01 = "talk" } },
		{ dur = 1.6, move = "top_down", subject = "ruoi", face = { ruoi = "tu_tin" }, action = { ruoi = "hands_hips" } },
		{ dur = 1.4, move = "zoom_in", subject = "nu_01", face = { nu_01 = "long_lanh" }, action = { nu_01 = "talk" } },
		{ dur = 1.5, move = "dutch_tilt", subject = "ruoi", face = { ruoi = "cuoi_gian" }, action = { ruoi = "point" } },
		{ dur = 1.5, move = "three_quarter", subject = "nam_01", face = { nam_01 = "cuoi_tru" }, action = { nam_01 = "shrug" } },
		{ dur = 1.6, move = "speed_ramp", subject = "ruoi", face = { ruoi = "mat_sao", nu_01 = "rang_ro" }, action = { ruoi = "victory", nu_01 = "jump_joy" } },
		{ dur = 1.4, move = "over_back", subject = "ruoi", action = { ruoi = "wave", nam_01 = "laugh" }, face = { nam_01 = "cuoi_sac" } },
		{ dur = 1.6, move = "zoom_out_reveal", subject = "ruoi", face = { ruoi = "cuoi_hip" }, action = { ruoi = "laugh" } },
	},
}
