"""Chuẩn thế giới & kiến trúc @Gneef cho Blender 5.3.

Quy tắc cố định:
- Phố ngoại ô Roblox tươi sáng, gọn gàng, sạch sẽ: nhà khối vuông mái dốc màu pastel/tươi
  tương phản mạnh (xanh teal, vàng kem, đỏ gạch, xanh dương nhạt) kèm khung cửa sổ, phào chỉ
  và hàng rào TRẮNG dày nổi bật.
- Luật khép kín chân trời (Zero Void): lớp cây thông/cây khối Roblox + mái nhà xa bao quanh
  360 độ dưới nền trời xanh tươi có mây khối trắng mềm — không bao giờ lộ nền trống.
- Nội thất gọn: phòng chữ nhật nhỏ đối xứng, tường xanh teal + phào trắng + sàn gỗ ấm hoặc
  thảm đỏ, tối đa 3-5 đạo cụ chính, hỗ trợ bật/tắt trần (`bat_tat_tran`) cho góc `top_down`.
- Tỷ lệ đạo cụ (Oversized Readability): phóng to +15%..25% (`PROP_OVERSIZE = 1.20`) với đường nét dày.
"""
from __future__ import annotations

import math
from typing import Iterable, Optional, Tuple

from vai_gneef import gan_vat_lieu_gneef

STUD = 0.35
PROP_OVERSIZE = 1.20  # Phóng to 20% mặc định để đọc rõ trong 0.5s trên điện thoại

MAU_NHA_PASTEL = (
    ("#2A7B88", "#1E5B66"),  # Xanh teal
    ("#F4D37A", "#C99A3B"),  # Vàng kem
    ("#D96459", "#A64138"),  # Đỏ gạch
    ("#7EB6E8", "#4D86BA"),  # Xanh dương nhạt
)


def _ensure_collection(name: str, parent=None):
    import bpy

    if name in bpy.data.collections:
        return bpy.data.collections[name]
    col = bpy.data.collections.new(name)
    (parent or bpy.context.scene.collection).children.link(col)
    return col


def _link_only(obj, collection) -> None:
    for c in list(obj.users_collection):
        c.objects.unlink(obj)
    collection.objects.link(obj)


def _mat_mau_sach(ten: str, hex_color: str, roughness: float = 0.55):
    """Vật liệu sơn mịn sáng sạch cho phào trắng / kính / mây / tán lá khối."""
    import bpy

    if ten in bpy.data.materials:
        return bpy.data.materials[ten]
    h = hex_color.lstrip("#")
    r, g, b = (int(h[i:i + 2], 16) / 255.0 for i in (0, 2, 4))
    # Chuyển sRGB -> Linear gần đúng
    lr, lg, lb = r ** 2.2, g ** 2.2, b ** 2.2
    mat = bpy.data.materials.new(name=ten)
    mat.use_nodes = True
    bsdf = mat.node_tree.nodes.get("Principled BSDF")
    if bsdf:
        bsdf.inputs["Base Color"].default_value = (lr, lg, lb, 1.0)
        bsdf.inputs["Roughness"].default_value = roughness
        if "Specular IOR Level" in bsdf.inputs:
            bsdf.inputs["Specular IOR Level"].default_value = 0.25
    return mat


def _add_box(name: str, size: Tuple[float, float, float], loc: Tuple[float, float, float], col, bevel: float = 0.03):
    import bpy

    bpy.ops.mesh.primitive_cube_add(size=1.0, location=loc)
    obj = bpy.context.active_object
    obj.name = name
    obj.scale = size
    bpy.ops.object.transform_apply(scale=True)
    if bevel > 0:
        mod = obj.modifiers.new("Bevel", "BEVEL")
        mod.width = bevel
        mod.segments = 2
    _link_only(obj, col)
    return obj


def tao_cay_thong_roblox(loc: Tuple[float, float, float], scale: float = 1.0, col=None, ten: str = "Pine"):
    """Cây thông khối Roblox xanh tươi 3 tầng cho vòng khép kín chân trời."""
    import bpy

    col = col or _ensure_collection("Gneef_Horizon")
    root = bpy.data.objects.new(ten, None)
    root.location = loc
    col.objects.link(root)

    trunk = _add_box(f"{ten}_Trunk", (0.55 * scale, 0.55 * scale, 1.6 * scale), (0, 0, 0.8 * scale), col, bevel=0.04)
    gan_vat_lieu_gneef(trunk, "wood_planks", base_color="#7A4E2D", accent_color="#59351C", uv_scale=2.0)
    trunk.parent = root

    mat_leaf = _mat_mau_sach("Gneef_PineLeaf", "#2E8B57", roughness=0.68)
    tiers = ((2.4, 1.4, 1.8), (1.85, 1.3, 2.9), (1.25, 1.2, 3.9))
    for i, (w, h, z) in enumerate(tiers):
        t = _add_box(f"{ten}_Tier{i}", (w * scale, w * scale, h * scale), (0, 0, z * scale), col, bevel=0.06)
        t.data.materials.append(mat_leaf)
        t.parent = root
    return root


