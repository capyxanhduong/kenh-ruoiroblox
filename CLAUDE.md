# Luật sản xuất kênh Ruồi Roblox — Chuẩn DNA @Gneef (BẮT BUỘC)

Làm việc với chủ kênh bằng **tiếng Việt**. Đây là bộ luật duy nhất và cố định cho mọi tập phim và mọi phiên làm việc trong repo này.

## 1. Benchmark & Công cụ duy nhất
- **Benchmark duy nhất:** **@Gneef**.
- **Kho 3 video mẫu chuẩn @Gneef:** https://drive.google.com/drive/folders/1lpwi5pY45Fczxmrkb0Q1WnrV_ReUcva0
- **Công cụ dựng hình & render:** 100% **headless Blender 5.3** (`blender -b --python ...`).
- **CẤM TUYỆT ĐỐI:** Không dùng engine bên ngoài, không dùng plugin đồng bộ cũ, không dùng quay màn hình thủ công. Mọi cảnh, nhân vật, vật liệu, ánh sáng, hoạt ảnh và render đều chạy bằng Python trong Blender 5.3 headless.

## 2. Năm trụ cột đồ họa & đạo diễn @Gneef (KHÔNG ĐƯỢC VI PHẠM)

1. **Vật liệu vải & bề mặt thật 1024×1024 (`scripts/vai_gneef.py`)**
   - Tự sinh texture 1024×1024 + bump map nhẹ bằng Pillow vào cache cục bộ `assets/textures_gneef/`: áo len dệt gân (`ribbed_knit`), sơ mi caro (`plaid`), váy hoa/tạp dề (`floral`), quần jeans (`jeans`), quần thể thao sọc (`striped_track`), ván gỗ (`wood_planks`), tường xanh cổ vịt / kem có phào chỉ trắng (`wall_teal_trim`, `wall_cream_trim`), hàng rào trắng (`white_fence`), đất vườn có đinh vuông (`studded_soil`).
   - **CẤM** vật liệu nhựa 1 màu phẳng trên trang phục và bề mặt bối cảnh.

2. **Ánh sáng sáng trong, mặt nhân vật luôn rõ (`scripts/anh_sang_gneef.py`)**
   - Render engine: **EEVEE**, Color Management: **`AgX`** với Look **`AgX - Punchy`**, **`use_dof = False`** trên mọi camera.
   - Luôn có **front fill mềm chiếu thẳng mặt** để mặt nhân vật **KHÔNG BAO GIỜ bị tối/bẩn**, kể cả trong cảnh đêm hay bão tuyết.
   - 2 preset chuẩn: `ban_ngay_gneef` và `bao_bang_dem_gneef`. TUYỆT ĐỐI KHÔNG sương mù xám đục hay bóng tối đen bết.

3. **Tỷ lệ nhân vật chuẩn Roblox R6 Blocky (`scripts/nhan_vat_gneef.py`)**
   - **Chuẩn Roblox R6 Blocky cổ điển** (TUYỆT ĐỐI KHÔNG dựng người cao gầy R15, KHÔNG chibi đầu quá khổ, KHÔNG tay chân uốn dẻo kiểu mì sợi).
   - **Quy ước đơn vị:** `1 stud = 0.35m` (tỷ lệ **40% chân : 40% thân : 20% đầu**; tổng chiều cao thiếu niên/người lớn = `5.0 studs = 1.75m`; trẻ nhỏ = `~1.15m`):
     - **Đầu (Head):** hình trụ tròn lùn bầu Roblox (`cao 1.02 studs`, `rộng 1.15 studs`, bo tròn cạnh trên/dưới), hạ `head_pivot` xuống `LIMB_H + TORSO_H + HEAD_H * 0.46` đặt sát vai không lộ cổ gầy.
     - **Thân (Torso):** khối hộp `2.0w × 2.0h × 1.0d studs` cho cả nam & nữ, `BEVEL_M = 0.016m` sắc nét kiểu khối Roblox.
     - **Tay (Arms):** mỗi bên `1.0w × 2.0h × 1.0d studs`, áp sát thân, chia 2 vật liệu: `short_sleeve` (`42%` áo / `58%` da `#FFE0B2`) và `long_sleeve` (`78%` áo / `22%` bàn tay da `#FFE0B2`).
     - **Chân (Legs):** mỗi bên `1.0w × 2.0h × 1.0d studs`, đặt sát nhau, `86%` trên quần vải + `14%` dưới giày & viền đế mỏng (`shoeColor`/`soleColor`).
     - **Tóc & phụ kiện:** khối tóc dày gọn ôm sát đỉnh và hai bên đầu, giữ nguyên 10 kiểu tóc nữ nhiều lớp, KHÔNG bay lơ lửng trên đầu, KHÔNG che khuất mắt/lông mày.

