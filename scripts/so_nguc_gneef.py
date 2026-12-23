"""Số phát sáng trước ngực Ruồi (diegetic HUD) + đèn hắt ngược lên mặt + Glare FOG_GLOW ở compositor."""
from __future__ import annotations

import math
from pathlib import Path

import bpy

import pbr_that as P
from ruoi_gneef import ong

FONT = Path(r"C:\Windows\Fonts\ariblk.ttf")
CHE_DO = {
    # chữ, màu lõi, màu đèn, công suất đèn (W)
    "dem": ("50,000", "#35E6FF", (0.30, 0.90, 1.0), 7.0),
    "vo_cuc": ("∞", "#FFC414", (1.0, 0.68, 0.18), 7.0),
}
AO_Y = -0.175          # mặt trước áo


def _phat(ten, hexc, manh):
    if ten in bpy.data.materials:
        return bpy.data.materials[ten]
    m = bpy.data.materials.new(ten)
    m.use_nodes = True
    nt = m.node_tree
    nt.nodes.clear()
    e = nt.nodes.new("ShaderNodeEmission")
    e.inputs["Color"].default_value = P.lin(hexc)
    e.inputs["Strength"].default_value = manh
    o = nt.nodes.new("ShaderNodeOutputMaterial")
    nt.links.new(e.outputs[0], o.inputs[0])
    return m


def _chu(ten, chu, co, y, z, mat, vien=0.0):
    c = bpy.data.curves.new(ten, "FONT")
    c.body, c.size, c.align_x, c.align_y = chu, co, "CENTER", "CENTER"
    c.font = bpy.data.fonts.load(str(FONT), check_existing=True)
    c.offset = vien
    o = bpy.data.objects.new(ten, c)
    bpy.context.scene.collection.objects.link(o)
    o.location, o.rotation_euler = (0, y, z), (math.radians(90), 0, 0)
    c.materials.append(mat)
    o.visible_shadow = False
    return o


# kích thước đo từ video @Gneef theo bề rộng thân 0.70m
SO_RONG, SO_CAO = 0.48, 0.140          # số 5 chữ số: 0.69 x 0.20 thân
VC_RONG, VC_CAO = 0.61, 0.315          # ∞: 0.87 x 0.45 thân
Z_MAC_DINH = {"dem": 1.022, "vo_cuc": 1.140}


def _vat(ten, o):
    o.visible_shadow = False
    return o


def tao_so_nguc(che_do="dem", z=None, arm=None):
    chu, hexc, mau_den, w = CHE_DO[che_do]
    z = Z_MAC_DINH[che_do] if z is None else z
    col = bpy.context.scene.collection
    y = AO_Y - 0.020                                   # cách áo 0.02m, ngoài quai túi (0.012m)
    ra = []
    if che_do == "dem":
        loi = _phat("Gneef_So_dem", hexc, 4.5)
        dam = _phat("Gneef_So_Vien", "#06343F", 1.0)
        trang = _phat("Gneef_So_Trang", "#C9FBFF", 2.6)
        chinh = _chu("Gneef_So", chu, 0.14, y, z, loi)
        bpy.context.view_layer.update()
        kx, kz = SO_RONG / chinh.dimensions.x, SO_CAO / chinh.dimensions.y
        nen = _chu("Gneef_So_Vien", chu, 0.14, y + 0.004, z - 0.005, dam, 0.14 * 0.035)
        sang = _chu("Gneef_So_Sang", chu, 0.14, y - 0.001, z + 0.002, trang, -0.14 * 0.012)
        for o in (chinh, nen, sang):
            o.scale = (kx, kz, 1)
            ra.append(o)
        net = _phat("Gneef_So_Vong", hexc, 2.0)
        for s in (-1, 1):                               # hai cung mảnh trên/dưới + hạt sáng
            cung = [(x, y + 0.002, z + s * (0.098 + 0.022 * (1 - (x / 0.345) ** 2))) for x in (-0.345 + 0.69 * i / 24 for i in range(25))]
            ra.append(_vat("v", ong(f"Gneef_Cung_{s}", cung, 0.0022, net, col, 6)))
        for i, (hx, hz, r) in enumerate(((-0.30, 0.075, 0.006), (-0.325, -0.03, 0.008), (0.31, 0.02, 0.007), (0.29, -0.085, 0.005), (-0.08, 0.135, 0.005), (0.17, -0.13, 0.004))):
            ra.append(_vat("h", ong(f"Gneef_Hat_{i}", [(hx - r, y, z + hz), (hx, y, z + hz), (hx + r, y, z + hz)], lambda t, r=r: r * (1 - abs(2 * t - 1) * 0.9), trang, col, 8)))
    else:
        def duong(yy):
            p = []
            for i in range(96):
                t = 2 * math.pi * i / 96
                k = 1 + math.sin(t) ** 2
                p.append((VC_RONG / 2 * math.cos(t) / k * 0.91, yy, z + VC_CAO / 2 * math.sin(t) * math.cos(t) / k / 0.354 * 0.86))
            return p
        ra.append(_vat("o", ong("Gneef_VC_Toi", duong(y + 0.006), 0.034, _phat("Gneef_VC_Toi", "#5A2E00", 1.0), col, 8, kin=True, dep=0.2)))
        ra.append(_vat("o", ong("Gneef_VC", duong(y), 0.026, _phat("Gneef_VC", "#FFAE00", 2.2), col, 12, kin=True, dep=0.4)))
        ra.append(_vat("o", ong("Gneef_VC_Loi", duong(y - 0.012), 0.008, _phat("Gneef_VC_Loi", "#FFE55A", 3.0), col, 8, kin=True)))
    ld = bpy.data.lights.new("Gneef_DenSo", "POINT")
    ld.color, ld.energy, ld.shadow_soft_size, ld.use_shadow = mau_den, w, 0.12, False
    den = bpy.data.objects.new("Gneef_DenSo", ld)
    col.objects.link(den)
    den.location = (0, AO_Y - 0.24, z + 0.09)
    ra.append(den)
    bpy.context.view_layer.update()
    if arm is not None:
        for o in ra:
            wm = o.matrix_world.copy()
            o.parent, o.parent_type, o.parent_bone = arm, "BONE", "than"
            bpy.context.view_layer.update()
            o.matrix_world = wm
    bpy.context.view_layer.update()
    return ra


def bat_glare(scene, manh=1.0, nguong=1.6):
    ng = bpy.data.node_groups.new("Gneef_Comp", "CompositorNodeTree")
    ng.interface.new_socket("Image", in_out="OUTPUT", socket_type="NodeSocketColor")
    rl = ng.nodes.new("CompositorNodeRLayers")
    g = ng.nodes.new("CompositorNodeGlare")
    g.inputs["Type"].default_value = "Fog Glow"
    g.inputs["Threshold"].default_value = nguong
    g.inputs["Strength"].default_value = manh
    g.inputs["Size"].default_value = 0.6
    g.inputs["Quality"].default_value = "High"
    out = ng.nodes.new("NodeGroupOutput")
    ng.links.new(rl.outputs["Image"], g.inputs["Image"])
    ng.links.new(g.outputs["Image"], out.inputs["Image"])
    scene.compositing_node_group = ng
    scene.render.use_compositing = True
