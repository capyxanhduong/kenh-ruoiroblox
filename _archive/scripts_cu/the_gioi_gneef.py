"""Chuẩn thế giới & kiến trúc đo thực tế từ video @Gneef cho Blender 5.3.

Thông số kiến trúc chuẩn @Gneef:
- Cửa ra vào chuẩn vai R6: `1.55m x 2.55m`, khung phào trắng dày `0.20m`, nẹp đồng vàng dưới đáy cửa.
- Mọi cửa sổ bắt buộc có khung trắng dày kèm thanh chia chữ thập `+` (4 ô kính).
- Chiều cao tầng/trần: `3.8m`; hành lang nội thất gọn rộng `3.5m` (thảm đỏ giữa rộng `1.6m`), hỗ trợ tắt trần `top_down`.
- Đường phố ngoại ô (`tao_duong_pho_gneef`): lòng đường nhựa `8.5m` có vạch vàng đứt + 2 vỉa hè `2.3m` có khe chia ô & bó vỉa `0.14m`.
- Vòng cây nền 360° Zero Void: cao `6.5–9.0m` kèm mái nhà xa + mây khối trắng mềm.
- Tỷ lệ đạo cụ (Oversized Readability): phóng to +15%..25% (`PROP_OVERSIZE = 1.20`).
"""
from __future__ import annotations

import math
from typing import Tuple

from vai_gneef import gan_vat_lieu_gneef

STUD = 0.35
PROP_OVERSIZE = 1.20
FLOOR_HEIGHT = 3.8
DOOR_W, DOOR_H = 1.55, 2.55
DOOR_TRIM = 0.20
HALLWAY_W = 3.5
RUG_W = 1.6
ROAD_W = 8.5
SIDEWALK_W = 2.3
CURB_H = 0.14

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


def _mat_mau_sach(ten: str, hex_color: str, roughness: float = 0.55, metallic: float = 0.0):
    """Vật liệu sơn mịn sáng sạch cho phào trắng / kính / mây / nẹp đồng / vạch kẻ đường."""
    import bpy

    if ten in bpy.data.materials:
        return bpy.data.materials[ten]
    h = hex_color.lstrip("#")
    r, g, b = (int(h[i:i + 2], 16) / 255.0 for i in (0, 2, 4))
    lr, lg, lb = r ** 2.2, g ** 2.2, b ** 2.2
    mat = bpy.data.materials.new(name=ten)
    mat.use_nodes = True
    bsdf = mat.node_tree.nodes.get("Principled BSDF")
    if bsdf:
        bsdf.inputs["Base Color"].default_value = (lr, lg, lb, 1.0)
        bsdf.inputs["Roughness"].default_value = roughness
        if "Metallic" in bsdf.inputs:
            bsdf.inputs["Metallic"].default_value = metallic
        if "Specular IOR Level" in bsdf.inputs:
            bsdf.inputs["Specular IOR Level"].default_value = 0.25
    return mat


def _add_box(name: str, size: Tuple[float, float, float], loc: Tuple[float, float, float], col, bevel: float = 0.025):
    import bpy

    bpy.ops.mesh.primitive_cube_add(size=1.0, location=loc)
    obj = bpy.context.active_object
    obj.name = name
    obj.scale = size
    bpy.ops.object.transform_apply(scale=True)
    if bevel > 0:
        mod = obj.modifiers.new("Bevel", "BEVEL")
        mod.width = min(bevel, min(size) * 0.25)
        mod.segments = 2
    _link_only(obj, col)
    return obj


