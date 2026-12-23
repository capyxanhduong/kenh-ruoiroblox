"""Hệ biểu cảm 2D chuẩn DNA @Gneef (1024x1024 RGBA sắc nét, roughness 0.35).

Gồm đúng 9 biểu cảm tự sinh bằng Pillow vào `assets/faces_gneef/`:
- 8 biểu cảm sạch dùng cho 95% thời lượng:
    1. binh_thuong  (mắt oval đen, mày thư giãn, miệng cười nhẹ/ngang)
    2. vui_tuoi     (miệng chữ D tươi, mày nâng nhẹ)
    3. ngac_nhien   (miệng chữ O nhỏ gọn, mày nhướng cao)
    4. lo_lang      (đầu mày nhíu hướng lên, miệng căng nhỏ)
    5. buon_ba      (mày cụp, miệng cong xuống nhẹ)
    6. tuc_gian     (mày chữ V sắc, miệng mím chặt)
    7. nghi_ngo     (1 mày nhướng, 1 mày ngang, miệng lệch nhẹ)
    8. hao_hung     (mắt sáng to, miệng cười mở)
- Đúng 1 biểu cảm đỉnh điểm (tối đa 1 lần / 0.5s mỗi tập tại cú twist):
    9. soc_cuc_dai  (mắt trợn trắng anime + miệng há to)

TUYỆT ĐỐI KHÔNG vẽ hiệu ứng comic bay lơ lửng (giọt mồ hôi xanh, đám mây, dấu chấm hỏi, gân đỏ).

Chạy độc lập để sinh toàn bộ 9 ảnh mặt 1024x1024:
    python scripts/bieu_cam_gneef.py
"""
from __future__ import annotations

from pathlib import Path
from typing import Dict

from PIL import Image, ImageDraw

ROOT = Path(__file__).resolve().parents[1]
FACES_DIR = ROOT / "assets" / "faces_gneef"
FACE_SIZE = 1024

BIEU_CAM_SACH = (
    "binh_thuong",
    "vui_tuoi",
    "ngac_nhien",
    "lo_lang",
    "buon_ba",
    "tuc_gian",
    "nghi_ngo",
    "hao_hung",
)
BIEU_CAM_TWIST = ("soc_cuc_dai",)
TAT_CA_BIEU_CAM = BIEU_CAM_SACH + BIEU_CAM_TWIST

INK = (22, 22, 28, 255)
WHITE = (255, 255, 255, 255)
MOUTH_DARK = (58, 26, 30, 255)
TONGUE = (232, 108, 122, 255)


def _draw_oval_eye(draw: ImageDraw.ImageDraw, cx: int, cy: int, rx: int, ry: int, sparkle: bool = True, big_shine: bool = False) -> None:
    """Mắt oval đen to rõ kiểu @Gneef, sắc nét không viền mờ."""
    draw.ellipse([cx - rx, cy - ry, cx + rx, cy + ry], fill=INK)
    if sparkle:
        sr = int(rx * (0.34 if big_shine else 0.25))
        sx = cx - int(rx * 0.28)
        sy = cy - int(ry * 0.34)
        draw.ellipse([sx - sr, sy - sr, sx + sr, sy + sr], fill=WHITE)
        if big_shine:
            sr2 = int(rx * 0.16)
            draw.ellipse([cx + int(rx * 0.18) - sr2, cy + int(ry * 0.24) - sr2,
                          cx + int(rx * 0.18) + sr2, cy + int(ry * 0.24) + sr2], fill=WHITE)


def _draw_brow(draw: ImageDraw.ImageDraw, p0: tuple[int, int], p1: tuple[int, int], width: int = 20) -> None:
    """Lông mày mảnh gọn có bo tròn 2 đầu."""
    draw.line([p0, p1], fill=INK, width=width)
    r = width // 2
    for px, py in (p0, p1):
        draw.ellipse([px - r, py - r, px + r, py + r], fill=INK)


