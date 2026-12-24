"""Hệ 14 biểu cảm 2D chuẩn 6 Mảng cho Ruồi & nhân vật phụ (1024x1024 RGBA, supersample 2048).

Giữ nguyên 10 mặt cũ + bổ sung 4 mặt thiết yếu từ bộ 4 clip mẫu:
- `nghiem_tuc`: mắt tròn nhìn thẳng, mày ngang, miệng mím thẳng.
- `tu_dac`: cười nhếch mép tự tin / cười đểu (1 bên mày nhướn).
- `het_to`: mở miệng nói/hét rõ (đóng cảnh thoại trực tiếp không cần lip-sync).
- `tuc_gian_mo_mat`: mày cau chữ V, mắt trừng mở to, miệng gầm/mím.

Hỗ trợ thêm ký hiệu cảm xúc 2D nhẹ sát mặt (`phu_hieu`):
- `mo_hoi`: giọt mồ hôi xanh bên thái dương (căng thẳng, sợ hãi).
- `lap_lanh`: dấu sao 4 cánh nhỏ bên trán (tự tin, tự đắc).
- `ngai_tim`: vệt bóng tím/hồng nhẹ trên má (ngại ngùng, lo lắng).
- `run`: 3 nét run rẩy sát mép mặt (giận mạnh, run bần bật).

Chạy độc lập để sinh ảnh: python scripts/bieu_cam_gneef.py
"""
from __future__ import annotations

import math
import subprocess
import sys
from pathlib import Path
from typing import Dict, Optional

ROOT = Path(__file__).resolve().parents[1]
FACES_DIR = ROOT / "assets" / "faces_gneef"
FACE_SIZE = 1024

TAT_CA_BIEU_CAM = (
    "cuoi_nhe",
    "cuoi_tit",
    "tu_dac",
    "nghiem_tuc",
    "nham_mat_u_u",
    "o_do",
    "het_to",
    "lo_lang_gon_song",
    "tuc_gian_mo_mat",
    "can_rang_nham_mat",
    "buon_ba",
    "hoang_so_trang_mat",
    "khoc_nuoc_mat",
    "chet_x_x",
)

TAT_CA_PHU_HIEU = (None, "mo_hoi", "lap_lanh", "ngai_tim", "run")

ALIAS = {
    "binh_thuong": "cuoi_nhe",
    "vui_tuoi": "cuoi_tit",
    "hao_hung": "cuoi_tit",
    "cuoi_deu": "tu_dac",
    "tu_tin": "tu_dac",
    "diem_tinh": "nghiem_tuc",
    "ngac_nhien": "o_do",
    "noi_to": "het_to",
    "giat_minh_mo_mieng": "het_to",
    "lo_lang": "lo_lang_gon_song",
    "nghi_ngo": "lo_lang_gon_song",
    "cau_may": "tuc_gian_mo_mat",
    "tuc_gian": "tuc_gian_mo_mat",
    "het_quyet_tam": "can_rang_nham_mat",
    "hoang_hot": "hoang_so_trang_mat",
    "soc_cuc_dai": "hoang_so_trang_mat",
}


def ten_chuan(name: str) -> str:
    name = ALIAS.get(name, name)
    if name not in TAT_CA_BIEU_CAM:
        raise ValueError(f"Biểu cảm '{name}' không hợp lệ. Chọn trong: {TAT_CA_BIEU_CAM}")
    return name


def chuan_phu_hieu(phu_hieu: Optional[str]) -> Optional[str]:
    if not phu_hieu:
        return None
    if phu_hieu not in TAT_CA_PHU_HIEU:
        raise ValueError(f"Phụ hiệu '{phu_hieu}' không hợp lệ. Chọn trong: {TAT_CA_PHU_HIEU[1:]}")
    return phu_hieu


INK = (22, 22, 28, 255)
INK_SHADOW = (48, 44, 58, 220)
WHITE = (255, 255, 255, 255)
MOUTH_DARK = (58, 26, 30, 255)
RED = (214, 36, 44, 255)
TEAR = (64, 170, 255, 190)
SWEAT = (78, 196, 255, 235)
SWEAT_HI = (225, 248, 255, 240)
SPARKLE = (255, 248, 210, 245)
BLUSH_PURPLE = (166, 118, 204, 145)
TONGUE = (232, 108, 122, 255)


def _line(d, pts, width, fill=INK):
    """Nét bút dày đầu tròn."""
    d.line(pts, fill=fill, width=width, joint="curve")
    r = width / 2
    for x, y in (pts[0], pts[-1]):
        d.ellipse([x - r, y - r, x + r, y + r], fill=fill)


