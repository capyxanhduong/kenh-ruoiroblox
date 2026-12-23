"""Dàn 21 nhân vật chuẩn Roblox R6 Blocky + DNA @Gneef cho Blender 5.3.

Quy ước tỷ lệ khóa cứng:
- 1 stud = 0.35m (thiếu niên/người lớn = 5.0 studs = 1.75m; trẻ nhỏ = ~1.15m)
- Đầu (Head): hình trụ tròn Roblox (cao 1.2 studs, rộng 1.15 studs, bo tròn trên/dưới),
  đặt sát vai gần như không lộ cổ gầy.
- Thân (Torso): 2.0w x 2.0h x 1.0d studs, bevel nhẹ 0.04m (nữ bóp eo nhẹ 1.8w).
- Tay (Arms): mỗi bên 1.0w x 2.0h x 1.0d studs, áp sát thân, 75% trên là tay áo vải + 25% dưới là bàn tay da #FFE0B2.
- Chân (Legs): mỗi bên 1.0w x 2.0h x 1.0d studs, đặt sát nhau, 80% trên là quần vải + 20% dưới là giày & đế (`shoeColor`, `soleColor`).
- Phụ kiện: dựng đầy đủ các phụ kiện chính từ `phu_kien` (`glasses_round/square/thin`, `apron`, `cap/cap_backward`, `bag`, `skirt/long_skirt`, `tie`).
- Mặt 2D: cong ôm đầu, `face.visible_shadow = False` (không đổ bóng lên má).
- Giữ nguyên 10 kiểu tóc nữ nhiều lớp + 11 kiểu tóc nam, ôm sát đầu, không che mắt/lông mày.

Chạy độc lập để kiểm tra toàn bộ 21 nhân vật & tự sinh texture mặt/vải:
    python scripts/nhan_vat_gneef.py
"""
from __future__ import annotations

import json
import math
from pathlib import Path
from typing import Dict, Tuple

from bieu_cam_gneef import TAT_CA_BIEU_CAM, doi_bieu_cam, sinh_tat_ca_mat, tao_vat_lieu_mat_gneef
from vai_gneef import GENERATORS, gan_vat_lieu_gneef

ROOT = Path(__file__).resolve().parents[1]
CAST_INDEX_PATH = ROOT / "cast_library" / "cast_index.json"

STUD = 0.35
HEAD_H = 1.02 * STUD       # 0.357m (đầu lùn bầu tròn chuẩn đo từ @Gneef: 40% chân : 40% thân : 20% đầu)
HEAD_W = 1.15 * STUD       # 0.4025m
HEAD_R = HEAD_W / 2.0
TORSO_W = 2.0 * STUD       # 0.70m (thân nam & nữ đều 2.0 studs)
TORSO_H = 2.0 * STUD       # 0.70m
TORSO_D = 1.0 * STUD       # 0.35m
LIMB_W = 1.0 * STUD        # 0.35m
LIMB_H = 2.0 * STUD        # 0.70m
LIMB_D = 1.0 * STUD        # 0.35m
BEVEL_M = 0.016            # Cạnh hộp Roblox sắc nét, không bo dày kiểu cục xà phòng

SLEEVE_RATIOS = {
    "dai": 0.85,           # 85% trên vải áo, 15% dưới bàn tay da #FFE0B2
    "ngan": 0.40,          # 40% trên vải áo, 60% dưới cánh tay da #FFE0B2
    "long_sleeve": 0.85,
    "short_sleeve": 0.40,
}


def tai_cast_index() -> dict:
    return json.loads(CAST_INDEX_PATH.read_text(encoding="utf-8"))


def lay_thong_tin_nhan_vat(char_id: str) -> dict:
    data = tai_cast_index()
    for c in data["nhan_vat"]:
        if c["id"] == char_id:
            return c
    raise KeyError(f"Không tìm thấy nhân vật '{char_id}' trong cast_index.json")


def _hex_to_linear_rgba(hex_color: str) -> Tuple[float, float, float, float]:
    h = hex_color.strip().lstrip("#")
    r, g, b = (int(h[i:i + 2], 16) / 255.0 for i in (0, 2, 4))
    return (r ** 2.2, g ** 2.2, b ** 2.2, 1.0)


def _mat_don_sach(ten: str, hex_color: str, roughness: float = 0.62):
    """Vật liệu lì mềm cho da (#FFE0B2), tóc, gọng kính, đế giày (không bóng loáng nhựa)."""
    import bpy

    if ten in bpy.data.materials:
        return bpy.data.materials[ten]
    mat = bpy.data.materials.new(name=ten)
    mat.use_nodes = True
    bsdf = mat.node_tree.nodes.get("Principled BSDF")
    if bsdf:
        bsdf.inputs["Base Color"].default_value = _hex_to_linear_rgba(hex_color)
        bsdf.inputs["Roughness"].default_value = roughness
        if "Specular IOR Level" in bsdf.inputs:
            bsdf.inputs["Specular IOR Level"].default_value = 0.18
    return mat


