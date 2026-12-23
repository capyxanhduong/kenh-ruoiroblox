"""Hệ 11 biểu cảm 2D đo chuẩn từ video @Gneef (1024x1024 RGBA sắc nét, roughness 0.35, Blender 5.3 EEVEE).

Thông số tỷ lệ mặt chuẩn @Gneef:
- Gom 2 mắt gần nhau (`lx = 0.38 * S`, `rx = 0.62 * S`), miệng sát mắt (`my = 0.61 * S`), nét vẽ phóng to +25%.
- Tương thích Blender 5.3 EEVEE: `mat.surface_render_method = "BLENDED"`.

Danh sách 11 biểu cảm:
- 8 mặt sạch nền (`BIEU_CAM_SACH`):
    1. `binh_thuong`   — mắt oval đen đặc (không chấm trắng), mày thư giãn, miệng cười nhẹ
    2. `vui_tuoi`      — mắt oval có chấm sáng nhẹ, mày nâng, miệng cười chữ D tươi
    3. `ngac_nhien`    — 2 mắt oval đen đặc + chấm tròn miệng nhỏ (không cần mày)
    4. `lo_lang`       — mắt oval đen đặc, đầu mày nhíu hướng lên, miệng gợn căng nhỏ
    5. `buon_ba`       — mắt oval đen đặc, mày cụp sâu, miệng cong xuống rõ
    6. `tuc_gian`      — mắt oval đen đặc, mày chữ V sắc, miệng mím chặt
    7. `nghi_ngo`      — mắt oval đen đặc, 1 mày nhướng, 1 mày ngang, miệng lệch nhẹ
    8. `hao_hung`      — mắt to có chấm sáng nhẹ, mày nâng cao, miệng cười mở
- 2 mặt cao trào (`BIEU_CAM_CAO_TRAO`):
    9. `hoang_hot`     — 2 mắt tròn trắng to sát nhau, đồng tử chấm nhỏ, nếp nhăn thâm dưới mắt, miệng mím cong căng xuống
   10. `het_quyet_tam` — mắt đen + mày chữ V + miệng há chữ D úp ngược nền trắng viền đen dày
- 1 mặt twist đỉnh điểm (`BIEU_CAM_TWIST` — tối đa 1 lần 0.5s/tập):
   11. `soc_cuc_dai`   — mắt trợn trắng chiếm ~50% ngang mặt + nếp nhăn dưới mắt + miệng há cực đại lộ cả 2 hàm răng & lưỡi

TUYỆT ĐỐI KHÔNG vẽ hiệu ứng comic bay lơ lửng (giọt mồ hôi xanh, đám mây, dấu chấm hỏi, gân đỏ).

Chạy độc lập để sinh toàn bộ 11 ảnh mặt 1024x1024:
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
BIEU_CAM_CAO_TRAO = (
    "hoang_hot",
    "het_quyet_tam",
)
BIEU_CAM_TWIST = ("soc_cuc_dai",)
TAT_CA_BIEU_CAM = BIEU_CAM_SACH + BIEU_CAM_CAO_TRAO + BIEU_CAM_TWIST

INK = (22, 22, 28, 255)
INK_SHADOW = (48, 44, 58, 220)
WHITE = (255, 255, 255, 255)
MOUTH_DARK = (58, 26, 30, 255)
TONGUE = (232, 108, 122, 255)


def _draw_oval_eye(draw, cx: int, cy: int, rx: int, ry: int, sparkle: bool = False, big_shine: bool = False) -> None:
    """Mắt oval đen to rõ kiểu @Gneef (mặc định đen đặc cổ điển không chấm trắng to)."""
    draw.ellipse([cx - rx, cy - ry, cx + rx, cy + ry], fill=INK)
    if sparkle:
        sr = int(rx * (0.24 if big_shine else 0.18))
        sx = cx - int(rx * 0.26)
        sy = cy - int(ry * 0.32)
        draw.ellipse([sx - sr, sy - sr, sx + sr, sy + sr], fill=WHITE)
        if big_shine:
            sr2 = int(rx * 0.12)
            draw.ellipse([
                cx + int(rx * 0.18) - sr2, cy + int(ry * 0.24) - sr2,
                cx + int(rx * 0.18) + sr2, cy + int(ry * 0.24) + sr2,
            ], fill=WHITE)


def _draw_brow(draw, p0: tuple[int, int], p1: tuple[int, int], width: int = 30) -> None:
    """Lông mày gọn sắc nét, bo tròn 2 đầu."""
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

    lx, rx = int(S * 0.38), int(S * 0.62)
    ey = int(S * 0.43)
    my = int(S * 0.61)
    cx = S // 2

    if name == "binh_thuong":
        _draw_oval_eye(d, lx, ey, 98, 148, sparkle=False)
        _draw_oval_eye(d, rx, ey, 98, 148, sparkle=False)
        _draw_brow(d, (lx - 96, ey - 206), (lx + 92, ey - 216), 30)
        _draw_brow(d, (rx - 92, ey - 216), (rx + 96, ey - 206), 30)
        d.arc([cx - 156, my - 72, cx + 156, my + 84], start=16, end=164, fill=INK, width=34)

    elif name == "vui_tuoi":
        _draw_oval_eye(d, lx, ey, 102, 152, sparkle=True, big_shine=False)
        _draw_oval_eye(d, rx, ey, 102, 152, sparkle=True, big_shine=False)
        _draw_brow(d, (lx - 98, ey - 232), (lx + 92, ey - 256), 30)
        _draw_brow(d, (rx - 92, ey - 256), (rx + 98, ey - 232), 30)
        box = [cx - 206, my - 80, cx + 206, my + 166]
        d.chord(box, start=0, end=180, fill=MOUTH_DARK, outline=INK, width=28)
        d.chord([cx - 120, my + 24, cx + 120, my + 154], start=0, end=180, fill=TONGUE)
        d.line([(cx - 200, my + 43), (cx + 200, my + 43)], fill=INK, width=30)

    elif name == "ngac_nhien":
        # 2 mắt oval đen đặc + chấm tròn miệng nhỏ (không cần mày)
        _draw_oval_eye(d, lx, ey, 104, 158, sparkle=False)
        _draw_oval_eye(d, rx, ey, 104, 158, sparkle=False)
        d.ellipse([cx - 46, my - 22, cx + 46, my + 74], fill=INK)

    elif name == "lo_lang":
        _draw_oval_eye(d, lx, ey + 4, 96, 144, sparkle=False)
        _draw_oval_eye(d, rx, ey + 4, 96, 144, sparkle=False)
        _draw_brow(d, (lx - 104, ey - 186), (lx + 90, ey - 248), 30)
        _draw_brow(d, (rx - 90, ey - 248), (rx + 104, ey - 186), 30)
        pts = [
            (cx - 128, my + 26),
            (cx - 64, my + 2),
            (cx, my + 28),
            (cx + 64, my + 2),
            (cx + 128, my + 26),
        ]
        d.line(pts, fill=INK, width=32, joint="curve")
        for px, py in (pts[0], pts[-1]):
            d.ellipse([px - 16, py - 16, px + 16, py + 16], fill=INK)

    elif name == "buon_ba":
        _draw_oval_eye(d, lx, ey + 20, 92, 134, sparkle=False)
        _draw_oval_eye(d, rx, ey + 20, 92, 134, sparkle=False)
        _draw_brow(d, (lx - 110, ey - 136), (lx + 88, ey - 242), 30)
        _draw_brow(d, (rx - 88, ey - 242), (rx + 110, ey - 136), 30)
        d.arc([cx - 168, my - 8, cx + 168, my + 196], start=195, end=345, fill=INK, width=34)

    elif name == "tuc_gian":
        _draw_oval_eye(d, lx, ey + 8, 98, 140, sparkle=False)
        _draw_oval_eye(d, rx, ey + 8, 98, 140, sparkle=False)
        _draw_brow(d, (lx - 112, ey - 240), (lx + 102, ey - 146), 34)
        _draw_brow(d, (rx - 102, ey - 146), (rx + 112, ey - 240), 34)
        d.line([(cx - 150, my + 28), (cx + 150, my + 28)], fill=INK, width=34)
        d.ellipse([cx - 167, my + 11, cx - 133, my + 45], fill=INK)
        d.ellipse([cx + 133, my + 11, cx + 167, my + 45], fill=INK)

    elif name == "nghi_ngo":
        _draw_oval_eye(d, lx, ey, 96, 142, sparkle=False)
        _draw_oval_eye(d, rx, ey + 10, 96, 126, sparkle=False)
        _draw_brow(d, (lx - 98, ey - 248), (lx + 94, ey - 274), 30)
        _draw_brow(d, (rx - 102, ey - 182), (rx + 102, ey - 182), 32)
        d.line([(cx - 134, my + 36), (cx + 144, my - 6)], fill=INK, width=32)

    elif name == "hao_hung":
        _draw_oval_eye(d, lx, ey - 6, 110, 164, sparkle=True, big_shine=True)
        _draw_oval_eye(d, rx, ey - 6, 110, 164, sparkle=True, big_shine=True)
        _draw_brow(d, (lx - 102, ey - 252), (lx + 96, ey - 282), 30)
        _draw_brow(d, (rx - 96, ey - 282), (rx + 102, ey - 252), 30)
        box = [cx - 234, my - 88, cx + 234, my + 190]
        d.chord(box, start=0, end=180, fill=MOUTH_DARK, outline=INK, width=30)
        d.chord([cx - 142, my + 36, cx + 142, my + 178], start=0, end=180, fill=TONGUE)
        d.rectangle([cx - 190, my + 36, cx + 190, my + 74], fill=WHITE)
        d.line([(cx - 230, my + 51), (cx + 230, my + 51)], fill=INK, width=30)

    elif name == "hoang_hot":
        # Cao trào 1: 2 mắt tròn trắng to sát nhau, đồng tử chấm nhỏ, nếp nhăn thâm dưới mắt, miệng mím cong căng xuống
        hlx, hrx = int(S * 0.39), int(S * 0.61)
        hey = int(S * 0.42)
        for ex in (hlx, hrx):
            d.ellipse([ex - 195, hey - 205, ex + 195, hey + 205], fill=WHITE, outline=INK, width=34)
            d.ellipse([ex - 30, hey - 32, ex + 30, hey + 32], fill=INK)
            # Nếp nhăn thâm dưới mắt
            d.arc([ex - 150, hey + 160, ex + 150, hey + 266], start=20, end=160, fill=INK_SHADOW, width=22)
            d.arc([ex - 105, hey + 192, ex + 105, hey + 286], start=25, end=155, fill=INK, width=14)
        _draw_brow(d, (hlx - 140, hey - 245), (hlx + 95, hey - 305), 30)
        _draw_brow(d, (hrx - 95, hey - 305), (hrx + 140, hey - 245), 30)
        # Miệng mím cong căng xuống
        d.arc([cx - 195, my + 48, cx + 195, my + 260], start=192, end=348, fill=INK, width=38)

    elif name == "het_quyet_tam":
        # Cao trào 2: mắt đen + mày chữ V + miệng há chữ D úp ngược nền trắng viền đen dày
        _draw_oval_eye(d, lx, ey + 6, 102, 146, sparkle=False)
        _draw_oval_eye(d, rx, ey + 6, 102, 146, sparkle=False)
        _draw_brow(d, (lx - 122, ey - 252), (lx + 106, ey - 142), 38)
        _draw_brow(d, (rx - 106, ey - 142), (rx + 122, ey - 252), 38)
        # Miệng chữ D úp ngược (vòm cong lên trên, đáy ngang) nền trắng viền đen dày
        m_box = [cx - 220, my - 26, cx + 220, my + 258]
        d.chord(m_box, start=180, end=360, fill=WHITE, outline=INK, width=36)
        d.line([(cx - 216, my + 116), (cx + 216, my + 116)], fill=INK, width=36)

    elif name == "soc_cuc_dai":
        # Twist 0.5s: mắt trợn trắng chiếm ~50% ngang mặt + nếp nhăn dưới mắt + miệng há cực đại lộ cả 2 hàm răng & lưỡi
        slx, srx = int(S * 0.34), int(S * 0.66)
        sey = int(S * 0.39)
        for ex in (slx, srx):
            d.ellipse([ex - 252, sey - 260, ex + 252, sey + 240], fill=WHITE, outline=INK, width=36)
            d.ellipse([ex - 164, sey - 172, ex + 164, sey + 158], outline=INK, width=12)
            d.ellipse([ex - 42, sey - 44, ex + 42, sey + 40], fill=INK)
            d.arc([ex - 168, sey + 198, ex + 168, sey + 312], start=20, end=160, fill=INK, width=18)
            d.arc([ex - 118, sey + 230, ex + 118, sey + 334], start=28, end=152, fill=INK, width=13)

        _draw_brow(d, (slx - 162, sey - 304), (slx + 126, sey - 352), 34)
        _draw_brow(d, (srx - 126, sey - 352), (srx + 162, sey - 304), 34)

        m_top, m_bot = my - 46, my + 458
        d.ellipse([cx - 314, m_top, cx + 314, m_bot], fill=MOUTH_DARK, outline=INK, width=36)
        d.ellipse([cx - 188, my + 192, cx + 188, my + 422], fill=TONGUE)
        d.chord([cx - 284, m_top + 14, cx + 284, m_top + 206], start=192, end=348, fill=WHITE, outline=INK, width=20)
        d.chord([cx - 264, m_bot - 192, cx + 264, m_bot - 14], start=14, end=166, fill=WHITE, outline=INK, width=20)
        d.ellipse([cx - 314, m_top, cx + 314, m_bot], outline=INK, width=36)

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
    """Sinh toàn bộ 11 texture mặt 1024x1024 vào `assets/faces_gneef/`."""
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
            if k in BIEU_CAM_TWIST:
                tag = "TWIST 0.5s"
            elif k in BIEU_CAM_CAO_TRAO:
                tag = "CAO TRAO"
            else:
                tag = "CLEAN 8"
            print(f"OK [{tag:10s}] {k:15s} -> {p.name} ({p.stat().st_size // 1024} KB)")
        print(f"Tong cong {len(out)} texture mat 1024x1024 tai {FACES_DIR}")