def tao_nha_ngoai_o(
    loc: Tuple[float, float, float],
    rot_z: float = 0.0,
    wall_hex: str = "#2A7B88",
    roof_hex: str = "#1E5B66",
    size: Tuple[float, float, float] = (5.6, 4.8, 3.6),
    col=None,
    ten: str = "House",
):
    """Nhà phố ngoại ô khối vuông mái dốc màu pastel + khung cửa sổ & phào TRẮNG dày."""
    import bpy

    col = col or _ensure_collection("Gneef_World")
    root = bpy.data.objects.new(ten, None)
    root.location = loc
    root.rotation_euler = (0.0, 0.0, rot_z)
    col.objects.link(root)

    w, d, h = size
    body = _add_box(f"{ten}_Body", (w, d, h), (0, 0, h / 2), col, bevel=0.04)
    gan_vat_lieu_gneef(body, "wall_teal_trim", base_color=wall_hex, accent_color="#FFFFFF", uv_scale=1.2)
    body.parent = root

    # Mái dốc 2 mái gọn sạch
    roof_h = 1.6
    bpy.ops.mesh.primitive_cone_add(vertices=4, radius1=max(w, d) * 0.78, depth=roof_h, location=(0, 0, h + roof_h / 2))
    roof = bpy.context.active_object
    roof.name = f"{ten}_Roof"
    roof.rotation_euler = (0, 0, math.radians(45))
    roof.scale = (w / max(w, d) * 1.06, d / max(w, d) * 1.06, 1.0)
    bpy.ops.object.transform_apply(scale=True)
    _link_only(roof, col)
    roof.data.materials.append(_mat_mau_sach(f"Gneef_Roof_{roof_hex}", roof_hex, roughness=0.6))
    roof.parent = root

    # Phào trắng & khung cửa sổ dày nổi bật mặt trước (-Y)
    mat_white = _mat_mau_sach("Gneef_TrimWhite", "#FFFFFF", roughness=0.45)
    mat_glass = _mat_mau_sach("Gneef_WindowGlass", "#AEE4FF", roughness=0.18)
    for sx in (-w * 0.28, w * 0.28):
        frame = _add_box(f"{ten}_WinFrame_{sx:.1f}", (1.15, 0.16, 1.15), (sx, -d / 2 - 0.04, h * 0.56), col, bevel=0.02)
        frame.data.materials.append(mat_white)
        frame.parent = root
        pane = _add_box(f"{ten}_WinPane_{sx:.1f}", (0.85, 0.18, 0.85), (sx, -d / 2 - 0.06, h * 0.56), col, bevel=0.01)
        pane.data.materials.append(mat_glass)
        pane.parent = root

    # Cửa chính giữa + khung trắng
    door_f = _add_box(f"{ten}_DoorFrame", (1.28, 0.18, 2.25), (0, -d / 2 - 0.04, 1.12), col, bevel=0.02)
    door_f.data.materials.append(mat_white)
    door_f.parent = root
    door = _add_box(f"{ten}_Door", (1.0, 0.20, 2.05), (0, -d / 2 - 0.06, 1.03), col, bevel=0.02)
    gan_vat_lieu_gneef(door, "wood_planks", base_color="#B5835A", accent_color="#8B5E3C", uv_scale=1.5)
    door.parent = root
    return root


def tao_vong_chan_troi_360(radius: float = 28.0, so_cay: int = 28, so_nha: int = 8) -> None:
    """Luật Zero Void: vòng 360 độ gồm cây thông + mái nhà xa + mây khối trắng mềm."""
    col = _ensure_collection("Gneef_Horizon")

    # Vòng cây thông 360 độ
    for i in range(so_cay):
        ang = (2.0 * math.pi * i) / so_cay
        r = radius + (1.8 if i % 2 == 0 else -1.2)
        sc = 1.15 + (i % 3) * 0.22
        tao_cay_thong_roblox((math.cos(ang) * r, math.sin(ang) * r, 0.0), scale=sc, col=col, ten=f"HorizonPine_{i:02d}")

    # Lớp nhà ngoại ô xa xen kẽ
    for j in range(so_nha):
        ang = (2.0 * math.pi * j) / so_nha + 0.22
        r = radius + 6.5
        wall_hex, roof_hex = MAU_NHA_PASTEL[j % len(MAU_NHA_PASTEL)]
        tao_nha_ngoai_o(
            loc=(math.cos(ang) * r, math.sin(ang) * r, 0.0),
            rot_z=ang + math.pi / 2,
            wall_hex=wall_hex,
            roof_hex=roof_hex,
            col=col,
            ten=f"HorizonHouse_{j:02d}",
        )

    # Mây khối trắng mềm trên trời
    mat_cloud = _mat_mau_sach("Gneef_CloudWhite", "#FFFFFF", roughness=0.85)
    for k in range(10):
        ang = (2.0 * math.pi * k) / 10.0
        r = radius + 10.0
        z = 14.0 + (k % 3) * 2.5
        c = _add_box(f"HorizonCloud_{k:02d}", (5.5, 2.8, 1.3), (math.cos(ang) * r, math.sin(ang) * r, z), col, bevel=0.35)
        c.data.materials.append(mat_cloud)


