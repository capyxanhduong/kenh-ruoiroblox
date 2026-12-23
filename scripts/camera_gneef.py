"""Hệ đặt camera dọc 9:16 chuẩn DNA @Gneef cho Blender 5.3.

Quy tắc khóa cứng:
- Khung dọc 9:16 (`1080x1920` final hoặc `360x640` nháp Cửa 2), `24fps`.
- `use_dof = False` CỨNG trên mọi camera.
- 5 cự ly chuẩn:
  - `close_75`: đầu + ngực chiếm 70-85% chiều cao khung hình (cảnh thoại/cảm xúc).
  - `medium_two_shot`: khung 2 nhân vật từ thắt lưng trở lên.
  - `wide_street`: toàn cảnh phố/sân vườn ngoại ô.
  - `insert_prop`: cận cảnh đạo cụ / biển chữ phóng to trước ngực hoặc trên bàn (đọc trong 0.5s).
  - `top_down`: góc cắt mái từ trên cao, tự động gọi `bat_tat_tran(False)`.
- Tự động gọi `gan_den_fill_theo_camera()` để mặt nhân vật luôn sáng trong ở mọi góc quay.
"""
from __future__ import annotations

from typing import Tuple

from anh_sang_gneef import gan_den_fill_theo_camera
from the_gioi_gneef import bat_tat_tran

SHOT_PRESETS = {
    "close_75": {
        "offset": (0.16, -1.65, 1.46),
        "look_offset": (0.0, 0.0, 1.38),
        "lens": 52.0,
    },
    "medium_two_shot": {
        "offset": (0.0, -3.15, 1.38),
        "look_offset": (0.0, 0.0, 1.18),
        "lens": 42.0,
    },
    "wide_street": {
        "offset": (2.4, -7.2, 2.55),
        "look_offset": (0.0, 0.0, 1.25),
        "lens": 32.0,
    },
    "insert_prop": {
        "offset": (0.08, -1.15, 1.32),
        "look_offset": (0.0, 0.0, 1.05),
        "lens": 58.0,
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
    from mathutils import Vector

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

    cam_obj.location = (sx + ox, sy + oy, sz + oz)
    target = Vector((sx + lx, sy + ly, sz + lz))
    direction = target - cam_obj.location
    cam_obj.rotation_euler = direction.to_track_quat("-Z", "Y").to_euler()

    cam_obj.data.lens = spec["lens"]
    cam_obj.data.sensor_fit = "VERTICAL"
    cam_obj.data.clip_start = 0.05
    cam_obj.data.clip_end = 250.0
    # Khóa cứng tắt DOF chuẩn @Gneef
    cam_obj.data.dof.use_dof = False

    scene.camera = cam_obj

    # Tự động cắt trần khi quay `top_down`, bật lại cho góc khác
    bat_tat_tran(hien=(kieu != "top_down"))

    if gan_fill:
        gan_den_fill_theo_camera(cam_obj, preset=light_preset)

    return cam_obj


if __name__ == "__main__":
    print("Camera @Gneef san sang:", ", ".join(sorted(SHOT_PRESETS)))
