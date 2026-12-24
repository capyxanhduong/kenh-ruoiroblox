"""LookDev & 5 bộ không khí ánh sáng chuẩn Mảng 5 (Blender 5.3 EEVEE + AgX Punchy).

5 bộ không khí (`che_do`):
- `ngoai_troi_nang` (alias `ngay`): nắng sáng trong, tươi rực, vignette cực nhẹ.
- `trong_nha_sang`: sáng trắng ấm nhẹ (phòng khách, lớp học).
- `trong_nha_lanh`: sáng trắng xanh lạnh (bệnh viện, đồn công an).
- `den_vang_am`: vàng cam ấm sâu, góc tường tối (nhà gỗ tối, hành lang đèn tường).
- `dem_lanh_bao` (alias `dem`, `bao`): xanh dương–tím lạnh / bão xám u ám, nền tối ~50%.
- `toi_kinh_di`: tối sâu 60–75% (tủ áo, kho tối, kinh dị nhẹ).

Kèm 2 hàm đèn tiện ích:
- `den_mat_chinh(...)`: đèn dịu riêng chiếu mặt nhân vật chính để mặt luôn rõ gấp 1,5–2,5 lần nền tối.
- `den_vien_bi_an(...)`: đèn viền sau vai/đầu cho kẻ bí ẩn trong bóng tối (mặt giữ tối rờn rợn).
"""
from __future__ import annotations

import bpy
import numpy as np
from mathutils import Vector

BO_ANH_SANG = {
    "ngoai_troi_nang": dict(
        gain=(1.02, 1.01, 0.98),
        lift=(1.00, 1.00, 0.99),
        vignette=0.06,
        glare=0.25,
        tint=(1.0, 0.96, 0.88, 1.0),
        mat_energy=10.0,
        mat_color=(1.0, 0.98, 0.94),
    ),
    "trong_nha_sang": dict(
        gain=(1.02, 1.01, 0.97),
        lift=(1.00, 1.00, 0.98),
        vignette=0.08,
        glare=0.22,
        tint=(1.0, 0.95, 0.86, 1.0),
        mat_energy=12.0,
        mat_color=(1.0, 0.97, 0.92),
    ),
    "trong_nha_lanh": dict(
        gain=(0.97, 1.00, 1.04),
        lift=(0.98, 0.99, 1.02),
        vignette=0.10,
        glare=0.22,
        tint=(0.92, 0.97, 1.0, 1.0),
        mat_energy=12.0,
        mat_color=(0.94, 0.98, 1.0),
    ),
    "den_vang_am": dict(
        gain=(1.08, 1.00, 0.88),
        lift=(1.02, 0.98, 0.92),
        vignette=0.18,
        glare=0.42,
        tint=(1.0, 0.88, 0.68, 1.0),
        mat_energy=16.0,
        mat_color=(1.0, 0.90, 0.74),
    ),
    "dem_lanh_bao": dict(
        gain=(0.94, 0.98, 1.08),
        lift=(0.94, 0.96, 1.05),
        vignette=0.20,
        glare=0.38,
        tint=(0.86, 0.93, 1.0, 1.0),
        mat_energy=18.0,
        mat_color=(0.90, 0.95, 1.0),
    ),
    "toi_kinh_di": dict(
        gain=(1.02, 0.97, 0.95),
        lift=(0.90, 0.88, 0.90),
        vignette=0.28,
        glare=0.35,
        tint=(1.0, 0.90, 0.82, 1.0),
        mat_energy=22.0,
        mat_color=(1.0, 0.94, 0.86),
    ),
}

ALIAS_CHE_DO = {
    "ngay": "ngoai_troi_nang",
    "dem": "dem_lanh_bao",
    "bao": "dem_lanh_bao",
    "lanh": "trong_nha_lanh",
    "am": "den_vang_am",
    "kinh_di": "toi_kinh_di",
}

