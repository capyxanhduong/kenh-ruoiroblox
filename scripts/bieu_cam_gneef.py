"""Hệ biểu cảm 2D chuẩn DNA @Gneef (1024x1024 RGBA sắc nét, roughness 0.35, tương thích Blender 5.3 EEVEE).

Gồm đúng 9 biểu cảm tự sinh bằng Pillow vào `assets/faces_gneef/`:
- 8 biểu cảm sạch dùng cho 95% thời lượng (mắt/mày/miệng phóng to +25% đọc rõ trên điện thoại):
    1. binh_thuong  (mắt oval đen to rõ, mày thư giãn, miệng cười nhẹ/ngang)
    2. vui_tuoi     (miệng chữ D tươi, mày nâng nhẹ)
    3. ngac_nhien   (miệng chữ O nhỏ gọn, mày nhướng cao)
    4. lo_lang      (mắt hơi mở to + đầu mày nhíu lên + miệng gợn căng ngang)
    5. buon_ba      (mày cụp sâu + miệng cong xuống rõ)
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

import subprocess
import sys
from pathlib import Path
from typing import Dict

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


def _draw_oval_eye(draw, cx: int, cy: int, rx: int, ry: int, sparkle: bool = True, big_shine: bool = False) -> None:
    """Mắt oval đen to rõ kiểu @Gneef (+25% kích thước cho màn hình điện thoại)."""
    draw.ellipse([cx - rx, cy - ry, cx + rx, cy + ry], fill=INK)
    if sparkle:
        sr = int(rx * (0.35 if big_shine else 0.27))
        sx = cx - int(rx * 0.27)
        sy = cy - int(ry * 0.33)
        draw.ellipse([sx - sr, sy - sr, sx + sr, sy + sr], fill=WHITE)
        if big_shine:
            sr2 = int(rx * 0.17)
            draw.ellipse([
                cx + int(rx * 0.19) - sr2, cy + int(ry * 0.24) - sr2,
                cx + int(rx * 0.19) + sr2, cy + int(ry * 0.24) + sr2,
            ], fill=WHITE)


def _draw_brow(draw, p0: tuple[int, int], p1: tuple[int, int], width: int = 28) -> None:
    """Lông mày mảnh gọn, bo tròn 2 đầu."""
    draw.line([p0, p1], fill=INK, width=width)
    r = width // 2
    for px, py in (p0, p1):
        draw.ellipse([px - r, py - r, px + r, py + r], fill=INK)


def _render_face_image(name: str, size: int = FACE_SIZE):
    from PIL import Image, ImageDraw

    # Vẽ supersample 2x (2048x2048) rồi thu LANCZOS để nét sắc mịn, không viền mờ
    S = size * 2
    img = Image.new("RGBA", (S, S), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)

    # Tỷ lệ phóng to ~25% để mắt/mày/miệng cực kỳ rõ và dễ thương trên điện thoại 9:16
    lx, rx = int(S * 0.31), int(S * 0.69)
    ey = int(S * 0.46)
    my = int(S * 0.72)
    cx = S // 2

    if name == "binh_thuong":
        _draw_oval_eye(d, lx, ey, 114, 160)
        _draw_oval_eye(d, rx, ey, 114, 160)
        _draw_brow(d, (lx - 110, ey - 224), (lx + 108, ey - 234), 30)
        _draw_brow(d, (rx - 108, ey - 234), (rx + 110, ey - 224), 30)
        d.arc([cx - 158, my - 88, cx + 158, my + 74], start=18, end=162, fill=INK, width=32)

    elif name == "vui_tuoi":
        _draw_oval_eye(d, lx, ey, 116, 164)
        _draw_oval_eye(d, rx, ey, 116, 164)
        _draw_brow(d, (lx - 112, ey - 252), (lx + 108, ey - 278), 30)
        _draw_brow(d, (rx - 108, ey - 278), (rx + 112, ey - 252), 30)
        box = [cx - 208, my - 92, cx + 208, my + 162]
        d.chord(box, start=0, end=180, fill=MOUTH_DARK, outline=INK, width=28)
        d.chord([cx - 122, my + 20, cx + 122, my + 150], start=0, end=180, fill=TONGUE)
        d.line([(cx - 202, my + 35), (cx + 202, my + 35)], fill=INK, width=30)

    elif name == "ngac_nhien":
        _draw_oval_eye(d, lx, ey, 122, 178)
        _draw_oval_eye(d, rx, ey, 122, 178)
        _draw_brow(d, (lx - 104, ey - 290), (lx + 104, ey - 310), 30)
        _draw_brow(d, (rx - 104, ey - 310), (rx + 104, ey - 290), 30)
        d.ellipse([cx - 84, my - 70, cx + 84, my + 116], fill=MOUTH_DARK, outline=INK, width=30)

    elif name == "lo_lang":
        # Tách rõ khỏi buon_ba: mắt hơi mở to hơn + đầu mày nhíu lên + miệng gợn căng ngang
        _draw_oval_eye(d, lx, ey - 4, 124, 172, sparkle=True, big_shine=False)
        _draw_oval_eye(d, rx, ey - 4, 124, 172, sparkle=True, big_shine=False)
        _draw_brow(d, (lx - 116, ey - 222), (lx + 106, ey - 284), 30)
        _draw_brow(d, (rx - 106, ey - 284), (rx + 116, ey - 222), 30)
        # Miệng gợn sóng căng ngang (lo lắng, hồi hộp)
        pts = [
            (cx - 140, my + 18),
            (cx - 70, my - 8),
            (cx, my + 22),
            (cx + 70, my - 8),
            (cx + 140, my + 18),
        ]
        d.line(pts, fill=INK, width=32, joint="curve")
        for px, py in (pts[0], pts[-1]):
            d.ellipse([px - 16, py - 16, px + 16, py + 16], fill=INK)

    elif name == "buon_ba":
        # Tách rõ khỏi lo_lang: mắt hạ nhẹ + mày cụp sâu phía ngoài + miệng cong xuống rõ
        _draw_oval_eye(d, lx, ey + 24, 102, 138)
        _draw_oval_eye(d, rx, ey + 24, 102, 138)
        _draw_brow(d, (lx - 122, ey - 148), (lx + 98, ey - 256), 30)
        _draw_brow(d, (rx - 98, ey - 256), (rx + 122, ey - 148), 30)
        d.arc([cx - 168, my - 12, cx + 168, my + 196], start=195, end=345, fill=INK, width=34)

    elif name == "tuc_gian":
        _draw_oval_eye(d, lx, ey + 8, 112, 148)
        _draw_oval_eye(d, rx, ey + 8, 112, 148)
        _draw_brow(d, (lx - 120, ey - 260), (lx + 116, ey - 164), 34)
        _draw_brow(d, (rx - 116, ey - 164), (rx + 120, ey - 260), 34)
        d.line([(cx - 150, my + 22), (cx + 150, my + 22)], fill=INK, width=34)
        d.ellipse([cx - 167, my + 5, cx - 133, my + 39], fill=INK)
        d.ellipse([cx + 133, my + 5, cx + 167, my + 39], fill=INK)

    elif name == "nghi_ngo":
        _draw_oval_eye(d, lx, ey, 112, 152)
        _draw_oval_eye(d, rx, ey + 10, 112, 134)
        _draw_brow(d, (lx - 110, ey - 268), (lx + 106, ey - 294), 30)
        _draw_brow(d, (rx - 112, ey - 196), (rx + 112, ey - 196), 32)
        d.line([(cx - 132, my + 32), (cx + 144, my - 8)], fill=INK, width=32)

    elif name == "hao_hung":
        _draw_oval_eye(d, lx, ey - 8, 128, 180, sparkle=True, big_shine=True)
        _draw_oval_eye(d, rx, ey - 8, 128, 180, sparkle=True, big_shine=True)
        _draw_brow(d, (lx - 114, ey - 276), (lx + 112, ey - 304), 30)
        _draw_brow(d, (rx - 112, ey - 304), (rx + 114, ey - 276), 30)
        box = [cx - 236, my - 96, cx + 236, my + 186]
        d.chord(box, start=0, end=180, fill=MOUTH_DARK, outline=INK, width=30)
        d.chord([cx - 144, my + 32, cx + 144, my + 174], start=0, end=180, fill=TONGUE)
        d.rectangle([cx - 192, my + 32, cx + 192, my + 70], fill=WHITE)
        d.line([(cx - 232, my + 45), (cx + 232, my + 45)], fill=INK, width=30)

    elif name == "soc_cuc_dai":
        # Đúng 1 biểu cảm đỉnh điểm twist 0.5s: mắt trợn trắng anime + miệng há to
        for ex in (lx, rx):
            d.ellipse([ex - 184, ey - 228, ex + 184, ey + 214], fill=WHITE, outline=INK, width=34)
            d.ellipse([ex - 118, ey - 148, ex + 118, ey + 138], outline=INK, width=12)
            d.ellipse([ex - 38, ey - 40, ex + 38, ey + 36], fill=INK)
        _draw_brow(d, (lx - 136, ey - 318), (lx + 118, ey - 356), 32)
        _draw_brow(d, (rx - 118, ey - 356), (rx + 136, ey - 318), 32)
        d.ellipse([cx - 228, my - 132, cx + 228, my + 272], fill=MOUTH_DARK, outline=INK, width=34)
        d.ellipse([cx - 138, my + 88, cx + 138, my + 250], fill=TONGUE)

    else:
        raise ValueError(f"Không có biểu cảm '{name}'. Hỗ trợ: {TAT_CA_BIEU_CAM}")

    return img.resize((size, size), Image.LANCZOS)


def ensure_face(name: str, force: bool = False) -> Path:
    if name not in TAT_CA_BIEU_CAM:
        raise ValueError(f"Biểu cảm '{name}' không hợp lệ. Chọn trong: {TAT_CA_BIEU_CAM}")
    FACES_DIR.mkdir(parents=True, exist_ok=True)
    path = FACES_DIR / f"{name}.png"
    if force or not path.exists():
        try:
            img = _render_face_image(name, FACE_SIZE)
            img.save(path, optimize=True)
        except ModuleNotFoundError:
            subprocess.run(["python", str(Path(__file__).resolve()), "--gen", name], check=True)
    return path


def sinh_tat_ca_mat(force: bool = False) -> Dict[str, Path]:
    """Sinh toàn bộ 9 texture mặt 1024x1024 vào `assets/faces_gneef/`."""
    return {name: ensure_face(name, force=force) for name in TAT_CA_BIEU_CAM}


def tao_vat_lieu_mat_gneef(expression: str = "binh_thuong"):
    """Tạo Blender 5.3 EEVEE Material mặt 2D trong suốt sắc nét, roughness 0.35."""
    import bpy

    mat_name = f"Gneef_Face_{expression}"
    if mat_name in bpy.data.materials:
        return bpy.data.materials[mat_name]

    img_path = ensure_face(expression)
    mat = bpy.data.materials.new(name=mat_name)
    mat.use_nodes = True
    # Blender 5.3 EEVEE: dùng surface_render_method = "BLENDED"
    if hasattr(mat, "surface_render_method"):
        mat.surface_render_method = "BLENDED"
    elif hasattr(mat, "blend_method"):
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
    if len(sys.argv) >= 3 and sys.argv[1] == "--gen":
        ensure_face(sys.argv[2], force=True)
    else:
        out = sinh_tat_ca_mat(force=True)
        for k, p in out.items():
            tag = "TWIST 0.5s" if k in BIEU_CAM_TWIST else "CLEAN 95%"
            print(f"OK [{tag:10s}] {k:14s} -> {p.name} ({p.stat().st_size // 1024} KB)")
        print(f"Tong cong {len(out)} texture mat 1024x1024 tai {FACES_DIR}")
