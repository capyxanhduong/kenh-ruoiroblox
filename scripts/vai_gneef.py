"""Vật liệu vải & bề mặt thật 1024x1024 chuẩn DNA @Gneef cho Blender 5.3.

Tự sinh bộ texture albedo + bump map nhẹ bằng Pillow vào cache cục bộ
`assets/textures_gneef/` (đã ignore trong `.gitignore`).
CẤM vật liệu nhựa 1 màu phẳng trên trang phục và bề mặt bối cảnh.

Chạy độc lập để sinh trước toàn bộ bộ texture mặc định:
    python scripts/vai_gneef.py
"""
from __future__ import annotations

import hashlib
import math
import random
from pathlib import Path
from typing import Optional, Tuple

from PIL import Image, ImageChops, ImageDraw, ImageFilter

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
}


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


def _tile_noise(size: int, seed: int, tile: int = 128, spread: int = 14) -> Image.Image:
    """Tạo nhiễu sợi vải nhẹ dạng tile nhanh (không chạy vòng lặp 1M pixel)."""
    rng = random.Random(seed)
    patch = Image.new("L", (tile, tile), 128)
    data = [128 + rng.randint(-spread, spread) for _ in range(tile * tile)]
    patch.putdata(data)
    out = Image.new("L", (size, size), 128)
    for y in range(0, size, tile):
        for x in range(0, size, tile):
            out.paste(patch, (x, y))
    return out


def _apply_micro_grain(color_img: Image.Image, noise_l: Image.Image, strength: float = 0.08) -> Image.Image:
    """Trộn nhẹ hạt sợi vào ảnh màu để bề mặt không bao giờ phẳng như nhựa."""
    gray_rgb = Image.merge("RGB", (noise_l, noise_l, noise_l))
    return Image.blend(color_img, ImageChops.hard_light(color_img, gray_rgb), strength)