def _render_face_image(name: str, size: int = FACE_SIZE) -> Image.Image:
    # Vẽ supersample 2x rồi thu LANCZOS để nét sắc mịn không răng cưa, không viền mờ
    S = size * 2
    img = Image.new("RGBA", (S, S), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)

    # Tọa độ chuẩn trên canvas 2048x2048
    lx, rx = int(S * 0.34), int(S * 0.66)
    ey = int(S * 0.48)
    my = int(S * 0.69)
    cx = S // 2

    if name == "binh_thuong":
        _draw_oval_eye(d, lx, ey, 90, 128)
        _draw_oval_eye(d, rx, ey, 90, 128)
        _draw_brow(d, (lx - 86, ey - 178), (lx + 86, ey - 186), 24)
        _draw_brow(d, (rx - 86, ey - 186), (rx + 86, ey - 178), 24)
        d.arc([cx - 125, my - 70, cx + 125, my + 58], start=18, end=162, fill=INK, width=26)

    elif name == "vui_tuoi":
        _draw_oval_eye(d, lx, ey, 92, 132)
        _draw_oval_eye(d, rx, ey, 92, 132)
        _draw_brow(d, (lx - 88, ey - 204), (lx + 86, ey - 224), 24)
        _draw_brow(d, (rx - 86, ey - 224), (rx + 88, ey - 204), 24)
        # Miệng chữ D tươi
        box = [cx - 165, my - 72, cx + 165, my + 128]
        d.chord(box, start=0, end=180, fill=MOUTH_DARK, outline=INK, width=22)
        d.chord([cx - 95, my + 16, cx + 95, my + 120], start=0, end=180, fill=TONGUE)
        d.line([(cx - 160, my + 28), (cx + 160, my + 28)], fill=INK, width=24)

    elif name == "ngac_nhien":
        _draw_oval_eye(d, lx, ey, 96, 142)
        _draw_oval_eye(d, rx, ey, 96, 142)
        _draw_brow(d, (lx - 82, ey - 236), (lx + 82, ey - 252), 24)
        _draw_brow(d, (rx - 82, ey - 252), (rx + 82, ey - 236), 24)
        # Miệng chữ O nhỏ gọn
        d.ellipse([cx - 66, my - 56, cx + 66, my + 92], fill=MOUTH_DARK, outline=INK, width=24)

    elif name == "lo_lang":
        _draw_oval_eye(d, lx, ey + 8, 86, 120)
        _draw_oval_eye(d, rx, ey + 8, 86, 120)
        # Đầu mày trong nhíu hướng lên
        _draw_brow(d, (lx - 92, ey - 162), (lx + 84, ey - 216), 24)
        _draw_brow(d, (rx - 84, ey - 216), (rx + 92, ey - 162), 24)
        # Miệng căng nhỏ gợn nhẹ
        d.arc([cx - 102, my - 12, cx + 102, my + 92], start=205, end=335, fill=INK, width=26)

    elif name == "buon_ba":
        _draw_oval_eye(d, lx, ey + 14, 84, 114)
        _draw_oval_eye(d, rx, ey + 14, 84, 114)
        # Mày cụp xuống phía ngoài
        _draw_brow(d, (lx - 94, ey - 146), (lx + 82, ey - 196), 24)
        _draw_brow(d, (rx - 82, ey - 196), (rx + 94, ey - 146), 24)
        # Miệng cong xuống nhẹ
        d.arc([cx - 122, my + 6, cx + 122, my + 122], start=200, end=340, fill=INK, width=26)

    elif name == "tuc_gian":
        _draw_oval_eye(d, lx, ey + 6, 88, 118)
        _draw_oval_eye(d, rx, ey + 6, 88, 118)
        # Mày chữ V sắc
        _draw_brow(d, (lx - 96, ey - 212), (lx + 92, ey - 132), 28)
        _draw_brow(d, (rx - 92, ey - 132), (rx + 96, ey - 212), 28)
        # Miệng mím chặt
        d.line([(cx - 118, my + 18), (cx + 118, my + 18)], fill=INK, width=28)
        d.ellipse([cx - 130, my + 4, cx - 106, my + 32], fill=INK)
        d.ellipse([cx + 106, my + 4, cx + 130, my + 32], fill=INK)

    elif name == "nghi_ngo":
        _draw_oval_eye(d, lx, ey, 88, 120)
        _draw_oval_eye(d, rx, ey + 6, 88, 108)
        # 1 mày nhướng, 1 mày ngang
        _draw_brow(d, (lx - 86, ey - 218), (lx + 84, ey - 238), 24)
        _draw_brow(d, (rx - 88, ey - 164), (rx + 88, ey - 164), 26)
        # Miệng lệch nhẹ
        d.line([(cx - 104, my + 24), (cx + 114, my - 4)], fill=INK, width=26)

    elif name == "hao_hung":
        _draw_oval_eye(d, lx, ey - 6, 102, 144, sparkle=True, big_shine=True)
        _draw_oval_eye(d, rx, ey - 6, 102, 144, sparkle=True, big_shine=True)
        _draw_brow(d, (lx - 90, ey - 222), (lx + 88, ey - 246), 24)
        _draw_brow(d, (rx - 88, ey - 246), (rx + 90, ey - 222), 24)
        # Miệng cười mở rạng rỡ
        box = [cx - 190, my - 80, cx + 190, my + 150]
        d.chord(box, start=0, end=180, fill=MOUTH_DARK, outline=INK, width=24)
        d.chord([cx - 115, my + 24, cx + 115, my + 140], start=0, end=180, fill=TONGUE)
        d.rectangle([cx - 155, my + 24, cx + 155, my + 56], fill=WHITE)
        d.line([(cx - 186, my + 35), (cx + 186, my + 35)], fill=INK, width=24)

    elif name == "soc_cuc_dai":
        # Đúng 1 biểu cảm đỉnh điểm twist 0.5s: mắt trợn trắng anime + miệng há to
        for ex in (lx, rx):
            d.ellipse([ex - 150, ey - 186, ex + 150, ey + 174], fill=WHITE, outline=INK, width=28)
            # Vòng shock mỏng bên trong tròng trắng + đồng tử siêu nhỏ sắc nét
            d.ellipse([ex - 96, ey - 120, ex + 96, ey + 112], outline=INK, width=10)
            d.ellipse([ex - 30, ey - 32, ex + 30, ey + 28], fill=INK)
        # Mày vọt cao sát trán
        _draw_brow(d, (lx - 110, ey - 260), (lx + 96, ey - 292), 26)
        _draw_brow(d, (rx - 96, ey - 292), (rx + 110, ey - 260), 26)
        # Miệng há to cực đại
        d.ellipse([cx - 185, my - 110, cx + 185, my + 225], fill=MOUTH_DARK, outline=INK, width=28)
        d.ellipse([cx - 110, my + 72, cx + 110, my + 206], fill=TONGUE)

    else:
        raise ValueError(f"Không có biểu cảm '{name}'. Hỗ trợ: {TAT_CA_BIEU_CAM}")

    return img.resize((size, size), Image.LANCZOS)


