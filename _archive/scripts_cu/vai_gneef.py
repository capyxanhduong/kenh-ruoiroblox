"""Vật liệu vải & bề mặt thật 1024x1024 chuẩn DNA @Gneef cho Blender 5.3.

Tự sinh 13 bộ texture albedo + bump map nhẹ bằng Pillow vào cache cục bộ
`assets/textures_gneef/` (đã ignore trong `.gitignore`).
- Vật liệu lặp bề mặt dùng tọa độ `Object` để giữ đúng tỷ lệ mét thực (không kéo giãn).
- Chỉ tường nội thất có phào chân/trần (`wall_teal_trim`, `wall_cream_trim`) dùng `Generated`.
- CẤM vật liệu nhựa 1 màu phẳng trên trang phục và bề mặt bối cảnh.

Chạy độc lập để sinh trước toàn bộ 13 bộ texture mặc định:
    python scripts/vai_gneef.py
"""
from __future__ import annotations

import hashlib
import math
import random
import subprocess
import sys
from pathlib import Path
from typing import Optional, Tuple

ROOT = Path(__file__).resolve().parents[1]
CACHE_DIR = ROOT / "assets" / "textures_gneef"
TEX_SIZE = 1024

RGB = Tuple[int, int, int]

DEFAULT_PALETTES = {
    "ribbed_knit": ("#D98E73", "#B96E54"),
    "plaid": ("#A8956A", "#7C2D12"),
    "floral": ("#FDF2F8", "#FB7E6B"),
    "jeans": ("#3B5B85", "#273F60"),
    "striped_track": ("#1F2937", "#F9FAFB"),
    "wood_planks": ("#B5835A", "#8B5E3C"),
    "studded_soil": ("#7A5230", "#5C3C20"),
    "white_fence": ("#F5F6F8", "#DCE1E8"),
    "wall_teal_trim": ("#2A7B88", "#F8FAFC"),
    "wall_cream_trim": ("#F5ECD7", "#FFFFFF"),
    "house_siding": ("#2A7B88", "#1E5B66"),
    "grass_fresh": ("#5DBE56", "#3E983A"),
    "roof_shingles": ("#355C7D", "#233E56"),
}

# Chỉ tường nội thất có phào chân/trần dùng Generated; mọi vật liệu lặp khác dùng Object (mét thực)
GENERATED_UV_KINDS = {"wall_teal_trim", "wall_cream_trim"}


def hex_to_rgb(color: str | RGB) -> RGB:
    if isinstance(color, tuple):
        return (int(color[0]), int(color[1]), int(color[2]))
    h = color.strip().lstrip("#")
    if len(h) == 3:
        h = "".join(c * 2 for c in h)
    return (int(h[0:2], 16), int(h[2:4], 16), int(h[4:6], 16))


def _clamp(v: float) -> int:
    return max(0, min(255, int(round(v))))


def _shade(rgb: RGB, factor: float) -> RGB:
    return (_clamp(rgb[0] * factor), _clamp(rgb[1] * factor), _clamp(rgb[2] * factor))


def _blend(c1: RGB, c2: RGB, t: float) -> RGB:
    return (
        _clamp(c1[0] * (1.0 - t) + c2[0] * t),
        _clamp(c1[1] * (1.0 - t) + c2[1] * t),
        _clamp(c1[2] * (1.0 - t) + c2[2] * t),
    )


def _tile_noise(size: int, seed: int, tile: int = 128, spread: int = 14):
    """Tạo nhiễu sợi vải nhẹ dạng tile nhanh (không chạy vòng lặp 1M pixel)."""
    from PIL import Image

    rng = random.Random(seed)
    patch = Image.new("L", (tile, tile), 128)
    data = [128 + rng.randint(-spread, spread) for _ in range(tile * tile)]
    patch.putdata(data)
    out = Image.new("L", (size, size), 128)
    for y in range(0, size, tile):
        for x in range(0, size, tile):
            out.paste(patch, (x, y))
    return out