def _gen_ribbed_knit(base: RGB, accent: RGB, size: int) -> Tuple[Image.Image, Image.Image]:
    """Áo len dệt gân dọc có rãnh nổi và vân sợi mềm."""
    col = Image.new("RGB", (size, size), base)
    bmp = Image.new("L", (size, size), 128)
    dc = ImageDraw.Draw(col)
    db = ImageDraw.Draw(bmp)

    rib_w = 16
    dark = _shade(base, 0.78)
    light = _shade(base, 1.08)
    stitch_col = _blend(base, accent, 0.25)

    for x in range(0, size, rib_w):
        dc.rectangle([x, 0, x + rib_w // 2, size], fill=light)
        dc.rectangle([x + rib_w // 2, 0, x + rib_w - 1, size], fill=dark)
        db.rectangle([x, 0, x + rib_w // 2, size], fill=195)
        db.rectangle([x + rib_w // 2, 0, x + rib_w - 1, size], fill=75)

    # Mũi đan chữ V nhỏ dọc theo gân
    step_y = 16
    for x in range(0, size, rib_w):
        cx = x + rib_w // 4
        for y in range(0, size, step_y):
            dc.line([(cx - 3, y), (cx, y + 6), (cx + 3, y)], fill=stitch_col, width=1)
            db.line([(cx - 3, y), (cx, y + 6), (cx + 3, y)], fill=230, width=1)

    noise = _tile_noise(size, seed=101, spread=18)
    col = _apply_micro_grain(col, noise, 0.14)
    bmp = Image.blend(bmp.filter(ImageFilter.GaussianBlur(1.2)), noise, 0.18)
    return col, bmp


def _gen_plaid(base: RGB, accent: RGB, size: int) -> Tuple[Image.Image, Image.Image]:
    """Sơ mi caro sắc nét + vân dệt vải cotton."""
    col = Image.new("RGB", (size, size), base)
    dc = ImageDraw.Draw(col)
    mid = _blend(base, accent, 0.55)
    fine = _shade(accent, 0.72)
    cream = _blend(base, (250, 248, 240), 0.55)

    cell = 128
    # Sọc ngang & dọc chồng lớp tạo ô caro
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

    # Vân dệt ngang dọc cho bump map
    bmp = Image.new("L", (size, size), 128)
    db = ImageDraw.Draw(bmp)
    for k in range(0, size, 6):
        db.line([(k, 0), (k, size)], fill=152, width=1)
        db.line([(0, k), (size, k)], fill=110, width=1)
    noise = _tile_noise(size, seed=202, spread=14)
    col = _apply_micro_grain(col, noise, 0.10)
    bmp = Image.blend(bmp, noise, 0.25).filter(ImageFilter.GaussianBlur(0.6))
    return col, bmp


def _gen_floral(base: RGB, accent: RGB, size: int) -> Tuple[Image.Image, Image.Image]:
    """Váy hoa / tạp dề nền cotton tươi + họa tiết hoa lá sạch kiểu @Gneef."""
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
            # 2 lá nhỏ
            for ang in (-0.6, 2.5):
                lx = cx + int(math.cos(ang) * (r * 1.4))
                ly = cy + int(math.sin(ang) * (r * 1.4))
                dc.ellipse([lx - 10, ly - 6, lx + 10, ly + 6], fill=leaf_col)
            # 5 cánh hoa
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

    # Sợi vải cotton nhẹ
    for k in range(0, size, 8):
        db.line([(k, 0), (k, size)], fill=136, width=1)
        db.line([(0, k), (size, k)], fill=120, width=1)
    noise = _tile_noise(size, seed=304, spread=12)
    col = _apply_micro_grain(col, noise, 0.08)
    bmp = Image.blend(bmp.filter(ImageFilter.GaussianBlur(0.8)), noise, 0.25)
    return col, bmp


def _gen_jeans(base: RGB, accent: RGB, size: int) -> Tuple[Image.Image, Image.Image]:
    """Quần jeans với vân dệt chéo twill + đường chỉ nổi nhẹ."""
    col = Image.new("RGB", (size, size), base)
    bmp = Image.new("L", (size, size), 124)
    dc = ImageDraw.Draw(col)
    db = ImageDraw.Draw(bmp)

    twill_light = _blend(base, (220, 232, 245), 0.16)
    twill_dark = _shade(base, 0.84)

    # Vân chéo 45 độ đặc trưng của vải denim
    step = 8
    for i in range(-size, size * 2, step):
        dc.line([(i, 0), (i - size, size)], fill=twill_light, width=2)
        dc.line([(i + 4, 0), (i + 4 - size, size)], fill=twill_dark, width=2)
        db.line([(i, 0), (i - size, size)], fill=165, width=2)
        db.line([(i + 4, 0), (i + 4 - size, size)], fill=98, width=2)

    # Đường chỉ đôi vàng đất dọc biên
    stitch = (218, 165, 92)
    for sx in (28, 42):
        for sy in range(0, size, 24):
            dc.line([(sx, sy), (sx, sy + 14)], fill=stitch, width=3)
            db.line([(sx, sy), (sx, sy + 14)], fill=220, width=3)

    noise = _tile_noise(size, seed=404, spread=22)
    col = _apply_micro_grain(col, noise, 0.16)
    bmp = Image.blend(bmp, noise, 0.30).filter(ImageFilter.GaussianBlur(0.5))
    return col, bmp


def _gen_striped_track(base: RGB, accent: RGB, size: int) -> Tuple[Image.Image, Image.Image]:
    """Quần thể thao sọc dọc sắc nét trên nền vải thun micro-mesh."""
    col = Image.new("RGB", (size, size), base)
    bmp = Image.new("L", (size, size), 126)
    dc = ImageDraw.Draw(col)
    db = ImageDraw.Draw(bmp)

    # Hai sọc thể thao trắng/nhấn chạy dọc giữa
    cx = size // 2
    for offset in (-34, 14):
        dc.rectangle([cx + offset, 0, cx + offset + 20, size], fill=accent)
        db.rectangle([cx + offset, 0, cx + offset + 20, size], fill=162)

    # Lưới thun nhỏ
    for y in range(0, size, 8):
        db.line([(0, y), (size, y)], fill=115, width=1)
    for x in range(0, size, 8):
        db.line([(x, 0), (x, size)], fill=138, width=1)

    noise = _tile_noise(size, seed=505, spread=12)
    col = _apply_micro_grain(col, noise, 0.09)
    bmp = Image.blend(bmp, noise, 0.22).filter(ImageFilter.GaussianBlur(0.5))
    return col, bmp


def _gen_wood_planks(base: RGB, accent: RGB, size: int) -> Tuple[Image.Image, Image.Image]:
    """Ván gỗ ấm với đường ghép tấm và thớ gỗ tự nhiên."""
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
        # Thớ gỗ gợn nhẹ
        for g in range(10):
            gy = y0 + 8 + int((ph - 16) * g / 10)
            gcol = _shade(pcol, 0.90 if g % 2 == 0 else 1.06)
            pts = []
            for x in range(0, size + 64, 64):
                pts.append((x, gy + int(math.sin(x * 0.015 + idx + g) * 3)))
            dc.line(pts, fill=gcol, width=2)
            db.line(pts, fill=160 if g % 2 == 0 else 130, width=2)
        # Khe ghép ván
        dc.rectangle([0, y1 - 3, size, y1], fill=seam_col)
        db.rectangle([0, y1 - 3, size, y1], fill=45)
        # Mối nối dọc lệch hàng
        jx = ((idx * 370) + 180) % size
        dc.rectangle([jx, y0, jx + 3, y1], fill=seam_col)
        db.rectangle([jx, y0, jx + 3, y1], fill=55)

    noise = _tile_noise(size, seed=607, spread=14)
    col = _apply_micro_grain(col, noise, 0.10)
    bmp = Image.blend(bmp.filter(ImageFilter.GaussianBlur(0.8)), noise, 0.18)
    return col, bmp


def _gen_studded_soil(base: RGB, accent: RGB, size: int) -> Tuple[Image.Image, Image.Image]:
    """Đất vườn có đinh vuông đặc trưng (studded soil plot)."""
    col = Image.new("RGB", (size, size), base)
    bmp = Image.new("L", (size, size), 110)
    dc = ImageDraw.Draw(col)
    db = ImageDraw.Draw(bmp)

    rng = random.Random(707)
    # Hạt đất tự nhiên
    for _ in range(900):
        x = rng.randint(0, size - 1)
        y = rng.randint(0, size - 1)
        r = rng.randint(3, 10)
        sc = _shade(base if rng.random() > 0.4 else accent, 0.85 + rng.random() * 0.3)
        dc.ellipse([x - r, y - r, x + r, y + r], fill=sc)

    # Đinh vuông đều kiểu khối đất vườn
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


def _gen_white_fence(base: RGB, accent: RGB, size: int) -> Tuple[Image.Image, Image.Image]:
    """Hàng rào gỗ sơn trắng sạch có rãnh dọc và thớ gỗ mịn."""
    col = Image.new("RGB", (size, size), base)
    bmp = Image.new("L", (size, size), 155)
    dc = ImageDraw.Draw(col)
    db = ImageDraw.Draw(bmp)

    slat_w = 128
    for x in range(0, size, slat_w):
        dc.rectangle([x, 0, x + slat_w - 6, size], fill=base)
        dc.rectangle([x + slat_w - 6, 0, x + slat_w - 1, size], fill=accent)
        db.rectangle([x + slat_w - 6, 0, x + slat_w - 1, size], fill=60)
        # Thớ dọc sơn trắng rất nhẹ
        for gx in range(x + 12, x + slat_w - 12, 18):
            dc.line([(gx, 0), (gx, size)], fill=_blend(base, accent, 0.18), width=1)
            db.line([(gx, 0), (gx, size)], fill=145, width=1)

    noise = _tile_noise(size, seed=808, spread=8)
    col = _apply_micro_grain(col, noise, 0.06)
    bmp = Image.blend(bmp.filter(ImageFilter.GaussianBlur(0.8)), noise, 0.14)
    return col, bmp


def _gen_wall_trim(base: RGB, trim: RGB, size: int) -> Tuple[Image.Image, Image.Image]:
    """Tường sơn mịn (xanh cổ vịt / kem) kèm phào chỉ trắng dưới chân & trên trần."""
    col = Image.new("RGB", (size, size), base)
    bmp = Image.new("L", (size, size), 132)
    dc = ImageDraw.Draw(col)
    db = ImageDraw.Draw(bmp)

    trim_shadow = _shade(trim, 0.86)
    # Phào trên (crown molding)
    dc.rectangle([0, 0, size, 64], fill=trim)
    dc.rectangle([0, 64, size, 72], fill=trim_shadow)
    db.rectangle([0, 0, size, 64], fill=205)
    db.rectangle([0, 64, size, 72], fill=95)

    # Chân tường + ô phào wainscoting dưới (chiếm 28% đáy)
    wain_top = int(size * 0.72)
    dc.rectangle([0, wain_top, size, size], fill=trim)
    dc.rectangle([0, wain_top - 10, size, wain_top], fill=trim_shadow)
    db.rectangle([0, wain_top, size, size], fill=200)
    db.rectangle([0, wain_top - 10, size, wain_top], fill=100)

    # Khung ô phào nổi đều đặn
    panel_w = 256
    for x in range(0, size, panel_w):
        box = [x + 28, wain_top + 28, x + panel_w - 28, size - 48]
        dc.rectangle(box, outline=trim_shadow, width=6)
        db.rectangle(box, outline=115, width=6)

    noise = _tile_noise(size, seed=909, spread=9)
    col = _apply_micro_grain(col, noise, 0.07)
    bmp = Image.blend(bmp.filter(ImageFilter.GaussianBlur(0.9)), noise, 0.15)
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
        col_img, bmp_img = GENERATORS[kind](rgb_base, rgb_accent, size)
        col_img.save(color_path, optimize=True)
        bmp_img.save(bump_path, optimize=True)

    return color_path, bump_path


def sinh_tat_ca_mac_dinh(force: bool = False) -> dict[str, Tuple[Path, Path]]:
    """Sinh toàn bộ 10 bộ texture 1024x1024 mặc định vào `assets/textures_gneef/`."""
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
    import bpy  # chỉ import khi chạy trong Blender 5.3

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
    links.new(tex_coord.outputs["Generated"], mapping.inputs["Vector"])

    # Color texture (Box projection để mesh không cần UV tay vẫn không méo)
    tex_col = nodes.new("ShaderNodeTexImage")
    tex_col.location = (-220, 140)
    tex_col.projection = "BOX"
    tex_col.projection_blend = 0.15
    tex_col.image = bpy.data.images.load(str(color_path), check_existing=True)
    tex_col.image.colorspace_settings.name = "sRGB"
    links.new(mapping.outputs["Vector"], tex_col.inputs["Vector"])
    links.new(tex_col.outputs["Color"], bsdf.inputs["Base Color"])

    # Bump texture (Non-Color)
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
    """Gắn trực tiếp vật liệu vải/bề mặt chuẩn @Gneef vào một object Blender."""
    mat_name = ten or f"Gneef_{kind}_{base_color or 'def'}_{accent_color or 'def'}"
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
    results = sinh_tat_ca_mac_dinh(force=True)
    for k, (cp, bp) in results.items():
        print(f"OK {k:16s} -> {cp.name} ({cp.stat().st_size // 1024} KB), {bp.name} ({bp.stat().st_size // 1024} KB)")
    print(f"Tong cong {len(results)} bo texture 1024x1024 tai {CACHE_DIR}")