def _link_only(obj, col) -> None:
    for c in list(obj.users_collection):
        c.objects.unlink(obj)
    col.objects.link(obj)


def _add_beveled_box(name: str, size: Tuple[float, float, float], loc: Tuple[float, float, float], col, bevel: float = BEVEL_M):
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


def _tao_dau_tru_roblox(name: str, col, skin_mat):
    """Đầu hình trụ tròn Roblox (cao 1.2 studs, rộng 1.15 studs, bo tròn cạnh trên/dưới)."""
    import bpy

    bpy.ops.mesh.primitive_cylinder_add(vertices=32, radius=HEAD_R, depth=HEAD_H, location=(0.0, 0.0, 0.0))
    head = bpy.context.active_object
    head.name = name
    mod = head.modifiers.new("Bevel", "BEVEL")
    mod.width = 0.075
    mod.segments = 4
    bpy.ops.object.shade_smooth()
    head.data.materials.append(skin_mat)
    _link_only(head, col)
    return head


def _tao_mat_cong_om_dau(name: str, col, expression: str):
    """Mesh mặt 2D cong ôm sát mặt trước (-Y) của khối trụ đầu, visible_shadow = False."""
    import bpy
    import bmesh

    mesh = bpy.data.meshes.new(name)
    obj = bpy.data.objects.new(name, mesh)
    col.objects.link(obj)

    bm = bmesh.new()
    seg_u = 16
    seg_v = 8
    r = HEAD_R + 0.004
    arc_half = math.radians(48.0)
    h_half = HEAD_H * 0.38
    z_offset = -0.01

    verts = []
    for iv in range(seg_v + 1):
        v = iv / seg_v
        z = z_offset + (-h_half + 2.0 * h_half * v)
        row = []
        for iu in range(seg_u + 1):
            u = iu / seg_u
            ang = -arc_half + 2.0 * arc_half * u
            x = math.sin(ang) * r
            y = -math.cos(ang) * r
            row.append(bm.verts.new((x, y, z)))
        verts.append(row)

    uv_layer = bm.loops.layers.uv.new("UVMap")
    for iv in range(seg_v):
        for iu in range(seg_u):
            f = bm.faces.new((
                verts[iv][iu],
                verts[iv][iu + 1],
                verts[iv + 1][iu + 1],
                verts[iv + 1][iu],
            ))
            f.smooth = True
            uvs = (
                (iu / seg_u, iv / seg_v),
                ((iu + 1) / seg_u, iv / seg_v),
                ((iu + 1) / seg_u, (iv + 1) / seg_v),
                (iu / seg_u, (iv + 1) / seg_v),
            )
            for loop, uv in zip(f.loops, uvs):
                loop[uv_layer].uv = uv

    bm.to_mesh(mesh)
    bm.free()
    obj.data.materials.append(tao_vat_lieu_mat_gneef(expression))
    # Không để mesh mặt 2D đổ bóng hộp lên má trong Blender 5.3 EEVEE
    if hasattr(obj, "visible_shadow"):
        obj.visible_shadow = False
    return obj