def tao_cua_so_4_o(
    ten: str,
    loc: Tuple[float, float, float],
    col,
    parent=None,
    w: float = 1.25,
    h: float = 1.25,
    trim: float = 0.14,
):
    """Cửa sổ chuẩn @Gneef: khung trắng dày + thanh chia chữ thập `+` tạo đúng 4 ô kính."""
    mat_white = _mat_mau_sach("Gneef_TrimWhite", "#FFFFFF", roughness=0.45)
    mat_glass = _mat_mau_sach("Gneef_WindowGlass", "#AEE4FF", roughness=0.18)

    x, y, z = loc
    frame = _add_box(f"{ten}_Frame", (w + trim, 0.16, h + trim), (x, y, z), col, bevel=0.015)
    frame.data.materials.append(mat_white)
    if parent:
        frame.parent = parent

    pane = _add_box(f"{ten}_Glass", (w - 0.06, 0.18, h - 0.06), (x, y - 0.015, z), col, bevel=0.008)
    pane.data.materials.append(mat_glass)
    if parent:
        pane.parent = parent

    # Thanh chia chữ thập `+` (dọc + ngang)
    v_bar = _add_box(f"{ten}_CrossV", (0.09, 0.21, h), (x, y - 0.02, z), col, bevel=0.008)
    v_bar.data.materials.append(mat_white)
    if parent:
        v_bar.parent = parent

    h_bar = _add_box(f"{ten}_CrossH", (w, 0.21, 0.09), (x, y - 0.02, z), col, bevel=0.008)
    h_bar.data.materials.append(mat_white)
    if parent:
        h_bar.parent = parent

    return frame


def tao_cua_ra_vao_r6(ten: str, loc: Tuple[float, float, float], col, parent=None):
    """Cửa ra vào chuẩn vai R6: 1.55m x 2.55m, khung phào trắng dày 0.20m, nẹp đồng vàng dưới đáy."""
    mat_white = _mat_mau_sach("Gneef_TrimWhite", "#FFFFFF", roughness=0.45)
    mat_brass = _mat_mau_sach("Gneef_BrassThreshold", "#D4AF37", roughness=0.30, metallic=0.85)

    x, y, z0 = loc
    # Khung phào trắng dày 0.20m bao 2 bên và trên đỉnh
    frame_w = DOOR_W + DOOR_TRIM * 2.0
    frame_h = DOOR_H + DOOR_TRIM
    door_f = _add_box(f"{ten}_Frame", (frame_w, 0.22, frame_h), (x, y, z0 + frame_h / 2.0), col, bevel=0.015)
    door_f.data.materials.append(mat_white)
    if parent:
        door_f.parent = parent

    # Cánh cửa gỗ 1.55m x 2.55m
    door = _add_box(f"{ten}_Leaf", (DOOR_W, 0.24, DOOR_H), (x, y - 0.02, z0 + DOOR_H / 2.0), col, bevel=0.015)
    gan_vat_lieu_gneef(door, "wood_planks", base_color="#B5835A", accent_color="#8B5E3C", uv_scale=0.8)
    if parent:
        door.parent = parent

    # Nẹp đồng vàng dưới đáy cửa
    brass = _add_box(f"{ten}_BrassStrip", (DOOR_W + 0.04, 0.28, 0.06), (x, y - 0.025, z0 + 0.03), col, bevel=0.006)
    brass.data.materials.append(mat_brass)
    if parent:
        brass.parent = parent

    # Tay nắm đồng tròn
    knob = _add_box(f"{ten}_Handle", (0.10, 0.12, 0.10), (x + DOOR_W * 0.36, y - 0.16, z0 + 1.12), col, bevel=0.03)
    knob.data.materials.append(mat_brass)
    if parent:
        knob.parent = parent

    return door


def tao_cay_thong_roblox(loc: Tuple[float, float, float], total_height: float = 7.6, col=None, ten: str = "Pine"):
    """Cây thông khối Roblox xanh tươi 3 tầng cao 6.5–9.0m, có texture lá nhẹ (không nhựa trơn)."""
    import bpy

    col = col or _ensure_collection("Gneef_Horizon")
    root = bpy.data.objects.new(ten, None)
    root.location = loc
    col.objects.link(root)

    # Tỷ lệ theo tổng chiều cao mục tiêu (mặc định 7.6m, dải 6.5..9.0m)
    scale = total_height / 5.0
    trunk = _add_box(f"{ten}_Trunk", (0.55 * scale, 0.55 * scale, 1.6 * scale), (0, 0, 0.8 * scale), col, bevel=0.04)
    gan_vat_lieu_gneef(trunk, "wood_planks", base_color="#7A4E2D", accent_color="#59351C", uv_scale=0.8)
    trunk.parent = root

    tiers = ((2.4, 1.4, 1.9), (1.85, 1.3, 3.1), (1.25, 1.2, 4.2))
    for i, (w, h, z) in enumerate(tiers):
        t = _add_box(f"{ten}_Tier{i}", (w * scale, w * scale, h * scale), (0, 0, z * scale), col, bevel=0.06)
        gan_vat_lieu_gneef(
            t,
            "grass_fresh",
            base_color="#2E8B57",
            accent_color="#1F6A40",
            roughness=0.78,
            bump_strength=0.10,
            uv_scale=0.75,
        )
        t.parent = root
    return root


