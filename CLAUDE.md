# Luật sản xuất kênh Ruồi Roblox — Chuẩn DNA @Gneef (BẮT BUỘC)

Làm việc với chủ kênh bằng **tiếng Việt**. Đây là bộ luật duy nhất và cố định cho mọi tập phim và mọi phiên làm việc trong repo này.

## 0. Nhân vật Ruồi (chốt 2026-12-23, THAY mọi mô tả Ruồi bên dưới)
Đọc `quy-trinh/ruoi-thong-so.md` trước khi dựng Ruồi. Dựng bằng `scripts/ruoi_gneef.py` (`tao_ruoi`, `dat_tu_the`, `doi_mat`), không dùng Ruồi trong `nhan_vat_gneef.py`.

## 1. Benchmark & Công cụ duy nhất
- **Benchmark duy nhất:** **@Gneef**.
- **Kho 3 video mẫu chuẩn @Gneef:** https://drive.google.com/drive/folders/1lpwi5pY45Fczxmrkb0Q1WnrV_ReUcva0
- **Công cụ dựng hình & render:** 100% **headless Blender 5.3** (`blender -b --python ...`).
- **CẤM TUYỆT ĐỐI:** Không dùng engine bên ngoài, không dùng plugin đồng bộ cũ, không dùng quay màn hình thủ công. Mọi cảnh, nhân vật, vật liệu, ánh sáng, hoạt ảnh và render đều chạy bằng Python trong Blender 5.3 headless.

## 2. Năm trụ cột đồ họa & đạo diễn @Gneef (KHÔNG ĐƯỢC VI PHẠM)

1. **Vật liệu vải & bề mặt thật 1024×1024 (`scripts/vai_gneef.py`)**
   - Tự sinh 13 bộ texture 1024×1024 + bump map nhẹ bằng Pillow vào cache cục bộ `assets/textures_gneef/`: `ribbed_knit` (`rib_w = 28` chống moiré), `plaid`, `floral`, `jeans`, `striped_track`, `wood_planks`, `studded_soil`, `white_fence`, `house_siding`, `grass_fresh`, `roof_shingles` (dùng tọa độ `Object` + `BOX` projection theo mét thực), cùng `wall_teal_trim` và `wall_cream_trim` (dùng `Generated` cho tường nội thất).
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
     - **Tay (Arms):** mỗi bên `1.0w × 2.0h × 1.0d studs`, áp sát thân, chia 2 vật liệu: `tay_ao: "dai"` (`85%` trên vải áo / `15%` dưới bàn tay da `#FFE0B2`) và `tay_ao: "ngan"` (`40%` trên vải áo / `60%` dưới cánh tay da `#FFE0B2`).
     - **Chân (Legs):** mỗi bên `1.0w × 2.0h × 1.0d studs`, đặt sát nhau, `89%` trên quần vải + `11%` (10–12%) đáy chân làm giày & viền đế mỏng (`shoeColor`/`soleColor`).
     - **Tóc & phụ kiện:** khối tóc dày gọn ôm sát đỉnh và hai bên đầu, giữ nguyên 10 kiểu tóc nữ nhiều lớp, KHÔNG bay lơ lửng trên đầu, KHÔNG che khuất mắt/lông mày.