# --- Phụ kiện chính đọc từ `phu_kien` của `cast_index.json` ---
def _dung_phu_kien(prefix: str, accessories: list[str], info: dict, root, torso, head, torso_w: float, col) -> None:
    import bpy

    mau = info["mau"]
    accent = mau.get("accentColor", "#111827")
    pants_col = mau.get("pantsColor", "#374151")
    mat_dark = _mat_don_sach(f"{prefix}_AccDark", "#18181B", roughness=0.35)
    mat_accent = _mat_don_sach(f"{prefix}_AccAccent", accent, roughness=0.5)

    for acc in accessories:
        if acc in ("glasses_round", "glasses_square", "glasses_thin"):
            y_front = -(HEAD_R + 0.022)
            z_eye = 0.018
            thick = 0.011 if acc == "glasses_thin" else 0.016
            for sx in (-0.078, 0.078):
                if acc == "glasses_round":
                    bpy.ops.mesh.primitive_torus_add(
                        major_radius=0.056, minor_radius=thick * 0.55,
                        location=(sx, y_front, z_eye),
                        rotation=(math.radians(90), 0.0, 0.0),
                    )
                    rim = bpy.context.active_object
                    rim.name = f"{prefix}_GlassRim_{sx:.2f}"
                    _link_only(rim, col)
                else:
                    rim = _add_beveled_box(f"{prefix}_GlassRim_{sx:.2f}", (0.115, 0.018, 0.088), (sx, y_front, z_eye), col, bevel=0.008)
                rim.data.materials.append(mat_dark)
                rim.parent = head
            # Cầu kính + gọng hai bên
            bridge = _add_beveled_box(f"{prefix}_GlassBridge", (0.048, 0.014, thick), (0.0, y_front, z_eye + 0.006), col, bevel=0.003)
            bridge.data.materials.append(mat_dark)
            bridge.parent = head
            for sx in (-1, 1):
                arm = _add_beveled_box(f"{prefix}_GlassTemple_{sx}", (0.012, HEAD_R * 0.95, thick), (sx * (HEAD_R + 0.008), -HEAD_R * 0.45, z_eye + 0.01), col, bevel=0.002)
                arm.data.materials.append(mat_dark)
                arm.parent = head

        elif acc == "apron":
            bib = _add_beveled_box(f"{prefix}_ApronBib", (torso_w * 0.76, 0.028, TORSO_H * 0.78), (0.0, -TORSO_D / 2.0 - 0.014, -TORSO_H * 0.06), col, bevel=0.008)
            gan_vat_lieu_gneef(bib, "floral", base_color=accent, accent_color=mau["shirtColor"], uv_scale=1.6)
            bib.parent = torso
            belt = _add_beveled_box(f"{prefix}_ApronBelt", (torso_w + 0.03, TORSO_D + 0.03, 0.055), (0.0, 0.0, -TORSO_H * 0.34), col, bevel=0.008)
            belt.data.materials.append(mat_accent)
            belt.parent = torso

        elif acc in ("cap", "cap_backward"):
            dir_y = 1.0 if acc == "cap_backward" else -1.0
            crown = _add_beveled_box(f"{prefix}_CapCrown", (HEAD_W * 1.08, HEAD_W * 1.08, HEAD_H * 0.36), (0.0, 0.0, HEAD_H * 0.42), col, bevel=0.05)
            gan_vat_lieu_gneef(crown, "jeans", base_color=accent, accent_color=mau["shirtColor"], uv_scale=1.8)
            crown.parent = head
            visor = _add_beveled_box(f"{prefix}_CapVisor", (HEAD_W * 0.96, HEAD_W * 0.52, 0.032), (0.0, dir_y * (HEAD_R + 0.09), HEAD_H * 0.27), col, bevel=0.01)
            gan_vat_lieu_gneef(visor, "jeans", base_color=accent, accent_color=mau["shirtColor"], uv_scale=1.8)
            visor.parent = head

        elif acc == "bag":
            strap = _add_beveled_box(f"{prefix}_BagStrap", (0.055, TORSO_D + 0.04, TORSO_H * 1.05), (0.0, 0.0, 0.0), col, bevel=0.008)
            strap.rotation_euler = (0.0, math.radians(34), 0.0)
            strap.data.materials.append(mat_dark)
            strap.parent = torso
            pouch = _add_beveled_box(f"{prefix}_BagPouch", (0.14, 0.24, 0.24), (torso_w / 2.0 + 0.05, 0.02, -TORSO_H * 0.36), col, bevel=0.02)
            gan_vat_lieu_gneef(pouch, "jeans", base_color=accent, accent_color=mau["shirtColor"], uv_scale=2.0)
            pouch.parent = torso

        elif acc in ("skirt", "long_skirt"):
            is_long = acc == "long_skirt"
            sk_h = LIMB_H * (0.72 if is_long else 0.42)
            z_mid = LIMB_H - sk_h / 2.0 + 0.02
            bpy.ops.mesh.primitive_cone_add(
                vertices=4,
                radius1=torso_w * (0.78 if is_long else 0.74),
                radius2=torso_w * 0.66,
                depth=sk_h,
                location=(0.0, 0.0, z_mid),
            )
            sk = bpy.context.active_object
            sk.name = f"{prefix}_{acc}"
            sk.rotation_euler = (0.0, 0.0, math.radians(45))
            sk.scale = (1.0, (TORSO_D / torso_w) * 1.18, 1.0)
            bpy.ops.object.transform_apply(scale=True)
            mod = sk.modifiers.new("Bevel", "BEVEL")
            mod.width = 0.02
            mod.segments = 2
            _link_only(sk, col)
            gan_vat_lieu_gneef(sk, info["vat_lieu"]["quan"], base_color=pants_col, accent_color=accent, uv_scale=1.6)
            sk.parent = root

        elif acc == "tie":
            knot = _add_beveled_box(f"{prefix}_TieKnot", (0.085, 0.032, 0.075), (0.0, -TORSO_D / 2.0 - 0.014, TORSO_H * 0.36), col, bevel=0.01)
            knot.data.materials.append(mat_accent)
            knot.parent = torso
            blade = _add_beveled_box(f"{prefix}_TieBlade", (0.075, 0.026, TORSO_H * 0.56), (0.0, -TORSO_D / 2.0 - 0.012, TORSO_H * 0.05), col, bevel=0.008)
            blade.data.materials.append(mat_accent)
            blade.parent = torso


