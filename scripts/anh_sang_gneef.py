"""Preset ánh sáng chuẩn DNA @Gneef cho Blender 5.3 EEVEE.

2 preset cố định:
- `ban_ngay_gneef`: trời xanh tươi sáng trong, nắng ấm sạch, front fill mềm chiếu thẳng mặt.
- `bao_bang_dem_gneef`: cảnh đêm / bão tuyết lạnh sắc nét nhưng mặt nhân vật VẪN sáng rõ,
  không bao giờ bị tối/bẩn nhờ front fill mềm + bounce băng sạch.
- `gan_den_fill_theo_camera(cam_obj, preset)`: gắn đèn `Gneef_FrontFill` mềm đi theo trục
  nhìn của camera đang kích hoạt để mọi góc quay 360° trên phố đều sáng mặt 100%.

Quy tắc bắt buộc:
- Engine: EEVEE
- Color Management: AgX với Look `AgX - Punchy`
- `use_dof = False` trên mọi camera
"""
from __future__ import annotations

import math
from typing import Tuple


def _chon_engine_eevee(scene) -> str:
    """Tự nhận đúng tên enum EEVEE trên Blender 5.x (BLENDER_EEVEE / BLENDER_EEVEE_NEXT)."""
    prop = scene.render.bl_rna.properties["engine"]
    valid = {item.identifier for item in prop.enum_items}
    for candidate in ("BLENDER_EEVEE_NEXT", "BLENDER_EEVEE"):
        if candidate in valid:
            scene.render.engine = candidate
            return candidate
    raise RuntimeError(f"Không tìm thấy EEVEE trong danh sách engine: {sorted(valid)}")


def _thiet_lap_quan_ly_mau(scene, exposure: float = 0.15) -> None:
    vs = scene.view_settings
    vs.view_transform = "AgX"
    try:
        vs.look = "AgX - Punchy"
    except TypeError:
        vs.look = "None"
    vs.exposure = exposure
    vs.gamma = 1.0


def tat_dof_toan_scene(scene) -> None:
    """Tắt DOF trên toàn bộ camera để khung hình luôn sắc nét kiểu @Gneef."""
    import bpy

    for cam in bpy.data.cameras:
        cam.dof.use_dof = False


def _xoa_den_gneef_cu(scene) -> None:
    import bpy

    for obj in list(scene.objects):
        if obj.type == "LIGHT" and obj.name.startswith("Gneef_"):
            bpy.data.objects.remove(obj, do_unlink=True)


def _aim_at(obj, target: Tuple[float, float, float]) -> None:
    from mathutils import Vector

    direction = Vector(target) - obj.location
    obj.rotation_euler = direction.to_track_quat("-Z", "Y").to_euler()


def _tao_den(
    scene,
    ten: str,
    light_type: str,
    location: Tuple[float, float, float],
    target: Tuple[float, float, float],
    color: Tuple[float, float, float],
    energy: float,
    size: float = 2.0,
    use_shadow: bool = True,
):
    import bpy

    ldata = bpy.data.lights.new(name=ten, type=light_type)
    ldata.color = color
    ldata.energy = energy
    if hasattr(ldata, "use_shadow"):
        ldata.use_shadow = use_shadow
    if light_type == "AREA":
        ldata.shape = "RECTANGLE"
        ldata.size = size
        ldata.size_y = size * 0.75
    elif light_type == "SUN":
        ldata.angle = math.radians(2.2)

    obj = bpy.data.objects.new(name=ten, object_data=ldata)
    scene.collection.objects.link(obj)
    obj.location = location
    _aim_at(obj, target)
    return obj


def _cai_world_sky(scene, top_color: Tuple[float, float, float], horizon_color: Tuple[float, float, float], strength: float) -> None:
    import bpy

    if scene.world is None:
        scene.world = bpy.data.worlds.new("Gneef_World")
    world = scene.world
    world.use_nodes = True
    nt = world.node_tree
    nodes = nt.nodes
    links = nt.links
    nodes.clear()

    out = nodes.new("ShaderNodeOutputWorld")
    out.location = (460, 0)

    bg = nodes.new("ShaderNodeBackground")
    bg.location = (220, 0)
    bg.inputs["Strength"].default_value = strength

    ramp = nodes.new("ShaderNodeValToRGB")
    ramp.location = (-80, 0)
    ramp.color_ramp.elements[0].position = 0.0
    ramp.color_ramp.elements[0].color = (*horizon_color, 1.0)
    ramp.color_ramp.elements[1].position = 0.55
    ramp.color_ramp.elements[1].color = (*top_color, 1.0)

    sep = nodes.new("ShaderNodeSeparateXYZ")
    sep.location = (-280, 0)

    tc = nodes.new("ShaderNodeTexCoord")
    tc.location = (-480, 0)

    links.new(tc.outputs["Generated"], sep.inputs["Vector"])
    links.new(sep.outputs["Z"], ramp.inputs["Fac"])
    links.new(ramp.outputs["Color"], bg.inputs["Color"])
    links.new(bg.outputs["Background"], out.inputs["Surface"])