def ensure_face(name: str, force: bool = False) -> Path:
    if name not in TAT_CA_BIEU_CAM:
        raise ValueError(f"Biểu cảm '{name}' không hợp lệ. Chọn trong: {TAT_CA_BIEU_CAM}")
    FACES_DIR.mkdir(parents=True, exist_ok=True)
    path = FACES_DIR / f"{name}.png"
    if force or not path.exists():
        img = _render_face_image(name, FACE_SIZE)
        img.save(path, optimize=True)
    return path


def sinh_tat_ca_mat(force: bool = False) -> Dict[str, Path]:
    """Sinh toàn bộ 9 texture mặt 1024x1024 vào `assets/faces_gneef/`."""
    return {name: ensure_face(name, force=force) for name in TAT_CA_BIEU_CAM}


def tao_vat_lieu_mat_gneef(expression: str = "binh_thuong"):
    """Tạo Blender 5.3 Material mặt 2D trong suốt sắc nét, roughness 0.35."""
    import bpy

    mat_name = f"Gneef_Face_{expression}"
    if mat_name in bpy.data.materials:
        return bpy.data.materials[mat_name]

    img_path = ensure_face(expression)
    mat = bpy.data.materials.new(name=mat_name)
    mat.use_nodes = True
    if hasattr(mat, "blend_method"):
        mat.blend_method = "BLEND"

    nt = mat.node_tree
    nodes = nt.nodes
    links = nt.links
    nodes.clear()

    out = nodes.new("ShaderNodeOutputMaterial")
    out.location = (460, 0)

    bsdf = nodes.new("ShaderNodeBsdfPrincipled")
    bsdf.location = (180, 0)
    bsdf.inputs["Roughness"].default_value = 0.35
    if "Specular IOR Level" in bsdf.inputs:
        bsdf.inputs["Specular IOR Level"].default_value = 0.2

    tex = nodes.new("ShaderNodeTexImage")
    tex.location = (-160, 0)
    tex.extension = "CLIP"
    tex.image = bpy.data.images.load(str(img_path), check_existing=True)
    tex.image.colorspace_settings.name = "sRGB"

    links.new(tex.outputs["Color"], bsdf.inputs["Base Color"])
    links.new(tex.outputs["Alpha"], bsdf.inputs["Alpha"])
    links.new(bsdf.outputs["BSDF"], out.inputs["Surface"])
    return mat


def doi_bieu_cam(face_obj, expression: str):
    """Đổi biểu cảm ngay lập tức trên mesh mặt cong ôm khối trụ đầu."""
    mat = tao_vat_lieu_mat_gneef(expression)
    if face_obj.data.materials:
        face_obj.data.materials[0] = mat
    else:
        face_obj.data.materials.append(mat)
    return mat


if __name__ == "__main__":
    out = sinh_tat_ca_mat(force=True)
    for k, p in out.items():
        tag = "TWIST 0.5s" if k in BIEU_CAM_TWIST else "CLEAN 95%"
        print(f"OK [{tag:10s}] {k:14s} -> {p.name} ({p.stat().st_size // 1024} KB)")
    print(f"Tong cong {len(out)} texture mat 1024x1024 tai {FACES_DIR}")