4. **Hệ biểu cảm 9 mặt & diễn xuất tiết chế thật (`scripts/bieu_cam_gneef.py` + `assets/faces_gneef/`)**
   - Mặt 2D sắc nét dán ôm mặt trước khối trụ đầu (`roughness = 0.35`, không viền mờ), tự sinh bằng Pillow độ phân giải `1024×1024`:
   - **8 biểu cảm sạch dùng cho 95% thời lượng** (mắt oval đen to rõ, lông mày mảnh, miệng tối giản):
     1. `binh_thuong` — mắt oval đen, mày thư giãn, miệng cười nhẹ/ngang
     2. `vui_tuoi` — miệng chữ D tươi, mày nâng nhẹ
     3. `ngac_nhien` — miệng chữ O nhỏ gọn, mày nhướng cao
     4. `lo_lang` — đầu mày nhíu hướng lên, miệng căng nhỏ
     5. `buon_ba` — mày cụp, miệng cong xuống nhẹ
     6. `tuc_gian` — mày chữ V sắc, miệng mím chặt
     7. `nghi_ngo` — 1 mày nhướng, 1 mày ngang, miệng lệch nhẹ
     8. `hao_hung` — mắt sáng to, miệng cười mở
   - **Đúng 1 biểu cảm đỉnh điểm:** `soc_cuc_dai` (mắt trợn trắng anime + miệng há to) — **CHỈ được phép dùng tối đa 1 lần (0.5 giây)** tại cú twist mạnh nhất của tập.
   - **Luật diễn xuất cơ thể:** động tác gọn, dứt khoát (nghiêng đầu 8–15°, chỉ tay, ôm ngực, lùi 1 bước, giơ đạo cụ ngang ngực), **đúng 1 hành động vật lý cụ thể cho mỗi câu thoại**.
   - **CẤM TUYỆT ĐỐI** quờ quạng lố bịch và hiệu ứng comic 2D bay lơ lửng (giọt mồ hôi xanh, đám mây, dấu chấm hỏi, gân đỏ).

5. **Chuẩn thế giới, kiến trúc & khung hình 9:16 chặt (`scripts/the_gioi_gneef.py`)**
   - **Kiến trúc phố ngoại ô Roblox tươi sáng, gọn gàng, sạch sẽ:** nhà dùng `house_siding` + `roof_shingles`, chiều cao tầng/trần **`3.8m`**, cửa ra vào chuẩn vai R6 **`1.55m × 2.55m`** (phào trắng dày `0.20m` + nẹp đồng vàng), mọi cửa sổ có khung trắng dày + thanh chia chữ thập **`+`** (4 ô kính), đường phố `tao_duong_pho_gneef()` (lòng đường `8.5m` vạch vàng đứt + 2 vỉa hè `2.3m` có khe chia ô & bó vỉa `0.14m`).
   - **Luật khép kín chân trời (Zero Void):** vòng cây thông nền cao **`6.5–9.0m`** + mái nhà xa bao quanh **360°** dưới nền trời xanh tươi có mây khối trắng mềm — góc máy KHÔNG BAO GIỜ được lộ nền trống.
   - **Chuẩn nội thất gọn:** hành lang/phòng đối xứng rộng **`3.5m`**, trần **`3.8m`**, thảm đỏ giữa rộng **`1.6m`**, tương phản 2 màu mạnh (tường xanh teal + phào trắng + sàn gỗ ấm), tối đa 3–5 đạo cụ chính, hỗ trợ tắt trần để quay góc `top_down` cắt mái.
   - **Tỷ lệ đạo cụ (Oversized Readability):** mọi vật phẩm quan trọng (hạt giống, đèn bàn, biển giá, cây đột biến) phóng to hơn thực tế **15–25%** với đường nét dày, đọc rõ ngay trong **0.5 giây** trên màn hình điện thoại.
   - **Khung hình dọc 9:16 chặt:** đầu + ngực chiếm **70–85% chiều cao khung** ở cảnh thoại/cảm xúc.
   - **Không khí thế giới:** trong trẻo, bão hòa màu cao, bóng đổ tiếp xúc mềm dưới chân; cảnh đêm/bão băng vẫn sáng trong nhờ ánh sáng phản chiếu xanh băng + fill sáng mặt nhân vật.

