"""Hệ đặt camera dọc 9:16 chuẩn DNA @Gneef (kế thừa từ `cam_ro.py`) cho Blender 5.3.

Quy tắc khóa cứng:
- Khung dọc 9:16 (`1080x1920` final hoặc `360x640` nháp Cửa 2), `24fps`, `CAO_CAM_BIEN = 36.0`.
- `use_dof = False` CỨNG trên mọi camera.
- 5 cự ly chuẩn @Gneef:
  - `close_75`: đầu + ngực chiếm 70-85% chiều cao khung hình (cảnh thoại/cảm xúc).
  - `medium_two_shot`: khung 2 nhân vật từ thắt lưng trở lên.
  - `wide_street`: toàn cảnh phố/sân vườn ngoại ô.
  - `insert_prop`: cận cảnh đạo cụ / biển chữ phóng to (đọc trong 0.5s).
  - `top_down`: góc cắt mái từ trên cao, tự động gọi `bat_tat_tran(False)`.
- Hỗ trợ chuyển động máy mượt (`chuyen_dong`: `push_in`, `pull_back`, `drift`) và `handheld_shake`.
- Tự động gọi `gan_den_fill_theo_camera()` để mặt nhân vật luôn sáng trong ở mọi góc quay.
"""
from __future__ import annotations

import math
from typing import Tuple

from anh_sang_gneef import gan_den_fill_theo_camera
from the_gioi_gneef import bat_tat_tran

CAO_CAM_BIEN = 36.0

SHOT_PRESETS = {
    "close_75": {
        "offset": (0.20, -2.05, 1.38),
        "look_offset": (0.0, 0.0, 1.24),
        "lens": 45.0,
    },
    "medium_two_shot": {
        "offset": (0.28, -3.75, 1.35),
        "look_offset": (0.0, 0.0, 1.06),
        "lens": 42.0,
    },
    "wide_street": {
        "offset": (1.6, -5.8, 1.95),
        "look_offset": (0.0, 0.0, 1.15),
        "lens": 34.0,
    },
    "insert_prop": {
        "offset": (0.10, -1.35, 1.28),
        "look_offset": (0.0, 0.0, 1.05),
        "lens": 52.0,
    },
    "top_down": {
        "offset": (0.0, -0.35, 7.8),
        "look_offset": (0.0, 0.0, 0.4),
        "lens": 35.0,
    },
}


def cai_khung_9_16(scene=None, draft: bool = False, fps: int = 24) -> None:
    """Thiết lập độ phân giải dọc 9:16 (1080x1920 hoặc 360x640 cho Cửa 2) và 24fps."""
    import bpy

    scene = scene or bpy.context.scene
    scene.render.resolution_x = 360 if draft else 1080
    scene.render.resolution_y = 640 if draft else 1920
    scene.render.resolution_percentage = 100
    scene.render.fps = fps


def _dat_huong(cam_obj, vt, dich) -> None:
    from mathutils import Vector

    cam_obj.location = Vector(vt)
    d = Vector(dich) - Vector(vt)
    cam_obj.rotation_mode = "XYZ"
    if abs(d.x) < 1e-6 and abs(d.y) < 1e-6:
        cam_obj.rotation_euler = (0.0, 0.0, 0.0)
    else:
        cam_obj.rotation_euler = d.to_track_quat("-Z", "Y").to_euler()