def tao_nha_ngoai_o(
    loc: Tuple[float, float, float],
    rot_z: float = 0.0,
    wall_hex: str = "#2A7B88",
    roof_hex: str = "#1E5B66",
    size: Tuple[float, float, float] = (6.4, 5.2, FLOOR_HEIGHT),
    col=None,
    ten: str = "House",
):
    """Nhà phố ngoại ô chuẩn @Gneef: tường `house_siding`, mái `roof_shingles`, trần 3.8m, cửa R6 + cửa sổ 4 ô `+`."""
    import bpy

    col = col or _ensure_collection("Gneef_World")
    root = bpy.data.objects.new(ten, None)
    root.location = loc
    root.rotation_euler = (0.0, 0.0, rot_z)
    col.objects.link(root)

    w, d, h = size
    body = _add_box(f"{ten}_Body", (w, d, h), (0, 0, h / 2), col, bevel=0.04)
    gan_vat_lieu_gneef(body, "house_siding", base_color=wall_hex, accent_color=roof_hex, uv_scale=0.7)
    body.parent = root

    roof_h = 1.8
    bpy.ops.mesh.primitive_cone_add(vertices=4, radius1=max(w, d) * 0.78, depth=roof_h, location=(0, 0, h + roof_h / 2))
    roof = bpy.context.active_object
    roof.name = f"{ten}_Roof"
    roof.rotation_euler = (0, 0, math.radians(45))
    roof.scale = (w / max(w, d) * 1.06, d / max(w, d) * 1.06, 1.0)
    bpy.ops.object.transform_apply(scale=True)
    _link_only(roof, col)
    gan_vat_lieu_gneef(roof, "roof_shingles", base_color=roof_hex, accent_color="#1A2634", roughness=0.64, uv_scale=0.55)
    roof.parent = root

    # Hai cửa sổ khung trắng dày kèm thanh chia chữ thập `+` (4 ô kính)
    for sx in (-w * 0.32, w * 0.32):
        tao_cua_so_4_o(f"{ten}_Win_{sx:.1f}", (sx, -d / 2 - 0.04, h * 0.56), col, parent=root)

    # Cửa ra vào chuẩn vai R6 (1.55m x 2.55m, phào trắng 0.20m, nẹp đồng vàng)
    tao_cua_ra_vao_r6(f"{ten}_Door", (0.0, -d / 2 - 0.04, 0.0), col, parent=root)
    return root


