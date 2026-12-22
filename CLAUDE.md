# Ruồi Roblox — luật sản xuất (khoá cho mọi phiên)

Kênh phụ video dọc 9:16, Roblox thuần nhẹ máy, màu tươi kiểu Ghibli. Làm việc với chủ kênh bằng **tiếng Việt**.
Quy trình chi tiết: `quy-trinh/quy-trinh-ruoi.md`.

## 1. Nhận diện (không thương lượng)
- Tách biệt 100% khỏi Dương Roblox và Rô Tới Chơi. Không copy nhân vật, biểu cảm, code hay tài liệu từ dự án khác.
- Nhân vật chính luôn là `ruoi`: nam 15 tuổi, tóc đen rối có chỏm mái, kính tròn mảnh, hoodie khoá kéo vàng chanh–đen
  (`#FACC15`/`#111827`), quần xám đậm, giày trắng đế vàng, túi đeo chéo nhỏ. Ảnh chuẩn: `assets/refs/ruoi_thiet_ke_3_goc.png`.
- Da mọi nhân vật `#FFE0B2`, nhựa mịn (SmoothPlastic), khung R6 chunky.
- Tóc nữ: CẤM dựng bằng khối hộp. Chỉ Hair Accessory/mesh có lọn, mái, tầng, độ phồng; 10 nữ = 10 kiểu khác nhau.

## 2. Bắt đầu bất kỳ tập/phiên mới nào (làm đủ, đúng thứ tự)
1. Đọc và XEM: `cast_library/bang-21-nhan-vat-ruoi.jpg`, `cast_library/cast_index.json`, `cast_library/bang-36-bieu-cam.md`.
2. Luôn chọn `ruoi` làm chính + đúng các vai phụ cần thiết từ `nam_01..10`, `nu_01..10`.
   Chỉ dựng vai mới khi kịch bản đòi nhân vật đặc biệt.
3. Tuỳ biến bằng `CastLibrary.spawn()` (trang phục, phụ kiện, 36 biểu cảm) cho khớp kịch bản.
4. Lập `src/shared/Cutlist_<Tap>.luau` theo 4 trụ cột:
   - Kịch bản móc xích: mỗi cảnh kéo sang cảnh sau bằng một câu hỏi hoặc hệ quả.
   - Nhịp cắt `1.4–1.8s/shot`, `0%` khung tĩnh.
   - 10 kiểu lia: `top_down`, `three_quarter`, `flycam`, `zoom_in`, `zoom_out_reveal`, `speed_ramp`,
     `over_back`, `ots`, `dutch_tilt`, `whip_pan` (không lặp 1 kiểu 2 shot liền).
   - 20 động tác R6 (`ActionsR6`): `idle talk wave point walk run jump_joy facepalm think shrug arms_crossed
     hands_hips recoil cry laugh stomp nod shake_head sneak victory`.
5. `.\tools\rojo.exe serve` để đồng bộ vào Roblox Studio (**KHÔNG dùng MCP**) → quay OBS `9:16` có chớp xanh
   `#00FF00` → hậu kỳ 1 lệnh `python scripts/ghep_final.py` (`-15 LUFS`, `24fps`, `1080x1920`).

## 3. Cổng duyệt
- Dừng chờ chủ kênh duyệt: (1) dàn vai + trang phục của tập, (2) Cutlist, (3) video nháp trước bản cuối.
- Không tự sửa kịch bản hay thêm bớt thoại.

## 4. Code và file
- `src/shared/`: `CastLibrary`, `HairLibrary`, `FaceRig2D`, `ActionsR6`, `CameraMoves`, `Showcase21Cast`, `Cutlist_*`.
- `src/client/FilmRunner.client.luau`: đổi `EPISODE` sang tập đang quay.
- Thêm/sửa nhân vật thì chạy `python scripts/xuat_cast_index.py` để cập nhật `cast_index.json`.
- `tap/<tap>.md`: kịch bản và ghi chú từng tập.
- Video, voice, nhạc, file place KHÔNG commit. Video ra: `C:\Projects\kenh-ruoiroblox-out\`.
- `rojo.exe` không commit; thiếu thì tải bản Rojo v7 Windows x86_64 từ GitHub `rojo-rbx/rojo` vào `tools/`.

## 5. An toàn
- Repo GitHub đang công khai thì không commit mật khẩu, token, thông tin cá nhân.
- Trước khi báo "xong": Showcase/FilmRunner phải được chạy thật trong Studio; chưa chạy thì nói rõ là chưa.