def _cong(p0, c, p1, n=28):
    return [tuple((1 - t) ** 2 * p0[k] + 2 * t * (1 - t) * c[k] + t * t * p1[k] for k in (0, 1)) for t in (i / n for i in range(n + 1))]


def _eye(d, cx, cy, rx=95, ry=160):
    d.ellipse([cx - rx, cy - ry, cx + rx, cy + ry], fill=INK)


def _eye_white(d, cx, cy, rx=135, ry=175, px=0, py=0, prx=42, pry=54):
    """Mắt nền trắng viền đen đậm + con ngươi (giống nét vẽ rõ trên điện thoại ở 4 clip mẫu)."""
    d.ellipse([cx - rx, cy - ry, cx + rx, cy + ry], fill=WHITE, outline=INK, width=32)
    d.ellipse([cx + px - prx, cy + py - pry, cx + px + prx, cy + py + pry], fill=INK)


def _ve_phu_hieu(d, S: int, phu_hieu: Optional[str]):
    if not phu_hieu:
        return
    if phu_hieu == "mo_hoi":
        # Giọt mồ hôi xanh bên thái dương phải (trên ảnh là góc phải trên)
        gx, gy = int(S * 0.80), int(S * 0.25)
        giot = (
            _cong((gx, gy - 115), (gx + 95, gy + 30), (gx, gy + 95))
            + _cong((gx, gy + 95), (gx - 95, gy + 30), (gx, gy - 115))
        )
        d.polygon(giot, fill=SWEAT)
        _line(d, giot + giot[:2], 22, INK)
        d.ellipse([gx - 26, gy + 6, gx - 4, gy + 44], fill=SWEAT_HI)
    elif phu_hieu == "lap_lanh":
        # Dấu sao 4 cánh nhỏ kiểu tự đắc bên trán phải
        sx, sy, R, r = int(S * 0.78), int(S * 0.23), 95, 24
        pts = []
        for i in range(8):
            ang = i * math.pi / 4
            rad = R if i % 2 == 0 else r
            pts.append((sx + math.cos(ang) * rad, sy + math.sin(ang) * rad))
        d.polygon(pts, fill=SPARKLE)
        _line(d, pts + [pts[0]], 18, INK)
    elif phu_hieu == "ngai_tim":
        # Vệt bóng tím/hồng nhẹ trên hai má (ngại/lo)
        for mx in (int(S * 0.24), int(S * 0.76)):
            my = int(S * 0.56)
            d.ellipse([mx - 95, my - 48, mx + 95, my + 48], fill=BLUSH_PURPLE)
            for dx in (-42, 0, 42):
                _line(d, [(mx + dx - 12, my + 24), (mx + dx + 12, my - 24)], 14, (122, 68, 165, 190))
    elif phu_hieu == "run":
        # 3 vạch run rẩy sát 2 bên thái dương
        for side in (-1, 1):
            bx = int(S * (0.5 + side * 0.36))
            for dy in (-90, 0, 90):
                y0 = int(S * 0.36) + dy
                pts = [(bx + side * (16 if k % 2 else -16), y0 + k * 24) for k in range(4)]
                _line(d, pts, 20, INK)