# --- Hệ dựng 21 kiểu tóc (giữ nguyên 10 kiểu tóc nữ nhiều lớp + 11 kiểu nam) ---
_HAIR_UNIT = HEAD_R * 1.24


def _h_pt(x: float, y_up: float, z_back: float) -> Tuple[float, float, float]:
    return (x * _HAIR_UNIT, z_back * _HAIR_UNIT, y_up * _HAIR_UNIT)


def _hair_ellipsoid(ctx, pos: Tuple[float, float, float], size: Tuple[float, float, float], rot_euler=(0.0, 0.0, 0.0), mat=None):
    import bpy

    bpy.ops.mesh.primitive_uv_sphere_add(segments=12, ring_count=8, radius=0.5, location=pos)
    obj = bpy.context.active_object
    obj.name = f"{ctx['prefix']}_HairLock"
    obj.scale = (size[0] * _HAIR_UNIT, size[2] * _HAIR_UNIT, size[1] * _HAIR_UNIT)
    obj.rotation_euler = rot_euler
    bpy.ops.object.shade_smooth()
    obj.data.materials.append(mat or ctx["mat"])
    _link_only(obj, ctx["col"])
    obj.parent = ctx["head"]
    return obj


def _hair_strand(ctx, a: Tuple[float, float, float], b: Tuple[float, float, float], width: float, depth: float | None = None):
    from mathutils import Vector

    va = Vector(_h_pt(*a))
    vb = Vector(_h_pt(*b))
    diff = vb - va
    length = diff.length
    if length < 1e-4:
        return
    mid = (va + vb) * 0.5
    quat = diff.normalized().to_track_quat("Z", "Y")
    d = depth if depth is not None else width * 0.58
    _hair_ellipsoid(
        ctx,
        (mid.x, mid.y, mid.z),
        (width, (length / _HAIR_UNIT) * 1.32, d),
        rot_euler=quat.to_euler(),
    )


def _hair_curve(ctx, p0, p1, p2, width: float, segments: int = 4, wave: float = 0.0, phase: float = 0.0):
    prev = p0
    for i in range(1, segments + 1):
        t = i / segments
        x = p0[0] * (1 - t) ** 2 + p1[0] * 2 * (1 - t) * t + p2[0] * t ** 2
        y = p0[1] * (1 - t) ** 2 + p1[1] * 2 * (1 - t) * t + p2[1] * t ** 2
        z = p0[2] * (1 - t) ** 2 + p1[2] * 2 * (1 - t) * t + p2[2] * t ** 2
        if wave:
            mag = math.hypot(x, z)
            ox, oz = (x / mag, z / mag) if mag > 1e-3 else (0.0, 1.0)
            off = math.sin(t * math.pi * 3.0 + phase) * wave
            x += ox * off
            z += oz * off
        cur = (x, y, z)
        _hair_strand(ctx, prev, cur, width * (1.0 - 0.42 * t * t))
        prev = cur


def _h_cap(ctx, puff: float = 1.0):
    _hair_ellipsoid(ctx, _h_pt(0, 0.44, 0.12), (1.62 * puff, 0.78 * puff, 1.44 * puff))
    _hair_ellipsoid(ctx, _h_pt(0, 0.08, 0.34), (1.58 * puff, 1.20 * puff, 0.88 * puff))


def _h_bangs(ctx, part: float, lift: float = 0.44, count: int = 7):
    safe_lift = max(lift, 0.44)
    for i in range(count):
        x = -0.60 + i * (1.20 / max(1, count - 1))
        p0 = (part * 0.28 + x * 0.35, 0.72, -0.34)
        tip = (x * 1.05, safe_lift - abs(x - part * 0.28) * 0.05 + (i % 2) * 0.04, -0.68)
        _hair_curve(ctx, p0, (x, 0.72, -0.74), tip, 0.25, 3)


def _h_side_locks(ctx, y_end: float, wave: float = 0.0):
    for s in (-1, 1):
        _hair_curve(ctx, (s * 0.56, 0.60, -0.36), (s * 0.86, 0.10, -0.50), (s * 0.74, y_end, -0.50), 0.25, 5, wave, s)
        _hair_curve(ctx, (s * 0.66, 0.55, -0.16), (s * 0.94, 0.0, -0.26), (s * 0.84, y_end - 0.1, -0.22), 0.30, 5, wave, s + 1)