## 3. Vai trò cố định (Gemini vs Claude Code)
- **Gemini** là đạo diễn: viết kịch bản và xuất file **`cutlist_<tap>.json`** (chốt góc máy, thời lượng, thoại, hành động, biểu cảm, ánh sáng).
- **Claude Code** là đội thi công: đọc và thực thi **đúng 1-1 theo `cutlist_*.json`**.
- **CẤM** tự chế thêm góc máy, tự thay đổi nhịp cắt, tự thêm/bớt thoại hay tự đổi cảm xúc ngoài JSON.

## 4. Phần cứng, Thông số xuất & 3 Cổng duyệt bắt buộc
- **Phần cứng mục tiêu:** RTX 5060 Ti (8GB VRAM).
- **Song song tối đa:** **2 worker Blender** cùng lúc (`--phan 0/2` và `--phan 1/2`). Không chạy quá 2 worker để tránh tràn VRAM.
- **Thông số video chuẩn:** dọc `1080x1920` (9:16), **`24fps`**, âm thanh chuẩn hóa **`-15 LUFS`** (`scripts/ghep_final.py`).
- **Phụ đề chuẩn @Gneef:** mỗi lần chỉ hiện **1–2 chữ**, font không chân siêu đậm màu trắng viền đen dày, căn giữa ngang ở vị trí **65–70% từ trên xuống**.
- **Luôn chạy đủ 3 cổng duyệt (dừng chờ chủ kênh duyệt xong từng cổng mới qua cổng tiếp theo):**
  1. **Cửa 1 (Khóa style):** render lưới **6 ảnh `1080x1920`** đại diện các góc máy/ánh sáng/nhân vật chính để khóa chất liệu, mặt và ánh sáng.
  2. **Cửa 2 (Bản nháp nhịp):** render video nháp **`360x640 @ 4 samples`** ghép đủ voice + phụ đề để kiểm tra nhịp cắt và diễn xuất.
  3. **Cửa 3 (Bản Final):** render cuối **`1080x1920 @ 8 samples`**, hậu kỳ ghép âm thanh `-15 LUFS` và phụ đề chuẩn @Gneef.

## 5. Cấu trúc module lõi & Dàn 21 nhân vật
- `scripts/vai_gneef.py`: sinh bộ texture 1024×1024 + bump map nhẹ vào `assets/textures_gneef/` và gắn vật liệu chuẩn Blender 5.3.
- `scripts/anh_sang_gneef.py`: 2 preset ánh sáng `ban_ngay_gneef` và `bao_bang_dem_gneef`.
- `scripts/bieu_cam_gneef.py`: sinh 9 texture mặt 1024×1024 sắc nét vào `assets/faces_gneef/` (8 biểu cảm sạch + 1 `soc_cuc_dai`) và hàm gắn/đổi mặt ôm khối trụ đầu (`roughness = 0.35`).
- `scripts/nhan_vat_gneef.py` + `cast_library/cast_index.json`: 21 nhân vật (`ruoi` + `nam_01..10` + `nu_01..10`), chuẩn R6 Blocky `1 stud = 0.35m`, giữ nguyên 10 kiểu tóc nữ nhiều lớp, mặc định dùng vật liệu vải từ `vai_gneef.py` và 9 mặt từ `bieu_cam_gneef.py`.
- `scripts/the_gioi_gneef.py`: dựng phố ngoại ô Roblox tươi sáng, hàng rào/phào trắng, vòng chân trời 360° Zero Void, phòng nội thất gọn hỗ trợ `top_down` cắt mái, và đạo cụ phóng to +15–25%.
- `scripts/ghep_final.py`: ghép video 9:16 `24fps`, phụ đề @Gneef 1–2 chữ ở vị trí 65–70% chiều cao, chuẩn hóa âm thanh `-15 LUFS`.

## 6. Bảo mật Repo Public
- Repo GitHub ở chế độ **Public**.
- **TUYỆT ĐỐI KHÔNG** commit `.blend`, `.mp4`, `.mp3`, `.wav`, ảnh output nặng, cache texture tự sinh (`assets/textures_gneef/`, `assets/faces_gneef/`), hay bất kỳ API key / token / secret nào.
- Mọi file output render và video final lưu ngoài repo tại `C:\Projects\kenh-ruoiroblox-out\`.