# Giữ biến hằng cũ để tương thích ngược nếu script cũ import trực tiếp
GAIN = BO_ANH_SANG["ngoai_troi_nang"]["gain"]
LIFT = BO_ANH_SANG["ngoai_troi_nang"]["lift"]
VIGNETTE = BO_ANH_SANG["den_vang_am"]["vignette"]
GAIN_DEM = BO_ANH_SANG["dem_lanh_bao"]["gain"]
LIFT_DEM = BO_ANH_SANG["dem_lanh_bao"]["lift"]


def chuan_che_do(che_do: str) -> str:
    ten = ALIAS_CHE_DO.get(che_do, che_do)
    if ten not in BO_ANH_SANG:
        raise ValueError(f"Chế độ ánh sáng '{che_do}' không hợp lệ. Chọn trong: {tuple(BO_ANH_SANG)}")
    return ten


def _anh_vignette(rong, cao, do_manh):
    ten = f"Kenh_Vignette_{rong}x{cao}_{int(round(do_manh * 100))}"
    if ten in bpy.data.images:
        return bpy.data.images[ten]
    x = np.linspace(-1.0, 1.0, rong, dtype=np.float32)
    y = np.linspace(-1.0, 1.0, cao, dtype=np.float32)
    r = np.sqrt((x[None, :] ** 2 + y[:, None] ** 2) / 2.0)          # 0 ở tâm, 1 ở góc
    k = np.clip((r - 0.45) / 0.55, 0.0, 1.0)
    v = 1.0 - do_manh * k * k * (3.0 - 2.0 * k)
    px = np.ones((cao, rong, 4), dtype=np.float32)
    px[..., :3] = v[..., None]
    im = bpy.data.images.new(ten, rong, cao, alpha=True, float_buffer=True)
    im.pixels.foreach_set(px.ravel())
    im.pack()
    return im


def ap_compositor_kenh(sc, glare=None, che_do="ngoai_troi_nang"):
    """AgX Punchy, tắt DOF, Glare Fog Glow, Color Balance và Vignette theo đúng 1 trong 5 bộ không khí."""
    ten = chuan_che_do(che_do)
    cfg = BO_ANH_SANG[ten]
    glare_val = cfg["glare"] if glare is None else glare

    sc.view_settings.view_transform = "AgX"
    sc.view_settings.look = "AgX - Punchy"
    for c in bpy.data.cameras:
        c.dof.use_dof = False

    ng = bpy.data.node_groups.new(f"Kenh_Comp_{ten}", "CompositorNodeTree")
    ng.interface.new_socket("Image", in_out="OUTPUT", socket_type="NodeSocketColor")
    rl = ng.nodes.new("CompositorNodeRLayers")

    g = ng.nodes.new("CompositorNodeGlare")
    g.inputs["Type"].default_value = "Fog Glow"
    g.inputs["Threshold"].default_value = 1.4
    g.inputs["Strength"].default_value = glare_val
    g.inputs["Size"].default_value = 0.65
    g.inputs["Quality"].default_value = "High"
    g.inputs["Tint"].default_value = cfg["tint"]

    cb = ng.nodes.new("CompositorNodeColorBalance")
    cb.inputs["Color Lift"].default_value = (*cfg["lift"], 1.0)
    cb.inputs["Color Gain"].default_value = (*cfg["gain"], 1.0)

    vg = ng.nodes.new("CompositorNodeImage")
    r = sc.render
    vg.image = _anh_vignette(r.resolution_x, r.resolution_y, cfg["vignette"])

    mix = ng.nodes.new("ShaderNodeMix")
    mix.data_type, mix.blend_type = "RGBA", "MULTIPLY"
    mix.inputs[0].default_value = 1.0

    out = ng.nodes.new("NodeGroupOutput")
    ng.links.new(rl.outputs["Image"], g.inputs["Image"])
    ng.links.new(g.outputs["Image"], cb.inputs["Image"])
    ng.links.new(cb.outputs["Image"], mix.inputs[6])
    ng.links.new(vg.outputs["Image"], mix.inputs[7])
    ng.links.new(mix.outputs[2], out.inputs["Image"])
    sc.compositing_node_group = ng
    sc.render.use_compositing = True