def _h_curtain(ctx, y_end: float, flare: float, wave: float = 0.0, width: float = 0.38):
    for i in range(-5, 6):
        a = math.radians(i * 22)
        s, c = math.sin(a), math.cos(a)
        stagger = (i % 2) * 0.12
        _hair_curve(
            ctx,
            (s * 0.50, 0.66, c * 0.50 + 0.10),
            (s * 1.04, 0.05, c * 0.96 + 0.05),
            (s * (0.82 + flare), y_end + stagger, c * (0.74 + flare) + 0.05),
            width,
            5,
            wave,
            float(i),
        )


def _h_tufts(ctx, height: float):
    for i in range(-3, 4):
        x = i * 0.20
        _hair_curve(ctx, (x * 0.5, 0.62, 0.15), (x, 0.80 + height, -0.05), (x * 1.30, 0.70 + height * 0.5, -0.44), 0.23, 3)
        _hair_curve(ctx, (x * 0.5, 0.62, 0.20), (x * 1.08, 0.80 + height, 0.58), (x * 1.35, 0.45, 0.88), 0.26, 3)


def _h_nape(ctx, y_end: float):
    for i in range(-3, 4):
        a = math.radians(i * 30)
        s, c = math.sin(a), math.cos(a)
        _hair_curve(ctx, (s * 0.55, 0.45, c * 0.62), (s * 0.86, 0.0, c * 0.84), (s * 0.68, y_end, c * 0.64), 0.29, 3)


