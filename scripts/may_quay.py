"""Hàm camera giật nhanh – phanh êm cực gọn (Blender 5.3).

Mục tiêu duy nhất: chấm dứt bệnh camera trôi chậm rùa bò đều đều.
Dùng đường cong `giat_em(t)`: đi ~80% quãng đường trong 0,3–0,4 giây đầu rồi hãm phanh êm ở điểm dừng.
"""
from __future__ import annotations

import math
import bpy
from mathutils import Matrix, Vector


def giat_em(t: float, do_gat: float = 3.5) -> float:
    """Đường cong vào nhanh – phanh êm (ease-out mạnh). t trong [0, 1].
    do_gat=3.5 -> tại 30% thời gian đầu đã đi được ~72% quãng đường (cảm giác lia/bay rất khét).
    """
    u = min(1.0, max(0.0, t))
    return 1.0 - (1.0 - u) ** do_gat


def giat_2_nhip(t: float, moc: float = 0.48) -> tuple[float, float]:
    """Dùng cho cú máy 2 nhịp trong 1 cảnh (vd: lia nhanh tới khung ảnh rồi phóng sát vào).
    Trả về (u_lia, u_zoom) đều dùng đường cong vào nhanh – phanh êm.
    """
    if t <= moc:
        return giat_em(t / max(1e-4, moc), 3.8), 0.0
    return 1.0, giat_em((t - moc) / max(1e-4, 1.0 - moc), 2.6)


def dat_cam_giat(
    cam_obj,
    f: int,
    f0: int,
    f1: int,
    vi_tri_dau,
    vi_tri_cuoi,
    nhin_dau,
    nhin_cuoi=None,
    lens_dau: float = 32.0,
    lens_cuoi: float | None = None,
    nghieng_do: float = 0.0,
    do_gat: float = 3.5,
):
    """Đặt vị trí, hướng nhìn, tiêu cự và độ nghiêng camera ở frame `f` theo nhịp giật nhanh – phanh êm.

    Gọi mỗi frame (hoặc đặt keyframe) cho mọi cú bay vút mở đầu, lia nhanh trong phòng, hay phóng sát vào vật.
    """
    t = 0.0 if f1 <= f0 else (f - f0) / (f1 - f0)
    u = giat_em(t, do_gat)
    p0, p1 = Vector(vi_tri_dau), Vector(vi_tri_cuoi)
    n0 = Vector(nhin_dau)
    n1 = Vector(nhin_dau if nhin_cuoi is None else nhin_cuoi)

    pos = p0.lerp(p1, u)
    tgt = n0.lerp(n1, u)
    cam_obj.location = pos

    huong = (tgt - pos)
    if huong.length > 1e-5:
        q = huong.to_track_quat("-Z", "Y")
        if nghieng_do:
            q = q @ Matrix.Rotation(math.radians(nghieng_do), 3, "Z").to_quaternion()
        cam_obj.rotation_euler = q.to_euler()

    cam_obj.data.dof.use_dof = False
    l1 = lens_dau if lens_cuoi is None else lens_cuoi
    cam_obj.data.lens = lens_dau + (l1 - lens_dau) * u
    return cam_obj