def dat_camera_gneef(
    kieu: str = "close_75",
    subject_pos: Tuple[float, float, float] = (0.0, 0.0, 0.0),
    ten: str = "Gneef_Camera",
    draft: bool = False,
    gan_fill: bool = True,
    light_preset: str = "ban_ngay_gneef",
    scene=None,
):
    """Đặt và kích hoạt camera 9:16 chuẩn @Gneef (`use_dof = False` cứng)."""
    import bpy

    if kieu not in SHOT_PRESETS:
        raise ValueError(f"Không có kiểu camera '{kieu}'. Chọn trong: {sorted(SHOT_PRESETS)}")

    scene = scene or bpy.context.scene
    cai_khung_9_16(scene, draft=draft)

    cam_obj = bpy.data.objects.get(ten)
    if cam_obj is None or cam_obj.type != "CAMERA":
        cam_data = bpy.data.cameras.new(name=ten)
        cam_obj = bpy.data.objects.new(name=ten, object_data=cam_data)
        scene.collection.objects.link(cam_obj)

    spec = SHOT_PRESETS[kieu]
    sx, sy, sz = subject_pos
    ox, oy, oz = spec["offset"]
    lx, ly, lz = spec["look_offset"]

    vt = (sx + ox, sy + oy, sz + oz)
    dich = (sx + lx, sy + ly, sz + lz)
    _dat_huong(cam_obj, vt, dich)

    cam_obj["goc"] = [float(v) for v in vt]
    cam_obj["nhin"] = [float(v) for v in dich]

    cam_obj.data.lens = spec["lens"]
    cam_obj.data.sensor_fit = "VERTICAL"
    cam_obj.data.sensor_height = CAO_CAM_BIEN
    cam_obj.data.clip_start = 0.05
    cam_obj.data.clip_end = 250.0
    cam_obj.data.dof.use_dof = False

    scene.camera = cam_obj
    bat_tat_tran(hien=(kieu != "top_down"))

    if gan_fill:
        gan_den_fill_theo_camera(cam_obj, preset=light_preset)

    return cam_obj


def chuyen_dong(cam_obj, k: float, kieu: str = "push_in", bien: float = 0.05) -> None:
    """Chuyển động máy mượt tuyến tính theo tiến độ shot `k` trong [0, 1]."""
    from mathutils import Vector

    vt = Vector(cam_obj["goc"])
    dich = Vector(cam_obj["nhin"])
    d = dich - vt
    if kieu == "push_in":
        _dat_huong(cam_obj, vt + d * bien * k, dich)
    elif kieu == "pull_back":
        _dat_huong(cam_obj, vt - d * bien * k, dich)
    elif kieu == "drift":
        ngang = d.cross(Vector((0, 0, 1)))
        ngang = ngang.normalized() if ngang.length > 1e-6 else Vector((1, 0, 0))
        lech = ngang * d.length * bien * (k - 0.5) + d * bien * 0.5 * k
        _dat_huong(cam_obj, vt + lech, dich + ngang * d.length * bien * 0.4 * (k - 0.5))
    else:
        raise ValueError(f"Kiểu chuyển động không hợp lệ: {kieu}")


def handheld_shake(cam_obj, amp: float = 0.010, frame: int | None = None, seed: float = 0.0) -> None:
    """Rung tay cầm nhẹ đa tần số để không khung nào bị đơ."""
    import bpy
    from mathutils import Euler, Vector

    f = bpy.context.scene.frame_current if frame is None else frame
    t = float(f) / 24.0 + float(seed)
    dx = amp * (0.60 * math.sin(2 * math.pi * 2.7 * t) + 0.40 * math.sin(2 * math.pi * 6.3 * t + 1.1))
    dy = amp * 0.5 * math.sin(2 * math.pi * 3.1 * t + 0.7)
    dz = amp * (0.55 * math.cos(2 * math.pi * 2.3 * t + 0.4) + 0.45 * math.sin(2 * math.pi * 5.9 * t))
    q_base = cam_obj.rotation_euler.to_quaternion()
    cam_obj.location = cam_obj.location + q_base @ Vector((dx, dz, dy))
    rot_amp = amp * 0.42
    q_moi = q_base @ Euler((
        rot_amp * math.sin(2 * math.pi * 3.4 * t + 0.3),
        rot_amp * math.cos(2 * math.pi * 2.9 * t + 1.7),
        rot_amp * 0.8 * math.sin(2 * math.pi * 4.1 * t + 2.1),
    ), "XYZ").to_quaternion()
    cam_obj.rotation_euler = q_moi.to_euler(cam_obj.rotation_mode)


if __name__ == "__main__":
    print("Camera @Gneef san sang:", ", ".join(sorted(SHOT_PRESETS)))