def den_mat_chinh(col, vi_tri_dau, che_do="toi_kinh_di", huong_mat=(0.0, -1.0, 0.0), khoang_cach=1.25):
    """Đặt đèn Area dịu không đổ bóng trước mặt nhân vật chính để mặt luôn rõ trong mọi cảnh tối (Mảng 5)."""
    cfg = BO_ANH_SANG[chuan_che_do(che_do)]
    d = Vector(huong_mat).normalized()
    pos = Vector(vi_tri_dau) + d * khoang_cach + Vector((0.0, 0.0, 0.12))
    ld = bpy.data.lights.new("Kenh_DenMatChinh", "AREA")
    ld.shape = "DISK"
    ld.size = 0.85
    ld.color = cfg["mat_color"]
    ld.energy = cfg["mat_energy"]
    ld.use_shadow = False
    o = bpy.data.objects.new("Kenh_DenMatChinh", ld)
    col.objects.link(o)
    o.location = pos
    o.rotation_euler = (Vector(vi_tri_dau) - pos).to_track_quat("-Z", "Y").to_euler()
    return o


def den_vien_bi_an(col, vi_tri_dau, huong_mat=(0.0, -1.0, 0.0), mau=(0.75, 0.86, 1.0), manh=32.0):
    """Đèn viền từ phía sau/trên đầu kẻ bí ẩn: giữ mặt tối rờn rợn nhưng tách rõ viền vai và đầu (Mảng 5)."""
    d = Vector(huong_mat).normalized()
    pos = Vector(vi_tri_dau) - d * 1.15 + Vector((0.35, 0.0, 0.85))
    ld = bpy.data.lights.new("Kenh_DenVienBiAn", "SPOT")
    ld.color = mau
    ld.energy = manh
    ld.spot_size = 1.0
    ld.spot_blend = 0.55
    ld.shadow_soft_size = 0.15
    o = bpy.data.objects.new("Kenh_DenVienBiAn", ld)
    col.objects.link(o)
    o.location = pos
    o.rotation_euler = (Vector(vi_tri_dau) - pos).to_track_quat("-Z", "Y").to_euler()
    return o


def them_van_san(mat, do_san=0.003, rough=0.82, co_hat=95.0):
    """Gắn bump hạt nhỏ cho bề mặt BỐI CẢNH còn trơn. Luôn bỏ qua mọi vật liệu nhân vật (Mảng 4)."""
    if (
        mat.name.startswith(("Ruoi_", "NV_", "Gneef_Face_"))
        or mat.get("pbr_that")
        or mat.get("van_san")
        or not mat.node_tree
    ):
        return False
    if mat.surface_render_method == "BLENDED":
        return False
    b = next((n for n in mat.node_tree.nodes if n.type == "BSDF_PRINCIPLED"), None)
    if b is None or b.inputs["Normal"].is_linked or b.inputs["Metallic"].default_value > 0.5:
        return False
    nt = mat.node_tree
    pos = nt.nodes.new("ShaderNodeNewGeometry")
    hat = nt.nodes.new("ShaderNodeTexNoise")
    hat.inputs["Scale"].default_value = co_hat
    hat.inputs["Detail"].default_value = 3.0
    bump = nt.nodes.new("ShaderNodeBump")
    bump.inputs["Strength"].default_value = 0.7
    bump.inputs["Distance"].default_value = do_san
    nt.links.new(pos.outputs["Position"], hat.inputs["Vector"])
    nt.links.new(hat.outputs["Fac"], bump.inputs["Height"])
    nt.links.new(bump.outputs["Normal"], b.inputs["Normal"])
    b.inputs["Roughness"].default_value = rough
    mat["van_san"] = True
    return True


def van_san_ca_canh():
    return sum(them_van_san(m) for m in bpy.data.materials)