def tao_duong_pho_gneef(length: float = 48.0, loc: Tuple[float, float, float] = (0.0, 0.0, 0.0)):
    """Đường phố ngoại ô @Gneef: lòng đường nhựa 8.5m có vạch vàng đứt + 2 vỉa hè 2.3m có khe chia ô & bó vỉa 0.14m."""
    import bpy

    col = _ensure_collection("Gneef_Street")
    root = bpy.data.objects.new("Gneef_StreetRoot", None)
    root.location = loc
    col.objects.link(root)

    mat_asphalt = _mat_mau_sach("Gneef_Asphalt", "#2C313C", roughness=0.82)
    mat_dash = _mat_mau_sach("Gneef_RoadYellow", "#FACC15", roughness=0.55)
    mat_walk = _mat_mau_sach("Gneef_Sidewalk", "#D5DBE3", roughness=0.78)
    mat_curb = _mat_mau_sach("Gneef_Curb", "#A6B0BD", roughness=0.75)
    mat_seam = _mat_mau_sach("Gneef_SidewalkSeam", "#8C96A5", roughness=0.85)

    # Lòng đường nhựa 8.5m chạy dọc trục X
    road = _add_box("Street_Asphalt", (length, ROAD_W, 0.12), (0.0, 0.0, -0.06), col, bevel=0.0)
    road.data.materials.append(mat_asphalt)
    road.parent = root

    # Vạch vàng đứt giữa đường
    dash_len, gap_len = 2.2, 2.0
    x = -length / 2.0 + 1.5
    idx = 0
    while x < length / 2.0 - 1.5:
        d = _add_box(f"Street_Dash_{idx:02d}", (dash_len, 0.22, 0.015), (x, 0.0, 0.008), col, bevel=0.0)
        d.data.materials.append(mat_dash)
        d.parent = root
        x += dash_len + gap_len
        idx += 1

    # 2 bên vỉa hè rộng 2.3m + bó vỉa cao 0.14m + khe chia ô đều 2.0m
    for side, sy in (("N", 1.0), ("S", -1.0)):
        curb_y = sy * (ROAD_W / 2.0 + 0.12)
        curb = _add_box(f"Street_Curb_{side}", (length, 0.24, CURB_H), (0.0, curb_y, CURB_H / 2.0), col, bevel=0.015)
        curb.data.materials.append(mat_curb)
        curb.parent = root

        walk_y = sy * (ROAD_W / 2.0 + 0.24 + SIDEWALK_W / 2.0)
        walk = _add_box(f"Street_Sidewalk_{side}", (length, SIDEWALK_W, CURB_H), (0.0, walk_y, CURB_H / 2.0), col, bevel=0.0)
        walk.data.materials.append(mat_walk)
        walk.parent = root

        # Khe chia ô vỉa hè mỗi 2.0m
        sx = -length / 2.0 + 2.0
        s_idx = 0
        while sx < length / 2.0:
            seam = _add_box(f"Street_Seam_{side}_{s_idx:02d}", (0.04, SIDEWALK_W, 0.012), (sx, walk_y, CURB_H + 0.004), col, bevel=0.0)
            seam.data.materials.append(mat_seam)
            seam.parent = root
            sx += 2.0
            s_idx += 1

    return root


def tao_vong_chan_troi_360(radius: float = 28.0, so_cay: int = 28, so_nha: int = 8) -> None:
    """Luật Zero Void: vòng 360 độ gồm cây thông cao 6.5–9.0m + mái nhà xa + mây khối trắng mềm."""
    col = _ensure_collection("Gneef_Horizon")

    for i in range(so_cay):
        ang = (2.0 * math.pi * i) / so_cay
        r = radius + (1.8 if i % 2 == 0 else -1.2)
        # Chiều cao cây nền dao động đúng 6.5m .. 9.0m
        tree_h = 6.5 + ((i * 37) % 11) * 0.25
        tao_cay_thong_roblox((math.cos(ang) * r, math.sin(ang) * r, 0.0), total_height=tree_h, col=col, ten=f"HorizonPine_{i:02d}")

    for j in range(so_nha):
        ang = (2.0 * math.pi * j) / so_nha + 0.22
        r = radius + 7.5
        wall_hex, roof_hex = MAU_NHA_PASTEL[j % len(MAU_NHA_PASTEL)]
        tao_nha_ngoai_o(
            loc=(math.cos(ang) * r, math.sin(ang) * r, 0.0),
            rot_z=ang + math.pi / 2,
            wall_hex=wall_hex,
            roof_hex=roof_hex,
            col=col,
            ten=f"HorizonHouse_{j:02d}",
        )

    mat_cloud = _mat_mau_sach("Gneef_CloudWhite", "#FFFFFF", roughness=0.85)
    for k in range(10):
        ang = (2.0 * math.pi * k) / 10.0
        r = radius + 10.0
        z = 15.0 + (k % 3) * 2.5
        c = _add_box(f"HorizonCloud_{k:02d}", (5.5, 2.8, 1.3), (math.cos(ang) * r, math.sin(ang) * r, z), col, bevel=0.35)
        c.data.materials.append(mat_cloud)