def _apply_micro_grain(color_img, noise_l, strength: float = 0.08):
    """Trộn nhẹ hạt sợi vào ảnh màu để bề mặt không bao giờ phẳng như nhựa."""
    from PIL import Image, ImageChops

    gray_rgb = Image.merge("RGB", (noise_l, noise_l, noise_l))
    return Image.blend(color_img, ImageChops.hard_light(color_img, gray_rgb), strength)


def _gen_ribbed_knit(base: RGB, accent: RGB, size: int):
    """Áo len dệt gân dọc dày (`rib_w = 28`) chống moiré ở 360p/1080p."""
    from PIL import Image, ImageDraw, ImageFilter
    col = Image.new("RGB", (size, size), base)
    bmp = Image.new("L", (size, size), 128)
    dc = ImageDraw.Draw(col)
    db = ImageDraw.Draw(bmp)

    rib_w = 28
    dark = _shade(base, 0.76)
    light = _shade(base, 1.09)
    stitch_col = _blend(base, accent, 0.28)

    for x in range(0, size, rib_w):
        half = rib_w // 2
        dc.rectangle([x, 0, x + half, size], fill=light)
        dc.rectangle([x + half, 0, x + rib_w - 1, size], fill=dark)
        db.rectangle([x, 0, x + half, size], fill=202)
        db.rectangle([x + half, 0, x + rib_w - 1, size], fill=70)

    # Mũi đan chữ V rõ nét dọc theo gân len
    step_y = 22
    for x in range(0, size, rib_w):
        cx = x + rib_w // 4
        for y in range(0, size, step_y):
            dc.line([(cx - 5, y), (cx, y + 9), (cx + 5, y)], fill=stitch_col, width=2)
            db.line([(cx - 5, y), (cx, y + 9), (cx + 5, y)], fill=232, width=2)

    noise = _tile_noise(size, seed=101, spread=16)
    col = _apply_micro_grain(col, noise, 0.13)
    bmp = Image.blend(bmp.filter(ImageFilter.GaussianBlur(1.4)), noise, 0.18)
    return col, bmp


def _gen_plaid(base: RGB, accent: RGB, size: int):
    """Sơ mi caro sắc nét + vân dệt vải cotton."""
    from PIL import Image, ImageDraw, ImageFilter
    col = Image.new("RGB", (size, size), base)
    dc = ImageDraw.Draw(col)
    mid = _blend(base, accent, 0.55)
    fine = _shade(accent, 0.72)
    cream = _blend(base, (250, 248, 240), 0.55)

    cell = 128
    for i in range(0, size, cell):
        dc.rectangle([i, 0, i + 34, size], fill=mid)
        dc.rectangle([i + 56, 0, i + 66, size], fill=cream)
        dc.rectangle([i + 92, 0, i + 98, size], fill=fine)
    overlay = Image.new("RGB", (size, size), base)
    do = ImageDraw.Draw(overlay)
    for j in range(0, size, cell):
        do.rectangle([0, j, size, j + 34], fill=mid)
        do.rectangle([0, j + 56, size, j + 66], fill=cream)
        do.rectangle([0, j + 92, size, j + 98], fill=fine)
    col = Image.blend(col, overlay, 0.5)

    bmp = Image.new("L", (size, size), 128)
    db = ImageDraw.Draw(bmp)
    for k in range(0, size, 6):
        db.line([(k, 0), (k, size)], fill=152, width=1)
        db.line([(0, k), (size, k)], fill=110, width=1)
    noise = _tile_noise(size, seed=202, spread=14)
    col = _apply_micro_grain(col, noise, 0.10)
    bmp = Image.blend(bmp, noise, 0.25).filter(ImageFilter.GaussianBlur(0.6))
    return col, bmp


