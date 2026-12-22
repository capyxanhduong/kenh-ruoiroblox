# Quy trình sản xuất Ruồi Roblox

## Cài một lần
1. Mở Roblox Studio, tạo place Baseplate, lưu `ruoi.rbxl` (ngoài Git).
2. `.\tools\rojo.exe serve` → Studio: tab Plugins → Rojo → Connect.
3. Asset Manager → Import `assets/ruoi_36_faces_6x6.png` → Copy Asset ID →
   dán vào `FaceRig2D.ATLAS_ID` (`"rbxassetid://<id>"`). Chưa dán thì hiện mặt vẽ tạm.
4. (Tuỳ chọn) Muốn thay tóc bằng Hair Accessory catalog: thêm `tên_kiểu = assetId` vào `HairLibrary.ASSETS`,
   chạy `Showcase21Cast.run()` trong Edit mode (tự nạp vào `ReplicatedStorage.HairCache`), lưu place.

## Duyệt dàn nhân vật
Command Bar: `require(game.ReplicatedStorage.Shared.Showcase21Cast).run()`
rồi `.back()`, `.threeQuarter()`, `.front()`.
Chụp chính diện lưu `cast_library/bang-21-nhan-vat-ruoi.jpg`; sau lưng lưu `bang-10-nu-sau-lung.jpg`.

## Mỗi tập
| Bước | Việc | Ra |
|---|---|---|
| 1 | Đọc bảng nhân vật + biểu cảm, chọn vai | danh sách vai trong `tap/<tap>.md` |
| 2 | Kịch bản móc xích: hook 3s đầu, mỗi cảnh đẩy sang cảnh sau, kết có cú lật | `tap/<tap>.md` |
| 3 | `Cutlist_<Tap>.luau`: 1.4–1.8s/shot, lia máy đa dạng, mặt và động tác đổi theo thoại | Cutlist |
| 4 | Sửa `EPISODE` trong FilmRunner, Play | diễn thử |
| 5 | OBS quay cửa sổ game (canvas 9:16 cắt giữa), Record → bấm `P` | bản quay |
| 6 | `python scripts/ghep_final.py <bản quay> --voice voice.mp3 --music nhac.mp3 --name <tap>` | mp4 1080x1920 |

## Tự kiểm trước khi gửi duyệt
- Không shot nào đứng yên; không có shot ngoài 1.4–1.8s (FilmRunner cảnh báo ở Output).
- Tóc, kính, váy không xuyên người khi diễn; mặt đúng cảm xúc câu thoại.
- Âm lượng -15 LUFS, chớp xanh không lọt vào video.