def gan_den_fill_theo_camera(cam_obj, preset: str = "ban_ngay_gneef"):
    """Gắn đèn `Gneef_FrontFill` mềm (không đổ bóng) đi theo trục nhìn của camera.

    Giúp mặt nhân vật luôn sáng trong 100% dù camera quay bất kỳ hướng nào trên phố.
    """
    import bpy

    scene = bpy.context.scene
    for obj in list(scene.objects):
        if obj.type == "LIGHT" and obj.name == "Gneef_FrontFill":
            bpy.data.objects.remove(obj, do_unlink=True)

    is_night = preset == "bao_bang_dem_gneef"
    ldata = bpy.data.lights.new(name="Gneef_FrontFill", type="AREA")
    ldata.shape = "RECTANGLE"
    ldata.size = 3.2
    ldata.size_y = 2.4
    ldata.color = (1.0, 0.96, 0.92) if is_night else (1.0, 0.99, 0.97)
    ldata.energy = 150.0 if is_night else 115.0
    if hasattr(ldata, "use_shadow"):
        ldata.use_shadow = False

    light_obj = bpy.data.objects.new(name="Gneef_FrontFill", object_data=ldata)
    scene.collection.objects.link(light_obj)
    light_obj.parent = cam_obj
    # Đặt ngay phía trên-trước ống kính và chiếu dọc theo trục -Z của camera
    light_obj.location = (0.0, 0.35, -0.25)
    light_obj.rotation_euler = (0.0, 0.0, 0.0)
    return light_obj


def ban_ngay_gneef(scene=None, target: Tuple[float, float, float] = (0.0, 0.0, 1.4)) -> dict:
    """Preset 1: Ban ngày sáng trong, trời xanh tươi, mặt nhân vật sáng sạch."""
    import bpy

    scene = scene or bpy.context.scene
    engine = _chon_engine_eevee(scene)
    _thiet_lap_quan_ly_mau(scene, exposure=0.12)
    tat_dof_toan_scene(scene)
    _xoa_den_gneef_cu(scene)

    _cai_world_sky(
        scene,
        top_color=(0.24, 0.58, 0.96),
        horizon_color=(0.76, 0.91, 1.0),
        strength=1.15,
    )

    tx, ty, tz = target
    _tao_den(
        scene,
        "Gneef_KeySun",
        "SUN",
        (tx + 5.0, ty - 6.0, tz + 8.5),
        target,
        color=(1.0, 0.97, 0.91),
        energy=3.2,
        use_shadow=True,
    )
    _tao_den(
        scene,
        "Gneef_FrontFill",
        "AREA",
        (tx, ty - 4.2, tz + 0.5),
        target,
        color=(1.0, 0.99, 0.97),
        energy=120.0,
        size=3.6,
        use_shadow=False,
    )
    _tao_den(
        scene,
        "Gneef_RimLight",
        "AREA",
        (tx - 3.0, ty + 4.0, tz + 3.0),
        target,
        color=(0.90, 0.96, 1.0),
        energy=95.0,
        size=2.6,
        use_shadow=False,
    )

    return {"preset": "ban_ngay_gneef", "engine": engine, "look": "AgX - Punchy", "use_dof": False}


def bao_bang_dem_gneef(scene=None, target: Tuple[float, float, float] = (0.0, 0.0, 1.4)) -> dict:
    """Preset 2: Đêm / bão băng xanh lạnh nhưng mặt nhân vật VẪN sáng rõ không ám bẩn."""
    import bpy

    scene = scene or bpy.context.scene
    engine = _chon_engine_eevee(scene)
    _thiet_lap_quan_ly_mau(scene, exposure=0.22)
    tat_dof_toan_scene(scene)
    _xoa_den_gneef_cu(scene)

    _cai_world_sky(
        scene,
        top_color=(0.07, 0.14, 0.30),
        horizon_color=(0.24, 0.40, 0.62),
        strength=0.95,
    )

    tx, ty, tz = target
    _tao_den(
        scene,
        "Gneef_KeyMoon",
        "SUN",
        (tx - 4.5, ty - 5.0, tz + 7.5),
        target,
        color=(0.72, 0.87, 1.0),
        energy=2.2,
        use_shadow=True,
    )
    _tao_den(
        scene,
        "Gneef_FrontFill",
        "AREA",
        (tx, ty - 3.8, tz + 0.4),
        target,
        color=(1.0, 0.96, 0.92),
        energy=155.0,
        size=3.8,
        use_shadow=False,
    )
    _tao_den(
        scene,
        "Gneef_SnowBounce",
        "AREA",
        (tx, ty - 2.2, tz - 1.2),
        target,
        color=(0.82, 0.93, 1.0),
        energy=65.0,
        size=4.0,
        use_shadow=False,
    )
    _tao_den(
        scene,
        "Gneef_RimIce",
        "AREA",
        (tx + 3.2, ty + 3.8, tz + 2.6),
        target,
        color=(0.66, 0.88, 1.0),
        energy=130.0,
        size=2.8,
        use_shadow=False,
    )

    return {"preset": "bao_bang_dem_gneef", "engine": engine, "look": "AgX - Punchy", "use_dof": False}


PRESETS = {
    "ban_ngay_gneef": ban_ngay_gneef,
    "bao_bang_dem_gneef": bao_bang_dem_gneef,
}


def ap_dung_anh_sang(preset: str, scene=None, target: Tuple[float, float, float] = (0.0, 0.0, 1.4)) -> dict:
    if preset not in PRESETS:
        raise ValueError(f"Không có preset ánh sáng '{preset}'. Chọn: {sorted(PRESETS)}")
    return PRESETS[preset](scene=scene, target=target)


if __name__ == "__main__":
    print("Preset anh sang @Gneef san sang:", ", ".join(sorted(PRESETS)))