def _gen_floral(base: RGB, accent: RGB, size: int):
    """Váy hoa / tạp dề nền cotton tươi + họa tiết hoa lá sạch kiểu @Gneef."""
    from PIL import Image, ImageDraw, ImageFilter
    col = Image.new("RGB", (size, size), base)
    bmp = Image.new("L", (size, size), 128)
    dc = ImageDraw.Draw(col)
    db = ImageDraw.Draw(bmp)

    leaf_col = (106, 168, 114)
    center_col = (252, 211, 77)
    petal_alt = _blend(accent, (255, 255, 255), 0.35)

    rng = random.Random(303)
    grid = 128
    for gy in range(0, size, grid):
        for gx in range(0, size, grid):
            cx = gx + grid // 2 + rng.randint(-18, 18)
            cy = gy + grid // 2 + rng.randint(-18, 18)
            r = rng.randint(14, 20)
            pcol = accent if (gx // grid + gy // grid) % 2 == 0 else petal_alt
            for ang in (-0.6, 2.5):
                lx = cx + int(math.cos(ang) * (r * 1.4))
                ly = cy + int(math.sin(ang) * (r * 1.4))
                dc.ellipse([lx - 10, ly - 6, lx + 10, ly + 6], fill=leaf_col)
            for k in range(5):
                a = k * (2 * math.pi / 5)
                px = cx + int(math.cos(a) * (r * 0.72))
                py = cy + int(math.sin(a) * (r * 0.72))
                pr = int(r * 0.56)
                dc.ellipse([px - pr, py - pr, px + pr, py + pr], fill=pcol)
                db.ellipse([px - pr, py - pr, px + pr, py + pr], fill=158)
            cr = int(r * 0.38)
            dc.ellipse([cx - cr, cy - cr, cx + cr, cy + cr], fill=center_col)
            db.ellipse([cx - cr, cy - cr, cx + cr, cy + cr], fill=178)

    for k in range(0, size, 8):
        db.line([(k, 0), (k, size)], fill=136, width=1)
        db.line([(0, k), (size, k)], fill=120, width=1)
    noise = _tile_noise(size, seed=304, spread=12)
    col = _apply_micro_grain(col, noise, 0.08)
    bmp = Image.blend(bmp.filter(ImageFilter.GaussianBlur(0.8)), noise, 0.25)
    return col, bmp


def _gen_jeans(base: RGB, accent: RGB, size: int):
    """Quần jeans với vân dệt chéo twill tương phản rõ hơn + đường chỉ nổi."""
    from PIL import Image, ImageDraw, ImageFilter
    col = Image.new("RGB", (size, size), base)
    bmp = Image.new("L", (size, size), 124)
    dc = ImageDraw.Draw(col)
    db = ImageDraw.Draw(bmp)

    twill_light = _blend(base, (226, 238, 252), 0.25)
    twill_dark = _shade(base, 0.76)

    step = 10
    for i in range(-size, size * 2, step):
        dc.line([(i, 0), (i - size, size)], fill=twill_light, width=3)
        dc.line([(i + 5, 0), (i + 5 - size, size)], fill=twill_dark, width=3)
        db.line([(i, 0), (i - size, size)], fill=182, width=3)
        db.line([(i + 5, 0), (i + 5 - size, size)], fill=84, width=3)

    stitch = (224, 170, 92)
    for sx in (28, 44):
        for sy in range(0, size, 26):
            dc.line([(sx, sy), (sx, sy + 15)], fill=stitch, width=3)
            db.line([(sx, sy), (sx, sy + 15)], fill=226, width=3)

    noise = _tile_noise(size, seed=404, spread=22)
    col = _apply_micro_grain(col, noise, 0.17)
    bmp = Image.blend(bmp, noise, 0.28).filter(ImageFilter.GaussianBlur(0.5))
    return col, bmp


def _gen_striped_track(base: RGB, accent: RGB, size: int):
    """Quần thể thao sọc dọc sắc nét trên nền vải thun micro-mesh."""
    from PIL import Image, ImageDraw, ImageFilter
    col = Image.new("RGB", (size, size), base)
    bmp = Image.new("L", (size, size), 126)
    dc = ImageDraw.Draw(col)
    db = ImageDraw.Draw(bmp)

    cx = size // 2
    for offset in (-34, 14):
        dc.rectangle([cx + offset, 0, cx + offset + 20, size], fill=accent)
        db.rectangle([cx + offset, 0, cx + offset + 20, size], fill=162)

    for y in range(0, size, 8):
        db.line([(0, y), (size, y)], fill=115, width=1)
    for x in range(0, size, 8):
        db.line([(x, 0), (x, size)], fill=138, width=1)

    noise = _tile_noise(size, seed=505, spread=12)
    col = _apply_micro_grain(col, noise, 0.09)
    bmp = Image.blend(bmp, noise, 0.22).filter(ImageFilter.GaussianBlur(0.5))
    return col, bmp


def _gen_wood_planks(base: RGB, accent: RGB, size: int):
    """Ván gỗ ấm với đường ghép tấm và thớ gỗ tự nhiên."""
    from PIL import Image, ImageDraw, ImageFilter
    col = Image.new("RGB", (size, size), base)
    bmp = Image.new("L", (size, size), 145)
    dc = ImageDraw.Draw(col)
    db = ImageDraw.Draw(bmp)

    rng = random.Random(606)
    planks = 8
    ph = size // planks
    seam_col = _shade(accent, 0.55)

    for idx in range(planks):
        y0 = idx * ph
        y1 = y0 + ph - 1
        tone = 0.92 + rng.random() * 0.16
        pcol = _shade(base, tone)
        dc.rectangle([0, y0, size, y1], fill=pcol)
        for g in range(10):
            gy = y0 + 8 + int((ph - 16) * g / 10)
            gcol = _shade(pcol, 0.90 if g % 2 == 0 else 1.06)
            pts = [(x, gy + int(math.sin(x * 0.015 + idx + g) * 3)) for x in range(0, size + 64, 64)]
            dc.line(pts, fill=gcol, width=2)
            db.line(pts, fill=160 if g % 2 == 0 else 130, width=2)
        dc.rectangle([0, y1 - 3, size, y1], fill=seam_col)
        db.rectangle([0, y1 - 3, size, y1], fill=45)
        jx = ((idx * 370) + 180) % size
        dc.rectangle([jx, y0, jx + 3, y1], fill=seam_col)
        db.rectangle([jx, y0, jx + 3, y1], fill=55)

    noise = _tile_noise(size, seed=607, spread=14)
    col = _apply_micro_grain(col, noise, 0.10)
    bmp = Image.blend(bmp.filter(ImageFilter.GaussianBlur(0.8)), noise, 0.18)
    return col, bmp


def _gen_studded_soil(base: RGB, accent: RGB, size: int):
    """Đất vườn có đinh vuông đặc trưng (studded soil plot)."""
    from PIL import Image, ImageDraw, ImageFilter
    col = Image.new("RGB", (size, size), base)
    bmp = Image.new("L", (size, size), 110)
    dc = ImageDraw.Draw(col)
    db = ImageDraw.Draw(bmp)

    rng = random.Random(707)
    for _ in range(900):
        x = rng.randint(0, size - 1)
        y = rng.randint(0, size - 1)
        r = rng.randint(3, 10)
        sc = _shade(base if rng.random() > 0.4 else accent, 0.85 + rng.random() * 0.3)
        dc.ellipse([x - r, y - r, x + r, y + r], fill=sc)

    step = 64
    stud = 26
    pad = (step - stud) // 2
    stud_top = _shade(base, 1.12)
    stud_edge = _shade(accent, 0.72)
    for y in range(0, size, step):
        for x in range(0, size, step):
            x0, y0 = x + pad, y + pad
            x1, y1 = x0 + stud, y0 + stud
            dc.rectangle([x0 - 2, y0 - 2, x1 + 2, y1 + 2], fill=stud_edge)
            dc.rectangle([x0, y0, x1, y1], fill=stud_top)
            db.rectangle([x0 - 2, y0 - 2, x1 + 2, y1 + 2], fill=80)
            db.rectangle([x0, y0, x1, y1], fill=225)

    noise = _tile_noise(size, seed=708, spread=20)
    col = _apply_micro_grain(col, noise, 0.14)
    bmp = Image.blend(bmp.filter(ImageFilter.GaussianBlur(1.0)), noise, 0.22)
    return col, bmp


def _gen_white_fence(base: RGB, accent: RGB, size: int):
    """Hàng rào gỗ sơn trắng sạch có rãnh dọc và thớ gỗ mịn."""
    from PIL import Image, ImageDraw, ImageFilter
    col = Image.new("RGB", (size, size), base)
    bmp = Image.new("L", (size, size), 155)
    dc = ImageDraw.Draw(col)
    db = ImageDraw.Draw(bmp)

    slat_w = 128
    for x in range(0, size, slat_w):
        dc.rectangle([x, 0, x + slat_w - 6, size], fill=base)
        dc.rectangle([x + slat_w - 6, 0, x + slat_w - 1, size], fill=accent)
        db.rectangle([x + slat_w - 6, 0, x + slat_w - 1, size], fill=60)
        for gx in range(x + 12, x + slat_w - 12, 18):
            dc.line([(gx, 0), (gx, size)], fill=_blend(base, accent, 0.18), width=1)
            db.line([(gx, 0), (gx, size)], fill=145, width=1)

    noise = _tile_noise(size, seed=808, spread=8)
    col = _apply_micro_grain(col, noise, 0.06)
    bmp = Image.blend(bmp.filter(ImageFilter.GaussianBlur(0.8)), noise, 0.14)
    return col, bmp


def _gen_wall_trim(base: RGB, trim: RGB, size: int):
    """Tường nội thất sơn mịn (xanh cổ vịt / kem) kèm phào chỉ trắng dưới chân & trên trần."""
    from PIL import Image, ImageDraw, ImageFilter
    col = Image.new("RGB", (size, size), base)
    bmp = Image.new("L", (size, size), 132)
    dc = ImageDraw.Draw(col)
    db = ImageDraw.Draw(bmp)

    trim_shadow = _shade(trim, 0.86)
    dc.rectangle([0, 0, size, 64], fill=trim)
    dc.rectangle([0, 64, size, 72], fill=trim_shadow)
    db.rectangle([0, 0, size, 64], fill=205)
    db.rectangle([0, 64, size, 72], fill=95)

    wain_top = int(size * 0.72)
    dc.rectangle([0, wain_top, size, size], fill=trim)
    dc.rectangle([0, wain_top - 10, size, wain_top], fill=trim_shadow)
    db.rectangle([0, wain_top, size, size], fill=200)
    db.rectangle([0, wain_top - 10, size, wain_top], fill=100)

    panel_w = 256
    for x in range(0, size, panel_w):
        box = [x + 28, wain_top + 28, x + panel_w - 28, size - 48]
        dc.rectangle(box, outline=trim_shadow, width=6)
        db.rectangle(box, outline=115, width=6)

    noise = _tile_noise(size, seed=909, spread=9)
    col = _apply_micro_grain(col, noise, 0.07)
    bmp = Image.blend(bmp.filter(ImageFilter.GaussianBlur(0.9)), noise, 0.15)
    return col, bmp


def _gen_house_siding(base: RGB, accent: RGB, size: int):
    """Ván gỗ sơn ngang sạch kiểu nhà ngoại ô Roblox @Gneef."""
    from PIL import Image, ImageDraw, ImageFilter
    col = Image.new("RGB", (size, size), base)
    bmp = Image.new("L", (size, size), 150)
    dc = ImageDraw.Draw(col)
    db = ImageDraw.Draw(bmp)

    boards = 12
    bh = size // boards
    shadow = _shade(base, 0.78)
    highlight = _shade(base, 1.08)

    for i in range(boards):
        y0 = i * bh
        y1 = y0 + bh - 1
        tone = 0.96 + (i % 3) * 0.03
        dc.rectangle([0, y0, size, y1], fill=_shade(base, tone))
        dc.rectangle([0, y0, size, y0 + 4], fill=highlight)
        dc.rectangle([0, y1 - 6, size, y1], fill=shadow)
        db.rectangle([0, y0, size, y0 + 8], fill=188)
        db.rectangle([0, y1 - 7, size, y1], fill=62)
        # Đường vân sơn ngang rất mảnh
        for gy in range(y0 + 18, y1 - 12, 18):
            dc.line([(0, gy), (size, gy)], fill=_shade(base, 0.94), width=1)

    noise = _tile_noise(size, seed=1010, spread=10)
    col = _apply_micro_grain(col, noise, 0.08)
    bmp = Image.blend(bmp.filter(ImageFilter.GaussianBlur(0.8)), noise, 0.16)
    return col, bmp


def _gen_grass_fresh(base: RGB, accent: RGB, size: int):
    """Thảm cỏ xanh tươi có sợi & bụi nhỏ mềm, sạch sẽ không cũ bẩn."""
    from PIL import Image, ImageDraw, ImageFilter
    col = Image.new("RGB", (size, size), base)
    bmp = Image.new("L", (size, size), 124)
    dc = ImageDraw.Draw(col)
    db = ImageDraw.Draw(bmp)

    rng = random.Random(1111)
    light_blade = _shade(base, 1.15)
    dark_blade = _blend(base, accent, 0.65)

    # Các cụm cỏ mềm rải đều
    for _ in range(1800):
        x = rng.randint(0, size - 1)
        y = rng.randint(0, size - 1)
        h = rng.randint(8, 18)
        lean = rng.randint(-5, 5)
        c = light_blade if rng.random() > 0.45 else dark_blade
        dc.line([(x, y), (x + lean, y - h)], fill=c, width=3)
        db.line([(x, y), (x + lean, y - h)], fill=175 if c == light_blade else 105, width=3)

    noise = _tile_noise(size, seed=1112, spread=16)
    col = _apply_micro_grain(col, noise, 0.11)
    bmp = Image.blend(bmp.filter(ImageFilter.GaussianBlur(0.9)), noise, 0.24)
    return col, bmp


def _gen_roof_shingles(base: RGB, accent: RGB, size: int):
    """Ngói mái khối sạch, xếp lớp so le rõ ràng kiểu nhà ngoại ô @Gneef."""
    from PIL import Image, ImageDraw, ImageFilter
    col = Image.new("RGB", (size, size), base)
    bmp = Image.new("L", (size, size), 148)
    dc = ImageDraw.Draw(col)
    db = ImageDraw.Draw(bmp)

    rows = 8
    cols = 8
    rh = size // rows
    cw = size // cols
    seam = _shade(accent, 0.62)
    top_hl = _shade(base, 1.10)

    for r in range(rows):
        y0 = r * rh
        y1 = y0 + rh - 1
        offset = (cw // 2) if (r % 2 == 1) else 0
        for c_idx in range(-1, cols + 1):
            x0 = c_idx * cw + offset
            x1 = x0 + cw - 1
            tone = 0.94 + ((r * 3 + c_idx) % 4) * 0.04
            tile_col = _shade(base, tone)
            dc.rectangle([x0, y0, x1, y1], fill=tile_col)
            dc.rectangle([x0 + 3, y0 + 2, x1 - 3, y0 + 8], fill=top_hl)
            dc.rectangle([x0, y1 - 6, x1, y1], fill=seam)
            dc.rectangle([x1 - 4, y0, x1, y1], fill=seam)
            db.rectangle([x0, y0, x1, y0 + 10], fill=192)
            db.rectangle([x0, y1 - 7, x1, y1], fill=58)
            db.rectangle([x1 - 5, y0, x1, y1], fill=72)

    noise = _tile_noise(size, seed=1212, spread=11)
    col = _apply_micro_grain(col, noise, 0.08)
    bmp = Image.blend(bmp.filter(ImageFilter.GaussianBlur(0.8)), noise, 0.16)
    return col, bmp


GENERATORS = {
    "ribbed_knit": _gen_ribbed_knit,
    "plaid": _gen_plaid,
    "floral": _gen_floral,
    "jeans": _gen_jeans,
    "striped_track": _gen_striped_track,
    "wood_planks": _gen_wood_planks,
    "studded_soil": _gen_studded_soil,
    "white_fence": _gen_white_fence,
    "wall_teal_trim": _gen_wall_trim,
    "wall_cream_trim": _gen_wall_trim,
    "house_siding": _gen_house_siding,
    "grass_fresh": _gen_grass_fresh,
    "roof_shingles": _gen_roof_shingles,
}


def ensure_texture(
    kind: str,
    base_color: Optional[str | RGB] = None,
    accent_color: Optional[str | RGB] = None,
    size: int = TEX_SIZE,
    force: bool = False,
) -> Tuple[Path, Path]:
    """Đảm bảo cặp ảnh (color_png, bump_png) 1024x1024 tồn tại trong cache cục bộ."""
    if kind not in GENERATORS:
        raise ValueError(f"Không hỗ trợ loại vật liệu '{kind}'. Hỗ trợ: {sorted(GENERATORS)}")

    def_base, def_accent = DEFAULT_PALETTES[kind]
    rgb_base = hex_to_rgb(base_color or def_base)
    rgb_accent = hex_to_rgb(accent_color or def_accent)

    sig = ""
    if base_color is not None or accent_color is not None:
        raw = f"{rgb_base}_{rgb_accent}_{size}".encode("utf-8")
        sig = "_" + hashlib.md5(raw).hexdigest()[:8]

    CACHE_DIR.mkdir(parents=True, exist_ok=True)
    color_path = CACHE_DIR / f"{kind}{sig}_color.png"
    bump_path = CACHE_DIR / f"{kind}{sig}_bump.png"

    if force or not color_path.exists() or not bump_path.exists():
        try:
            col_img, bmp_img = GENERATORS[kind](rgb_base, rgb_accent, size)
            col_img.save(color_path, optimize=True)
            bmp_img.save(bump_path, optimize=True)
        except ModuleNotFoundError:
            # Khi chạy trong Python tích hợp của Blender 5.3 không có Pillow, tự gọi Python hệ thống sinh cache
            b_hex = "#{:02x}{:02x}{:02x}".format(*rgb_base)
            a_hex = "#{:02x}{:02x}{:02x}".format(*rgb_accent)
            subprocess.run(
                ["python", str(Path(__file__).resolve()), "--gen", kind, b_hex, a_hex, str(size)],
                check=True,
            )

    return color_path, bump_path


def sinh_tat_ca_mac_dinh(force: bool = False) -> dict[str, Tuple[Path, Path]]:
    """Sinh toàn bộ 13 bộ texture 1024x1024 mặc định vào `assets/textures_gneef/`."""
    return {kind: ensure_texture(kind, force=force) for kind in GENERATORS}


def tao_vat_lieu_gneef(
    ten: str,
    kind: str,
    base_color: Optional[str | RGB] = None,
    accent_color: Optional[str | RGB] = None,
    roughness: float = 0.72,
    bump_strength: float = 0.14,
    uv_scale: float = 1.0,
):
    """Tạo (hoặc lấy lại) Blender 5.3 Material dùng ảnh 1024x1024 + Bump map nhẹ."""
    import bpy

    if ten in bpy.data.materials:
        return bpy.data.materials[ten]

    color_path, bump_path = ensure_texture(kind, base_color=base_color, accent_color=accent_color)

    mat = bpy.data.materials.new(name=ten)
    mat.use_nodes = True
    nt = mat.node_tree
    nodes = nt.nodes
    links = nt.links
    nodes.clear()

    out = nodes.new("ShaderNodeOutputMaterial")
    out.location = (520, 0)

    bsdf = nodes.new("ShaderNodeBsdfPrincipled")
    bsdf.location = (220, 0)
    bsdf.inputs["Roughness"].default_value = roughness
    if "Specular IOR Level" in bsdf.inputs:
        bsdf.inputs["Specular IOR Level"].default_value = 0.25

    tex_coord = nodes.new("ShaderNodeTexCoord")
    tex_coord.location = (-680, 0)

    mapping = nodes.new("ShaderNodeMapping")
    mapping.location = (-480, 0)
    mapping.inputs["Scale"].default_value = (uv_scale, uv_scale, uv_scale)

    # Dùng Object cho vật liệu lặp bề mặt để giữ tỷ lệ mét thực; chỉ tường nội thất dùng Generated
    coord_socket = "Generated" if kind in GENERATED_UV_KINDS else "Object"
    links.new(tex_coord.outputs[coord_socket], mapping.inputs["Vector"])

    tex_col = nodes.new("ShaderNodeTexImage")
    tex_col.location = (-220, 140)
    tex_col.projection = "BOX"
    tex_col.projection_blend = 0.15
    tex_col.image = bpy.data.images.load(str(color_path), check_existing=True)
    tex_col.image.colorspace_settings.name = "sRGB"
    links.new(mapping.outputs["Vector"], tex_col.inputs["Vector"])
    links.new(tex_col.outputs["Color"], bsdf.inputs["Base Color"])

    tex_bmp = nodes.new("ShaderNodeTexImage")
    tex_bmp.location = (-220, -160)
    tex_bmp.projection = "BOX"
    tex_bmp.projection_blend = 0.15
    tex_bmp.image = bpy.data.images.load(str(bump_path), check_existing=True)
    tex_bmp.image.colorspace_settings.name = "Non-Color"
    links.new(mapping.outputs["Vector"], tex_bmp.inputs["Vector"])

    bump = nodes.new("ShaderNodeBump")
    bump.location = (20, -160)
    bump.inputs["Strength"].default_value = bump_strength
    bump.inputs["Distance"].default_value = 0.015
    links.new(tex_bmp.outputs["Color"], bump.inputs["Height"])
    links.new(bump.outputs["Normal"], bsdf.inputs["Normal"])

    links.new(bsdf.outputs["BSDF"], out.inputs["Surface"])
    return mat


def gan_vat_lieu_gneef(
    obj,
    kind: str,
    base_color: Optional[str | RGB] = None,
    accent_color: Optional[str | RGB] = None,
    roughness: float = 0.72,
    bump_strength: float = 0.14,
    uv_scale: float = 1.0,
    ten: Optional[str] = None,
):
    """Gắn trực tiếp vật liệu vải/bề mặt chuẩn @Gneef vào object Blender (tách tên theo uv_scale & roughness)."""
    mat_name = ten or f"Gneef_{kind}_{base_color or 'def'}_{accent_color or 'def'}_s{uv_scale:.2f}_r{roughness:.2f}"
    mat = tao_vat_lieu_gneef(
        ten=mat_name,
        kind=kind,
        base_color=base_color,
        accent_color=accent_color,
        roughness=roughness,
        bump_strength=bump_strength,
        uv_scale=uv_scale,
    )
    if obj.data.materials:
        obj.data.materials[0] = mat
    else:
        obj.data.materials.append(mat)
    return mat


if __name__ == "__main__":
    if len(sys.argv) >= 6 and sys.argv[1] == "--gen":
        _, _, k_arg, b_arg, a_arg, sz_arg = sys.argv[:6]
        ensure_texture(k_arg, base_color=b_arg, accent_color=a_arg, size=int(sz_arg), force=True)
    else:
        results = sinh_tat_ca_mac_dinh(force=True)
        for k, (cp, bp) in results.items():
            uv_mode = "Generated" if k in GENERATED_UV_KINDS else "Object"
            print(f"OK {k:16s} [{uv_mode:9s}] -> {cp.name} ({cp.stat().st_size // 1024} KB), {bp.name} ({bp.stat().st_size // 1024} KB)")
        print(f"Tong cong {len(results)} bo texture 1024x1024 tai {CACHE_DIR}")