def _render_face_image(name: str, size: int = FACE_SIZE, phu_hieu: Optional[str] = None):
    from PIL import Image, ImageDraw

    S = size * 2
    img = Image.new("RGBA", (S, S), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    lx, rx = int(S * 0.38), int(S * 0.62)
    ey, my, cx = int(S * 0.43), int(S * 0.61), S // 2
    W = 40

    def mays(trong, ngoai):
        """Đôi mày: dy đầu trong / đầu ngoài so với tâm mắt (âm = cao hơn)."""
        for ex, s in ((lx, 1), (rx, -1)):
            _line(d, _cong((ex - s * 100, ey + ngoai), (ex, ey + (trong + ngoai) / 2 - 26), (ex + s * 92, ey + trong)), 34)

    if name == "cuoi_nhe":
        _eye(d, lx, ey), _eye(d, rx, ey)
        _line(d, _cong((cx - 150, my), (cx, my + 130), (cx + 150, my)), W)
    elif name == "cuoi_tit":
        for ex in (lx, rx):
            _line(d, [(ex - 112, ey + 40), (ex, ey - 66), (ex + 112, ey + 40)], 46)
        d.chord([cx - 180, my - 150, cx + 180, my + 170], 0, 180, fill=MOUTH_DARK, outline=INK, width=30)
        d.chord([cx - 100, my + 50, cx + 100, my + 156], 0, 180, fill=TONGUE)
    elif name == "tu_dac":
        # Cười nhếch mép tự tin: mắt tròn hơi thu, 1 bên mày nhướn cao, miệng nhếch lệch phải
        _eye_white(d, lx, ey + 10, 118, 138, px=14, py=-6, prx=44, pry=52)
        _eye_white(d, rx, ey + 10, 118, 138, px=14, py=-6, prx=44, pry=52)
        _line(d, _cong((lx - 96, ey - 165), (lx, ey - 175), (lx + 92, ey - 150)), 34)
        _line(d, _cong((rx - 92, ey - 185), (rx + 10, ey - 240), (rx + 104, ey - 190)), 34)
        _line(d, _cong((cx - 125, my + 60), (cx + 25, my + 88), (cx + 155, my - 12)), 42)
    elif name == "nghiem_tuc":
        # Nghiêm túc / điềm tĩnh: mắt nhìn thẳng, mày ngang dày, miệng mím thẳng
        _eye_white(d, lx, ey + 8, 120, 145, prx=46, pry=56)
        _eye_white(d, rx, ey + 8, 120, 145, prx=46, pry=56)
        _line(d, [(lx - 104, ey - 172), (lx + 96, ey - 162)], 38)
        _line(d, [(rx - 96, ey - 162), (rx + 104, ey - 172)], 38)
        _line(d, [(cx - 130, my + 48), (cx + 130, my + 48)], 42)
    elif name == "nham_mat_u_u":
        for ex in (lx, rx):
            _line(d, _cong((ex - 112, ey - 8), (ex, ey + 128), (ex + 112, ey - 8)), 42)
        _line(d, _cong((cx - 110, my + 20), (cx, my + 104), (cx + 110, my + 20)), W)
    elif name == "o_do":
        _eye(d, lx, ey), _eye(d, rx, ey)
        d.ellipse([cx - 158, my - 70, cx + 158, my + 240], fill=RED, outline=INK, width=44)
    elif name == "het_to":
        # Mở miệng nói to / gào lên (thay lip-sync cho câu thoại trực tiếp)
        _eye_white(d, lx, ey, 130, 165, prx=44, pry=54)
        _eye_white(d, rx, ey, 130, 165, prx=44, pry=54)
        mays(-225, -185)
        d.ellipse([cx - 165, my - 35, cx + 165, my + 245], fill=MOUTH_DARK, outline=INK, width=38)
        d.chord([cx - 108, my + 95, cx + 108, my + 235], 0, 180, fill=TONGUE)
    elif name == "lo_lang_gon_song":
        _eye(d, lx, ey + 10, 90, 148), _eye(d, rx, ey + 10, 90, 148)
        mays(-222, -170)
        _line(d, [(cx - 190 + i * 6.0, my + 56 + 36 * math.sin(i / 63 * 3 * 2 * math.pi)) for i in range(64)], 36)
    elif name == "tuc_gian_mo_mat":
        # Giận dữ mở mắt trừng (mày cau chữ V sắc, mắt trừng, miệng mím cau xuống)
        _eye_white(d, lx, ey + 14, 124, 148, px=10, prx=44, pry=54)
        _eye_white(d, rx, ey + 14, 124, 148, px=-10, prx=44, pry=54)
        _line(d, [(lx - 110, ey - 195), (lx + 105, ey - 102)], 44)
        _line(d, [(rx + 110, ey - 195), (rx - 105, ey - 102)], 44)
        _line(d, _cong((cx - 148, my + 92), (cx, my + 6), (cx + 148, my + 92)), 44)
    elif name == "can_rang_nham_mat":
        for ex, s in ((lx, 1), (rx, -1)):
            _line(d, [(ex - s * 100, ey - 92), (ex + s * 86, ey), (ex - s * 100, ey + 92)], 46)
        box = [cx - 196, my - 4, cx + 196, my + 180]
        d.rounded_rectangle(box, 64, fill=WHITE, outline=INK, width=34)
        _line(d, [(cx - 180, my + 88), (cx + 180, my + 88)], 18)
        for x in (-98, 0, 98):
            _line(d, [(cx + x, my + 24), (cx + x, my + 152)], 16)
    elif name == "buon_ba":
        _eye(d, lx, ey + 24, 88, 140), _eye(d, rx, ey + 24, 88, 140)
        mays(-206, -124)
        _line(d, _cong((cx - 170, my + 150), (cx, my - 40), (cx + 170, my + 150)), 46)
    elif name == "hoang_so_trang_mat":
        for ex in (lx, rx):
            giot = _cong((ex, ey - 228), (ex + 300, ey + 190), (ex, ey + 168)) + _cong((ex, ey + 168), (ex - 300, ey + 190), (ex, ey - 228))
            d.polygon(giot, fill=WHITE)
            _line(d, giot + giot[:2], 34)
            _eye(d, ex, ey + 36, 32, 40)
        mays(-312, -262)
        d.chord([cx - 130, my + 34, cx + 130, my + 330], 180, 360, fill=MOUTH_DARK, outline=INK, width=34)
    elif name == "khoc_nuoc_mat":
        for ex in (lx, rx):
            d.rounded_rectangle([ex - 56, ey + 40, ex + 56, ey + 640], 56, fill=TEAR)
            _line(d, [(ex - 18, ey + 130), (ex - 18, ey + 540)], 18, (220, 244, 255, 230))
            _eye(d, ex, ey + 4, 92, 138)
        mays(-222, -146)
        d.ellipse([cx - 112, my + 24, cx + 112, my + 214], fill=RED, outline=INK, width=44)
    elif name == "chet_x_x":
        for ex in (lx, rx):
            _line(d, [(ex - 88, ey - 88), (ex + 88, ey + 88)], 48)
            _line(d, [(ex - 88, ey + 88), (ex + 88, ey - 88)], 48)
        d.ellipse([cx - 118, my + 10, cx + 118, my + 210], fill=MOUTH_DARK, outline=INK, width=36)
    else:
        raise ValueError(name)

    _ve_phu_hieu(d, S, phu_hieu)
    return img.resize((size, size), Image.LANCZOS)


def ensure_face(name: str, force: bool = False, phu_hieu: Optional[str] = None) -> Path:
    name = ten_chuan(name)
    phu_hieu = chuan_phu_hieu(phu_hieu)
    FACES_DIR.mkdir(parents=True, exist_ok=True)
    fname = f"{name}__{phu_hieu}.png" if phu_hieu else f"{name}.png"
    path = FACES_DIR / fname
    if force or not path.exists():
        try:
            img = _render_face_image(name, FACE_SIZE, phu_hieu=phu_hieu)
            img.save(path, optimize=True)
        except ModuleNotFoundError:
            cmd = ["python", str(Path(__file__).resolve()), "--gen", name]
            if phu_hieu:
                cmd += ["--phu-hieu", phu_hieu]
            subprocess.run(cmd, check=True)
    return path


def sinh_tat_ca_mat(force: bool = False) -> Dict[str, Path]:
    """Sinh toàn bộ 14 texture mặt 1024x1024 vào `assets/faces_gneef/`."""
    return {name: ensure_face(name, force=force) for name in TAT_CA_BIEU_CAM}


def tao_vat_lieu_mat_gneef(expression: str = "binh_thuong", phu_hieu: Optional[str] = None):
    """Tạo Blender 5.3 EEVEE Material mặt 2D trong suốt sắc nét, roughness 0.35."""
    import bpy

    expression = ten_chuan(expression)
    phu_hieu = chuan_phu_hieu(phu_hieu)
    mat_name = f"Gneef_Face_{expression}" + (f"__{phu_hieu}" if phu_hieu else "")
    if mat_name in bpy.data.materials:
        return bpy.data.materials[mat_name]

    img_path = ensure_face(expression, phu_hieu=phu_hieu)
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


def doi_bieu_cam(face_obj, expression: str, phu_hieu: Optional[str] = None):
    """Đổi biểu cảm ngay lập tức trên mesh mặt cong ôm khối trụ đầu."""
    mat = tao_vat_lieu_mat_gneef(expression, phu_hieu=phu_hieu)
    if face_obj.data.materials:
        face_obj.data.materials[0] = mat
    else:
        face_obj.data.materials.append(mat)
    return mat


if __name__ == "__main__":
    if len(sys.argv) >= 3 and sys.argv[1] == "--gen":
        ph = sys.argv[4] if len(sys.argv) >= 5 and sys.argv[3] == "--phu-hieu" else None
        ensure_face(sys.argv[2], force=True, phu_hieu=ph)
    else:
        out = sinh_tat_ca_mat(force=True)
        for k, p in out.items():
            print(f"OK {k:20s} -> {p.name} ({p.stat().st_size // 1024} KB)")
        print(f"Tong cong {len(out)} texture mat 1024x1024 tai {FACES_DIR}")