def tao_san_vuon_ngoai_o(size: float = 20.0) -> None:
    """Sân vườn ngoại ô đối xứng: cỏ `grass_fresh` + đất `studded_soil` + hàng rào trắng + vòng 360° (6.5–9m)."""
    col = _ensure_collection("Gneef_World")

    ground = _add_box("Gneef_Lawn", (size * 4.5, size * 4.5, 0.4), (0, 0, -0.2), col, bevel=0.0)
    gan_vat_lieu_gneef(ground, "grass_fresh", roughness=0.80, bump_strength=0.10, uv_scale=0.35)

    soil = _add_box("Gneef_GardenPlot", (5.6, 5.6, 0.16), (0, 0, 0.08), col, bevel=0.02)
    gan_vat_lieu_gneef(soil, "studded_soil", uv_scale=0.55)

    half = size / 2.0
    fence_specs = [
        ("Fence_N", (size, 0.25, 1.15), (0, half, 0.575)),
        ("Fence_S", (size, 0.25, 1.15), (0, -half, 0.575)),
        ("Fence_E", (0.25, size, 1.15), (half, 0, 0.575)),
        ("Fence_W", (0.25, size, 1.15), (-half, 0, 0.575)),
    ]
    for name, sz, loc in fence_specs:
        f = _add_box(name, sz, loc, col, bevel=0.02)
        gan_vat_lieu_gneef(f, "white_fence", uv_scale=0.85)

    tao_vong_chan_troi_360(radius=size * 1.4)


def tao_phong_noi_that_gon(
    width: float = HALLWAY_W,
    depth: float = 6.8,
    height: float = FLOOR_HEIGHT,
    wall_kind: str = "wall_teal_trim",
    co_tham_do: bool = True,
) -> dict:
    """Hành lang / phòng nội thất gọn chuẩn @Gneef: rộng 3.5m, trần 3.8m, thảm đỏ giữa 1.6m, hỗ trợ tắt trần `top_down`."""
    col = _ensure_collection("Gneef_Interior")
    t = 0.22

    floor = _add_box("Room_Floor", (width, depth, 0.2), (0, 0, -0.1), col, bevel=0.0)
    gan_vat_lieu_gneef(floor, "wood_planks", uv_scale=0.55)

    if co_tham_do:
        rug_w = min(RUG_W, width * 0.8)
        rug = _add_box("Room_RedRug", (rug_w, depth * 0.78, 0.03), (0, 0, 0.015), col, bevel=0.012)
        gan_vat_lieu_gneef(rug, "ribbed_knit", base_color="#C93B3B", accent_color="#992424", uv_scale=0.9)

    walls = [
        ("Room_Wall_Back", (width, t, height), (0, depth / 2, height / 2)),
        ("Room_Wall_Front", (width, t, height), (0, -depth / 2, height / 2)),
        ("Room_Wall_Left", (t, depth, height), (-width / 2, 0, height / 2)),
        ("Room_Wall_Right", (t, depth, height), (width / 2, 0, height / 2)),
    ]
    for name, sz, loc in walls:
        w = _add_box(name, sz, loc, col, bevel=0.02)
        gan_vat_lieu_gneef(w, wall_kind, uv_scale=1.0)

    # Cửa ra vào R6 ở tường cuối
    tao_cua_ra_vao_r6("Room_BackDoor", (0.0, depth / 2 - t / 2, 0.0), col)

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
    obj = _add_box(ten, scaled, loc, col, bevel=0.025)
    obj.data.materials.append(_mat_mau_sach(f"Gneef_Prop_{hex_color}", hex_color, roughness=0.45))
    return obj


