"""Ghép 3 sheet biểu cảm 4x3 trong assets/refs thành atlas 6x6 nền trong suốt.

Mã 01..36 đọc theo hàng: sheet A = 01-12, B = 13-24, C = 25-36.
Atlas 1020x1020 (ô 170px) để Roblox không tự thu nhỏ khi upload.
"""
from pathlib import Path

from PIL import Image

ROOT = Path(__file__).resolve().parents[1]
SHEETS = ["bieu_cam_sheet_A_01-12.png", "bieu_cam_sheet_B_13-24.png", "bieu_cam_sheet_C_25-36.png"]
SRC_CELL, INSET, OUT_CELL = 576, 8, 170


def key_background(cell, sparkle):
    """Xoá nền màu da (để ô mặt đè lên đầu #FFE0B2 không lộ viền)."""
    px = cell.load()
    bg = px[24, 24][:3]
    w, h = cell.size
    for y in range(h):
        for x in range(w):
            r, g, b, _ = px[x, y]
            dist = max(abs(r - bg[0]), abs(g - bg[1]), abs(b - bg[2]))
            alpha = max(0, min(255, int((dist - 8) * 255 / 20)))
            # dấu sao trang trí ở góc ô cuối mỗi sheet: bỏ phần màu kem, giữ nét đen
            if sparkle and x > 408 and y > 408 and min(r, g, b) > 150:
                alpha = 0
            px[x, y] = (r, g, b, alpha)
    return cell


def main():
    atlas = Image.new("RGBA", (OUT_CELL * 6, OUT_CELL * 6), (0, 0, 0, 0))
    code = 0
    for name in SHEETS:
        sheet = Image.open(ROOT / "assets" / "refs" / name).convert("RGBA")
        assert sheet.size == (SRC_CELL * 4, SRC_CELL * 3), (name, sheet.size)
        for i in range(12):
            x, y = (i % 4) * SRC_CELL, (i // 4) * SRC_CELL
            cell = sheet.crop((x + INSET, y + INSET, x + SRC_CELL - INSET, y + SRC_CELL - INSET))
            cell = key_background(cell, sparkle=(i == 11)).resize((OUT_CELL, OUT_CELL), Image.LANCZOS)
            atlas.paste(cell, ((code % 6) * OUT_CELL, (code // 6) * OUT_CELL))
            code += 1
    out = ROOT / "assets" / "ruoi_36_faces_6x6.png"
    atlas.save(out)
    print("OK", out, atlas.size, code, "faces")


if __name__ == "__main__":
    main()