def _build_hair_style(ctx, style: str) -> None:
    if style == "messy_ahoge":
        _h_cap(ctx); _h_tufts(ctx, 0.18); _h_nape(ctx, -0.42); _h_bangs(ctx, 0.1, 0.44, 7)
        for s in (-1, 1):
            _hair_curve(ctx, (s * 0.60, 0.50, -0.20), (s * 0.96, 0.15, -0.38), (s * 0.84, -0.35, -0.40), 0.23, 3)
        _hair_curve(ctx, (0, 0.78, 0.05), (0.02, 1.22, -0.05), (0.26, 1.08, -0.10), 0.11, 4)
    elif style == "fluffy_brown":
        _h_cap(ctx, 1.04); _h_tufts(ctx, 0.10); _h_nape(ctx, -0.38); _h_bangs(ctx, -0.6, 0.44, 6)
    elif style == "side_part":
        _h_cap(ctx); _h_nape(ctx, -0.30); _h_bangs(ctx, 0.9, 0.45, 6)
    elif style == "spiky":
        _h_cap(ctx, 0.97)
        for i in range(-3, 4):
            for j in (-1, 0, 1):
                p0 = (i * 0.20, 0.66, j * 0.26)
                _hair_strand(ctx, p0, (p0[0] + i * 0.06, p0[1] + 0.36 - abs(i) * 0.03, p0[2] - 0.10 + j * 0.05), 0.19, 0.19)
    elif style == "short_brown":
        _h_cap(ctx, 0.98); _h_nape(ctx, -0.30); _h_bangs(ctx, 0.0, 0.50, 5)
    elif style == "neat_combed":
        _h_cap(ctx)
        for i in range(-3, 4):
            _hair_curve(ctx, (i * 0.20 + 0.08, 0.55, -0.56), (i * 0.22, 0.96, -0.20), (i * 0.20, 0.58, 0.58), 0.26, 4)
    elif style == "slick_back":
        _h_cap(ctx)
        for i in range(-3, 4):
            _hair_curve(ctx, (i * 0.19, 0.58, -0.56), (i * 0.22, 1.08, -0.24), (i * 0.22, 0.20, 0.86), 0.24, 5)
    elif style == "salt_pepper":
        _h_cap(ctx, 0.98); _h_nape(ctx, -0.25); _h_bangs(ctx, -0.95, 0.52, 5)
        for s in (-1, 1):
            _hair_ellipsoid(ctx, _h_pt(s * 0.72, 0.10, 0.05), (0.14, 0.50, 0.54))
    elif style == "high_and_tight":
        _hair_ellipsoid(ctx, _h_pt(0, 0.50, 0.10), (1.48, 0.54, 1.34))
        _hair_ellipsoid(ctx, _h_pt(0, 0.14, 0.30), (1.46, 0.94, 0.84))
    elif style == "crew_cut":
        _hair_ellipsoid(ctx, _h_pt(0, 0.45, 0.12), (1.50, 0.54, 1.38))
        _hair_ellipsoid(ctx, _h_pt(0, 0.12, 0.30), (1.46, 0.92, 0.84))
    elif style == "silver_elder":
        _h_cap(ctx, 0.97)
        for i in range(-3, 4):
            _hair_curve(ctx, (i * 0.20 - 0.14, 0.55, -0.54), (i * 0.22 + 0.08, 0.92, -0.15), (i * 0.22, 0.35, 0.74), 0.23, 4)
    # --- 10 kiểu tóc nữ nhiều lớp ---
    elif style == "long_wavy":
        _h_cap(ctx, 1.05); _h_curtain(ctx, -1.70, 0.10, 0.11); _h_side_locks(ctx, -1.30, 0.09); _h_bangs(ctx, 0.0, 0.44, 9)
    elif style == "bob_curl":
        _h_cap(ctx, 1.06); _h_curtain(ctx, -0.62, -0.16, 0.0, 0.44); _h_side_locks(ctx, -0.60); _h_bangs(ctx, 0.0, 0.44, 9)
    elif style == "high_ponytail":
        _h_cap(ctx, 1.02); _h_bangs(ctx, 0.2, 0.44, 6); _h_side_locks(ctx, -0.55, 0.04)
        _hair_ellipsoid(ctx, _h_pt(0, 0.72, 0.78), (0.46, 0.40, 0.40))
        for i in range(-2, 3):
            _hair_curve(ctx, (i * 0.06, 0.74, 0.82), (i * 0.30, 1.18, 1.50), (i * 0.22, -1.10 + abs(i) * 0.18, 1.12), 0.36, 6, 0.06, float(i))
    elif style == "twin_braids":
        _h_cap(ctx, 1.04); _h_bangs(ctx, 0.0, 0.44, 8); _h_nape(ctx, -0.20)
        tie_mat = _mat_don_sach("Gneef_HairTiePink", "#F472B6", roughness=0.55)
        for s in (-1, 1):
            for i in range(7):
                _hair_ellipsoid(ctx, _h_pt(s * (0.76 + i * 0.035) + (i % 2) * 0.07 * s, -0.08 - i * 0.20, -0.02 - i * 0.03),
                                (0.35 - i * 0.02, 0.29, 0.33 - i * 0.02))
            _hair_ellipsoid(ctx, _h_pt(s * 0.99, -1.48, -0.21), (0.30, 0.10, 0.30), mat=tie_mat)
            _hair_curve(ctx, (s * 1.0, -1.50, -0.21), (s * 1.05, -1.70, -0.22), (s * 0.98, -1.85, -0.25), 0.20, 2)
    elif style == "long_straight":
        _h_cap(ctx, 1.04); _h_curtain(ctx, -2.05, -0.06); _h_side_locks(ctx, -1.55); _h_bangs(ctx, 0.0, 0.44, 10)
    elif style == "big_curls":
        _h_cap(ctx, 1.10); _h_curtain(ctx, -1.45, 0.22, 0.19, 0.43); _h_side_locks(ctx, -1.15, 0.14); _h_bangs(ctx, -0.8, 0.45, 7)
    elif style == "half_up":
        _h_cap(ctx, 1.04); _h_curtain(ctx, -1.22, 0.04, 0.05); _h_side_locks(ctx, -0.90, 0.05); _h_bangs(ctx, 0.4, 0.44, 7)
        _hair_ellipsoid(ctx, _h_pt(0, 0.55, 0.86), (0.54, 0.46, 0.42))
        _hair_curve(ctx, (0, 0.55, 0.96), (0, 0.20, 1.32), (0, -0.45, 1.10), 0.38, 4)
    elif style == "low_bun":
        _h_cap(ctx, 1.02); _h_nape(ctx, -0.35); _h_bangs(ctx, 0.75, 0.45, 6); _h_side_locks(ctx, -0.55, 0.06)
        _hair_ellipsoid(ctx, _h_pt(0, -0.36, 0.84), (0.76, 0.58, 0.54))
        for i in range(6):
            a = math.radians(i * 60)
            _hair_strand(ctx, (math.cos(a) * 0.28, -0.36 + math.sin(a) * 0.22, 1.02),
                         (math.cos(a + 1.3) * 0.28, -0.36 + math.sin(a + 1.3) * 0.22, 1.02), 0.18)
    elif style == "c_curl_shoulder":
        _h_cap(ctx, 1.05); _h_curtain(ctx, -0.95, -0.24, 0.0, 0.44); _h_side_locks(ctx, -0.82); _h_bangs(ctx, -0.55, 0.45, 6)
    elif style == "grandma_bun":
        _h_cap(ctx, 1.03); _h_nape(ctx, -0.30); _h_bangs(ctx, 0.0, 0.48, 6); _h_side_locks(ctx, -0.30, 0.05)
        _hair_ellipsoid(ctx, _h_pt(0, 0.38, 0.86), (0.70, 0.66, 0.54))
        _hair_ellipsoid(ctx, _h_pt(0, 0.38, 1.10), (0.38, 0.36, 0.22))
    else:
        raise ValueError(f"Không có kiểu tóc '{style}'")