def tao_san_vuon_ngoai_o(size: float = 20.0) -> None:
    """Sân vườn ngoại ô đối xứng: cỏ tươi + luống đất đinh vuông + hàng rào trắng dày + vòng 360°."""
    col = _ensure_collection("Gneef_World")

    # Nền cỏ sáng sạch
    ground = _add_box("Gneef_Lawn", (size * 4.5, size * 4.5, 0.4), (0, 0, -0.2), col, bevel=0.0)
    ground.data.materials.append(_mat_mau_sach("Gneef_GrassFresh", "#5DBE56", roughness=0.78))

    # Luống đất vườn có đinh vuông ở trung tâm
    soil = _add_box("Gneef_GardenPlot", (5.6, 5.6, 0.16), (0, 0, 0.08), col, bevel=0.02)
    gan_vat_lieu_gneef(soil, "studded_soil", uv_scale=2.0)

    # Hàng rào trắng dày bao quanh sân
    half = size / 2.0
    fence_specs = [
        ("Fence_N", (size, 0.25, 1.15), (0, half, 0.575)),
        ("Fence_S", (size, 0.25, 1.15), (0, -half, 0.575)),
        ("Fence_E", (0.25, size, 1.15), (half, 0, 0.575)),
        ("Fence_W", (0.25, size, 1.15), (-half, 0, 0.575)),
    ]
    for name, sz, loc in fence_specs:
        f = _add_box(name, sz, loc, col, bevel=0.02)
        gan_vat_lieu_gneef(f, "white_fence", uv_scale=3.0)

    tao_vong_chan_troi_360(radius=size * 1.4)


def tao_phong_noi_that_gon(
    width: float = 6.4,
    depth: float = 5.2,
    height: float = 3.2,
    wall_kind: str = "wall_teal_trim",
    co_tham_do: bool = True,
) -> dict:
    """Phòng chữ nhật nhỏ đối xứng, tường tương phản + phào trắng + sàn gỗ ấm, hỗ trợ cắt mái `top_down`."""
    col = _ensure_collection("Gneef_Interior")
    t = 0.22

    floor = _add_box("Room_Floor", (width, depth, 0.2), (0, 0, -0.1), col, bevel=0.0)
    gan_vat_lieu_gneef(floor, "wood_planks", uv_scale=2.2)

    if co_tham_do:
        rug = _add_box("Room_RedRug", (width * 0.56, depth * 0.52, 0.04), (0, 0, 0.02), col, bevel=0.015)
        gan_vat_lieu_gneef(rug, "ribbed_knit", base_color="#C93B3B", accent_color="#992424", uv_scale=2.5)

    walls = [
        ("Room_Wall_Back", (width, t, height), (0, depth / 2, height / 2)),
        ("Room_Wall_Front", (width, t, height), (0, -depth / 2, height / 2)),
        ("Room_Wall_Left", (t, depth, height), (-width / 2, 0, height / 2)),
        ("Room_Wall_Right", (t, depth, height), (width / 2, 0, height / 2)),
    ]
    for name, sz, loc in walls:
        w = _add_box(name, sz, loc, col, bevel=0.02)
        gan_vat_lieu_gneef(w, wall_kind, uv_scale=1.5)

    ceiling = _add_box("Room_Ceiling", (width + t, depth + t, 0.2), (0, 0, height + 0.1), col, bevel=0.0)
    ceiling.data.materials.append(_mat_mau_sach("Gneef_CeilingWhite", "#FAFAFA", roughness=0.7))

    return {"collection": col, "ceiling": ceiling}


def bat_tat_tran(hien: bool = False) -> None:
    """Tắt trần khi quay góc `top_down` cắt mái, bật lại cho góc bình thường."""
    import bpy

    ceiling = bpy.data.objects.get("Room_Ceiling")
    if ceiling is not None:
        ceiling.hide_render = not hien
        ceiling.hide_viewport = not hien


def tao_dao_cu_doc_nhanh(
    ten: str,
    size: Tuple[float, float, float],
    loc: Tuple[float, float, float],
    hex_color: str = "#FACC15",
    oversize: float = PROP_OVERSIZE,
):
    """Tạo đạo cụ phóng to 15-25% (Oversized Readability) để đọc rõ trong 0.5s trên điện thoại."""
    col = _ensure_collection("Gneef_Props")
    scaled = (size[0] * oversize, size[1] * oversize, size[2] * oversize)
    obj = _add_box(ten, scaled, loc, col, bevel=0.03)
    obj.data.materials.append(_mat_mau_sach(f"Gneef_Prop_{hex_color}", hex_color, roughness=0.45))
    return obj


if __name__ == "__main__":
    print(f"Module the_gioi_gneef san sang (STUD={STUD}m, PROP_OVERSIZE={PROP_OVERSIZE:.2f}x).")
