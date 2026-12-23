"""LookDev khóa "chất kênh": kính lọc màu (compositor Blender 5.3) + vân sần cho bề mặt trơn."""
from __future__ import annotations

import bpy
import numpy as np

GAIN = (1.03, 1.01, 0.96)          # ngả vàng kem
LIFT = (1.01, 0.99, 0.97)          # bóng tối ngả nâu ấm
VIGNETTE = 0.16                    # tối ở góc (tuyến tính) ~ 8% trên ảnh sau AgX
GAIN_DEM = (1.00, 1.00, 1.02)      # che_do="dem": đêm lạnh sạch
LIFT_DEM = (0.97, 0.98, 1.03)


def _anh_vignette(rong, cao):
    ten = f"Kenh_Vignette_{rong}x{cao}"
    if ten in bpy.data.images:
        return bpy.data.images[ten]
    x = np.linspace(-1.0, 1.0, rong, dtype=np.float32)
    y = np.linspace(-1.0, 1.0, cao, dtype=np.float32)
    r = np.sqrt((x[None, :] ** 2 + y[:, None] ** 2) / 2.0)          # 0 ở tâm, 1 ở góc
    k = np.clip((r - 0.45) / 0.55, 0.0, 1.0)
    v = 1.0 - VIGNETTE * k * k * (3.0 - 2.0 * k)
    px = np.ones((cao, rong, 4), dtype=np.float32)
    px[..., :3] = v[..., None]
    im = bpy.data.images.new(ten, rong, cao, alpha=True, float_buffer=True)
    im.pixels.foreach_set(px.ravel())
    im.pack()
    return im


def ap_compositor_kenh(sc, glare=0.40, che_do="ngay"):
    """AgX Punchy, tắt DOF, Glare Fog Glow, Color Balance ấm ("ngay") hoặc lạnh ("dem"), vignette mảnh."""
    dem = che_do == "dem"
    sc.view_settings.view_transform = "AgX"
    sc.view_settings.look = "AgX - Punchy"
    for c in bpy.data.cameras:
        c.dof.use_dof = False

    ng = bpy.data.node_groups.new("Kenh_Comp", "CompositorNodeTree")
    ng.interface.new_socket("Image", in_out="OUTPUT", socket_type="NodeSocketColor")
    rl = ng.nodes.new("CompositorNodeRLayers")

    g = ng.nodes.new("CompositorNodeGlare")
    g.inputs["Type"].default_value = "Fog Glow"
    g.inputs["Threshold"].default_value = 1.6
    g.inputs["Strength"].default_value = glare
    g.inputs["Size"].default_value = 0.6
    g.inputs["Quality"].default_value = "High"
    g.inputs["Tint"].default_value = (1.0, 1.0, 1.0, 1.0) if dem else (1.0, 0.93, 0.82, 1.0)

    cb = ng.nodes.new("CompositorNodeColorBalance")
    cb.inputs["Color Lift"].default_value = (*(LIFT_DEM if dem else LIFT), 1.0)
    cb.inputs["Color Gain"].default_value = (*(GAIN_DEM if dem else GAIN), 1.0)

    vg = ng.nodes.new("CompositorNodeImage")
    r = sc.render
    vg.image = _anh_vignette(r.resolution_x, r.resolution_y)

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


def them_van_san(mat, do_san=0.003, rough=0.82, co_hat=95.0):
    """Gắn bump hạt nhỏ + độ nhám cho vật liệu Principled còn trơn. Trả về True nếu có gắn."""
    if mat.name.startswith("Ruoi_") or mat.get("pbr_that") or mat.get("van_san") or not mat.node_tree:
        return False                       # Ruồi đã khóa; vật liệu PBR đã có vân
    if mat.surface_render_method == "BLENDED":
        return False                       # mặt 2D, kính, nước
    b = next((n for n in mat.node_tree.nodes if n.type == "BSDF_PRINCIPLED"), None)
    if b is None or b.inputs["Normal"].is_linked or b.inputs["Metallic"].default_value > 0.5:
        return False                       # vật phát sáng, kim loại, hoặc đã có normal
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