HAIR_STYLES = (
    "messy_ahoge", "fluffy_brown", "side_part", "spiky", "short_brown",
    "neat_combed", "slick_back", "salt_pepper", "high_and_tight", "crew_cut", "silver_elder",
    "long_wavy", "bob_curl", "high_ponytail", "twin_braids", "long_straight",
    "big_curls", "half_up", "low_bun", "c_curl_shoulder", "grandma_bun",
)


def tao_nhan_vat_gneef(
    char_id: str,
    location: Tuple[float, float, float] = (0.0, 0.0, 0.0),
    rot_z: float = 0.0,
    bieu_cam: str | None = None,
    collection=None,
) -> Dict[str, object]:
    """Dựng 1 nhân vật chuẩn Roblox R6 Blocky @Gneef (đủ bàn tay da, giày/đế, phụ kiện, mặt 5.3)."""
    import bpy

    info = lay_thong_tin_nhan_vat(char_id)
    cast_meta = tai_cast_index()
    skin_hex = cast_meta.get("da", "#FFE0B2")
    expr = bieu_cam or info.get("bieu_cam_mac_dinh", "binh_thuong")

    col = collection or bpy.context.scene.collection
    prefix = f"Char_{char_id}"
    root = bpy.data.objects.new(prefix, None)
    root.location = location
    root.rotation_euler = (0.0, 0.0, rot_z)
    col.objects.link(root)

    torso_w = TORSO_W

    skin_mat = _mat_don_sach("Gneef_Skin", skin_hex, roughness=0.65)
    hair_mat = _mat_don_sach(f"Gneef_Hair_{char_id}", info["toc"]["mau"], roughness=0.58)
    mau = info["mau"]
    vat_lieu = info["vat_lieu"]

    shoe_hex = mau.get("shoeColor", "#F9FAFB")
    sole_hex = mau.get("soleColor", "#1F2937")
    shoe_mat = _mat_don_sach(f"Gneef_Shoe_{shoe_hex}", shoe_hex, roughness=0.55)
    sole_mat = _mat_don_sach(f"Gneef_Sole_{sole_hex}", sole_hex, roughness=0.72)

    # 1. Chân (89% trên quần vải + 11% đáy chân là giày 8% & viền đế mỏng 3%, trục xoay tại hông Z = 2.0*STUD)
    pants_h = LIMB_H * 0.89
    shoe_h = LIMB_H * 0.08
    sole_h = LIMB_H * 0.03
    legs = {}
    for side, sx in (("L", -0.5 * STUD), ("R", 0.5 * STUD)):
        hip = bpy.data.objects.new(f"{prefix}_Hip_{side}", None)
        hip.location = (sx, 0.0, LIMB_H)
        col.objects.link(hip)
        hip.parent = root

        leg = _add_beveled_box(f"{prefix}_Leg_{side}", (LIMB_W * 0.98, LIMB_D, pants_h), (0.0, 0.0, -pants_h / 2.0), col)
        gan_vat_lieu_gneef(leg, vat_lieu["quan"], base_color=mau["pantsColor"], accent_color=mau["accentColor"], uv_scale=1.5)
        leg.parent = hip

        shoe_z = -pants_h - shoe_h / 2.0
        shoe = _add_beveled_box(f"{prefix}_Shoe_{side}", (LIMB_W * 0.99, LIMB_D * 1.05, shoe_h), (0.0, -0.008, shoe_z), col, bevel=0.012)
        shoe.data.materials.append(shoe_mat)
        shoe.parent = hip

        sole_z = -pants_h - shoe_h - sole_h / 2.0
        sole = _add_beveled_box(f"{prefix}_Sole_{side}", (LIMB_W * 1.01, LIMB_D * 1.07, sole_h), (0.0, -0.008, sole_z), col, bevel=0.006)
        sole.data.materials.append(sole_mat)
        sole.parent = hip

        legs[side] = hip

    # 2. Thân (nam & nữ đều 2.0w x 2.0h x 1.0d studs, bevel sắc nét 0.016m)
    torso = _add_beveled_box(f"{prefix}_Torso", (torso_w, TORSO_D, TORSO_H), (0.0, 0.0, LIMB_H + TORSO_H / 2.0), col)
    gan_vat_lieu_gneef(torso, vat_lieu["ao"], base_color=mau["shirtColor"], accent_color=mau["accentColor"], uv_scale=1.5)
    torso.parent = root

    # 3. Tay (chia 2 phần: tay_ao "dai" 85%/15% hoặc "ngan" 40%/60%)
    sleeve_type = info.get("tay_ao", "dai")
    sleeve_ratio = SLEEVE_RATIOS.get(sleeve_type, 0.85)
    sleeve_h = LIMB_H * sleeve_ratio
    hand_h = LIMB_H * (1.0 - sleeve_ratio)
    arms = {}
    arm_x = torso_w / 2.0 + LIMB_W / 2.0 - 0.008
    for side, sx in (("L", -arm_x), ("R", arm_x)):
        shoulder = bpy.data.objects.new(f"{prefix}_Shoulder_{side}", None)
        shoulder.location = (sx, 0.0, LIMB_H + TORSO_H - 0.15 * STUD)
        col.objects.link(shoulder)
        shoulder.parent = root

        sleeve_z = 0.15 * STUD - sleeve_h / 2.0
        sleeve = _add_beveled_box(f"{prefix}_ArmSleeve_{side}", (LIMB_W, LIMB_D, sleeve_h), (0.0, 0.0, sleeve_z), col)
        gan_vat_lieu_gneef(sleeve, vat_lieu["ao"], base_color=mau["shirtColor"], accent_color=mau["accentColor"], uv_scale=1.5)
        sleeve.parent = shoulder

        hand_z = 0.15 * STUD - sleeve_h - hand_h / 2.0
        hand = _add_beveled_box(f"{prefix}_Hand_{side}", (LIMB_W * 0.98, LIMB_D * 0.98, hand_h), (0.0, 0.0, hand_z), col, bevel=BEVEL_M)
        hand.data.materials.append(skin_mat)
        hand.parent = shoulder

        arms[side] = shoulder

    # 4. Đầu trụ tròn lùn bầu đặt sát vai (tỷ lệ 40% chân : 40% thân : 20% đầu)
    head_pivot = bpy.data.objects.new(f"{prefix}_HeadPivot", None)
    head_pivot.location = (0.0, 0.0, LIMB_H + TORSO_H + HEAD_H * 0.46)
    col.objects.link(head_pivot)
    head_pivot.parent = root

    head = _tao_dau_tru_roblox(f"{prefix}_Head", col, skin_mat)
    head.parent = head_pivot

    # 5. Mặt 2D cong ôm mặt trước khối trụ đầu (visible_shadow = False)
    face = _tao_mat_cong_om_dau(f"{prefix}_Face", col, expr)
    face.parent = head

    # 6. Tóc ôm sát đầu
    _build_hair_style({"head": head, "col": col, "mat": hair_mat, "prefix": prefix}, info["toc"]["kieu"])

    # 7. Phụ kiện chính từ `phu_kien`
    _dung_phu_kien(prefix, info.get("phu_kien", []), info, root, torso, head, torso_w, col)

    sc = float(info.get("scale", 1.0))
    root.scale = (sc, sc, sc)

    return {
        "root": root,
        "torso": torso,
        "head_pivot": head_pivot,
        "head": head,
        "face": face,
        "arms": arms,
        "legs": legs,
        "doi_mat": lambda exp: doi_bieu_cam(face, exp),
    }