4. **Hệ biểu cảm 11 mặt đo thực tế & diễn xuất tiết chế thật (`scripts/bieu_cam_gneef.py` + `assets/faces_gneef/`)**
   - Mặt 2D sắc nét dán ôm mặt trước khối trụ đầu (`roughness = 0.35`, `surface_render_method = "BLENDED"`, `face.visible_shadow = False`), gom 2 mắt gần nhau (`0.38 / 0.62`), miệng sát mắt (`0.61`), phóng to nét vẽ `+25%`, tự sinh bằng Pillow `1024×1024`:
   - **8 mặt sạch nền:**
     1. `binh_thuong` — mắt oval đen đặc, mày thư giãn, miệng cười nhẹ
     2. `vui_tuoi` — mắt có chấm sáng nhẹ, mày nâng, miệng chữ D tươi
     3. `ngac_nhien` — 2 mắt oval đen đặc + chấm tròn miệng nhỏ (không cần mày)
     4. `lo_lang` — mắt oval đen đặc, đầu mày nhíu hướng lên, miệng gợn căng nhỏ
     5. `buon_ba` — mắt oval đen đặc, mày cụp sâu, miệng cong xuống rõ
     6. `tuc_gian` — mắt oval đen đặc, mày chữ V sắc, miệng mím chặt
     7. `nghi_ngo` — mắt oval đen đặc, 1 mày nhướng, 1 mày ngang, miệng lệch nhẹ
     8. `hao_hung` — mắt to có chấm sáng nhẹ, mày nâng cao, miệng cười mở
   - **2 mặt cao trào chuẩn @Gneef:**
     9. `hoang_hot` — 2 mắt tròn trắng to sát nhau, đồng tử chấm nhỏ, nếp nhăn thâm dưới mắt, miệng mím cong căng xuống
     10. `het_quyet_tam` — mắt đen + mày chữ V + miệng há chữ D úp ngược nền trắng viền đen dày
   - **Đúng 1 biểu cảm twist đỉnh điểm:**
     11. `soc_cuc_dai` — mắt trợn trắng chiếm ~50% ngang mặt + nếp nhăn dưới mắt + miệng há cực đại lộ cả hàm răng trên/dưới và lưỡi — **CHỈ dùng tối đa 1 lần (0.5 giây)/tập**.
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
- `scripts/vai_gneef.py`: sinh 13 bộ texture 1024×1024 + bump map nhẹ (`Object` UV + `BOX` projection) vào `assets/textures_gneef/`.
- `scripts/anh_sang_gneef.py`: 2 preset `ban_ngay_gneef` và `bao_bang_dem_gneef` + `gan_den_fill_theo_camera()`.
- `scripts/bieu_cam_gneef.py`: sinh 11 texture mặt 1024×1024 sắc nét vào `assets/faces_gneef/` (8 mặt sạch + 2 cao trào + 1 `soc_cuc_dai`).
- `scripts/nhan_vat_gneef.py` + `cast_library/cast_index.json`: 21 nhân vật (`ruoi` + `nam_01..10` + `nu_01..10`), chuẩn R6 Blocky 40:40:20 (`1 stud = 0.35m`), 10 kiểu tóc nữ nhiều lớp, `tay_ao` (`dai`/`ngan`), giày + đế, phụ kiện chính.
- `scripts/the_gioi_gneef.py`: phố ngoại ô Roblox tươi sáng, cửa R6 `1.55×2.55m`, cửa sổ `+` 4 ô, trần `3.8m`, hành lang `3.5m` thảm đỏ `1.6m`, đường phố `tao_duong_pho_gneef()`, vòng 360° Zero Void `6.5–9.0m`.
- `scripts/camera_gneef.py`: khóa `use_dof = False`, 5 cự ly (`close_75`, `medium_two_shot`, `wide_street`, `insert_prop`, `top_down`).
- `scripts/ghep_final.py`: ghép video 9:16 `24fps` (`1080x1920` hoặc `--draft` `360x640`), phụ đề @Gneef 1–2 chữ ở vị trí 65–70%, âm thanh `-15 LUFS`.
- `scripts/kiem_tra_dna_gneef.py`: kiểm tra tự động 5 hạng mục + test dựng thực tế trong headless Blender 5.3.

## 6. Bảo mật Repo Public
- Repo GitHub ở chế độ **Public**.
- **TUYỆT ĐỐI KHÔNG** commit `.blend`, `.mp4`, `.mp3`, `.wav`, ảnh output nặng, cache texture tự sinh (`assets/textures_gneef/`, `assets/faces_gneef/`), hay bất kỳ API key / token / secret nào.
- Mọi file output render và video final lưu ngoài repo tại `C:\Projects\kenh-ruoiroblox-out\`.
