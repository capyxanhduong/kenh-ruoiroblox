"""Hệ 10 biểu cảm 2D bản 21/12 cho Ruồi (1024x1024 RGBA, vẽ supersample 2048, nét bút dày mềm).

Cụm mắt gom gần (lx=0.38, rx=0.62), miệng sát mắt (my=0.61). Tên mặt cũ (11 mặt @Gneef) vẫn gọi được
qua bảng `ALIAS`. Chạy độc lập để sinh ảnh: python scripts/bieu_cam_gneef.py
"""
from __future__ import annotations

import math
import subprocess
import sys
from pathlib import Path
from typing import Dict

ROOT = Path(__file__).resolve().parents[1]
FACES_DIR = ROOT / "assets" / "faces_gneef"
FACE_SIZE = 1024

TAT_CA_BIEU_CAM = (
    "cuoi_nhe", "cuoi_tit", "nham_mat_u_u", "o_do", "lo_lang_gon_song",
    "can_rang_nham_mat", "buon_ba", "hoang_so_trang_mat", "khoc_nuoc_mat", "chet_x_x",
)
ALIAS = {
    "binh_thuong": "cuoi_nhe", "vui_tuoi": "cuoi_tit", "hao_hung": "cuoi_tit", "ngac_nhien": "o_do",
    "lo_lang": "lo_lang_gon_song", "nghi_ngo": "lo_lang_gon_song", "tuc_gian": "can_rang_nham_mat",
    "het_quyet_tam": "can_rang_nham_mat", "hoang_hot": "hoang_so_trang_mat", "soc_cuc_dai": "hoang_so_trang_mat",
}


def ten_chuan(name: str) -> str:
    name = ALIAS.get(name, name)
    if name not in TAT_CA_BIEU_CAM:
        raise ValueError(f"Biểu cảm '{name}' không hợp lệ. Chọn trong: {TAT_CA_BIEU_CAM}")
    return name


INK = (22, 22, 28, 255)
INK_SHADOW = (48, 44, 58, 220)
WHITE = (255, 255, 255, 255)
MOUTH_DARK = (58, 26, 30, 255)
RED = (214, 36, 44, 255)
TEAR = (64, 170, 255, 190)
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


def _render_face_image(name: str, size: int = FACE_SIZE):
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
    elif name == "nham_mat_u_u":
        for ex in (lx, rx):
            _line(d, _cong((ex - 112, ey - 8), (ex, ey + 128), (ex + 112, ey - 8)), 42)
        _line(d, _cong((cx - 110, my + 20), (cx, my + 104), (cx + 110, my + 20)), W)
    elif name == "o_do":
        _eye(d, lx, ey), _eye(d, rx, ey)
        d.ellipse([cx - 158, my - 70, cx + 158, my + 240], fill=RED, outline=INK, width=44)
    elif name == "lo_lang_gon_song":
        _eye(d, lx, ey + 10, 90, 148), _eye(d, rx, ey + 10, 90, 148)
        mays(-222, -170)
        _line(d, [(cx - 190 + i * 6.0, my + 56 + 36 * math.sin(i / 63 * 3 * 2 * math.pi)) for i in range(64)], 36)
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

    return img.resize((size, size), Image.LANCZOS)


def ensure_face(name: str, force: bool = False) -> Path:
    name = ten_chuan(name)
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
    """Sinh toàn bộ 10 texture mặt 1024x1024 vào `assets/faces_gneef/`."""
    return {name: ensure_face(name, force=force) for name in TAT_CA_BIEU_CAM}


def tao_vat_lieu_mat_gneef(expression: str = "binh_thuong"):
    """Tạo Blender 5.3 EEVEE Material mặt 2D trong suốt sắc nét, roughness 0.35."""
    import bpy

    expression = ten_chuan(expression)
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
            print(f"OK {k:20s} -> {p.name} ({p.stat().st_size // 1024} KB)")
        print(f"Tong cong {len(out)} texture mat 1024x1024 tai {FACES_DIR}")