def kiem_tra_dan_nhan_vat() -> dict:
    """Kiểm tra tính toàn vẹn của 21 nhân vật, 10 kiểu tóc nữ, vật liệu vải và 9 biểu cảm."""
    data = tai_cast_index()
    chars = data["nhan_vat"]
    assert len(chars) == 21, f"Cần đúng 21 nhân vật, hiện có {len(chars)}"
    nu_hairs = {c["toc"]["kieu"] for c in chars if c["nhom"] == "nu"}
    assert len(nu_hairs) == 10, f"Cần đúng 10 kiểu tóc nữ khác nhau, hiện có {len(nu_hairs)}"
    for c in chars:
        assert c["toc"]["kieu"] in HAIR_STYLES, f"Kiểu tóc không hợp lệ: {c['toc']['kieu']}"
        assert c["vat_lieu"]["ao"] in GENERATORS, f"Vật liệu áo không hợp lệ: {c['vat_lieu']['ao']}"
        assert c["vat_lieu"]["quan"] in GENERATORS, f"Vật liệu quần không hợp lệ: {c['vat_lieu']['quan']}"
        assert c.get("tay_ao") in ("dai", "ngan"), f"tay_ao không hợp lệ ở {c['id']}: {c.get('tay_ao')}"
        assert c["bieu_cam_mac_dinh"] in TAT_CA_BIEU_CAM, f"Biểu cảm không hợp lệ: {c['bieu_cam_mac_dinh']}"
        assert "shoeColor" in c["mau"], f"Thiếu shoeColor ở {c['id']}"
    faces = sinh_tat_ca_mat(force=False)
    return {"so_nhan_vat": len(chars), "so_toc_nu": len(nu_hairs), "so_bieu_cam": len(faces)}


if __name__ == "__main__":
    res = kiem_tra_dan_nhan_vat()
    print(f"OK cast_index.json: {res['so_nhan_vat']} nhan vat, {res['so_toc_nu']} kieu toc nu, {res['so_bieu_cam']} bieu cam @Gneef.")
