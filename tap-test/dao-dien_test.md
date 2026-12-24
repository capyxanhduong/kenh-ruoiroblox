# Hồ sơ Đạo diễn — Tập Test: Quay lưng trong ảnh

*Soạn 100% từ file `voice` + kịch bản chữ theo đúng chuẩn 6 Mảng (`quy-trinh/phan-tich-mau/mang-1..6.md` & `mau-dao-dien.md`). Không mở video gốc. Bàn giao cho Claude Code dựng 3D 1:1 bằng Blender 5.3.*

---

## Phần 1 — Thông tin chung & 4 Chặng câu chuyện

- **Tên tập:** Quay lưng trong ảnh (`test`)
- **Thời lượng voice:** `02:39` (`159,0s` | `30fps` = `4770 frames` | `1080×1920` | `-14 LUFS`)
- **Tổng số cảnh:** **`96 cảnh`** (trung bình **`1.66s/cảnh`**, `89/96` = `92.7%` nằm gọn trong `1,0–2,5s`, **100% cắt thẳng**)
- **Ngoại lệ nhịp cắt có chủ đích:**
  - Cắt dồn nhanh `0,6–0,7s`: `S12–S13` (lật sổ ảnh liên tiếp), `S29–S30` (tua nhanh ảnh sinh nhật từ 6 → 15 tuổi).
  - Giữ dài `3,0–3,5s`: `S65` (3,5s — Cảnh lộ bài #1: mặt cười + dòng phấn *"Mừng cháu Rô vào lớp 1"*), `S72` (3,0s — Cảnh lộ bài #2: *"Ông nợ con một cái khoác vai"*), `S96` (3,5s — Cảnh chốt cuối: cả 10 ông nội cùng cười).
- **Chia 4 chặng:**
  - **Chặng 1 (Luật lạ của thị trấn):** `0:00.0 – 0:24.5` (`24,5s`, 15,4% | `S01–S16`) | **BGM 1** (vui tươi nhẹ tò mò)
  - **Chặng 2 (Chuyện riêng của Rô & Ông nội):** `0:24.5 – 1:09.0` (`44,5s`, 28,0% | `S17–S45`) | **BGM 1** (đời thường, lắng dần cuối chặng)
  - **Chặng 3 (Biến cố, Cao trào & Cú lật):** `1:09.0 – 2:28.5` (`79,5s`, 50,0% | `S46–S91`) | **BGM 2** (piano/dây trầm buồn → dâng ấm áp xúc động; có **2 mốc ngắt nhạc 0,5–0,6s**)
  - **Chặng 4 (Kết gọn & Câu chốt):** `2:28.5 – 2:39.0` (`10,5s`, 6,6% | `S92–S96`) | **BGM 3** (ấm áp, tươi sáng dịu dàng)

---

## Phần 2 — Danh sách 5 Bối cảnh chính & Biển chữ tiếng Việt

### `BC1 — Phố thị trấn & Sân nhà hàng xóm / Bàn trực ban công an`
- **Vỏ không gian & vân bề mặt:** Đường lát đá, vỉa hè gạch, dãy nhà gạch đỏ/trắng kín chân trời, cây xanh; góc bàn trực ban tường xanh lạnh.
- **Đồ định danh & đạo cụ chủ chốt (phóng to 15–25%):** Khung ảnh cưới phóng to +20%, Thùng thư, Bàn trực ban + sổ ghi chép, Ghế đá vỉa hè.
- **Biển chữ tiếng Việt bắt buộc trong cảnh:** `THỊ TRẤN BÌNH YÊN`, `CÔNG AN THỊ TRẤN`, `TIỆM ẢNH RUỒI ROBLOX`.
- **Ánh sáng mặc định:** `ngoai_troi_nang`.

### `BC2 — Phòng khách nhà Rô (Tường ảnh gia đình & Tủ kỷ niệm)`
- **Vỏ không gian & vân bề mặt:** Tường sơn kem ốp lam gỗ (bamboo_veneer), sàn ván gỗ, thảm hoa văn (hessian_230 chỉ dùng cho thảm/nội thất).
- **Đồ định danh & đạo cụ chủ chốt (phóng to 15–25%):** Khung ảnh gia đình lớn (+20%), Tủ gỗ đặt khung ảnh, Bàn học/bàn trà + ghế gỗ, Mảng tường treo 10 khung ảnh (Chặng 4), Đồng hồ tròn.
- **Biển chữ tiếng Việt bắt buộc trong cảnh:** `NHÀ ÔNG NỘI`, `PHÒNG KHÁCH`, `ĐỒ KỶ NIỆM`.
- **Ánh sáng mặc định:** `trong_nha_sang`.

### `BC3 — Xưởng vẽ biển hiệu của Ông nội & Hàng rào dâm bụt trước sân`
- **Vỏ không gian & vân bề mặt:** Tường gạch cũ + bàn gỗ xưởng (bamboo_veneer), sân lát đá xen cỏ, hàng rào gỗ phủ kín bụi hoa dâm bụt đỏ.
- **Đồ định danh & đạo cụ chủ chốt (phóng to 15–25%):** Giá vẽ biển hiệu, Hộp phấn trắng & giẻ lau, Tấm bảng gỗ nâu to bằng lưng áo (+20%), Máy ảnh cũ trên tay mẹ, Bánh sinh nhật nhỏ.
- **Biển chữ tiếng Việt bắt buộc trong cảnh:** `XƯỞNG VẼ BIỂN HIỆU ÔNG NỘI`, `TẠP HÓA RUỒI ROBLOX`.
- **Ánh sáng mặc định:** `ngoai_troi_nang`.

### `BC4 — Phòng ngủ của Rô (Bàn học & Ngăn bàn bí mật)`
- **Vỏ không gian & vân bề mặt:** Tường gỗ ấm + sàn ván gỗ, rèm cửa sổ, giường đơn, bàn học gỗ có ngăn kéo sâu.
- **Đồ định danh & đạo cụ chủ chốt (phóng to 15–25%):** Ngăn kéo bàn học, Đèn bàn vàng chiếu tập trung, Bộ 10 tấm ảnh in giấy (+25% khi quay cận).
- **Biển chữ tiếng Việt bắt buộc trong cảnh:** `PHÒNG CỦA RÔ`, `LỚP 1 → LỚP 10`.
- **Ánh sáng mặc định:** `den_vang_am`.

### `BC5 — Phòng bệnh viện mùa đông (1 góc gọn)`
- **Vỏ không gian & vân bề mặt:** Tường gạch men trắng lạnh, sàn đá xám sạch, rèm ngăn giường màu xanh nhạt, cửa sổ trời xám.
- **Đồ định danh & đạo cụ chủ chốt (phóng to 15–25%):** Giường bệnh inox, Bình truyền dịch, Ghế nhựa mẹ ngồi.
- **Biển chữ tiếng Việt bắt buộc trong cảnh:** `BỆNH VIỆN THỊ TRẤN`, `PHÒNG 204`.
- **Ánh sáng mặc định:** `trong_nha_lanh`.

---

## Phần 3 — Danh sách Nhân vật trong tập

- **Nhân vật chính:** `Ruồi` (tên gọi trong tập: **Rô**, dùng `scripts/ruoi_gneef.py`, **quần áo sạch mịn**, KHÔNG phủ vải bố sần):
  - **15–16 tuổi (hiện tại):** `scale=1.0`, hoodie vàng-đen chuẩn Ruồi.
  - **6–7 tuổi (hồi tưởng):** `scale=0.72`, áo thun xanh nhạt / sơ mi trắng lớp 1.
  - **10–12 tuổi (hồi tưởng):** `scale=0.86`, áo thun vàng cam.
- **Nhân vật phụ (`scripts/dao_cu_hoi1.py`, quần áo sạch mịn):**
  - **Ông nội (`scale=1.32`):** tóc bạc chải gọn, **áo khoác/sơ mi nâu rộng thùng thình (`#6B4423`)**, quần xám đậm, hai bàn tay dính vệt phấn trắng nhẹ. Bình thường mặt `nghiem_tuc`, trên tấm bảng gỗ là nét vẽ phấn trắng mặt `cuoi_tit`.
  - **Mẹ Rô (`scale=1.26`):** tóc buộc gọn nâu đen, áo cardigan màu be/xanh rêu dịu, quần tối màu.
  - **Bà Sáu & Ông Sáu hàng xóm (`scale=1.28` / `1.30`):** bà Sáu áo bà ba tím nhạt (ảnh cưới mặc váy cưới); ông Sáu vest đen trong ảnh cưới (quay lưng).
  - **Thằng Tý (`scale=0.95`), Bạn học (`scale=0.95`), Công an & Người dân thị trấn (`scale=1.28–1.30`):** chỉ diễn **1 động tác lặp đơn giản** làm nền.

---

## Phần 4 — Bảng phân cảnh chi tiết từng giây (96 cảnh | 1 ý nhỏ = 1 cảnh)

### === CHẶNG 1 — LUẬT LẠ CỦA THỊ TRẤN (0:00.0 – 0:24.5) ===

#### S01 | 0:00.0 – 0:01.6 (1,6s) | Bối cảnh: `BC1` | Ánh sáng: `ngoai_troi_nang`
- **Lời thoại & phụ đề đỏ:** Ở thị trấn này, ai *qua đời*
- **Cỡ khung & góc máy:** Toàn cảnh rộng, hơi cao nhìn xuống nhẹ (0°). Hậu cảnh: dãy nhà thị trấn, biển 'THỊ TRẤN BÌNH YÊN' và 'TIỆM ẢNH RUỒI ROBLOX' kín khung.
- **Bố cục 9:16:** Phố thị trấn & người dân nằm vùng 30–62% Y (chừa trống vùng 66–70% Y cho chữ).
- **Chuyển động máy & tốc độ:** Bay/lướt vào mạnh từ ngoài phố tiến thẳng vào trung tâm thị trấn (cảnh #1 hút mắt).
- **Diễn xuất (đúng 1 hành động):** Người dân thị trấn đi bộ lặp đều hai bên đường, Rô bước chậm giữa phố nhìn quanh.
- **Mặt & đổi mặt:** `cuoi_nhe` (giữ nguyên cả cảnh).
- **Âm thanh:** BGM 1 vào (vui tươi nhẹ tò mò); SFX tiếng *vút* nhẹ mở đầu.

#### S02 | 0:01.6 – 0:03.4 (1,8s) | Bối cảnh: `BC2` | Ánh sáng: `trong_nha_sang`
- **Lời thoại & phụ đề đỏ:** thì người đó sẽ tự *quay lưng lại* trong mọi bức ảnh.
- **Cỡ khung & góc máy:** Cận khung ảnh đặt trên tủ gỗ, ngang tầm khung ảnh (0°). Hậu cảnh: tường sơn kem + đồng hồ tròn kín khung.
- **Bố cục 9:16:** Khung ảnh gia đình nằm gọn vùng 22–58% Y, nhìn rõ nhân vật trong ảnh xoay lưng.
- **Chuyển động máy & tốc độ:** Tiến chậm vào 10% thẳng tâm khung ảnh.
- **Diễn xuất (đúng 1 hành động):** Hình nhân vật trong bức ảnh từ mặt cười xoay phắt 180° quay lưng lại trong 0,4s.
- **Mặt & đổi mặt:** `nghiem_tuc` (giữ nguyên cả cảnh).
- **Âm thanh:** BGM 1 tiếp; SFX tiếng *xoẹt* kỳ lạ khi ảnh xoay lưng.

#### S03 | 0:03.4 – 0:05.2 (1,8s) | Bối cảnh: `BC1` | Ánh sáng: `ngoai_troi_nang`
- **Lời thoại & phụ đề đỏ:** Nhà có người đi xa thì chẳng cần chờ thư,
- **Cỡ khung & góc máy:** Trung cảnh trước cổng nhà gạch, ngang mắt (0°). Hậu cảnh: thùng thư trống mở nắp + hàng cây kín khung.
- **Bố cục 9:16:** Người phụ nữ (scale 1.26) đặt mặt ở 28–40% Y, tay xua nhẹ trước thùng thư.
- **Chuyển động máy & tốc độ:** Trượt ngang nhẹ từ trái sang phải 8%.
- **Diễn xuất (đúng 1 hành động):** Người phụ nữ lắc đầu nhẹ, phẩy tay bỏ qua thùng thư trống rồi quay vào nhà.
- **Mặt & đổi mặt:** `cuoi_nhe` (giữ nguyên cả cảnh).
- **Âm thanh:** BGM 1 tiếp.

#### S04 | 0:05.2 – 0:07.1 (1,9s) | Bối cảnh: `BC2` | Ánh sáng: `trong_nha_sang`
- **Lời thoại & phụ đề đỏ:** chỉ cần mỗi sáng nhìn *khung ảnh* trên tủ
- **Cỡ khung & góc máy:** Trung cảnh quay qua vai người phụ nữ hướng về tủ gỗ, ngang mắt (0°). Hậu cảnh: cửa sổ nắng sáng + tường ốp gỗ kín khung.
- **Bố cục 9:16:** Vai người ở mép trái, khung ảnh trên tủ nổi bật ở vùng 25–56% Y.
- **Chuyển động máy & tốc độ:** Tiến chậm vào 10% qua vai về phía khung ảnh.
- **Diễn xuất (đúng 1 hành động):** Người phụ nữ đứng trước tủ, hai tay chắp gọn trước bụng, nghiêng đầu nhìn khung ảnh.
- **Mặt & đổi mặt:** `cuoi_nhe` (giữ nguyên cả cảnh).
- **Âm thanh:** BGM 1 tiếp.

#### S05 | 0:07.1 – 0:09.0 (1,9s) | Bối cảnh: `BC2` | Ánh sáng: `trong_nha_sang`
- **Lời thoại & phụ đề đỏ:** xem người ấy còn *cười* với mình không là tự hiểu.
- **Cỡ khung & góc máy:** Cận mặt người phụ nữ đảo ra trước mặt, ngang mắt (0°). Hậu cảnh: phòng khách sáng ấm kín khung.
- **Bố cục 9:16:** Mặt nhân vật ở vùng 26–42% Y, không chạm vùng phụ đề.
- **Chuyển động máy & tốc độ:** Tiến chậm 8% vào gương mặt thở phào.
- **Diễn xuất (đúng 1 hành động):** Người phụ nữ đặt tay lên ngực thở phào nhẹ, gật đầu hài lòng.
- **Mặt & đổi mặt:** `lo_lang_gon_song` → nhảy tách sang **`cuoi_tit`** đúng chữ *"cười"* + nghiêng đầu nhẹ sang phải.
- **Âm thanh:** BGM 1 tiếp; SFX tiếng *ting* nhẹ yên tâm.

#### S06 | 0:09.0 – 0:10.9 (1,9s) | Bối cảnh: `BC1` | Ánh sáng: `trong_nha_lanh`
- **Lời thoại & phụ đề đỏ:** Có người *mất tích* thì câu đầu tiên công an hỏi
- **Cỡ khung & góc máy:** Trung cảnh bàn trực ban, ngang mắt (0°). Hậu cảnh: biển 'CÔNG AN THỊ TRẤN' trên tường xanh lạnh kín khung.
- **Bố cục 9:16:** Chú công an (scale 1.30) ngồi sau bàn, mặt ở 26–40% Y, tay giơ bút ghi chép.
- **Chuyển động máy & tốc độ:** Tiến chậm vào 10% hướng về chú công an.
- **Diễn xuất (đúng 1 hành động):** Chú công an gõ bút xuống sổ trực ban, ngẩng đầu hỏi người dân (đổi sang `het_to`, không nhép miệng).
- **Mặt & đổi mặt:** `nghiem_tuc` → nhảy tách sang **`het_to`** đúng chữ *"công an hỏi"* + hất nhẹ cằm về phía trước.
- **Âm thanh:** BGM 1 tiếp; SFX tiếng đặt sổ lên bàn.

#### S07 | 0:10.9 – 0:12.9 (2,0s) | Bối cảnh: `BC1` | Ánh sáng: `trong_nha_lanh`
- **Lời thoại & phụ đề đỏ:** là trong ảnh còn *thấy mặt* hay chỉ *thấy lưng*.
- **Cỡ khung & góc máy:** Cận bàn tay đặt 2 khung ảnh đối chiếu trên bàn trực ban, hơi cao nhìn xuống (0°). Hậu cảnh: mặt bàn gỗ tối + hồ sơ kín khung.
- **Bố cục 9:16:** Hai bức ảnh đặt song song vùng 24–58% Y: ảnh trái thấy mặt cười, ảnh phải chỉ thấy lưng.
- **Chuyển động máy & tốc độ:** Trượt ngang nhẹ từ ảnh trái sang ảnh phải 10%.
- **Diễn xuất (đúng 1 hành động):** Ngón tay chú công an gõ nhẹ từ ảnh thấy mặt sang ảnh quay lưng.
- **Mặt & đổi mặt:** `nghiem_tuc` (giữ nguyên cả cảnh).
- **Âm thanh:** BGM 1 tiếp.

#### S08 | 0:12.9 – 0:14.3 (1,4s) | Bối cảnh: `BC1` | Ánh sáng: `ngoai_troi_nang`
- **Lời thoại & phụ đề đỏ:** Ảnh cưới của bà Sáu hàng xóm
- **Cỡ khung & góc máy:** Trung cảnh hiên nhà bà Sáu, ngang mắt (0°). Hậu cảnh: tường gạch cũ + chậu hoa + khung ảnh cưới lớn kín khung.
- **Bố cục 9:16:** Bà Sáu (scale 1.28) đứng bên trái, khung ảnh cưới phóng to +20% vùng 22–56% Y bên phải.
- **Chuyển động máy & tốc độ:** Tiến chậm vào 10% hướng về bà Sáu và khung ảnh.
- **Diễn xuất (đúng 1 hành động):** Bà Sáu cầm khăn lau nhẹ viền khung ảnh cưới.
- **Mặt & đổi mặt:** `cuoi_nhe` (giữ nguyên cả cảnh).
- **Âm thanh:** BGM 1 tiếp.

#### S09 | 0:14.3 – 0:15.8 (1,5s) | Bối cảnh: `BC1` | Ánh sáng: `ngoai_troi_nang`
- **Lời thoại & phụ đề đỏ:** giờ chỉ còn *mình bà cười*,
- **Cỡ khung & góc máy:** Cận mặt bà Sáu nhìn lên khung ảnh cưới, ngang mắt (0°). Hậu cảnh: hiên nhà nắng dịu kín khung.
- **Bố cục 9:16:** Mặt bà Sáu ở vùng 26–42% Y.
- **Chuyển động máy & tốc độ:** Trượt ngang nhẹ 8% sang phía bà Sáu.
- **Diễn xuất (đúng 1 hành động):** Bà Sáu khẽ mỉm cười rồi ánh mắt chùng xuống nhẹ.
- **Mặt & đổi mặt:** `cuoi_nhe` → nhảy tách sang **`buon_ba`** đúng chữ *"cười"* + khẽ hạ cằm xuống.
- **Âm thanh:** BGM 1 tiếp.

#### S10 | 0:15.8 – 0:17.9 (2,1s) | Bối cảnh: `BC1` | Ánh sáng: `ngoai_troi_nang`
- **Lời thoại & phụ đề đỏ:** ông Sáu đứng bên cạnh đã *quay lưng 7 năm* nay.
- **Cỡ khung & góc máy:** Cận sát khung ảnh cưới, ngang khung (0°). Hậu cảnh: viền khung gỗ + tường gạch kín khung.
- **Bố cục 9:16:** Trong ảnh vùng 22–58% Y: cô dâu bà Sáu cười bên trái, chú rể ông Sáu quay hẳn lưng áo vest đen bên phải.
- **Chuyển động máy & tốc độ:** Tiến chậm 6% lệch nhẹ sang phía lưng ông Sáu.
- **Diễn xuất (đúng 1 hành động):** Hình tĩnh trong ảnh để nhấn rõ sức nặng 7 năm.
- **Mặt & đổi mặt:** `nghiem_tuc` (giữ nguyên cả cảnh).
- **Âm thanh:** BGM 1 hơi lắng nhẹ.

#### S11 | 0:17.9 – 0:19.7 (1,8s) | Bối cảnh: `BC2` | Ánh sáng: `den_vang_am` + `den_mat_chinh`
- **Lời thoại & phụ đề đỏ:** Nhà nào có người mất thì *sợ nhất* là mở lại sổ ảnh,
- **Cỡ khung & góc máy:** Trung cảnh qua vai người dân ngồi bên bàn mở quyển album dày, hơi cao (0°). Hậu cảnh: phòng tối ấm có đèn bàn kín khung.
- **Bố cục 9:16:** Quyển sổ ảnh nằm vùng 30–60% Y, bàn tay đặt ngập ngừng trên bìa sổ.
- **Chuyển động máy & tốc độ:** Tiến chậm vào 10% xuống quyển sổ ảnh.
- **Diễn xuất (đúng 1 hành động):** Hai tay người dân từ từ lật mở bìa sổ ảnh, vai hơi rụt lại.
- **Mặt & đổi mặt:** `lo_lang_gon_song` (giữ nguyên cả cảnh) | Ký hiệu 2D: `phu_hieu="mo_hoi"`.
- **Âm thanh:** BGM 1 tiếp; SFX tiếng mở bìa sổ.

#### S12 | 0:19.7 – 0:20.4 (0,7s) | Bối cảnh: `BC2` | Ánh sáng: `den_vang_am` + `den_mat_chinh`
- **Lời thoại & phụ đề đỏ:** vì lật trang nào
- **Cỡ khung & góc máy:** Từ trên cao nhìn thẳng xuống (90° top-down) trang sổ ảnh #1. Hậu cảnh: mặt bàn gỗ vân thật kín khung.
- **Bố cục 9:16:** Trang sổ mở phẳng ở vùng 20–60% Y, ảnh chụp 2 người quay lưng (cắt dồn 0,7s).
- **Chuyển động máy & tốc độ:** Tiến nhanh nhẹ 6% theo nhịp lật trang.
- **Diễn xuất (đúng 1 hành động):** Bàn tay lật phắt trang sổ thứ nhất.
- **Mặt & đổi mặt:** `nghiem_tuc` (giữ nguyên cả cảnh).
- **Âm thanh:** SFX tiếng lật giấy *xoẹt* nhanh.

#### S13 | 0:20.4 – 0:21.1 (0,7s) | Bối cảnh: `BC2` | Ánh sáng: `den_vang_am` + `den_mat_chinh`
- **Lời thoại & phụ đề đỏ:** cũng gặp
- **Cỡ khung & góc máy:** Cận trang sổ ảnh #2 góc nghiêng nhẹ 6° tạo cảm giác chạnh lòng. Hậu cảnh: mép trang giấy kín khung.
- **Bố cục 9:16:** Bức ảnh nhóm có 3 người quay lưng ở vùng 24–58% Y (cắt dồn 0,7s).
- **Chuyển động máy & tốc độ:** Nhích tiến nhanh 8%.
- **Diễn xuất (đúng 1 hành động):** Bàn tay lật tiếp sang trang thứ hai.
- **Mặt & đổi mặt:** `nghiem_tuc` (giữ nguyên cả cảnh).
- **Âm thanh:** SFX tiếng lật giấy *xoẹt* nhanh.

#### S14 | 0:21.1 – 0:22.1 (1,0s) | Bối cảnh: `BC2` | Ánh sáng: `den_vang_am` + `den_mat_chinh`
- **Lời thoại & phụ đề đỏ:** một *cái lưng*.
- **Cỡ khung & góc máy:** Cận mặt người xem sổ ảnh, ngang mắt (0°). Hậu cảnh: tường tối ấm kín khung.
- **Bố cục 9:16:** Mặt nhân vật vùng 26–42% Y.
- **Chuyển động máy & tốc độ:** Lùi nhẹ 6% tạo cảm giác hụt hẫng.
- **Diễn xuất (đúng 1 hành động):** Người dân khép vội quyển sổ lại, rũ mắt buồn.
- **Mặt & đổi mặt:** `lo_lang_gon_song` → nhảy tách sang **`buon_ba`** đúng chữ *"cái lưng"* + cúi nhẹ đầu xuống.
- **Âm thanh:** SFX tiếng khép sổ *bụp* gọn.

#### S15 | 0:22.1 – 0:23.3 (1,2s) | Bối cảnh: `BC2` | Ánh sáng: `den_vang_am` + `den_mat_chinh`
- **Lời thoại & phụ đề đỏ:** Nhiều nhà còn gom hết ảnh,
- **Cỡ khung & góc máy:** Trung cảnh người dân ôm chồng khung ảnh trên bàn, ngang mắt (0°). Hậu cảnh: tường gỗ + nhãn 'ĐỒ KỶ NIỆM' kín khung.
- **Bố cục 9:16:** Chồng khung ảnh trên tay nhân vật ở vùng 28–58% Y.
- **Chuyển động máy & tốc độ:** Trượt ngang nhẹ 8% bám theo tay gom ảnh.
- **Diễn xuất (đúng 1 hành động):** Người dân gom nhanh 3 khung ảnh trên tủ ôm gọn vào ngực.
- **Mặt & đổi mặt:** `buon_ba` (giữ nguyên cả cảnh).
- **Âm thanh:** BGM 1 tiếp.

#### S16 | 0:23.3 – 0:24.5 (1,2s) | Bối cảnh: `BC2` | Ánh sáng: `den_vang_am` + `den_mat_chinh`
- **Lời thoại & phụ đề đỏ:** *cất xuống đáy tủ*.
- **Cỡ khung & góc máy:** Cận ngăn đáy tủ gỗ tối, máy đặt thấp ngang sàn (0°). Hậu cảnh: khoang tủ tối kín khung.
- **Bố cục 9:16:** Chồng ảnh đặt vào đáy tủ ở vùng 28–58% Y rồi cánh tủ khép lại.
- **Chuyển động máy & tốc độ:** Lùi nhẹ 8% khi cánh tủ đóng sập.
- **Diễn xuất (đúng 1 hành động):** Đặt chồng ảnh vào đáy tủ rồi đẩy cánh tủ đóng lại gọn trong 0,4s.
- **Mặt & đổi mặt:** `buon_ba` (giữ nguyên cả cảnh).
- **Âm thanh:** BGM 1 chuyển êm sang Chặng 2; SFX tiếng đóng cửa tủ *cạch*.

### === CHẶNG 2 — CHUYỆN RIÊNG CỦA RÔ & ÔNG NỘI (0:24.5 – 1:09.0) ===

#### S17 | 0:24.5 – 0:25.7 (1,2s) | Bối cảnh: `BC2` | Ánh sáng: `trong_nha_sang`
- **Lời thoại & phụ đề đỏ:** Tôi mồ côi ba từ nhỏ,
- **Cỡ khung & góc máy:** Toàn cảnh phòng khách nhà Rô sáng ấm, ngang mắt (0°). Hậu cảnh: tường kem, lịch 'NHÀ ÔNG NỘI', cửa 'PHÒNG KHÁCH', ảnh gia đình treo tường kín khung.
- **Bố cục 9:16:** Rô (scale 0.72 hồi nhỏ) đứng giữa phòng vùng 30–60% Y.
- **Chuyển động máy & tốc độ:** Tiến chậm vào 10% hướng về Rô nhỏ.
- **Diễn xuất (đúng 1 hành động):** Rô nhỏ đứng ôm gấu bông nhìn quanh phòng khách.
- **Mặt & đổi mặt:** `buon_ba` (giữ nguyên cả cảnh).
- **Âm thanh:** BGM 1 đời thường ấm áp.

#### S18 | 0:25.7 – 0:26.8 (1,1s) | Bối cảnh: `BC2` | Ánh sáng: `trong_nha_sang`
- **Lời thoại & phụ đề đỏ:** ở với *mẹ và ông nội*.
- **Cỡ khung & góc máy:** Trung cảnh 3 người đứng gần nhau, ngang mắt (0°). Hậu cảnh: tường ốp lam gỗ + sofa kín khung.
- **Bố cục 9:16:** Mẹ (scale 1.26) bên trái, Rô (0.72) ở giữa, ông nội (scale 1.32) bên phải — mặt ở 25–44% Y.
- **Chuyển động máy & tốc độ:** Trượt ngang nhẹ 8% sang phía ông nội.
- **Diễn xuất (đúng 1 hành động):** Mẹ đặt tay lên vai Rô mỉm cười, ông nội đứng thẳng nghiêm nghị bên cạnh.
- **Mặt & đổi mặt:** `cuoi_nhe` (giữ nguyên cả cảnh).
- **Âm thanh:** BGM 1 tiếp.

#### S19 | 0:26.8 – 0:28.6 (1,8s) | Bối cảnh: `BC3` | Ánh sáng: `trong_nha_sang`
- **Lời thoại & phụ đề đỏ:** Ông tôi làm nghề *vẽ biển hiệu*
- **Cỡ khung & góc máy:** Trung cảnh trong xưởng vẽ của ông, ngang mắt (0°). Hậu cảnh: biển 'XƯỞNG VẼ BIỂN HIỆU ÔNG NỘI' + biển vẽ dở 'TẠP HÓA RUỒI ROBLOX' kín khung.
- **Bố cục 9:16:** Ông nội (scale 1.32) đứng bên giá vẽ vùng 25–58% Y.
- **Chuyển động máy & tốc độ:** Trượt ngang nhẹ từ trái sang phải 10%.
- **Diễn xuất (đúng 1 hành động):** Ông nội cầm phấn trắng đưa tay vẽ nét chữ dứt khoát lên tấm biển gỗ.
- **Mặt & đổi mặt:** `nghiem_tuc` (giữ nguyên cả cảnh).
- **Âm thanh:** BGM 1 tiếp; SFX tiếng phấn viết *rột rột*.

#### S20 | 0:28.6 – 0:30.1 (1,5s) | Bối cảnh: `BC3` | Ánh sáng: `trong_nha_sang`
- **Lời thoại & phụ đề đỏ:** nên tay lúc nào cũng *đầy phấn*.
- **Cỡ khung & góc máy:** Cận đôi bàn tay khối R6 của ông nội phủ bụi phấn trắng, hơi cao nhìn xuống (0°). Hậu cảnh: hộp phấn trắng + bàn gỗ xưởng kín khung.
- **Bố cục 9:16:** Hai bàn tay trắng phấn đặt gọn ở vùng 28–56% Y.
- **Chuyển động máy & tốc độ:** Tiến chậm vào 8%.
- **Diễn xuất (đúng 1 hành động):** Ông nội vỗ nhẹ hai tay vào nhau làm bụi phấn trắng bay lất phất.
- **Mặt & đổi mặt:** `nghiem_tuc` (giữ nguyên cả cảnh).
- **Âm thanh:** BGM 1 tiếp.

#### S21 | 0:30.1 – 0:31.8 (1,7s) | Bối cảnh: `BC3` | Ánh sáng: `trong_nha_sang`
- **Lời thoại & phụ đề đỏ:** Đã ít nói, mặt lại còn *rất nghiêm*.
- **Cỡ khung & góc máy:** Cận mặt ông nội góc thấp hất lên (0°) tạo cảm giác uy nghiêm trước đứa trẻ. Hậu cảnh: dầm gỗ xưởng kín khung.
- **Bố cục 9:16:** Khuôn mặt ông nội chiếm 24–44% Y, mày ngang miệng mím thẳng.
- **Chuyển động máy & tốc độ:** Tiến chậm 8% vào ánh mắt nghiêm nghị của ông.
- **Diễn xuất (đúng 1 hành động):** Ông nội đứng thẳng, chỉ khẽ quay đầu nhìn thẳng ống kính, không cười.
- **Mặt & đổi mặt:** `nghiem_tuc` (giữ nguyên cả cảnh).
- **Âm thanh:** BGM 1 tiếp.

#### S22 | 0:31.8 – 0:33.2 (1,4s) | Bối cảnh: `BC2` | Ánh sáng: `trong_nha_sang`
- **Lời thoại & phụ đề đỏ:** Ngoài tấm ảnh gia đình treo ở phòng khách
- **Cỡ khung & góc máy:** Cận khung ảnh gia đình 3 người (mẹ, Rô, ông nội) treo cao trên tường phòng khách (0°). Hậu cảnh: tường kem kín khung.
- **Bố cục 9:16:** Khung ảnh gia đình phóng to +20% nằm gọn vùng 22–56% Y.
- **Chuyển động máy & tốc độ:** Tiến chậm 8% vào khung ảnh gia đình.
- **Diễn xuất (đúng 1 hành động):** Khung ảnh rõ nét, cả 3 người đều nhìn thẳng ra phía trước.
- **Mặt & đổi mặt:** `cuoi_nhe` (giữ nguyên cả cảnh).
- **Âm thanh:** BGM 1 tiếp.

#### S23 | 0:33.2 – 0:34.6 (1,4s) | Bối cảnh: `BC2` | Ánh sáng: `trong_nha_sang`
- **Lời thoại & phụ đề đỏ:** thì ông *chẳng chịu chụp với ai*.
- **Cỡ khung & góc máy:** Trung cảnh ông nội xua tay từ chối hàng xóm giơ máy ảnh trong phòng khách, ngang mắt (0°). Hậu cảnh: cửa phòng khách + tủ gỗ kín khung.
- **Bố cục 9:16:** Ông nội (1.32) ở vùng 25–58% Y.
- **Chuyển động máy & tốc độ:** Lùi nhẹ 8% khi ông quay người bỏ đi.
- **Diễn xuất (đúng 1 hành động):** Ông nội giơ một tay xua dứt khoát từ chối chụp ảnh rồi quay người đi.
- **Mặt & đổi mặt:** `nghiem_tuc` (giữ nguyên cả cảnh).
- **Âm thanh:** BGM 1 tiếp.

#### S24 | 0:34.6 – 0:36.0 (1,4s) | Bối cảnh: `BC3` | Ánh sáng: `ngoai_troi_nang`
- **Lời thoại & phụ đề đỏ:** Vậy mà *sinh nhật* nào của tôi,
- **Cỡ khung & góc máy:** Trung cảnh bàn gỗ trước sân có chiếc bánh sinh nhật nhỏ cắm nến, ngang mắt (0°). Hậu cảnh: mái xưởng + cây xanh + trời nắng kín khung.
- **Bố cục 9:16:** Rô 6 tuổi (scale 0.72) cười tươi bên bánh sinh nhật vùng 28–58% Y.
- **Chuyển động máy & tốc độ:** Tiến chậm 10% hướng về Rô và chiếc bánh sinh nhật.
- **Diễn xuất (đúng 1 hành động):** Rô vỗ tay cười tít mắt trước chiếc bánh sinh nhật.
- **Mặt & đổi mặt:** `cuoi_tit` (giữ nguyên cả cảnh).
- **Âm thanh:** BGM 1 vui tươi lên nhẹ.

#### S25 | 0:36.0 – 0:37.4 (1,4s) | Bối cảnh: `BC3` | Ánh sáng: `ngoai_troi_nang`
- **Lời thoại & phụ đề đỏ:** ông cũng đòi *chụp hai ông cháu* một tấm.
- **Cỡ khung & góc máy:** Trung cảnh qua vai Rô nhỏ nhìn ông nội đứng ở cửa xưởng vẫy gọi, hơi thấp hất lên (0°). Hậu cảnh: cửa xưởng + biển hiệu kín khung.
- **Bố cục 9:16:** Ông nội (scale 1.32) đứng vùng 24–58% Y, tay vẫy gọn về phía hàng rào.
- **Chuyển động máy & tốc độ:** Tiến chậm 8% hướng về ông nội.
- **Diễn xuất (đúng 1 hành động):** Ông nội vẫy tay 2 nhịp gọi Rô, tay kia chỉ ra hàng rào dâm bụt.
- **Mặt & đổi mặt:** `nghiem_tuc` (giữ nguyên cả cảnh).
- **Âm thanh:** BGM 1 tiếp.

#### S26 | 0:37.4 – 0:39.2 (1,8s) | Bối cảnh: `BC3` | Ánh sáng: `ngoai_troi_nang`
- **Lời thoại & phụ đề đỏ:** Ông mặc cái *áo nâu rộng thùng thình*
- **Cỡ khung & góc máy:** Trung-cận phần thân & lưng áo khoác nâu rộng thùng thình của ông nội, ngang vai (0°). Hậu cảnh: cửa xưởng gỗ kín khung.
- **Bố cục 9:16:** Chiếc áo nâu rộng nổi bật ở vùng 24–58% Y (gieo nút thắt cho Chặng 3).
- **Chuyển động máy & tốc độ:** Xoay vòng nhẹ 10° quanh vai và tà áo rộng của ông.
- **Diễn xuất (đúng 1 hành động):** Ông nội chỉnh lại cổ áo nâu rộng thùng thình, hai vạt áo buông lỏng sau lưng.
- **Mặt & đổi mặt:** `nghiem_tuc` (giữ nguyên cả cảnh).
- **Âm thanh:** BGM 1 tiếp.

#### S27 | 0:39.2 – 0:41.4 (2,2s) | Bối cảnh: `BC3` | Ánh sáng: `ngoai_troi_nang`
- **Lời thoại & phụ đề đỏ:** rồi gọi tôi ra đứng *sát hàng rào dâm bụt* cho mẹ bấm máy.
- **Cỡ khung & góc máy:** Toàn cảnh sân quay qua vai mẹ giơ máy ảnh ngắm vào hai ông cháu đứng sát hàng rào hoa dâm bụt đỏ (0°). Hậu cảnh: hàng rào phủ hoa dâm bụt đỏ + dãy nhà thị trấn.
- **Bố cục 9:16:** Ông nội (1.32) và Rô 6 tuổi (0.72) đứng áp sát rào ở vùng 28–58% Y.
- **Chuyển động máy & tốc độ:** Tiến chậm vào 10% hướng về hai ông cháu sát hàng rào.
- **Diễn xuất (đúng 1 hành động):** Mẹ giơ máy ảnh ngang mắt bấm máy; Rô đứng cười, ông đứng thẳng sát hàng rào.
- **Mặt & đổi mặt:** `cuoi_tit` (giữ nguyên cả cảnh).
- **Âm thanh:** SFX tiếng chụp ảnh *tách* rõ.

#### S28 | 0:41.4 – 0:42.8 (1,4s) | Bối cảnh: `BC3` | Ánh sáng: `ngoai_troi_nang`
- **Lời thoại & phụ đề đỏ:** Năm tôi *6 tuổi* chụp tấm đầu tiên,
- **Cỡ khung & góc máy:** Trung cảnh góc ống kính máy ảnh của mẹ nhìn thẳng hai ông cháu, ngang mắt (0°). Hậu cảnh: hàng rào hoa dâm bụt đỏ kín khung.
- **Bố cục 9:16:** Rô 6 tuổi (0.72, áo xanh nhạt) đứng bên ông nội áo nâu (1.32), mặt ở 26–44% Y.
- **Chuyển động máy & tốc độ:** Tiến chậm 8% vào khung ảnh 6 tuổi.
- **Diễn xuất (đúng 1 hành động):** Rô giơ 2 ngón tay chữ V cười tít mắt; ông nội đứng thẳng, hai tay chắp sau lưng.
- **Mặt & đổi mặt:** `cuoi_tit` (giữ nguyên cả cảnh).
- **Âm thanh:** SFX tiếng chụp ảnh *tách*.

#### S29 | 0:42.8 – 0:43.4 (0,6s) | Bối cảnh: `BC3` | Ánh sáng: `ngoai_troi_nang`
- **Lời thoại & phụ đề đỏ:** tới năm
- **Cỡ khung & góc máy:** Cận khung ảnh in năm 9 tuổi (Rô scale 0.82, áo cam) trên nền hàng rào dâm bụt (0°). Hậu cảnh: tường rào kín khung.
- **Bố cục 9:16:** Tấm ảnh nằm gọn vùng 22–58% Y (cắt dồn tua nhanh thời gian 0,6s).
- **Chuyển động máy & tốc độ:** Nhích tiến nhanh 6%.
- **Diễn xuất (đúng 1 hành động):** Rô cao hơn một chút cười tươi, ông vẫn áo nâu chắp tay sau lưng.
- **Mặt & đổi mặt:** `cuoi_nhe` (giữ nguyên cả cảnh).
- **Âm thanh:** SFX tiếng chụp ảnh *tách* nhanh.

#### S30 | 0:43.4 – 0:44.0 (0,6s) | Bối cảnh: `BC3` | Ánh sáng: `ngoai_troi_nang`
- **Lời thoại & phụ đề đỏ:** *15 tuổi*
- **Cỡ khung & góc máy:** Trung cảnh Rô 12 tuổi (scale 0.90) đứng sát ông nội bên hàng rào dâm bụt (0°). Hậu cảnh: bụi hoa dâm bụt đỏ kín khung.
- **Bố cục 9:16:** Hai ông cháu ở vùng 26–58% Y (cắt dồn tua nhanh 0,6s).
- **Chuyển động máy & tốc độ:** Trượt ngang nhẹ 6%.
- **Diễn xuất (đúng 1 hành động):** Rô cao gần tới vai ông, đứng nghiêm; ông vẫn chắp tay sau lưng.
- **Mặt & đổi mặt:** `cuoi_nhe` (giữ nguyên cả cảnh).
- **Âm thanh:** SFX tiếng chụp ảnh *tách* nhanh.

#### S31 | 0:44.0 – 0:45.2 (1,2s) | Bối cảnh: `BC3` | Ánh sáng: `ngoai_troi_nang`
- **Lời thoại & phụ đề đỏ:** là vừa đủ *10 tấm*.
- **Cỡ khung & góc máy:** Cận xòe quạt 10 tấm ảnh sinh nhật trên tay Rô, hơi cao nhìn xuống (0°). Hậu cảnh: mặt bàn gỗ kín khung.
- **Bố cục 9:16:** Xấp 10 tấm ảnh xòe rõ vùng 24–58% Y.
- **Chuyển động máy & tốc độ:** Lùi nhẹ 8% khoe đủ xấp 10 tấm ảnh.
- **Diễn xuất (đúng 1 hành động):** Tay Rô xòe gọn xấp 10 tấm ảnh sinh nhật từ 6 tuổi tới 15 tuổi.
- **Mặt & đổi mặt:** `nghiem_tuc` (giữ nguyên cả cảnh).
- **Âm thanh:** SFX tiếng *xoẹt* xòe tập ảnh.

#### S32 | 0:45.2 – 0:47.0 (1,8s) | Bối cảnh: `BC1` | Ánh sáng: `ngoai_troi_nang`
- **Lời thoại & phụ đề đỏ:** Có một chuyện làm tôi *buồn* suốt mấy năm trời.
- **Cỡ khung & góc máy:** Cận mặt Rô (scale 0.86), ngang mắt (0°). Hậu cảnh: phố thị trấn đầy nắng kín khung.
- **Bố cục 9:16:** Mặt Rô đặt ở 26–42% Y, ánh mắt nhìn lệch sang phải có chút tủi thân.
- **Chuyển động máy & tốc độ:** Tiến chậm 8% vào gương mặt buồn của Rô.
- **Diễn xuất (đúng 1 hành động):** Rô hơi cúi vai, ngoái đầu nhìn sang nhóm bạn đằng xa, đổi mặt tủi thân.
- **Mặt & đổi mặt:** `nghiem_tuc` → nhảy tách sang **`buon_ba`** đúng chữ *"buồn"* + cúi nhẹ đầu 10°.
- **Âm thanh:** BGM 1 dịu nhẹ xuống một chút.

#### S33 | 0:47.0 – 0:48.4 (1,4s) | Bối cảnh: `BC1` | Ánh sáng: `ngoai_troi_nang`
- **Lời thoại & phụ đề đỏ:** Tụi bạn chụp với ông nội
- **Cỡ khung & góc máy:** Toàn cảnh trước 'TIỆM ẢNH RUỒI ROBLOX' với 2 cặp ông cháu hàng xóm đang tạo dáng, ngang mắt (0°). Hậu cảnh: mặt tiền tiệm ảnh + phố kín khung.
- **Bố cục 9:16:** Hai cặp ông cháu đặt gọn vùng 26–58% Y.
- **Chuyển động máy & tốc độ:** Trượt ngang nhẹ 10% từ trái sang phải.
- **Diễn xuất (đúng 1 hành động):** Hai ông nội cùng cúi nhẹ người xuống cười với cháu, thợ ảnh giơ máy.
- **Mặt & đổi mặt:** `cuoi_tit` (giữ nguyên cả cảnh).
- **Âm thanh:** BGM 1 tiếp.

#### S34 | 0:48.4 – 0:49.8 (1,4s) | Bối cảnh: `BC1` | Ánh sáng: `ngoai_troi_nang`
- **Lời thoại & phụ đề đỏ:** thì đứa nào cũng được *khoác vai*.
- **Cỡ khung & góc máy:** Trung-cận cánh tay ông nội của bạn khoác chặt lên vai cậu bạn, ngang vai (0°). Hậu cảnh: tường tiệm ảnh kín khung.
- **Bố cục 9:16:** Cánh tay khoác vai & 2 gương mặt cười nổi bật ở vùng 24–54% Y.
- **Chuyển động máy & tốc độ:** Tiến chậm 10% vào cánh tay khoác vai ấm áp.
- **Diễn xuất (đúng 1 hành động):** Ông nội vỗ nhẹ vai cháu rồi khoác chặt cười lớn, cậu bạn cười tít mắt.
- **Mặt & đổi mặt:** `cuoi_tit` (giữ nguyên cả cảnh).
- **Âm thanh:** BGM 1 tiếp.

#### S35 | 0:49.8 – 0:51.7 (1,9s) | Bối cảnh: `BC1` | Ánh sáng: `ngoai_troi_nang`
- **Lời thoại & phụ đề đỏ:** Ông thằng Tý *mất rồi*
- **Cỡ khung & góc máy:** Trung cảnh quay qua vai Rô nhìn thằng Tý (scale 0.95) cầm khung ảnh đứng bên ghế đá, ngang mắt (0°). Hậu cảnh: hàng rào + cây xanh kín khung.
- **Bố cục 9:16:** Thằng Tý ở vùng 26–56% Y, ôm khung ảnh trước ngực.
- **Chuyển động máy & tốc độ:** Tiến chậm vào 10% hướng về khung ảnh trên tay thằng Tý.
- **Diễn xuất (đúng 1 hành động):** Thằng Tý đưa khung ảnh ra cho Rô xem, mặt hơi buồn nhưng ấm áp.
- **Mặt & đổi mặt:** `buon_ba` (giữ nguyên cả cảnh).
- **Âm thanh:** BGM 1 tiếp.

#### S36 | 0:51.7 – 0:53.6 (1,9s) | Bối cảnh: `BC1` | Ánh sáng: `ngoai_troi_nang`
- **Lời thoại & phụ đề đỏ:** mà trong ảnh cánh tay ông vẫn còn *khoác lên vai* nó.
- **Cỡ khung & góc máy:** Cận sát khung ảnh của thằng Tý, ngang khung (0°). Hậu cảnh: tay thằng Tý giữ viền khung kín khung.
- **Bố cục 9:16:** Trong ảnh vùng 22–58% Y: ông thằng Tý đã quay lưng nhưng 1 cánh tay vẫn vắt qua khoác lên vai thằng Tý.
- **Chuyển động máy & tốc độ:** Tiến chậm 8% vào cánh tay khoác vai trong ảnh.
- **Diễn xuất (đúng 1 hành động):** Khung ảnh giữ yên rõ nét để người xem thấy chi tiết cánh tay khoác vai.
- **Mặt & đổi mặt:** `cuoi_nhe` (giữ nguyên cả cảnh).
- **Âm thanh:** BGM 1 tiếp.

#### S37 | 0:53.6 – 0:55.6 (2,0s) | Bối cảnh: `BC3` | Ánh sáng: `ngoai_troi_nang`
- **Lời thoại & phụ đề đỏ:** Còn ông tôi thì chỉ toàn *chắp hai tay sau lưng*,
- **Cỡ khung & góc máy:** Trung cảnh chếch phía sau lưng ông nội đứng sát hàng rào dâm bụt (lộ dáng áo nâu rộng phủ kín hai tay sau lưng), ngang vai (0°). Hậu cảnh: sân xưởng + mẹ cầm máy ảnh từ xa kín khung.
- **Bố cục 9:16:** Lưng áo nâu của ông ở vùng 24–58% Y, hai khuỷu tay giấu gọn sau tà áo rộng.
- **Chuyển động máy & tốc độ:** Trượt ngang nhẹ 8% phía sau lưng ông.
- **Diễn xuất (đúng 1 hành động):** Ông nội đưa cả hai tay ra sau lưng giữ chặt thứ gì đó dưới tà áo nâu.
- **Mặt & đổi mặt:** `nghiem_tuc` (giữ nguyên cả cảnh).
- **Âm thanh:** BGM 1 tiếp.

#### S38 | 0:55.6 – 0:57.5 (1,9s) | Bối cảnh: `BC3` | Ánh sáng: `ngoai_troi_nang`
- **Lời thoại & phụ đề đỏ:** đứng *thẳng đơ* nhìn vào ống kính.
- **Cỡ khung & góc máy:** Trung cảnh đảo ra trước mặt ông nội và Rô 10 tuổi (scale 0.86), ngang mắt (0°). Hậu cảnh: hàng rào hoa dâm bụt đỏ kín khung.
- **Bố cục 9:16:** Hai ông cháu đứng thẳng vùng 26–58% Y; khoảng cách giữa vai ông và vai Rô rõ rệt.
- **Chuyển động máy & tốc độ:** Tiến chậm 8% vào tư thế đứng thẳng đơ của ông.
- **Diễn xuất (đúng 1 hành động):** Ông đứng thẳng như tượng nhìn ống kính; Rô liếc mắt sang ông với vẻ tủi thân.
- **Mặt & đổi mặt:** `nghiem_tuc` → nhảy tách sang **`buon_ba`** đúng chữ *"ống kính"* + Rô nghiêng đầu liếc sang ông.
- **Âm thanh:** BGM 1 tiếp.

#### S39 | 0:57.5 – 0:59.8 (2,3s) | Bối cảnh: `BC3` | Ánh sáng: `ngoai_troi_nang`
- **Lời thoại & phụ đề đỏ:** Năm *10 tuổi* tôi mạnh dạn xin ông *khoác vai* một lần,
- **Cỡ khung & góc máy:** Cận mặt Rô 10 tuổi (0.86) ngước lên nhìn ông, hơi cao nhìn xuống (0°). Hậu cảnh: áo nâu ông nội + rào dâm bụt kín khung.
- **Bố cục 9:16:** Mặt Rô ở vùng 28–44% Y, tay nhỏ kéo nhẹ vạt áo nâu của ông.
- **Chuyển động máy & tốc độ:** Tiến chậm 8% vào gương mặt mong chờ của Rô.
- **Diễn xuất (đúng 1 hành động):** Rô níu nhẹ tà áo nâu của ông, ngước mặt lên mở miệng xin (`het_to` không nhép miệng).
- **Mặt & đổi mặt:** `lo_lang_gon_song` → nhảy tách sang **`het_to`** đúng chữ *"xin ông"* + ngước cằm lên phía ông | Ký hiệu 2D: `phu_hieu="ngai_tim"`.
- **Âm thanh:** BGM 1 tiếp.

#### S40 | 0:59.8 – 1:02.0 (2,2s) | Bối cảnh: `BC3` | Ánh sáng: `ngoai_troi_nang`
- **Lời thoại & phụ đề đỏ:** ông *lắc đầu* bảo đứng cho ngay ngắn.
- **Cỡ khung & góc máy:** Cận mặt ông nội góc thấp hất lên theo tầm mắt Rô (0°). Hậu cảnh: tán cây + trời xanh kín khung.
- **Bố cục 9:16:** Mặt ông nội ở vùng 24–42% Y.
- **Chuyển động máy & tốc độ:** Lùi nhẹ 6% tạo cảm giác khoảng cách lạnh lùng.
- **Diễn xuất (đúng 1 hành động):** Ông nội lắc đầu dứt khoát 2 nhịp sang trái-phải trong 0,4s, mặt vẫn giữ nét nghiêm.
- **Mặt & đổi mặt:** `nghiem_tuc` (giữ nguyên cả cảnh).
- **Âm thanh:** BGM 1 lắng xuống.

#### S41 | 1:02.0 – 1:03.3 (1,3s) | Bối cảnh: `BC3` | Ánh sáng: `ngoai_troi_nang`
- **Lời thoại & phụ đề đỏ:** Tới năm tôi *15 tuổi*
- **Cỡ khung & góc máy:** Trung cảnh Rô 15 tuổi (scale 1.0, hoodie vàng-đen chuẩn Ruồi) đã cao gần bằng ông bên hàng rào dâm bụt (0°). Hậu cảnh: hàng rào hoa dâm bụt đỏ kín khung.
- **Bố cục 9:16:** Hai ông cháu vùng 25–58% Y; ông vẫn chắp hai tay sau lưng.
- **Chuyển động máy & tốc độ:** Tiến chậm 8% về phía hai ông cháu.
- **Diễn xuất (đúng 1 hành động):** Rô đứng khoanh tay, liếc sang thấy hai tay ông vẫn giấu sau lưng.
- **Mặt & đổi mặt:** `buon_ba` (giữ nguyên cả cảnh).
- **Âm thanh:** BGM 1 lắng dần.

#### S42 | 1:03.3 – 1:04.5 (1,2s) | Bối cảnh: `BC3` | Ánh sáng: `ngoai_troi_nang`
- **Lời thoại & phụ đề đỏ:** ông vẫn *chắp tay sau lưng* y vậy.
- **Cỡ khung & góc máy:** Cận mặt Rô 15 tuổi bực bội ngoảnh mặt đi, ngang mắt (0°). Hậu cảnh: bụi hoa dâm bụt kín khung.
- **Bố cục 9:16:** Mặt Rô ở vùng 26–42% Y.
- **Chuyển động máy & tốc độ:** Nhích tiến nhanh 8% khi đèn máy ảnh lóe sáng.
- **Diễn xuất (đúng 1 hành động):** Rô cau mày bực bội quay phắt đầu sang trái ngay tiếng bấm máy.
- **Mặt & đổi mặt:** `buon_ba` → nhảy tách sang **`tuc_gian_mo_mat`** đúng chữ *"y vậy"* + quay phắt đầu sang trái.
- **Âm thanh:** SFX tiếng chụp ảnh *tách* lạnh lùng.

#### S43 | 1:04.5 – 1:05.8 (1,3s) | Bối cảnh: `BC4` | Ánh sáng: `den_vang_am` + `den_mat_chinh`
- **Lời thoại & phụ đề đỏ:** Tôi *giận quá*, nhét cả *10 tấm ảnh*
- **Cỡ khung & góc máy:** Trung cảnh cạnh bàn học phòng Rô, nghiêng nhẹ 6° thể hiện cơn giận. Hậu cảnh: tường gỗ + nhãn cửa 'PHÒNG CỦA RÔ' kín khung.
- **Bố cục 9:16:** Rô (1.0) đứng cạnh bàn, tay cầm xấp 10 tấm ảnh dúi vào ngăn kéo vùng 30–60% Y.
- **Chuyển động máy & tốc độ:** Tiến nhanh nhẹ 10% theo tay Rô.
- **Diễn xuất (đúng 1 hành động):** Rô dúi mạnh xấp 10 tấm ảnh xuống đáy ngăn kéo bàn học.
- **Mặt & đổi mặt:** `tuc_gian_mo_mat` (giữ nguyên cả cảnh) | Ký hiệu 2D: `phu_hieu="run"`.
- **Âm thanh:** BGM 1 fade out dần.

#### S44 | 1:05.8 – 1:07.0 (1,2s) | Bối cảnh: `BC4` | Ánh sáng: `den_vang_am` + `den_mat_chinh`
- **Lời thoại & phụ đề đỏ:** xuống *đáy ngăn bàn*.
- **Cỡ khung & góc máy:** Cận ngăn kéo bàn học bị đẩy đóng sập mạnh, hơi cao nhìn xuống (0°). Hậu cảnh: mặt bàn gỗ kín khung.
- **Bố cục 9:16:** Ngăn bàn đóng sập ở vùng 28–58% Y.
- **Chuyển động máy & tốc độ:** Lùi giật nhẹ 6% đúng cú đóng *rầm*.
- **Diễn xuất (đúng 1 hành động):** Tay Rô đẩy sập ngăn kéo đóng kín trong 0,3s.
- **Mặt & đổi mặt:** `tuc_gian_mo_mat` (giữ nguyên cả cảnh).
- **Âm thanh:** SFX tiếng đẩy sập ngăn bàn *rầm*.

#### S45 | 1:07.0 – 1:09.0 (2,0s) | Bối cảnh: `BC4` | Ánh sáng: `trong_nha_sang`
- **Lời thoại & phụ đề đỏ:** Năm sau ông gọi ra chụp thì tôi *không ra nữa*.
- **Cỡ khung & góc máy:** Trung cảnh từ trong phòng Rô nhìn qua khe cửa hé mở: ngoài sân ông nội mặc áo nâu đứng chờ 1 mình (0°). Hậu cảnh: sân xưởng + hàng rào dâm bụt kín khung.
- **Bố cục 9:16:** Rô quay lưng ngồi ở bàn bên trái (30–60% Y), qua khe cửa thấy dáng ông đứng chờ bên phải (26–52% Y).
- **Chuyển động máy & tốc độ:** Lùi chậm 8% tạo khoảng trống cô đơn.
- **Diễn xuất (đúng 1 hành động):** Rô chống cằm ngồi quay lưng lại cửa không nhúc nhích; ngoài sân ông nội khẽ hạ tay xuống.
- **Mặt & đổi mặt:** `tuc_gian_mo_mat` (giữ nguyên cả cảnh).
- **Âm thanh:** BGM 1 tắt hẳn, để khoảng lặng nhẹ chuyển sang Chặng 3.

### === CHẶNG 3 — BIẾN CỐ, CAO TRÀO & CÚ LẬT (1:09.0 – 2:28.5) ===

#### S46 | 1:09.0 – 1:11.1 (2,1s) | Bối cảnh: `BC5` | Ánh sáng: `trong_nha_lanh`
- **Lời thoại & phụ đề đỏ:** Mùa đông năm ấy ông *ho nặng* phải nằm viện,
- **Cỡ khung & góc máy:** Trung cảnh phòng bệnh viện mùa đông lạnh lẽo, ngang mắt (0°). Hậu cảnh: biển 'BỆNH VIỆN THỊ TRẤN' / 'PHÒNG 204', rèm xanh, cửa sổ trời xám kín khung.
- **Bố cục 9:16:** Ông nội nằm trên giường bệnh vùng 32–58% Y, cạnh bình truyền dịch.
- **Chuyển động máy & tốc độ:** Tiến chậm 8% về phía giường bệnh.
- **Diễn xuất (đúng 1 hành động):** Ông nội nằm co nhẹ trên giường bệnh, nhắm mắt chịu đau, thân rung nhẹ 1 nhịp ho.
- **Mặt & đổi mặt:** `nham_mat_u_u` (giữ nguyên cả cảnh).
- **Âm thanh:** BGM 2 vào (piano/dây trầm buồn sâu lắng); SFX tiếng gió đông nhẹ.

#### S47 | 1:11.1 – 1:13.1 (2,0s) | Bối cảnh: `BC5` | Ánh sáng: `trong_nha_lanh`
- **Lời thoại & phụ đề đỏ:** mẹ vào trông ông nên tôi *ở nhà một mình*.
- **Cỡ khung & góc máy:** Trung cảnh mẹ ngồi ghế nhựa bên giường nắm tay ông, ngang mắt (0°). Hậu cảnh: tường gạch trắng lạnh kín khung.
- **Bố cục 9:16:** Mẹ (scale 1.26) đặt mặt ở 28–42% Y, cúi đầu lo lắng chăm ông.
- **Chuyển động máy & tốc độ:** Trượt ngang nhẹ 8% sang phía mẹ.
- **Diễn xuất (đúng 1 hành động):** Mẹ ngồi cúi người đặt tay lên chăn ông, khẽ thở dài lo lắng.
- **Mặt & đổi mặt:** `lo_lang_gon_song` (giữ nguyên cả cảnh).
- **Âm thanh:** BGM 2 piano trầm tiếp.

#### S48 | 1:13.1 – 1:15.2 (2,1s) | Bối cảnh: `BC2` | Ánh sáng: `den_vang_am` + `den_mat_chinh`
- **Lời thoại & phụ đề đỏ:** Tối nào tôi cũng ngồi học ngay trước *tấm ảnh gia đình*,
- **Cỡ khung & góc máy:** Toàn cảnh phòng khách ban đêm tối góc tường, chỉ 1 đèn bàn vàng chiếu Rô ngồi học dưới khung ảnh gia đình (0°). Hậu cảnh: tường gỗ tối + khung ảnh sáng dịu kín khung.
- **Bố cục 9:16:** Rô ngồi bàn phía dưới (36–62% Y), khung ảnh gia đình treo nổi bật phía trên (18–40% Y). Dùng `den_mat_chinh` soi rõ mặt Rô.
- **Chuyển động máy & tốc độ:** Tiến chậm vào 10% hướng về bàn học và bức ảnh.
- **Diễn xuất (đúng 1 hành động):** Rô ngồi viết bài dưới đèn bàn vàng, ngẩng đầu liếc lên bức ảnh.
- **Mặt & đổi mặt:** `lo_lang_gon_song` (giữ nguyên cả cảnh).
- **Âm thanh:** BGM 2 tiếp; SFX tiếng đồng hồ tích tắc đêm khuya.

#### S49 | 1:15.2 – 1:17.0 (1,8s) | Bối cảnh: `BC2` | Ánh sáng: `den_vang_am` + `den_mat_chinh`
- **Lời thoại & phụ đề đỏ:** thấy ông còn *nhìn mình* là yên tâm.
- **Cỡ khung & góc máy:** Cận mặt Rô ngước nhìn lên khung ảnh, ngang mắt (0°). Hậu cảnh: phòng khách đèn vàng tối dịu kín khung.
- **Bố cục 9:16:** Mặt Rô ở vùng 26–42% Y, được đèn bàn hắt vàng ấm rõ nét (`den_mat_chinh`).
- **Chuyển động máy & tốc độ:** Tiến chậm 8% vào ánh mắt nhẹ nhõm của Rô.
- **Diễn xuất (đúng 1 hành động):** Rô nhìn lên trên, thả lỏng vai rồi khẽ mỉm cười yên tâm.
- **Mặt & đổi mặt:** `lo_lang_gon_song` → nhảy tách sang **`cuoi_nhe`** đúng chữ *"yên tâm"* + gật nhẹ đầu 1 cái.
- **Âm thanh:** BGM 2 tiếp.

#### S50 | 1:17.0 – 1:19.0 (2,0s) | Bối cảnh: `BC2` | Ánh sáng: `dem_lanh_bao` + `den_mat_chinh`
- **Lời thoại & phụ đề đỏ:** Tới *đêm thứ 5* thì bức ảnh có *động tĩnh*.
- **Cỡ khung & góc máy:** Cận khung ảnh gia đình trên tường, hơi thấp hất lên và nghiêng nhẹ 6° tạo bất an. Hậu cảnh: tường tối xanh lạnh ban đêm kín khung.
- **Bố cục 9:16:** Khung ảnh gia đình nằm gọn vùng 20–56% Y, rung khẽ một nhịp.
- **Chuyển động máy & tốc độ:** Tiến nhanh nhẹ 12% vào khung ảnh.
- **Diễn xuất (đúng 1 hành động):** Khung ảnh trên tường rung lắc nhẹ 1 nhịp *cạch*, bóng đèn hơi chớp nhẹ.
- **Mặt & đổi mặt:** `nghiem_tuc` (giữ nguyên cả cảnh).
- **Âm thanh:** BGM 2 hạ thấp; SFX tiếng khung ảnh rung *cạch*.

#### S51 | 1:19.0 – 1:20.2 (1,2s) | Bối cảnh: `BC2` | Ánh sáng: `dem_lanh_bao` + `den_mat_chinh`
- **Lời thoại & phụ đề đỏ:** Mẹ vẫn cười,
- **Cỡ khung & góc máy:** Cận sát nửa trái khung ảnh gia đình (0°). Hậu cảnh: viền gỗ khung ảnh kín khung.
- **Bố cục 9:16:** Hình mẹ trong ảnh vùng 22–58% Y vẫn giữ nguyên nụ cười dịu.
- **Chuyển động máy & tốc độ:** Trượt ngang chậm 8% từ phía mẹ sang phía ông nội.
- **Diễn xuất (đúng 1 hành động):** Hình mẹ đứng yên mỉm cười, trong khi mép vai ông bên phải bắt đầu nhúc nhích.
- **Mặt & đổi mặt:** `cuoi_nhe` (giữ nguyên cả cảnh).
- **Âm thanh:** NGẮT NHẠC (duck 0.6s từ 79.0–79.6s) tạo khoảng lặng rùng mình.

#### S52 | 1:20.2 – 1:21.5 (1,3s) | Bối cảnh: `BC2` | Ánh sáng: `dem_lanh_bao` + `den_mat_chinh`
- **Lời thoại & phụ đề đỏ:** còn ông thì từ từ *quay lưng lại*.
- **Cỡ khung & góc máy:** Cận nửa phải khung ảnh gia đình (0°). Hậu cảnh: viền khung ảnh + tường đêm xanh lạnh kín khung.
- **Bố cục 9:16:** Hình ông nội ở vùng 22–58% Y xoay hẳn 180° chỉ còn thấy lưng áo nâu.
- **Chuyển động máy & tốc độ:** Tiến siêu chậm 6% vào lưng ông nội trong ảnh.
- **Diễn xuất (đúng 1 hành động):** Hình ông nội từ từ quay hẳn lưng áo nâu lại trong 1,1s.
- **Mặt & đổi mặt:** `nghiem_tuc` (giữ nguyên cả cảnh).
- **Âm thanh:** BGM 2 dâng piano buồn; SFX tiếng xoay chậm trầm.

#### S53 | 1:21.5 – 1:22.8 (1,3s) | Bối cảnh: `BC2` | Ánh sáng: `dem_lanh_bao` + `den_mat_chinh`
- **Lời thoại & phụ đề đỏ:** Mẹ ở bệnh viện chưa gọi về,
- **Cỡ khung & góc máy:** Trung cảnh Rô ngồi chết lặng bên bàn học trong phòng khách đêm, ngang mắt (0°). Hậu cảnh: điện thoại bàn im lìm + phòng tối 55% kín khung; `den_mat_chinh` soi rõ mặt Rô.
- **Bố cục 9:16:** Rô ngồi giữa khung vùng 26–58% Y, chiếc bút tuột tay rơi xuống vở.
- **Chuyển động máy & tốc độ:** Lùi chậm 8% để Rô trông nhỏ bé cô độc.
- **Diễn xuất (đúng 1 hành động):** Cây bút tuột khỏi tay Rô rơi xuống mặt bàn *cạch*, hai vai Rô khựng cứng.
- **Mặt & đổi mặt:** `o_do` (giữ nguyên cả cảnh) | Ký hiệu 2D: `phu_hieu="mo_hoi"`.
- **Âm thanh:** BGM 2 piano trầm buồn; SFX tiếng bút rơi *cạch*.

#### S54 | 1:22.8 – 1:24.0 (1,2s) | Bối cảnh: `BC2` | Ánh sáng: `dem_lanh_bao` + `den_mat_chinh`
- **Lời thoại & phụ đề đỏ:** nhưng *tôi biết rồi*.
- **Cỡ khung & góc máy:** Cận mặt Rô dưới ánh sáng lạnh phòng đêm, ngang mắt (0°). Hậu cảnh: phòng khách đêm tối sâu kín khung; `den_mat_chinh` giữ mặt Rô sáng rõ.
- **Bố cục 9:16:** Mặt Rô ở vùng 26–42% Y.
- **Chuyển động máy & tốc độ:** Tiến chậm 8% vào gương mặt sụp xuống đau đớn của Rô.
- **Diễn xuất (đúng 1 hành động):** Rô từ sững sờ đổi mặt sang đau buồn, cúi chậm đầu xuống.
- **Mặt & đổi mặt:** `o_do` → nhảy tách sang **`buon_ba`** đúng chữ *"biết rồi"* + cúi chậm đầu xuống.
- **Âm thanh:** BGM 2 piano trầm tiếp.

#### S55 | 1:24.0 – 1:25.8 (1,8s) | Bối cảnh: `BC2` | Ánh sáng: `dem_lanh_bao` + `den_mat_chinh`
- **Lời thoại & phụ đề đỏ:** Suốt *một tuần* sau đám tang,
- **Cỡ khung & góc máy:** Toàn cảnh phòng khách u ám ban ngày không bật đèn (tông xám lạnh), ngang mắt (0°). Hậu cảnh: khung ảnh gia đình treo tường + sofa kín khung.
- **Bố cục 9:16:** Rô bước lặng lẽ qua hành lang phòng khách vùng 32–60% Y.
- **Chuyển động máy & tốc độ:** Trượt ngang chậm 8% bám theo bước chân Rô.
- **Diễn xuất (đúng 1 hành động):** Rô đi bộ thật chậm, đầu cúi gằm (`dau=(24,0,0), than=(12,0,0)`).
- **Mặt & đổi mặt:** `buon_ba` (giữ nguyên cả cảnh).
- **Âm thanh:** BGM 2 tiếp; SFX tiếng bước chân chậm trên sàn gỗ.

#### S56 | 1:25.8 – 1:27.6 (1,8s) | Bối cảnh: `BC2` | Ánh sáng: `dem_lanh_bao` + `den_mat_chinh`
- **Lời thoại & phụ đề đỏ:** lần nào đi ngang phòng khách tôi cũng *cúi mặt xuống đất*.
- **Cỡ khung & góc máy:** Cận mặt Rô cúi gằm nhìn xuống sàn gỗ, máy đặt hơi thấp (0°). Hậu cảnh: khung ảnh trên tường phía sau kín khung.
- **Bố cục 9:16:** Mặt Rô ở vùng 28–44% Y, mắt nhìn xuống đất tránh nhìn tường.
- **Chuyển động máy & tốc độ:** Bám theo bước đi chậm của Rô.
- **Diễn xuất (đúng 1 hành động):** Rô cúi gằm mặt bước qua bức tường treo ảnh gia đình, không dám ngước lên.
- **Mặt & đổi mặt:** `buon_ba` (giữ nguyên cả cảnh).
- **Âm thanh:** BGM 2 tiếp.

#### S57 | 1:27.6 – 1:29.6 (2,0s) | Bối cảnh: `BC4` | Ánh sáng: `dem_lanh_bao` + `den_mat_chinh`
- **Lời thoại & phụ đề đỏ:** Rồi một đêm *nhớ ông quá* không ngủ được,
- **Cỡ khung & góc máy:** Từ trên cao nhìn thẳng xuống (90° top-down) Rô nằm mở mắt trằn trọc trên giường đêm xanh tím lạnh. Hậu cảnh: chăn gối + sàn gỗ phòng ngủ tối kín khung; `den_mat_chinh` soi rõ mặt Rô.
- **Bố cục 9:16:** Rô nằm trên giường ở vùng 22–58% Y.
- **Chuyển động máy & tốc độ:** Lùi lên cao chậm 8% tạo cảm giác đêm dài trống trải.
- **Diễn xuất (đúng 1 hành động):** Rô nằm ngửa mở mắt nhìn trần nhà, xoay nhẹ đầu sang phía bàn học rồi ngồi bật dậy.
- **Mặt & đổi mặt:** `buon_ba` (giữ nguyên cả cảnh).
- **Âm thanh:** BGM 2 tiếp.

#### S58 | 1:29.6 – 1:31.5 (1,9s) | Bối cảnh: `BC4` | Ánh sáng: `den_vang_am` + `den_mat_chinh`
- **Lời thoại & phụ đề đỏ:** tôi mở ngăn bàn lấy *10 tấm ảnh* ra,
- **Cỡ khung & góc máy:** Trung cảnh qua vai Rô bật đèn bàn vàng ấm rồi kéo ngăn bàn học ra (0°). Hậu cảnh: mặt bàn học + tường gỗ tối ấm kín khung.
- **Bố cục 9:16:** Bàn tay Rô kéo ngăn kéo lộ ra xấp 10 tấm ảnh ở vùng 28–58% Y.
- **Chuyển động máy & tốc độ:** Tiến chậm vào 10% theo tay Rô lấy xấp ảnh.
- **Diễn xuất (đúng 1 hành động):** Rô bật công tắc đèn bàn *tách*, kéo ngăn kéo lấy xấp 10 tấm ảnh đặt lên mặt bàn.
- **Mặt & đổi mặt:** `buon_ba` (giữ nguyên cả cảnh).
- **Âm thanh:** SFX tiếng kéo ngăn bàn gỗ.

#### S59 | 1:31.5 – 1:33.6 (2,1s) | Bối cảnh: `BC4` | Ánh sáng: `den_vang_am` + `den_mat_chinh`
- **Lời thoại & phụ đề đỏ:** nhìn cái *lưng áo nâu* của ông cho đỡ nhớ.
- **Cỡ khung & góc máy:** Cận mặt Rô ngồi dưới ánh đèn bàn vàng ấm, ngang mắt (0°). Hậu cảnh: phòng ngủ tối 45%, mặt Rô sáng rõ (`den_mat_chinh`).
- **Bố cục 9:16:** Mặt Rô ở vùng 26–42% Y, hai tay nâng xấp ảnh ngay mép dưới.
- **Chuyển động máy & tốc độ:** Tiến chậm 8% vào gương mặt rưng rưng của Rô.
- **Diễn xuất (đúng 1 hành động):** Rô cúi xuống nâng tấm ảnh đầu tiên lên xem, khẽ rũ vai.
- **Mặt & đổi mặt:** `buon_ba` (giữ nguyên cả cảnh).
- **Âm thanh:** BGM 2 tiếp.

#### S60 | 1:33.6 – 1:35.1 (1,5s) | Bối cảnh: `BC4` | Ánh sáng: `den_vang_am` + `den_mat_chinh`
- **Lời thoại & phụ đề đỏ:** Tấm đầu tiên là năm tôi *6 tuổi*.
- **Cỡ khung & góc máy:** Cận bàn tay Rô rút tấm ảnh đầu tiên (góc dưới ảnh ghi '6 TUỔI') đặt dưới luồng đèn vàng (0°). Hậu cảnh: mặt bàn gỗ tối kín khung.
- **Bố cục 9:16:** Tấm ảnh phóng to +25% nằm ở vùng 22–58% Y.
- **Chuyển động máy & tốc độ:** Tiến chậm 8% vào tấm ảnh.
- **Diễn xuất (đúng 1 hành động):** Tay Rô đặt ngay ngắn tấm ảnh 6 tuổi dưới ánh đèn vàng.
- **Mặt & đổi mặt:** `nghiem_tuc` (giữ nguyên cả cảnh).
- **Âm thanh:** SFX tiếng giấy ảnh *xoẹt* nhẹ.

#### S61 | 1:35.1 – 1:36.6 (1,5s) | Bối cảnh: `BC4` | Ánh sáng: `den_vang_am` + `den_mat_chinh`
- **Lời thoại & phụ đề đỏ:** Trong ảnh ông đã *quay lưng lại thật*.
- **Cỡ khung & góc máy:** Cận sát nửa trên tấm ảnh 6 tuổi: thấy rõ mái tóc bạc và bờ vai áo nâu ông nội quay lưng (0°). Hậu cảnh: mép ảnh + bàn gỗ kín khung.
- **Bố cục 9:16:** Phần đầu & vai áo nâu ông quay lưng ở vùng 22–56% Y.
- **Chuyển động máy & tốc độ:** Trượt nhẹ từ vai xuống lưng áo nâu 10%.
- **Diễn xuất (đúng 1 hành động):** Ngón tay Rô khẽ chạm vào mép tấm ảnh rồi khựng lại.
- **Mặt & đổi mặt:** `buon_ba` (giữ nguyên cả cảnh).
- **Âm thanh:** BGM 2 ngưng nhẹ 1 nhịp chuẩn bị cú lật.

#### S62 | 1:36.6 – 1:38.0 (1,4s) | Bối cảnh: `BC4` | Ánh sáng: `den_vang_am` + `den_mat_chinh`
- **Lời thoại & phụ đề đỏ:** Nhưng hai tay ông chắp sau lưng
- **Cỡ khung & góc máy:** Cận mặt Rô sững sờ khi nhìn kỹ vào sau lưng ông trong ảnh, hơi nghiêng 5° tăng bất ngờ. Hậu cảnh: phòng ngủ tối ấm, mặt Rô sáng rõ.
- **Bố cục 9:16:** Mặt Rô ở vùng 26–42% Y, mắt mở to kinh ngạc.
- **Chuyển động máy & tốc độ:** Tiến nhanh nhẹ 12% vào đôi mắt mở to của Rô.
- **Diễn xuất (đúng 1 hành động):** Rô giật mình đưa sát tấm ảnh lên gần mặt hơn, nhảy biểu cảm ngỡ ngàng.
- **Mặt & đổi mặt:** `buon_ba` → nhảy tách sang **`o_do`** đúng chữ *"chắp sau lưng"* + nhích phắt đầu tới trước.
- **Âm thanh:** NGẮT NHẠC (duck 0.5s từ 97.6–98.1s) chuẩn bị bùng nổ cảm xúc.

#### S63 | 1:38.0 – 1:39.4 (1,4s) | Bối cảnh: `BC4` | Ánh sáng: `den_vang_am` + `den_mat_chinh`
- **Lời thoại & phụ đề đỏ:** lại cầm một *tấm bảng gỗ* to gần bằng lưng áo,
- **Cỡ khung & góc máy:** Trung cảnh qua vai Rô chiếu xuống tấm ảnh sáng rõ dưới đèn bàn vàng (0°). Hậu cảnh: bàn học + đèn bàn vàng ấm kín khung.
- **Bố cục 9:16:** Tấm ảnh trên tay Rô nổi bật vùng 24–58% Y, lộ rõ tấm bảng gỗ nâu to bằng lưng áo.
- **Chuyển động máy & tốc độ:** Tiến chậm 10% áp sát vào tấm bảng gỗ trong ảnh.
- **Diễn xuất (đúng 1 hành động):** Hai tay Rô hơi run nhẹ giữ tấm ảnh ngay dưới bóng đèn bàn.
- **Mặt & đổi mặt:** `o_do` (giữ nguyên cả cảnh).
- **Âm thanh:** BGM 2 dâng piano sáng bất ngờ; SFX tiếng *ting* bừng sáng.

#### S64 | 1:39.4 – 1:41.0 (1,6s) | Bối cảnh: `BC4` | Ánh sáng: `den_vang_am` + `den_mat_chinh`
- **Lời thoại & phụ đề đỏ:** *mặt bảng quay ra ngoài*.
- **Cỡ khung & góc máy:** Cận góc chếch mặt tấm bảng gỗ nâu quay ra ngoài trong bức ảnh 6 tuổi (0°). Hậu cảnh: lưng áo nâu + hai bàn tay ông ôm cạnh bảng kín khung.
- **Bố cục 9:16:** Tấm bảng gỗ chiếm trọn vùng 22–58% Y.
- **Chuyển động máy & tốc độ:** Xoay nhẹ 8° đưa mặt bảng vào chính diện.
- **Diễn xuất (đúng 1 hành động):** Ánh đèn vàng quét qua mặt bảng gỗ làm bật rõ nét phấn trắng.
- **Mặt & đổi mặt:** `o_do` (giữ nguyên cả cảnh).
- **Âm thanh:** BGM 2 bắt đầu dâng giai điệu ấm áp xúc động.

#### S65 | 1:41.0 – 1:44.5 (3,5s) | Bối cảnh: `BC4` | Ánh sáng: `den_vang_am` + `den_mat_chinh`
- **Lời thoại & phụ đề đỏ:** Trên bảng ông vẽ khuôn mặt của chính ông đang *cười híp cả mắt*, bên dưới là một dòng phấn trắng: *"Mừng cháu Rô vào lớp 1"*.
- **Cỡ khung & góc máy:** CẢNH LỘ BÀI #1 (giữ 3,5s): Cận cực nét chính diện mặt tấm bảng gỗ trong bức ảnh 6 tuổi (0°). Hậu cảnh: lưng áo nâu + hai bàn tay ông nắm chặt 2 cạnh bảng kín khung.
- **Bố cục 9:16:** Phóng to +25% gọn trong vùng 18–60% Y: nửa trên vẽ nét phấn trắng khuôn mặt ông nội `cuoi_tit` cười híp cả mắt; nửa dưới dòng phấn trắng to rõ: 'MỪNG CHÁU RÔ VÀO LỚP 1'.
- **Chuyển động máy & tốc độ:** Tiến siêu chậm 3% (đủ sức sống 3D mà người xem đọc trọn từng chữ trên bảng).
- **Diễn xuất (đúng 1 hành động):** Khung ảnh giữ rõ tuyệt đối dưới ánh đèn vàng ấm, nét phấn trắng nổi bật sáng rõ.
- **Mặt & đổi mặt:** `cuoi_tit` (giữ nguyên cả cảnh).
- **Âm thanh:** BGM 2 dâng cao cảm xúc xúc động (piano + dây ấm).

#### S66 | 1:44.5 – 1:46.5 (2,0s) | Bối cảnh: `BC4` | Ánh sáng: `den_vang_am` + `den_mat_chinh`
- **Lời thoại & phụ đề đỏ:** *(Rô bật khóc vỡ òa)*
- **Cỡ khung & góc máy:** Cận mặt Rô dưới ánh đèn vàng ấm, ngang mắt (0°). Hậu cảnh: phòng ngủ tối dịu, mặt Rô sáng rõ (`den_mat_chinh`).
- **Bố cục 9:16:** Mặt Rô ở vùng 26–42% Y, nước mắt bắt đầu trào ra.
- **Chuyển động máy & tốc độ:** Tiến chậm 8% vào gương mặt vỡ òa của Rô.
- **Diễn xuất (đúng 1 hành động):** Rô ngỡ ngàng rồi bật khóc nức nở, tay quẹt nhẹ mắt.
- **Mặt & đổi mặt:** `o_do` → nhảy tách sang **`khoc_nuoc_mat`** đúng chữ *"vỡ òa"* + hơi cúi nhẹ rồi ngẩng lên.
- **Âm thanh:** BGM 2 tiếp tục dâng cảm xúc.

#### S67 | 1:46.5 – 1:48.1 (1,6s) | Bối cảnh: `BC4` | Ánh sáng: `den_vang_am` + `den_mat_chinh`
- **Lời thoại & phụ đề đỏ:** Tôi trải *9 tấm còn lại* ra bàn.
- **Cỡ khung & góc máy:** Từ trên cao nhìn thẳng xuống (90° top-down) mặt bàn học đèn vàng. Hậu cảnh: mặt bàn gỗ vân thật kín khung.
- **Bố cục 9:16:** 9 tấm ảnh được Rô trải dàn hàng đều kín vùng 20–60% Y.
- **Chuyển động máy & tốc độ:** Lùi lên cao nhẹ 10% để thấy trọn cả 10 tấm ảnh trên bàn.
- **Diễn xuất (đúng 1 hành động):** Hai tay Rô lật và trải nhanh liên tiếp 9 tấm ảnh còn lại kín mặt bàn.
- **Mặt & đổi mặt:** `khoc_nuoc_mat` (giữ nguyên cả cảnh).
- **Âm thanh:** SFX tiếng trải ảnh liên tiếp *xoẹt xoẹt*.

#### S68 | 1:48.1 – 1:49.7 (1,6s) | Bối cảnh: `BC4` | Ánh sáng: `den_vang_am` + `den_mat_chinh`
- **Lời thoại & phụ đề đỏ:** Tấm nào ông cũng cầm *cái bảng ấy* sau lưng.
- **Cỡ khung & góc máy:** Cận lia sát mặt bàn qua hàng ảnh 7, 8, 9, 10 tuổi, góc hơi thấp (0°). Hậu cảnh: chân đèn bàn + dãy ảnh kín khung.
- **Bố cục 9:16:** Hàng ảnh nối tiếp nhau ở vùng 24–58% Y, tấm nào sau lưng áo nâu cũng có tấm bảng gỗ.
- **Chuyển động máy & tốc độ:** Trượt ngang mượt từ trái sang phải 15% dọc hàng ảnh.
- **Diễn xuất (đúng 1 hành động):** Tay Rô lướt nhẹ qua từng mép ảnh đang trải sáng dưới đèn vàng.
- **Mặt & đổi mặt:** `khoc_nuoc_mat` (giữ nguyên cả cảnh).
- **Âm thanh:** BGM 2 tiếp.

#### S69 | 1:49.7 – 1:51.5 (1,8s) | Bối cảnh: `BC4` | Ánh sáng: `den_vang_am` + `den_mat_chinh`
- **Lời thoại & phụ đề đỏ:** Trên bảng có một *ông nội đang cười* với tôi.
- **Cỡ khung & góc máy:** Trung cảnh trước mặt Rô đứng chống hai tay lên bàn cúi nhìn 10 tấm ảnh, ngang mắt (0°). Hậu cảnh: phòng ngủ đèn vàng ấm kín khung.
- **Bố cục 9:16:** Rô ở vùng 24–56% Y, ánh đèn vàng từ bàn hắt ngược lên gương mặt Rô.
- **Chuyển động máy & tốc độ:** Tiến chậm 8% vào gương mặt vừa khóc vừa cười nhẹ của Rô.
- **Diễn xuất (đúng 1 hành động):** Rô chống hai tay xuống bàn, mắt ướt nước mắt nhưng miệng khẽ nhếch lên xúc động.
- **Mặt & đổi mặt:** `khoc_nuoc_mat` (giữ nguyên cả cảnh).
- **Âm thanh:** BGM 2 tiếp.

#### S70 | 1:51.5 – 1:52.7 (1,2s) | Bối cảnh: `BC4` | Ánh sáng: `den_vang_am` + `den_mat_chinh`
- **Lời thoại & phụ đề đỏ:** Tấm năm tôi *7 tuổi* ghi:
- **Cỡ khung & góc máy:** Cận tay Rô nhặt tấm ảnh năm 7 tuổi lên từ mặt bàn (0°). Hậu cảnh: các tấm ảnh khác kín khung.
- **Bố cục 9:16:** Tấm ảnh 7 tuổi ở vùng 22–58% Y.
- **Chuyển động máy & tốc độ:** Tiến chậm 8% vào tấm ảnh 7 tuổi.
- **Diễn xuất (đúng 1 hành động):** Tay Rô xoay tấm ảnh 7 tuổi hướng thẳng về phía ánh đèn.
- **Mặt & đổi mặt:** `cuoi_tit` (giữ nguyên cả cảnh).
- **Âm thanh:** SFX tiếng lật giấy nhẹ.

#### S71 | 1:52.7 – 1:54.0 (1,3s) | Bối cảnh: `BC4` | Ánh sáng: `den_vang_am` + `den_mat_chinh`
- **Lời thoại & phụ đề đỏ:** *"Sún răng vẫn đẹp trai"*.
- **Cỡ khung & góc máy:** Cận sát mặt bảng gỗ trong tấm ảnh 7 tuổi (0°). Hậu cảnh: viền ảnh kín khung.
- **Bố cục 9:16:** Phóng to +25% vùng 20–58% Y: Rô 7 tuổi sún răng + bảng phấn trắng ghi 'SÚN RĂNG VẪN ĐẸP TRAI'.
- **Chuyển động máy & tốc độ:** Tiến siêu chậm 3% để người xem đọc rõ dòng phấn.
- **Diễn xuất (đúng 1 hành động):** Tấm ảnh rõ nét sáng vàng dưới đèn bàn.
- **Mặt & đổi mặt:** `cuoi_tit` (giữ nguyên cả cảnh).
- **Âm thanh:** BGM 2 ấm áp.

#### S72 | 1:54.0 – 1:57.0 (3,0s) | Bối cảnh: `BC4` | Ánh sáng: `den_vang_am` + `den_mat_chinh`
- **Lời thoại & phụ đề đỏ:** Tấm năm *11 tuổi* ghi: *"Ông nợ con một cái khoác vai"*.
- **Cỡ khung & góc máy:** CẢNH LỘ BÀI #2 (giữ 3,0s): Cận tấm ảnh năm 11 tuổi (góc hơi cao xuống, 0°). Hậu cảnh: mặt bàn gỗ ấm kín khung.
- **Bố cục 9:16:** Phóng to +25% vùng 20–58% Y: mặt ông vẽ cười hiền + chữ phấn trắng to rõ 'ÔNG NỢ CON MỘT CÁI KHOÁC VAI'.
- **Chuyển động máy & tốc độ:** Tiến siêu chậm 3% để người xem đọc thấm câu 'Ông nợ con một cái khoác vai'.
- **Diễn xuất (đúng 1 hành động):** Một giọt nước mắt của Rô rơi khẽ xuống mép dưới tấm ảnh.
- **Mặt & đổi mặt:** `cuoi_nhe` (giữ nguyên cả cảnh).
- **Âm thanh:** BGM 2 cao trào xúc động; SFX tiếng lật nhẹ.

#### S73 | 1:57.0 – 1:58.2 (1,2s) | Bối cảnh: `BC4` | Ánh sáng: `den_vang_am` + `den_mat_chinh`
- **Lời thoại & phụ đề đỏ:** Tấm năm *12 tuổi* ghi:
- **Cỡ khung & góc máy:** Trung cảnh qua vai Rô cầm tấm ảnh năm 12 tuổi, ngang mắt (0°). Hậu cảnh: bàn học trải ảnh sáng vàng kín khung.
- **Bố cục 9:16:** Tấm ảnh 12 tuổi trên tay Rô vùng 24–58% Y.
- **Chuyển động máy & tốc độ:** Tiến chậm 8% qua vai Rô.
- **Diễn xuất (đúng 1 hành động):** Rô lau nhanh nước mắt bằng tay trái, tay phải nâng tấm ảnh 12 tuổi.
- **Mặt & đổi mặt:** `khoc_nuoc_mat` (giữ nguyên cả cảnh).
- **Âm thanh:** BGM 2 tiếp; SFX tiếng lật nhẹ.

#### S74 | 1:58.2 – 1:59.5 (1,3s) | Bối cảnh: `BC4` | Ánh sáng: `den_vang_am` + `den_mat_chinh`
- **Lời thoại & phụ đề đỏ:** *"Cháu nội cao tới vai ông rồi"*.
- **Cỡ khung & góc máy:** Cận sát mặt bảng trong tấm ảnh năm 12 tuổi (0°). Hậu cảnh: dãy ảnh trải trên bàn kín khung.
- **Bố cục 9:16:** Phóng to +25% vùng 20–58% Y: bảng phấn ghi rõ 'CHÁU NỘI CAO TỚI VAI ÔNG RỒI'.
- **Chuyển động máy & tốc độ:** Tiến siêu chậm 3%.
- **Diễn xuất (đúng 1 hành động):** Ngón tay Rô khẽ vuốt dọc dòng chữ phấn trắng trên tấm ảnh.
- **Mặt & đổi mặt:** `cuoi_tit` (giữ nguyên cả cảnh).
- **Âm thanh:** BGM 2 tiếp.

#### S75 | 1:59.5 – 2:00.7 (1,2s) | Bối cảnh: `BC4` | Ánh sáng: `den_vang_am` + `den_mat_chinh`
- **Lời thoại & phụ đề đỏ:** Tấm *cuối cùng*
- **Cỡ khung & góc máy:** Cận mặt Rô đang khóc nức nở nâng tấm ảnh cuối (15 tuổi) bằng hai tay, ngang mắt (0°). Hậu cảnh: phòng ngủ đèn vàng ấm kín khung.
- **Bố cục 9:16:** Mặt Rô ở vùng 26–42% Y, hai vai run nhẹ.
- **Chuyển động máy & tốc độ:** Tiến chậm 8% vào gương mặt đẫm nước mắt của Rô.
- **Diễn xuất (đúng 1 hành động):** Rô nâng tấm ảnh thứ 10 lên ngang tầm mắt, hai tay hơi run.
- **Mặt & đổi mặt:** `khoc_nuoc_mat` (giữ nguyên cả cảnh) | Ký hiệu 2D: `phu_hieu="run"`.
- **Âm thanh:** BGM 2 lắng nhẹ trước câu chốt xúc động của ông.

#### S76 | 2:00.7 – 2:02.2 (1,5s) | Bối cảnh: `BC4` | Ánh sáng: `den_vang_am` + `den_mat_chinh`
- **Lời thoại & phụ đề đỏ:** nét phấn đã *run run xiêu vẹo*:
- **Cỡ khung & góc máy:** Cận nét phấn xiêu vẹo trên tấm ảnh cuối cùng (15 tuổi), hơi nghiêng 4° gợi nét chữ run. Hậu cảnh: bàn học tối ấm kín khung.
- **Bố cục 9:16:** Tấm bảng trong ảnh vùng 20–58% Y: nét phấn trắng run run nhưng vẫn vẽ ông cười hiền.
- **Chuyển động máy & tốc độ:** Tiến siêu chậm 4%.
- **Diễn xuất (đúng 1 hành động):** Tấm ảnh hơi rung cực nhẹ theo bàn tay Rô.
- **Mặt & đổi mặt:** `cuoi_nhe` (giữ nguyên cả cảnh).
- **Âm thanh:** BGM 2 dịu sâu.

#### S77 | 2:02.2 – 2:04.5 (2,3s) | Bối cảnh: `BC4` | Ánh sáng: `den_vang_am` + `den_mat_chinh`
- **Lời thoại & phụ đề đỏ:** *"Ông có quay lưng đâu, lúc nào ông cũng nhìn con"*.
- **Cỡ khung & góc máy:** Cận cực rõ dòng chữ phấn xiêu vẹo trên tấm ảnh thứ 10 (0°). Hậu cảnh: viền ảnh + ánh đèn bàn vàng ấm kín khung.
- **Bố cục 9:16:** Dòng chữ phấn trắng to rõ ở vùng 24–58% Y: 'ÔNG CÓ QUAY LƯNG ĐÂU, LÚC NÀO ÔNG CŨNG NHÌN CON'.
- **Chuyển động máy & tốc độ:** Tiến siêu chậm 3% để người xem đọc trọn từng chữ.
- **Diễn xuất (đúng 1 hành động):** Ánh đèn vàng tỏa quầng dịu ấm lên dòng chữ phấn trắng.
- **Mặt & đổi mặt:** `cuoi_nhe` (giữ nguyên cả cảnh).
- **Âm thanh:** BGM 2 dâng piano ấm áp trọn vẹn.

#### S78 | 2:04.5 – 2:06.9 (2,4s) | Bối cảnh: `BC3` | Ánh sáng: `ngoai_troi_nang`
- **Lời thoại & phụ đề đỏ:** Thì ra lần nào ông cũng *giấu sẵn tấm bảng* dưới lưng áo rộng,
- **Cỡ khung & góc máy:** HỒI TƯỞNG: Trung cảnh phía sau lưng ông nội trong xưởng, ngang vai (0°). Hậu cảnh: giá vẽ biển hiệu + cửa ra sân sáng nắng kín khung.
- **Bố cục 9:16:** Ông nội (1.32) đứng quay lưng vùng 24–58% Y, nhét tấm bảng gỗ to vào dưới vạt áo nâu rộng.
- **Chuyển động máy & tốc độ:** Tiến chậm 10% vào tấm bảng gỗ ông giấu sau lưng.
- **Diễn xuất (đúng 1 hành động):** Ông nội khéo léo luồn tấm bảng gỗ đã vẽ mặt cười vào sau lưng áo nâu rộng thùng thình.
- **Mặt & đổi mặt:** `cuoi_nhe` (giữ nguyên cả cảnh).
- **Âm thanh:** BGM 2 tiếp (giai điệu giải mã ấm áp); SFX tiếng sột soạt gỗ & vải áo.

#### S79 | 2:06.9 – 2:09.0 (2,1s) | Bối cảnh: `BC3` | Ánh sáng: `ngoai_troi_nang`
- **Lời thoại & phụ đề đỏ:** đợi tôi nhìn vào ống kính mới *rút ra*.
- **Cỡ khung & góc máy:** HỒI TƯỞNG: Trung cảnh góc nghiêng bên hông hàng rào dâm bụt (lộ cả mặt trước Rô lẫn sau lưng ông), ngang mắt (0°). Hậu cảnh: bụi hoa dâm bụt đỏ + sân nắng kín khung.
- **Bố cục 9:16:** Rô (0.86) nhìn thẳng phía trước bên trái, ông nội phía sau lưng rút tấm bảng quay mặt vẽ ra sau (vùng 26–58% Y).
- **Chuyển động máy & tốc độ:** Trượt ngang nhẹ 10% từ phía Rô sang phía sau lưng ông.
- **Diễn xuất (đúng 1 hành động):** Ngay khi Rô quay mặt nhìn ống kính mẹ, ông nội rút nhanh tấm bảng gỗ từ dưới áo ra giữ quay mặt bảng về sau.
- **Mặt & đổi mặt:** `nghiem_tuc` (giữ nguyên cả cảnh).
- **Âm thanh:** BGM 2 tiếp; SFX tiếng chụp ảnh *tách* vang xa nhẹ.

#### S80 | 2:09.0 – 2:11.1 (2,1s) | Bối cảnh: `BC3` | Ánh sáng: `ngoai_troi_nang`
- **Lời thoại & phụ đề đỏ:** Ông đứng *sát hàng rào* để đằng sau không ai nhìn thấy.
- **Cỡ khung & góc máy:** HỒI TƯỞNG: Toàn cảnh từ phía sau hàng rào hoa dâm bụt rậm nhìn xuyên qua, ngang lưng (0°). Hậu cảnh: hàng rào gỗ + bụi hoa dâm bụt đỏ che kín lưng ông.
- **Bố cục 9:16:** Hàng rào dâm bụt che kín toàn bộ tấm bảng phía sau lưng ông ở vùng 26–60% Y.
- **Chuyển động máy & tốc độ:** Lùi nhẹ 8% cho thấy tán lá dâm bụt che khuất hoàn toàn.
- **Diễn xuất (đúng 1 hành động):** Ông nội lùi sát lưng áp vào bụi hoa dâm bụt, đứng thẳng bất động.
- **Mặt & đổi mặt:** `nghiem_tuc` (giữ nguyên cả cảnh).
- **Âm thanh:** BGM 2 tiếp.

#### S81 | 2:11.1 – 2:12.5 (1,4s) | Bối cảnh: `BC3` | Ánh sáng: `den_vang_am` + `den_mat_chinh`
- **Lời thoại & phụ đề đỏ:** Ông biết kiểu gì cũng có ngày
- **Cỡ khung & góc máy:** HỒI TƯỞNG: Trung cảnh trong xưởng vẽ buổi tối đèn vàng ấm, ngang mắt (0°). Hậu cảnh: biển 'XƯỞNG VẼ BIỂN HIỆU ÔNG NỘI' + tường gạch ấm kín khung.
- **Bố cục 9:16:** Ông nội ngồi bên bàn gỗ, mặt ở vùng 26–42% Y, tay cầm khung ảnh nhỏ nhìn trầm ngâm.
- **Chuyển động máy & tốc độ:** Tiến chậm 8% về phía ông nội.
- **Diễn xuất (đúng 1 hành động):** Ông nội đặt khung ảnh xuống bàn, khẽ thở dài.
- **Mặt & đổi mặt:** `buon_ba` (giữ nguyên cả cảnh).
- **Âm thanh:** BGM 2 ấm sâu.

#### S82 | 2:12.5 – 2:13.9 (1,4s) | Bối cảnh: `BC3` | Ánh sáng: `den_vang_am` + `den_mat_chinh`
- **Lời thoại & phụ đề đỏ:** mình phải *quay lưng lại* trong ảnh.
- **Cỡ khung & góc máy:** Cận mặt ông nội dưới ánh đèn vàng xưởng, ngang mắt (0°). Hậu cảnh: tường gạch ấm tối dịu kín khung.
- **Bố cục 9:16:** Mặt ông nội ở vùng 25–42% Y.
- **Chuyển động máy & tốc độ:** Tiến chậm 8% vào ánh mắt quyết tâm của ông.
- **Diễn xuất (đúng 1 hành động):** Ông nội đổi từ nét buồn sang ánh mắt kiên định rồi cầm viên phấn trắng lên.
- **Mặt & đổi mặt:** `buon_ba` → nhảy tách sang **`nghiem_tuc`** đúng chữ *"trong ảnh"* + ngẩng nhẹ đầu quyết tâm.
- **Âm thanh:** BGM 2 tiếp.

#### S83 | 2:13.9 – 2:16.0 (2,1s) | Bối cảnh: `BC3` | Ánh sáng: `den_vang_am` + `den_mat_chinh`
- **Lời thoại & phụ đề đỏ:** Lúc ấy *sau lưng cầm gì* là hiện ra hết.
- **Cỡ khung & góc máy:** Cận bàn tay dính phấn trắng của ông nắn nót vẽ nét cười híp mắt lên tấm bảng gỗ (0°). Hậu cảnh: mặt bàn xưởng đèn vàng kín khung.
- **Bố cục 9:16:** Tấm bảng gỗ và bàn tay cầm phấn nằm gọn vùng 22–58% Y.
- **Chuyển động máy & tốc độ:** Tiến chậm 8% theo nét phấn trắng vẽ nụ cười.
- **Diễn xuất (đúng 1 hành động):** Tay ông đưa viên phấn trắng vẽ vòng cung đôi mắt cười híp trên bảng gỗ.
- **Mặt & đổi mặt:** `cuoi_nhe` (giữ nguyên cả cảnh).
- **Âm thanh:** SFX tiếng phấn viết nhẹ lên bảng *rột rột*.

#### S84 | 2:16.0 – 2:17.4 (1,4s) | Bối cảnh: `BC3` | Ánh sáng: `den_vang_am` + `den_mat_chinh`
- **Lời thoại & phụ đề đỏ:** Vậy nên ông vẽ sẵn *10 khuôn mặt*
- **Cỡ khung & góc máy:** Trung cảnh qua vai ông nội nhìn xuống tấm bảng gỗ vừa vẽ xong khuôn mặt cười híp mắt, hơi cao (0°). Hậu cảnh: bàn xưởng gỗ kín khung.
- **Bố cục 9:16:** Tấm bảng gỗ với khuôn mặt cười nổi bật vùng 26–58% Y.
- **Chuyển động máy & tốc độ:** Trượt ngang nhẹ 8%.
- **Diễn xuất (đúng 1 hành động):** Ông nội đặt viên phấn xuống, hai tay nâng tấm bảng lên ngắm.
- **Mặt & đổi mặt:** `cuoi_nhe` (giữ nguyên cả cảnh).
- **Âm thanh:** BGM 2 dâng cảm xúc ấm áp.

#### S85 | 2:17.4 – 2:18.8 (1,4s) | Bối cảnh: `BC3` | Ánh sáng: `den_vang_am` + `den_mat_chinh`
- **Lời thoại & phụ đề đỏ:** đợi tôi ở *phía sau*.
- **Cỡ khung & góc máy:** Cận mặt ông nội dưới ánh đèn vàng xưởng, ngang mắt (0°). Hậu cảnh: kệ sơn + tường xưởng tối ấm kín khung.
- **Bố cục 9:16:** Mặt ông nội ở vùng 24–42% Y — lần đầu tiên ông cười hiền hậu thực sự khi ở một mình.
- **Chuyển động máy & tốc độ:** Tiến chậm 8% vào nụ cười hiền hiếm hoi của ông.
- **Diễn xuất (đúng 1 hành động):** Ông nội ngắm tấm bảng, môi cong lên nụ cười hiền cực ấm áp.
- **Mặt & đổi mặt:** `cuoi_nhe` → nhảy tách sang **`cuoi_tit`** đúng chữ *"phía sau"* + gật nhẹ đầu hài lòng.
- **Âm thanh:** BGM 2 dâng ấm áp.

#### S86 | 2:18.8 – 2:20.4 (1,6s) | Bối cảnh: `BC3` | Ánh sáng: `ngoai_troi_nang`
- **Lời thoại & phụ đề đỏ:** Ông không *khoác vai* tôi được
- **Cỡ khung & góc máy:** HỒI TƯỞNG: Trung cảnh hai ông cháu đứng bên hàng rào dâm bụt, ngang mắt (0°). Hậu cảnh: hàng rào hoa dâm bụt đỏ kín khung.
- **Bố cục 9:16:** Ông nội (1.32) và Rô 10 tuổi (0.86) vùng 26–58% Y.
- **Chuyển động máy & tốc độ:** Trượt ngang nhẹ 8% sang phía sau lưng ông.
- **Diễn xuất (đúng 1 hành động):** Ông nội đứng thẳng, ánh mắt hơi thoáng buồn nhìn xuống đầu Rô nhưng không thể nhấc tay.
- **Mặt & đổi mặt:** `buon_ba` (giữ nguyên cả cảnh).
- **Âm thanh:** BGM 2 tiếp.

#### S87 | 2:20.4 – 2:22.3 (1,9s) | Bối cảnh: `BC3` | Ánh sáng: `ngoai_troi_nang`
- **Lời thoại & phụ đề đỏ:** là vì *tấm bảng to* phải giữ bằng *hai tay*.
- **Cỡ khung & góc máy:** Cận phía sau lưng áo nâu của ông: hai bàn tay đầy phấn gồng giữ chặt hai cạnh tấm bảng gỗ to (0°). Hậu cảnh: bụi hoa dâm bụt đỏ kín khung.
- **Bố cục 9:16:** Hai bàn tay ôm chặt hai bên tấm bảng gỗ chiếm vùng 22–58% Y.
- **Chuyển động máy & tốc độ:** Tiến chậm 10% vào hai bàn tay đầy phấn giữ bảng.
- **Diễn xuất (đúng 1 hành động):** Hai tay ông nội giữ thật chặt hai cạnh tấm bảng gỗ nặng không thể buông ra dù chỉ một tay.
- **Mặt & đổi mặt:** `nghiem_tuc` (giữ nguyên cả cảnh).
- **Âm thanh:** BGM 2 tiếp.

#### S88 | 2:22.3 – 2:24.0 (1,7s) | Bối cảnh: `BC3` | Ánh sáng: `dem_lanh_bao` + `den_mat_chinh`
- **Lời thoại & phụ đề đỏ:** Tôi *chạy ra xưởng* thì cái bảng ấy vẫn còn,
- **Cỡ khung & góc máy:** Trung cảnh Rô (1.0) chạy lao vào cửa xưởng vẽ của ông lúc trời sáng xám lạnh, ngang mắt (0°). Hậu cảnh: biển 'XƯỞNG VẼ BIỂN HIỆU ÔNG NỘI' kín khung.
- **Bố cục 9:16:** Rô chạy từ trái sang phải vùng 28–58% Y, dừng phắt trước bàn gỗ xưởng.
- **Chuyển động máy & tốc độ:** Bám theo đà chạy của Rô vào trong xưởng.
- **Diễn xuất (đúng 1 hành động):** Rô chạy mạnh (`than=(18,0,0)`), đẩy cửa xưởng xộc vào rồi phanh gấp trước bàn gỗ.
- **Mặt & đổi mặt:** `lo_lang_gon_song` (giữ nguyên cả cảnh).
- **Âm thanh:** SFX tiếng bước chân chạy dồn + mở cửa xưởng *két*.

#### S89 | 2:24.0 – 2:25.6 (1,6s) | Bối cảnh: `BC3` | Ánh sáng: `dem_lanh_bao` + `den_mat_chinh`
- **Lời thoại & phụ đề đỏ:** nhưng *mặt bảng đã lau sạch*.
- **Cỡ khung & góc máy:** Cận tấm bảng gỗ nâu dựng trên giá vẽ — mặt bảng trống trơn chỉ còn vệt bụi phấn mờ đã bị khăn lau sạch (0°). Hậu cảnh: tường gạch xưởng xám lạnh kín khung.
- **Bố cục 9:16:** Tấm bảng gỗ trống trơn phóng to +20% nằm gọn vùng 20–58% Y, bên cạnh có chiếc giẻ lau phấn.
- **Chuyển động máy & tốc độ:** Tiến chậm 8% vào mặt bảng trống trơn.
- **Diễn xuất (đúng 1 hành động):** Bàn tay Rô chậm rãi đặt lên mặt bảng gỗ trống trơn còn vương bụi phấn.
- **Mặt & đổi mặt:** `buon_ba` (giữ nguyên cả cảnh).
- **Âm thanh:** BGM 2 hạ trầm nhẹ.

#### S90 | 2:25.6 – 2:27.0 (1,4s) | Bối cảnh: `BC3` | Ánh sáng: `dem_lanh_bao` + `den_mat_chinh`
- **Lời thoại & phụ đề đỏ:** Tôi *mãi mãi* không biết được
- **Cỡ khung & góc máy:** Trung cảnh Rô ôm tấm bảng gỗ trống vào ngực giữa xưởng vắng, ngang mắt (0°). Hậu cảnh: giá vẽ + tường xưởng u ám kín khung; `den_mat_chinh` soi rõ mặt Rô.
- **Bố cục 9:16:** Rô đứng giữa xưởng vùng 26–58% Y, hai tay ôm sát tấm bảng gỗ nâu.
- **Chuyển động máy & tốc độ:** Lùi chậm 8% tạo khoảng trống tiếc nuối.
- **Diễn xuất (đúng 1 hành động):** Rô nhấc tấm bảng gỗ ôm chặt vào ngực.
- **Mặt & đổi mặt:** `buon_ba` (giữ nguyên cả cảnh).
- **Âm thanh:** BGM 2 lắng sâu.

#### S91 | 2:27.0 – 2:28.5 (1,5s) | Bối cảnh: `BC3` | Ánh sáng: `dem_lanh_bao` + `den_mat_chinh`
- **Lời thoại & phụ đề đỏ:** năm tôi *16 tuổi* ông đã viết gì.
- **Cỡ khung & góc máy:** Cận mặt Rô gục trán vào mép trên tấm bảng gỗ, ngang mắt (0°). Hậu cảnh: xưởng vẽ tối lạnh kín khung; `den_mat_chinh` giữ mặt Rô sáng rõ.
- **Bố cục 9:16:** Mặt Rô ở vùng 25–42% Y.
- **Chuyển động máy & tốc độ:** Tiến chậm 6% đầy day dứt.
- **Diễn xuất (đúng 1 hành động):** Rô cúi gục trán sát mép bảng, đổi sang khóc ân hận.
- **Mặt & đổi mặt:** `buon_ba` → nhảy tách sang **`khoc_nuoc_mat`** đúng chữ *"16 tuổi"* + cúi gục trán sát mép bảng.
- **Âm thanh:** BGM 2 fade out êm ái để chuyển sang BGM 3 ấm sáng.

### === CHẶNG 4 — KẾT GỌN & CÂU CHỐT (2:28.5 – 2:39.0) ===

#### S92 | 2:28.5 – 2:30.8 (2,3s) | Bối cảnh: `BC2` | Ánh sáng: `trong_nha_sang`
- **Lời thoại & phụ đề đỏ:** Nhà người ta mất ai thì *cất ảnh* người đó đi.
- **Cỡ khung & góc máy:** Trung cảnh nhắc lại hình ảnh người hàng xóm đóng nắp thùng 'ĐỒ KỶ NIỆM', ngang mắt (0°). Hậu cảnh: phòng khách sáng kín khung.
- **Bố cục 9:16:** Thùng ảnh cất đi ở vùng 30–60% Y.
- **Chuyển động máy & tốc độ:** Trượt ngang nhẹ 8%.
- **Diễn xuất (đúng 1 hành động):** Người hàng xóm đặt khung ảnh vào thùng cất gọn xuống góc tủ.
- **Mặt & đổi mặt:** `buon_ba` (giữ nguyên cả cảnh).
- **Âm thanh:** BGM 3 vào (nhạc ấm áp, tươi sáng dịu dàng).

#### S93 | 2:30.8 – 2:32.1 (1,3s) | Bối cảnh: `BC2` | Ánh sáng: `ngoai_troi_nang`
- **Lời thoại & phụ đề đỏ:** Còn hai mẹ con tôi đem cả *10 tấm* ra
- **Cỡ khung & góc máy:** Trung cảnh mẹ (1.26) và Rô (1.0) đứng cạnh tường phòng khách ngập ánh nắng sáng ấm, ngang mắt (0°). Hậu cảnh: tường phòng khách đã treo 9 khung ảnh sáng rực kín khung.
- **Bố cục 9:16:** Mẹ và Rô cùng đưa tay treo khung ảnh thứ 10 ở vùng 24–56% Y.
- **Chuyển động máy & tốc độ:** Tiến chậm 8% hướng về hai mẹ con.
- **Diễn xuất (đúng 1 hành động):** Mẹ và Rô cùng đặt khung ảnh thứ 10 lên đinh tường, chỉnh ngay ngắn.
- **Mặt & đổi mặt:** `cuoi_nhe` (giữ nguyên cả cảnh).
- **Âm thanh:** BGM 3 tươi sáng ấm áp; SFX tiếng treo khung *cạch* gọn.

#### S94 | 2:32.1 – 2:33.3 (1,2s) | Bối cảnh: `BC2` | Ánh sáng: `ngoai_troi_nang`
- **Lời thoại & phụ đề đỏ:** *treo kín phòng khách*.
- **Cỡ khung & góc máy:** Toàn cảnh phòng khách nhà Rô ngập nắng sớm, ngang mắt (0°). Hậu cảnh: bức tường treo thẳng tắp cả 10 khung ảnh (2 hàng × 5 khung) kín khung.
- **Bố cục 9:16:** Mẹ và Rô quay nhìn nhau cười ở vùng 28–58% Y dưới mảng tường 10 khung ảnh.
- **Chuyển động máy & tốc độ:** Lùi chậm 10% khoe trọn bức tường 10 tấm ảnh.
- **Diễn xuất (đúng 1 hành động):** Rô và mẹ quay sang nhìn nhau cười tít mắt đầy tự hào.
- **Mặt & đổi mặt:** `cuoi_nhe` → nhảy tách sang **`cuoi_tit`** đúng chữ *"phòng khách"* + Rô quay sang mỉm cười với mẹ.
- **Âm thanh:** BGM 3 tiếp.

#### S95 | 2:33.3 – 2:35.5 (2,2s) | Bối cảnh: `BC2` | Ánh sáng: `trong_nha_sang`
- **Lời thoại & phụ đề đỏ:** Sáng nào tôi cũng đứng chào ông *10 cái* rồi mới đi học.
- **Cỡ khung & góc máy:** Trung cảnh quay chếch sau vai Rô đeo balo đi học đứng trước bức tường 10 tấm ảnh, ngang mắt (0°). Hậu cảnh: 10 khung ảnh trên tường phòng khách sáng nắng kín khung.
- **Bố cục 9:16:** Rô bên trái (30–60% Y), bức tường 10 tấm ảnh sáng rực ở vùng 20–56% Y.
- **Chuyển động máy & tốc độ:** Trượt ngang nhẹ 8% sang bên phải.
- **Diễn xuất (đúng 1 hành động):** Rô đeo balo, giơ tay vẫy chào thật tươi (`tay_phai=(0,150,0)`) hướng về bức tường 10 tấm ảnh.
- **Mặt & đổi mặt:** `cuoi_tit` (giữ nguyên cả cảnh).
- **Âm thanh:** BGM 3 ấm áp rộn ràng nhẹ.

#### S96 | 2:35.5 – 2:39.0 (3,5s) | Bối cảnh: `BC2` | Ánh sáng: `trong_nha_sang`
- **Lời thoại & phụ đề đỏ:** Và cả *10 ông nội* cùng *cười* với tôi.
- **Cỡ khung & góc máy:** CẢNH CHỐT CUỐI (giữ 3,5s): Trung-cận trực diện bức tường 10 khung ảnh nắng sáng ấm áp (0°). Hậu cảnh: tường gỗ ấm + 10 khung ảnh lấp kín khung.
- **Bố cục 9:16:** Cả 10 bức ảnh xếp đều vùng 20–60% Y — trong mỗi bức ảnh, ông nội quay lưng áo nâu nhưng tấm bảng gỗ sau lưng đều vẽ khuôn mặt ông đang cười híp mắt nhìn thẳng ra phía Rô.
- **Chuyển động máy & tốc độ:** Lùi chậm êm ái 8% giữ hình ổn định ấm áp cho trọn câu kết.
- **Diễn xuất (đúng 1 hành động):** Ánh nắng sáng dịu quét nhẹ qua 10 khung ảnh; cả 10 khuôn mặt ông nội trên bảng phấn đều cười tươi rạng rỡ.
- **Mặt & đổi mặt:** `cuoi_tit` (giữ nguyên cả cảnh) | Ký hiệu 2D: `phu_hieu="lap_lanh"`.
- **Âm thanh:** BGM 3 kết nhẹ trọn vẹn (fade out 0.5s cuối); SFX tiếng *ting* ấm áp nhẹ.

---

## Phần 5 — Kế hoạch Âm thanh (`audio_test.json`) & Phụ đề (`sub_test.srt`)

### 5.1. Mảng nhạc nền (BGM) & Mốc ngắt nhạc (`duck`)
| Mảng | Thời gian | Vai trò & Không khí | File tham chiếu |
|---|---|---|---|
| `bgm_1` | `0:00.0 – 1:08.5` | Chặng 1–2: Nhạc đời thường nhẹ nhàng, tò mò tinh nghịch | `audio/bgm_1_doi_thuong.mp3` |
| `bgm_2` | `1:09.0 – 2:28.5` | Chặng 3: Piano & dây trầm buồn sâu lắng, dâng ấm áp từ lúc lật ảnh | `audio/bgm_2_piano_cam_xuc.mp3` |
| `bgm_3` | `2:28.5 – 2:39.0` | Chặng 4: Nhạc ấm áp, tươi sáng dịu dàng chốt phim | `audio/bgm_3_am_ap_ket.mp3` |
| **`duck #1`** | **`1:19.0 – 1:19.6`** | **Ngắt nhạc 0,6s** đúng lúc đêm thứ 5 ông nội bắt đầu từ từ quay lưng | `volume: 0.0` |
| **`duck #2`** | **`1:37.6 – 1:38.1`** | **Ngắt nhạc 0,5s** ngay khoảnh khắc Rô phát hiện tấm bảng gỗ sau lưng ông | `volume: 0.0` |

### 5.2. Danh sách Tiếng động (SFX) gắn theo giây
| Mốc giây | Cảnh | File SFX | Mô tả |
|---:|---|---|---|
| `0:00.0` | `S01` | `audio/sfx/vut_nhe.wav` | Tiếng vút nhẹ mở đầu cảnh #1 |
| `0:02.1` | `S02` | `audio/sfx/xoet_nhe.wav` | Hiệu ứng hình trong ảnh tự quay lưng |
| `0:07.8` | `S05` | `audio/sfx/ting_nhe.wav` | Tiếng ting nhẹ khi thấy ảnh còn cười |
| `0:09.6` | `S06` | `audio/sfx/go_ban_nhe.wav` | Tiếng đặt sổ lên bàn trực ban |
| `0:18.8` | `S11` | `audio/sfx/lat_trang.wav` | Tiếng mở bìa sổ ảnh |
| `0:19.8` | `S12` | `audio/sfx/lat_trang.wav` | Lật trang sổ 1 |
| `0:20.5` | `S13` | `audio/sfx/lat_trang.wav` | Lật trang sổ 2 |
| `0:21.5` | `S14` | `audio/sfx/khap_so.wav` | Tiếng khép sổ ảnh |
| `0:23.9` | `S16` | `audio/sfx/dong_tu.wav` | Tiếng đóng cánh tủ cất ảnh |
| `0:27.1` | `S19` | `audio/sfx/viet_phan.wav` | Tiếng phấn vẽ lên biển hiệu |
| `0:40.9` | `S27` | `audio/sfx/chup_anh_tach.wav` | Mẹ bấm máy chụp ảnh sinh nhật |
| `0:42.5` | `S28` | `audio/sfx/chup_anh_tach.wav` | Tách ảnh năm 6 tuổi |
| `0:43.1` | `S29` | `audio/sfx/chup_anh_tach.wav` | Tách ảnh tua nhanh |
| `0:43.7` | `S30` | `audio/sfx/chup_anh_tach.wav` | Tách ảnh tua nhanh |
| `0:44.3` | `S31` | `audio/sfx/lat_trang.wav` | Tiếng xòe 10 tấm ảnh |
| `1:03.9` | `S42` | `audio/sfx/chup_anh_tach.wav` | Tách ảnh năm 15 tuổi |
| `1:06.2` | `S44` | `audio/sfx/dong_ngan_ban.wav` | Rô đẩy sập ngăn bàn giận dữ |
| `1:09.2` | `S46` | `audio/sfx/gio_dong_nhe.wav` | Tiếng gió mùa đông lạnh |
| `1:13.5` | `S48` | `audio/sfx/dong_ho_tich_tac.wav` | Tiếng đồng hồ tích tắc đêm khuya |
| `1:18.2` | `S50` | `audio/sfx/khung_anh_rung.wav` | Tiếng khung ảnh rung có động tĩnh |
| `1:20.2` | `S52` | `audio/sfx/xoet_tram.wav` | Tiếng hình ông từ từ quay lưng |
| `1:22.1` | `S53` | `audio/sfx/but_roi.wav` | Tiếng cây bút tuột tay rơi xuống bàn |
| `1:24.3` | `S55` | `audio/sfx/buoc_chan_go.wav` | Tiếng bước chân lặng lẽ |
| `1:30.0` | `S58` | `audio/sfx/keo_ngan_ban.wav` | Tiếng kéo ngăn bàn lấy ảnh |
| `1:33.8` | `S60` | `audio/sfx/lat_trang.wav` | Rút tấm ảnh 6 tuổi |
| `1:38.1` | `S63` | `audio/sfx/ting_sang.wav` | Khoảnh khắc phát hiện tấm bảng gỗ sau lưng ông |
| `1:46.7` | `S67` | `audio/sfx/trai_anh_nhanh.wav` | Tiếng trải 9 tấm ảnh ra bàn |
| `1:51.6` | `S70` | `audio/sfx/lat_trang.wav` | Nhặt tấm ảnh 7 tuổi |
| `1:54.1` | `S72` | `audio/sfx/lat_trang.wav` | Chuyển sang tấm ảnh 11 tuổi |
| `1:57.1` | `S73` | `audio/sfx/lat_trang.wav` | Chuyển sang tấm ảnh 12 tuổi |
| `2:05.2` | `S78` | `audio/sfx/xoet_nhe.wav` | Ông giấu tấm bảng dưới lưng áo nâu |
| `2:08.4` | `S79` | `audio/sfx/chup_anh_tach.wav` | Mẹ bấm máy đúng lúc ông rút bảng |
| `2:14.1` | `S83` | `audio/sfx/viet_phan.wav` | Ông vẽ nụ cười bằng phấn trắng |
| `2:22.3` | `S88` | `audio/sfx/buoc_chan_chay.wav` | Rô chạy ra xưởng |
| `2:23.1` | `S88` | `audio/sfx/mo_cua_ket.wav` | Đẩy cửa xưởng vẽ |
| `2:31.6` | `S93` | `audio/sfx/treo_khung.wav` | Treo khung ảnh thứ 10 lên tường |
| `2:36.5` | `S96` | `audio/sfx/ting_nhe.wav` | Tiếng ting ấm áp chốt phim |

### 5.3. Lệnh hậu kỳ chuẩn 1 lệnh (`scripts/ghep_final.py`)
```powershell
python scripts/ghep_final.py render_test.mp4 --voice voice_test.m4a --audio-plan tap-test/audio_test.json --srt tap-test/sub_test.srt --name tap_test
```

### 5.4. Kiểm soát chất lượng 6 Mảng trước bàn giao
- [x] Tổng số cảnh: **96 cảnh** (`1,66s/cảnh`), **92,7%** nằm trong `1,0–2,5s`, **100% cắt thẳng**.
- [x] Chỉ có **2 cảnh lộ bài** (`S65` 3,5s, `S72` 3,0s) và **1 cảnh chốt cuối** (`S96` 3,5s) giữ dài trên 2,5s; **0 cảnh** dài quá 2,5s ngoài ý muốn.
- [x] **100% cảnh** có chuyển động máy quay (cảnh #1 bay/lướt vào mạnh; các cảnh đọc chữ tiến siêu chậm 3%).
- [x] **0 cặp cảnh liền nhau** trùng cả bối cảnh, cỡ khung và chiều nhìn.
- [x] Mặt nhân vật chính luôn đặt ở **25–42% Y**, đồ vật/chữ đọc ở **20–60% Y** (tránh tuyệt đối vùng phụ đề 66–70% Y); `use_dof = False`.
- [x] Mọi tên biểu cảm khớp 100% `scripts/bieu_cam_gneef.py`, mọi chế độ ánh sáng khớp 100% `scripts/chat_kenh.py`.
- [x] `sub_test.srt` đã kiểm định parse thành công qua `scripts/ghep_final.py` (`doc_srt_thanh_cum`), giữ chữ thường đúng chính tả + tô đỏ `*từ khóa*`.