def tao_goc_pho_vuon_nhanh() -> None:
    """Bối cảnh góc phố + sân vườn cắt gọn tối ưu render nhanh (< 2s/frame @ 8 samples EEVEE).

    Kế thừa chi tiết cửa sổ thụt sâu + thanh chia `+` + nhà pastel `house_siding` + ngói `roof_shingles`
    + cây thông nền cao 6.5–9.0m + vỉa hè/lòng đường, nhưng CHỈ dựng vật thể lọt khung hình.
    """
    col = _ensure_collection("Gneef_World")

    # Thảm cỏ xanh tươi gọn nhẹ
    ground = _add_box("Gneef_Lawn", (54.0, 54.0, 0.3), (0.0, 10.0, -0.15), col, bevel=0.0)
    gan_vat_lieu_gneef(ground, "grass_fresh", roughness=0.80, bump_strength=0.10, uv_scale=0.35)

    # Đường phố ngoại ô ngay phía trước sân (-Y)
    tao_duong_pho_gneef(length=36.0, loc=(0.0, -6.2, 0.0))

    # Luống đất vườn đinh vuông + hàng rào trắng sạch
    soil = _add_box("Gneef_GardenPlot", (4.8, 3.6, 0.14), (-2.6, 3.4, 0.07), col, bevel=0.02)
    gan_vat_lieu_gneef(soil, "studded_soil", uv_scale=0.55)

    fence_f = _add_box("Fence_FrontL", (7.0, 0.22, 1.05), (-5.2, 1.4, 0.525), col, bevel=0.02)
    gan_vat_lieu_gneef(fence_f, "white_fence", uv_scale=0.85)
    fence_r = _add_box("Fence_FrontR", (7.0, 0.22, 1.05), (5.2, 1.4, 0.525), col, bevel=0.02)
    gan_vat_lieu_gneef(fence_r, "white_fence", uv_scale=0.85)

    # 3 ngôi nhà ngoại ô pastel tạo chiều sâu gọn trong khung (không dựng thừa sau lưng camera)
    tao_nha_ngoai_o((0.0, 9.2, 0.0), rot_z=0.0, wall_hex="#2A7B88", roof_hex="#1E5B66", col=col, ten="House_Center")
    tao_nha_ngoai_o((-9.2, 10.5, 0.0), rot_z=math.radians(8), wall_hex="#F4D37A", roof_hex="#C99A3B", col=col, ten="House_Left")
    tao_nha_ngoai_o((9.2, 10.5, 0.0), rot_z=math.radians(-8), wall_hex="#D96459", roof_hex="#A64138", col=col, ten="House_Right")

    # 8 cây thông nền cao 6.5–8.8m khép kín chân trời phía sau (nhẹ, không dư thừa)
    hcol = _ensure_collection("Gneef_Horizon")
    pines = [
        (-13.5, 16.0, 7.6), (-7.0, 17.5, 8.6), (-2.8, 18.0, 7.2),
        (3.2, 17.8, 8.4), (7.8, 17.0, 7.4), (13.8, 16.0, 8.8),
        (-5.6, 5.2, 6.6), (5.8, 5.4, 6.8),
    ]
    for i, (px, py, ph) in enumerate(pines):
        tao_cay_thong_roblox((px, py, 0.0), total_height=ph, col=hcol, ten=f"PineFast_{i:02d}")

    # 4 cụm mây khối trắng mềm trên trời
    mat_cloud = _mat_mau_sach("Gneef_CloudWhite", "#FFFFFF", roughness=0.85)
    for k, (cx, cy, cz) in enumerate(((-9.0, 22.0, 13.5), (-1.5, 25.0, 15.0), (6.5, 23.0, 14.0), (14.0, 21.0, 13.0))):
        c = _add_box(f"CloudFast_{k}", (5.2, 2.4, 1.25), (cx, cy, cz), hcol, bevel=0.32)
        c.data.materials.append(mat_cloud)


if __name__ == "__main__":
    print(
        f"Module the_gioi_gneef san sang (FLOOR_H={FLOOR_HEIGHT}m, DOOR={DOOR_W}x{DOOR_H}m, "
        f"HALLWAY={HALLWAY_W}m, RUG={RUG_W}m, ROAD={ROAD_W}m, SIDEWALK={SIDEWALK_W}m)."
    )
