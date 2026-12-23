"""Diễn xuất toàn thân chuẩn @Gneef kế thừa từ `kenh-duongroblox2/tools/blender/dien_xuat.py`.

Gắn trực tiếp với hệ 11 biểu cảm `bieu_cam_gneef.py` và rig R6 chuẩn (`goc`, `than`, `dau`,
`tay_tren.R/L`, `tay_duoi.R/L`, `dui.R/L`, `cang.R/L`).
Góc xoay tính bằng độ, XYZ.
"""
from __future__ import annotations

import math

import bpy

from bieu_cam_gneef import ensure_face

# Dáng nền tự nhiên: tay giãn nhẹ ~14°, khuỷu hơi cong, chân đứng vững không cứng đơ
NEN = {
    "tay_tren.R": (4, 0, -14),
    "tay_tren.L": (4, 0, 14),
    "tay_duoi.R": (8, 0, 0),
    "tay_duoi.L": (8, 0, 0),
    "dui.R": (2, 0, -5),
    "dui.L": (2, 0, 5),
    "cang.R": (-4, 0, 0),
    "cang.L": (-4, 0, 0),
}

# Mỗi dáng tiết chế @Gneef: (bieu_cam_gneef, {xương: (x, y, z)})
CAM_XUC = {
    "binh_thuong": ("binh_thuong", {"dau": (0, 5, 4), "than": (0, 3, 0)}),
    "vui_tuoi": ("vui_tuoi", {"dau": (3, 4, -5), "than": (2, 3, 0), "tay_tren.R": (10, 0, -18), "tay_duoi.R": (26, 0, 0)}),
    "chao": ("vui_tuoi", {"tay_tren.R": (0, 0, -135), "tay_duoi.R": (16, 0, -20), "tay_tren.L": (6, 0, 12), "dau": (0, 7, -8), "than": (0, 5, 4)}),
    "chi_tay": ("het_quyet_tam", {"than": (-6, 8, 0), "dau": (4, -6, 0), "tay_tren.R": (82, 0, -6), "tay_duoi.R": (10, 0, 0), "tay_tren.L": (-8, 0, 16)}),
    "gio_dao_cu": ("hao_hung", {"tay_tren.R": (10, 0, -12), "tay_duoi.R": (78, 0, 0), "tay_tren.L": (4, 0, 15), "dau": (2, 4, -4)}),
    "om_nguc": ("lo_lang", {"than": (-5, 0, 0), "dau": (-6, 5, 6), "tay_tren.R": (44, 0, 16), "tay_duoi.R": (92, 0, 0), "tay_tren.L": (44, 0, -16), "tay_duoi.L": (92, 0, 0)}),
    "ngac_nhien": ("ngac_nhien", {"than": (8, 0, 0), "dau": (6, 0, 0), "tay_tren.R": (36, 0, -32), "tay_duoi.R": (56, 0, 0), "tay_tren.L": (36, 0, 32), "tay_duoi.L": (56, 0, 0)}),
    "hoang_hot": ("hoang_hot", {"than": (10, 0, 3), "dau": (5, 0, -7), "tay_tren.R": (96, 0, -18), "tay_duoi.R": (52, 0, 0), "tay_tren.L": (86, 0, 20), "tay_duoi.L": (56, 0, 0)}),
    "soc_cuc_dai": ("soc_cuc_dai", {"than": (12, 0, 0), "dau": (8, 0, 0), "tay_tren.R": (110, 0, -24), "tay_duoi.R": (46, 0, 0), "tay_tren.L": (110, 0, 24), "tay_duoi.L": (46, 0, 0)}),
    "buon_ba": ("buon_ba", {"than": (-10, 0, 0), "dau": (-14, 8, 5), "tay_tren.R": (8, 0, -4), "tay_tren.L": (8, 0, 4)}),
    "tuc_gian": ("tuc_gian", {"than": (-8, 0, 0), "dau": (-6, 0, 0), "tay_tren.R": (-12, 0, -22), "tay_duoi.R": (24, 0, 0), "tay_tren.L": (-12, 0, 22), "tay_duoi.L": (24, 0, 0)}),
    "nghi_ngo": ("nghi_ngo", {"than": (3, -8, 0), "dau": (-2, 12, 10), "tay_tren.R": (40, 0, 20), "tay_duoi.R": (104, 0, 0)}),
    "hao_hung": ("hao_hung", {"than": (6, 0, 0), "dau": (8, 0, -5), "tay_tren.R": (24, 0, -34), "tay_duoi.R": (58, 0, 0), "tay_tren.L": (24, 0, 34), "tay_duoi.L": (58, 0, 0)}),
}


def doi_mat_rig(arm, expression: str) -> None:
    """Đổi biểu cảm 2D từ 11 mặt `bieu_cam_gneef.py` trực tiếp lên vật liệu mặt của rig."""
    img_path = ensure_face(expression)
    img = bpy.data.images.load(str(img_path), check_existing=True)
    img.colorspace_settings.name = "sRGB"
    for o in arm.children_recursive:
        if o.type == "MESH" and "dau" in o.name:
            for s in o.material_slots:
                m = s.material
                if m and m.use_nodes:
                    tex = m.node_tree.nodes.get("Gneef_FaceTex")
                    if tex is not None:
                        tex.image = img
                        return


def dat_dang(arm, xuong: dict | None = None) -> None:
    """Đặt dáng toàn thân theo từ điển góc xoay xương (độ, XYZ)."""
    arm.animation_data_clear()
    goc = dict(NEN)
    if xuong:
        goc.update(xuong)
    for pb in arm.pose.bones:
        pb.rotation_mode = "XYZ"
        pb.rotation_euler = [math.radians(v) for v in goc.get(pb.name, (0, 0, 0))]
        pb.location = (0, 0, 0)


def dien(arm, cam_xuc: str, giu_dang: bool = False) -> None:
    """Áp dụng trọn bộ (biểu cảm + dáng cơ thể) cho 1 câu thoại."""
    mat, xuong = CAM_XUC[cam_xuc]
    doi_mat_rig(arm, mat)
    if not giu_dang:
        dat_dang(arm, xuong)


def song(arm, cam_xuc: str, t: float, noi: bool = False, pha: float = 0.0, giu_dang: bool = False) -> None:
    """Giữ nhân vật sống tự nhiên theo từng khung hình (nhịp thở nhẹ + gật đầu khi nói)."""
    mat, xuong_goc = CAM_XUC[cam_xuc]
    doi_mat_rig(arm, mat)
    if giu_dang:
        return
    d = dict(NEN)
    d.update(xuong_goc)

    def cong(xuong, dx=0.0, dy=0.0, dz=0.0):
        x, y, z = d.get(xuong, (0, 0, 0))
        d[xuong] = (x + dx, y + dy, z + dz)

    tho = math.sin(2 * math.pi * 0.35 * t + pha)
    lac = math.sin(2 * math.pi * 0.19 * t + pha * 2.1)
    cong("than", 1.1 * tho, 2.4 * lac, 1.0 * lac)
    cong(
        "dau",
        1.2 * math.sin(2 * math.pi * 0.55 * t + pha) + (3.0 * math.sin(2 * math.pi * 2.2 * t) if noi else 0.0),
        4.0 * math.sin(2 * math.pi * 0.23 * t + pha * 1.7),
        1.6 * lac,
    )
    for tay, s in (("tay_tren.R", 1), ("tay_tren.L", -1)):
        cong(tay, 2.0 * tho + (4.2 * math.sin(2 * math.pi * 1.3 * t + s) if noi else 0.0), 0, 0)
    dat_dang(arm, d)
