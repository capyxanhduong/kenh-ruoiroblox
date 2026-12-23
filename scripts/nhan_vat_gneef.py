"""Dàn 21 nhân vật chuẩn Roblox R6 40:40:20 + DNA @Gneef cho Blender 5.3.

Giai đoạn 1+2 hợp nhất:
- Kế thừa trực tiếp bộ rig R6 + khối tóc đẹp sẵn từ thư viện rig cục bộ (`dan_nhan_vat.blend`),
  KHÔNG dựng lại thô bằng cube/uv_sphere.
- Chuẩn hóa tỷ lệ R6 40:40:20 (`HEAD_H = 1.02`, `HEAD_W = 1.15`, thân vuông `2.0w`, `BEVEL_M = 0.016m`,
  tay áo dài `85%`/ngắn `40%` + da `#FFE0B2`, giày đế mỏng `10%`).
- Nhân vật chính `ruoi` (Ruồi, 15 tuổi): tóc đen rối `#1C1C20`, hoodie kéo khoá phối 2 màu
  Vàng trên (`#FACC15`) / Đen than dưới (`#1F2229`), mũ vàng sau cổ, dây rút trắng, khoá kéo bạc,
  kính tròn ôm sát mắt, túi đeo chéo đen, quần jeans xám đậm (`#3B4552`), giày trắng đế vàng.
- Gắn trực tiếp hệ 11 biểu cảm `bieu_cam_gneef.py` (`BLENDED`, không đổ bóng hộp lên má).
"""
from __future__ import annotations

import json
import math
import subprocess
import sys
from pathlib import Path
from typing import Dict, Tuple

from bieu_cam_gneef import TAT_CA_BIEU_CAM, ensure_face, sinh_tat_ca_mat
from vai_gneef import GENERATORS

ROOT = Path(__file__).resolve().parents[1]
CAST_INDEX_PATH = ROOT / "cast_library" / "cast_index.json"
RIG_SOURCE_BLEND = Path(r"C:\Projects\kenh-duongroblox2\thu-vien\nhan-vat\dan-chuan\dan_nhan_vat.blend")
OUTFIT_CACHE = ROOT / "assets" / "textures_gneef" / "char_outfits"

STUD = 0.35
HEAD_H = 1.02 * STUD
HEAD_W = 1.15 * STUD
TORSO_W = 2.0 * STUD
BEVEL_M = 0.016

SLEEVE_RATIOS = {
    "dai": 0.85,
    "ngan": 0.40,
}

# Ánh xạ 21 nhân vật sang các mẫu rig có sẵn khối tóc phù hợp trong thư viện rig R6
_RIG_TEMPLATE_MAP = {
    "ruoi": "NV_duong",
    "nam_01": "NV_dan_lua_01",
    "nam_02": "NV_dan_nuoc_01",
    "nam_03": "NV_dan_lua_03",
    "nam_04": "NV_dan_nuoc_03",
    "nam_05": "NV_ong_chu_rua_xe",
    "nam_06": "NV_doi_truong_nuoc",
    "nam_07": "NV_bac_ban_thit",
    "nam_08": "NV_doi_truong_lua",
    "nam_09": "NV_dan_lua_05",
    "nam_10": "NV_dan_nuoc_05",
    "nu_01": "NV_dan_lua_02",
    "nu_02": "NV_dan_nuoc_02",
    "nu_03": "NV_dan_lua_04",
    "nu_04": "NV_co_be_nuoc",
    "nu_05": "NV_dan_nuoc_04",
    "nu_06": "NV_dan_lua_06",
    "nu_07": "NV_dan_nuoc_06",
    "nu_08": "NV_dan_nuoc_08",
    "nu_09": "NV_dan_lua_02",
    "nu_10": "NV_dan_nuoc_08",
}

HAIR_STYLES = (
    "messy_ahoge", "fluffy_brown", "side_part", "spiky", "short_brown",
    "neat_combed", "slick_back", "salt_pepper", "high_and_tight", "crew_cut", "silver_elder",
    "long_wavy", "bob_curl", "high_ponytail", "twin_braids", "long_straight",
    "big_curls", "half_up", "low_bun", "c_curl_shoulder", "grandma_bun",
)


def tai_cast_index() -> dict:
    return json.loads(CAST_INDEX_PATH.read_text(encoding="utf-8"))


def lay_thong_tin_nhan_vat(char_id: str) -> dict:
    data = tai_cast_index()
    for c in data["nhan_vat"]:
        if c["id"] == char_id:
            return c
    raise KeyError(f"Không tìm thấy nhân vật '{char_id}' trong cast_index.json")


def _hex_to_linear(hex_color: str) -> Tuple[float, float, float, float]:
    h = hex_color.strip().lstrip("#")
    r, g, b = (int(h[i:i + 2], 16) / 255.0 for i in (0, 2, 4))
    return (r ** 2.2, g ** 2.2, b ** 2.2, 1.0)


def sinh_trang_phuc_nhan_vat(char_id: str, force: bool = False) -> Dict[str, Path]:
    """Sinh bộ texture 1024x1024 cho trang phục của nhân vật từ `vai_gneef.py` (cache cục bộ)."""
    char_dir = OUTFIT_CACHE / char_id
    char_dir.mkdir(parents=True, exist_ok=True)
    keys = ("than_truoc", "than_sau", "than_ben", "tay_truoc", "chan_truoc", "chan_day")
    paths = {k: char_dir / f"{k}.png" for k in keys}
    if not force and all(p.exists() for p in paths.values()):
        return paths

    try:
        from PIL import Image, ImageDraw
        from vai_gneef import ensure_texture, hex_to_rgb
    except ModuleNotFoundError:
        subprocess.run(["python", str(Path(__file__).resolve()), "--gen-outfit", char_id], check=True)
        return paths

    info = lay_thong_tin_nhan_vat(char_id)
    mau = info["mau"]
    vl = info["vat_lieu"]
    sleeve_ratio = SLEEVE_RATIOS.get(info.get("tay_ao", "dai"), 0.85)
    S = 1024

    if char_id == "ruoi":
        # Tạo hình chuẩn Ruồi (15 tuổi):
        # Hoodie kéo khoá phối 2 màu Vàng trên (#FACC15) / Đen than dưới (#1F2229),
        # mũ vàng sau cổ, dây rút trắng, khoá kéo bạc, quần jeans xám đậm (#3B4552), giày trắng đế vàng.
        yel_c, _ = ensure_texture("ribbed_knit", "#FACC15", "#E5B40A", size=S)
        chr_c, _ = ensure_texture("ribbed_knit", "#1F2229", "#14161B", size=S)
        jns_c, _ = ensure_texture("jeans", "#3B4552", "#28303B", size=S)

        im_yel = Image.open(yel_c).convert("RGB")
        im_chr = Image.open(chr_c).convert("RGB")
        im_jns = Image.open(jns_c).convert("RGB")

        split_y = int(S * 0.56)

        # Thân trước: 56% trên vàng #FACC15, 44% dưới đen than #1F2229, khoá kéo bạc + dây rút trắng
        than_tr = im_yel.copy()
        than_tr.paste(im_chr.crop((0, split_y, S, S)), (0, split_y))
        d = ImageDraw.Draw(than_tr)
        # Đường ranh 2 màu gọn sắc
        d.rectangle([0, split_y - 5, S, split_y + 5], fill=(24, 27, 34))
        # Cổ áo hoodie tối + dây rút trắng + đầu dây bạc
        d.chord([S // 2 - 165, -95, S // 2 + 165, 118], start=0, end=180, fill=(31, 34, 41))
        for dx in (-62, 62):
            d.line([(S // 2 + dx, 74), (S // 2 + dx, 310)], fill=(250, 250, 252), width=15)
            d.ellipse([S // 2 + dx - 11, 298, S // 2 + dx + 11, 326], fill=(209, 213, 219))
        # Khoá kéo bạc giữa ngực
        d.rectangle([S // 2 - 15, 0, S // 2 + 15, S], fill=(31, 34, 41))
        for y in range(18, S - 18, 24):
            d.rectangle([S // 2 - 7, y, S // 2 + 7, y + 11], fill=(214, 220, 228))
        # Đầu kéo bạc trên cổ
        d.rectangle([S // 2 - 14, 112, S // 2 + 14, 156], fill=(226, 232, 240), outline=(45, 52, 64), width=3)
        # Túi áo 2 bên dưới phần đen than
        d.rectangle([120, split_y + 70, S // 2 - 36, S - 80], outline=(62, 68, 82), width=8)
        d.rectangle([S // 2 + 36, split_y + 70, S - 120, S - 80], outline=(62, 68, 82), width=8)
        than_tr.save(paths["than_truoc"], optimize=True)

        # Thân sau: phối 2 màu vàng trên / đen than dưới
        than_sau = im_yel.copy()
        than_sau.paste(im_chr.crop((0, split_y, S, S)), (0, split_y))
        than_sau.save(paths["than_sau"], optimize=True)

        # Thân bên: phối 2 màu khớp thân trước/sau
        than_ben = im_yel.copy()
        than_ben.paste(im_chr.crop((0, split_y, S, S)), (0, split_y))
        than_ben.save(paths["than_ben"], optimize=True)

        # Tay áo dài (85% vải: trên vàng, cẳng tay đen than + 15% dưới bàn tay da #FFE0B2)
        tay = im_yel.copy()
        tay.paste(im_chr.crop((0, split_y, S, int(S * 0.85))), (0, split_y))
        dt = ImageDraw.Draw(tay)
        dt.rectangle([0, int(S * 0.85), S, S], fill=(255, 224, 178))
        tay.save(paths["tay_truoc"], optimize=True)

        # Quần jeans xám đậm (#3B4552) + 10% đáy chân giày trắng (#F9FAFB) đế vàng (#FACC15)
        # (Trong UV của chan_L/R: đáy ảnh y=S tương ứng cổ chân dưới)
        chan = im_jns.copy()
        dc = ImageDraw.Draw(chan)
        shoe_y = int(S * 0.90)
        sole_y = int(S * 0.97)
        dc.rectangle([0, shoe_y, S, sole_y], fill=(249, 250, 251))
        dc.line([(0, shoe_y), (S, shoe_y)], fill=(31, 34, 41), width=8)
        dc.rectangle([0, sole_y, S, S], fill=(250, 204, 21))
        chan.save(paths["chan_truoc"], optimize=True)

        Image.new("RGB", (256, 256), (250, 204, 21)).save(paths["chan_day"], optimize=True)
        return paths

    # Nhân vật khác trong dàn 21 người: đọc đúng màu & loại vải từ cast_index.json
    ao_c, _ = ensure_texture(vl["ao"], mau["shirtColor"], mau["accentColor"], size=S)
    qu_c, _ = ensure_texture(vl["quan"], mau["pantsColor"], mau["accentColor"], size=S)
    im_ao = Image.open(ao_c).convert("RGB")
    im_qu = Image.open(qu_c).convert("RGB")

    im_ao.save(paths["than_truoc"], optimize=True)
    im_ao.save(paths["than_sau"], optimize=True)
    im_ao.save(paths["than_ben"], optimize=True)

    tay = im_ao.copy()
    dt = ImageDraw.Draw(tay)
    dt.rectangle([0, int(S * sleeve_ratio), S, S], fill=(255, 224, 178))
    tay.save(paths["tay_truoc"], optimize=True)

    shoe_rgb = hex_to_rgb(mau.get("shoeColor", "#F9FAFB"))
    sole_rgb = hex_to_rgb(mau.get("soleColor", "#1F2937"))
    chan = im_qu.copy()
    dc = ImageDraw.Draw(chan)
    dc.rectangle([0, int(S * 0.90), S, int(S * 0.97)], fill=shoe_rgb)
    dc.rectangle([0, int(S * 0.97), S, S], fill=sole_rgb)
    chan.save(paths["chan_truoc"], optimize=True)

    Image.new("RGB", (256, 256), sole_rgb).save(paths["chan_day"], optimize=True)
    return paths


def _tao_mat_anh(ten: str, img_path: Path, roughness: float = 0.72):
    import bpy

    if ten in bpy.data.materials:
        mat = bpy.data.materials[ten]
        for n in mat.node_tree.nodes:
            if n.type == "TEX_IMAGE":
                n.image = bpy.data.images.load(str(img_path), check_existing=True)
                n.image.reload()
        return mat
    mat = bpy.data.materials.new(name=ten)
    mat.use_nodes = True
    nt = mat.node_tree
    nodes, links = nt.nodes, nt.links
    nodes.clear()
    out = nodes.new("ShaderNodeOutputMaterial")
    bsdf = nodes.new("ShaderNodeBsdfPrincipled")
    bsdf.inputs["Roughness"].default_value = roughness
    if "Specular IOR Level" in bsdf.inputs:
        bsdf.inputs["Specular IOR Level"].default_value = 0.20
    tex = nodes.new("ShaderNodeTexImage")
    tex.image = bpy.data.images.load(str(img_path), check_existing=True)
    tex.image.colorspace_settings.name = "sRGB"
    links.new(tex.outputs["Color"], bsdf.inputs["Base Color"])
    links.new(bsdf.outputs["BSDF"], out.inputs["Surface"])
    return mat


def _tao_mat_don(ten: str, hex_color: str, roughness: float = 0.55):
    import bpy

    if ten in bpy.data.materials:
        return bpy.data.materials[ten]
    mat = bpy.data.materials.new(name=ten)
    mat.use_nodes = True
    bsdf = mat.node_tree.nodes.get("Principled BSDF")
    if bsdf:
        bsdf.inputs["Base Color"].default_value = _hex_to_linear(hex_color)
        bsdf.inputs["Roughness"].default_value = roughness
        if "Specular IOR Level" in bsdf.inputs:
            bsdf.inputs["Specular IOR Level"].default_value = 0.20
    return mat


def _gan_xuong(obj, arm, bone_name: str) -> None:
    from mathutils import Matrix

    pb = arm.pose.bones[bone_name]
    obj.parent = arm
    obj.parent_type = "BONE"
    obj.parent_bone = bone_name
    obj.matrix_parent_inverse = (arm.matrix_world @ pb.matrix @ Matrix.Translation((0.0, pb.length, 0.0))).inverted()


def _thay_mat_dau_gneef(arm, expression: str = "binh_thuong") -> None:
    """Dán thẳng 11 biểu cảm @Gneef lên UV đầu trên nền da `#FFE0B2` (roughness 0.40, không đổ bóng hộp)."""
    import bpy

    dau_obj = next(o for o in arm.children_recursive if o.type == "MESH" and "dau" in o.name)
    mat = bpy.data.materials.new(name=f"Gneef_HeadFace_{arm.name}")
    mat.use_nodes = True
    nt = mat.node_tree
    nodes, links = nt.nodes, nt.links
    nodes.clear()

    out = nodes.new("ShaderNodeOutputMaterial")
    out.location = (520, 0)

    bsdf = nodes.new("ShaderNodeBsdfPrincipled")
    bsdf.location = (240, 0)
    bsdf.inputs["Roughness"].default_value = 0.40
    if "Specular IOR Level" in bsdf.inputs:
        bsdf.inputs["Specular IOR Level"].default_value = 0.18

    mix = nodes.new("ShaderNodeMix")
    mix.data_type = "RGBA"
    mix.location = (20, 40)
    mix.inputs["A"].default_value = _hex_to_linear("#FFE0B2")

    tex = nodes.new("ShaderNodeTexImage")
    tex.name = "Gneef_FaceTex"
    tex.location = (-260, 40)
    tex.extension = "CLIP"
    tex.image = bpy.data.images.load(str(ensure_face(expression)), check_existing=True)
    tex.image.colorspace_settings.name = "sRGB"

    tc = nodes.new("ShaderNodeTexCoord")
    tc.location = (-660, 40)
    mp = nodes.new("ShaderNodeMapping")
    mp.location = (-460, 40)

    links.new(tc.outputs["UV"], mp.inputs["Vector"])
    links.new(mp.outputs["Vector"], tex.inputs["Vector"])
    links.new(tex.outputs["Alpha"], mix.inputs["Factor"])
    links.new(tex.outputs["Color"], mix.inputs["B"])
    links.new(mix.outputs["Result"], bsdf.inputs["Base Color"])
    links.new(bsdf.outputs["BSDF"], out.inputs["Surface"])

    dau_obj.material_slots[0].link = "OBJECT"
    dau_obj.material_slots[0].material = mat


def _gan_phu_kien_ruoi(arm, col) -> None:
    """Gắn mũ hoodie vàng sau cổ, kính tròn ôm sát mắt, túi đeo chéo đen (trên rig hướng +Y)."""
    import bpy
    from mathutils import Vector

    bpy.context.view_layer.update()
    dau_obj = next(o for o in arm.children_recursive if o.type == "MESH" and "dau" in o.name)
    than_obj = next(o for o in arm.children_recursive if o.type == "MESH" and "than" in o.name)

    def bbox(o):
        pts = [o.matrix_world @ Vector(c) for c in o.bound_box]
        mn = Vector((min(p.x for p in pts), min(p.y for p in pts), min(p.z for p in pts)))
        mx = Vector((max(p.x for p in pts), max(p.y for p in pts), max(p.z for p in pts)))
        return (mn + mx) * 0.5, (mx - mn)

    hc, hs = bbox(dau_obj)
    tc, ts = bbox(than_obj)

    mat_frame = _tao_mat_don("Gneef_RuoiGlassFrame", "#18181B", roughness=0.30)
    mat_bag = _tao_mat_don("Gneef_RuoiBag", "#15181F", roughness=0.58)
    mat_zip = _tao_mat_don("Gneef_RuoiZipSilver", "#D1D5DB", roughness=0.28)
    mat_hood = _tao_mat_don("Gneef_RuoiHoodYellow", "#FACC15", roughness=0.72)

    def _link_clean(o):
        for c in list(o.users_collection):
            c.objects.unlink(o)
        col.objects.link(o)

    # 1. Kính tròn mảnh ôm sát mắt (+Y)
    y_front = hc.y + hs.y * 0.5 + 0.008
    z_eye = hc.z + 0.015
    for sx in (-0.056, 0.056):
        bpy.ops.mesh.primitive_torus_add(
            major_radius=0.042,
            minor_radius=0.0046,
            major_segments=28,
            minor_segments=10,
            location=(hc.x + sx, y_front, z_eye),
            rotation=(math.radians(90), 0.0, 0.0),
        )
        rim = bpy.context.active_object
        rim.name = f"ruoi_glass_{'L' if sx < 0 else 'R'}"
        _link_clean(rim)
        rim.data.materials.append(mat_frame)
        _gan_xuong(rim, arm, "dau")

    bpy.ops.mesh.primitive_cube_add(size=1.0, location=(hc.x, y_front, z_eye + 0.004))
    bridge = bpy.context.active_object
    bridge.name = "ruoi_glass_bridge"
    bridge.scale = (0.032, 0.007, 0.007)
    bpy.ops.object.transform_apply(scale=True)
    _link_clean(bridge)
    bridge.data.materials.append(mat_frame)
    _gan_xuong(bridge, arm, "dau")

    # 2. Mũ hoodie vàng gấp gọn sau cổ (-Y của thân)
    bpy.ops.mesh.primitive_cube_add(size=1.0, location=(tc.x, tc.y - ts.y * 0.48, tc.z + ts.z * 0.44))
    hood = bpy.context.active_object
    hood.name = "ruoi_hood_back"
    hood.scale = (0.36, 0.16, 0.14)
    bpy.ops.object.transform_apply(scale=True)
    mod_h = hood.modifiers.new("Bevel", "BEVEL")
    mod_h.width = 0.035
    mod_h.segments = 3
    _link_clean(hood)
    hood.data.materials.append(mat_hood)
    _gan_xuong(hood, arm, "than")

    # 3. Túi đeo chéo đen (dây chéo ôm ngực + túi nhỏ bên hông)
    bpy.ops.mesh.primitive_cube_add(size=1.0, location=(tc.x, tc.y, tc.z))
    strap = bpy.context.active_object
    strap.name = "ruoi_bag_strap"
    strap.scale = (0.040, ts.y + 0.022, ts.z * 1.03)
    strap.rotation_euler = (0.0, math.radians(-35), 0.0)
    bpy.ops.object.transform_apply(scale=True)
    _link_clean(strap)
    strap.data.materials.append(mat_bag)
    _gan_xuong(strap, arm, "than")

    bpy.ops.mesh.primitive_cube_add(size=1.0, location=(tc.x + ts.x * 0.5 + 0.050, tc.y - 0.02, tc.z - ts.z * 0.32))
    pouch = bpy.context.active_object
    pouch.name = "ruoi_bag_pouch"
    pouch.scale = (0.10, 0.20, 0.20)
    bpy.ops.object.transform_apply(scale=True)
    mod_p = pouch.modifiers.new("Bevel", "BEVEL")
    mod_p.width = 0.016
    mod_p.segments = 2
    _link_clean(pouch)
    pouch.data.materials.append(mat_bag)
    _gan_xuong(pouch, arm, "than")

    bpy.ops.mesh.primitive_cube_add(size=1.0, location=(tc.x + ts.x * 0.5 + 0.102, tc.y - 0.02, tc.z - ts.z * 0.26))
    zip_bar = bpy.context.active_object
    zip_bar.name = "ruoi_bag_zip"
    zip_bar.scale = (0.010, 0.15, 0.012)
    bpy.ops.object.transform_apply(scale=True)
    _link_clean(zip_bar)
    zip_bar.data.materials.append(mat_zip)
    _gan_xuong(zip_bar, arm, "than")


def tao_nhan_vat_gneef(
    char_id: str,
    location: Tuple[float, float, float] = (0.0, 0.0, 0.0),
    rot_z: float = math.pi,
    bieu_cam: str | None = None,
    dang: str = "binh_thuong",
    force_outfit: bool = False,
) -> Dict[str, object]:
    """Nạp và chuẩn hóa nhân vật từ bộ rig kế thừa sang đúng 100% DNA @Gneef (mặc định quay mặt -Y)."""
    import bpy
    from dien_xuat_gneef import CAM_XUC, dat_dang, dien, doi_mat_rig

    info = lay_thong_tin_nhan_vat(char_id)
    expr = bieu_cam or info.get("bieu_cam_mac_dinh", "binh_thuong")
    tpl_col = _RIG_TEMPLATE_MAP.get(char_id, "NV_duong")

    if not RIG_SOURCE_BLEND.exists():
        raise FileNotFoundError(f"Không tìm thấy thư viện rig R6: {RIG_SOURCE_BLEND}")

    outfit = sinh_trang_phuc_nhan_vat(char_id, force=force_outfit)

    with bpy.data.libraries.load(str(RIG_SOURCE_BLEND)) as (src, dst):
        dst.collections = [tpl_col]

    col = dst.collections[0]
    col.name = f"NV_{char_id}"
    bpy.context.scene.collection.children.link(col)
    bpy.context.view_layer.update()

    arm = next(o for o in col.all_objects if o.type == "ARMATURE")
    arm.name = char_id

    # Đổi tên sạch toàn bộ mesh con theo `char_id` (xóa dấu vết tên cũ)
    for o in arm.children_recursive:
        if o.type == "MESH":
            if "than" in o.name:
                o.name = f"{char_id}_than"
            elif "dau" in o.name:
                o.name = f"{char_id}_dau"
            elif "chan_L" in o.name:
                o.name = f"{char_id}_chan_L"
            elif "chan_R" in o.name:
                o.name = f"{char_id}_chan_R"
            elif "tay_L" in o.name:
                o.name = f"{char_id}_tay_L"
            elif "tay_R" in o.name:
                o.name = f"{char_id}_tay_R"
            elif "nen_toc" in o.name:
                o.name = f"{char_id}_nen_toc"
            elif "toc" in o.name:
                o.name = f"{char_id}_toc"

    # 1. Nhuộm màu tóc chuẩn từ cast_index.json
    hair_hex = info["toc"]["mau"]
    mat_toc = _tao_mat_don(f"Gneef_Hair_{char_id}", hair_hex, roughness=0.45)
    for o in arm.children_recursive:
        if o.type == "MESH" and "toc" in o.name:
            for s in o.material_slots:
                s.link = "OBJECT"
                s.material = mat_toc

    # 2. Gắn vật liệu vải 1024x1024 lên thân/tay/chân
    m_tr = _tao_mat_anh(f"Gneef_{char_id}_ThanTruoc", outfit["than_truoc"], roughness=0.72)
    m_sau = _tao_mat_anh(f"Gneef_{char_id}_ThanSau", outfit["than_sau"], roughness=0.72)
    m_ben = _tao_mat_anh(f"Gneef_{char_id}_ThanBen", outfit["than_ben"], roughness=0.72)
    m_tay = _tao_mat_anh(f"Gneef_{char_id}_Tay", outfit["tay_truoc"], roughness=0.70)
    m_chan = _tao_mat_anh(f"Gneef_{char_id}_Chan", outfit["chan_truoc"], roughness=0.68)
    m_day = _tao_mat_anh(f"Gneef_{char_id}_DayGiay", outfit["chan_day"], roughness=0.65)
    m_da = _tao_mat_don("Gneef_Skin", "#FFE0B2", roughness=0.52)
    m_ao_cap = _tao_mat_don(f"Gneef_{char_id}_AoCap", info["mau"]["shirtColor"], roughness=0.70)
    m_qu_cap = _tao_mat_don(f"Gneef_{char_id}_QuCap", info["mau"]["pantsColor"], roughness=0.70)

    for o in arm.children_recursive:
        if o.type != "MESH":
            continue
        if o.name.endswith("_than"):
            for s in o.material_slots:
                mn = s.material.name.split(".")[0] if s.material else ""
                s.link = "OBJECT"
                if mn == "in_than_truoc":
                    s.material = m_tr
                elif mn == "in_than_sau":
                    s.material = m_sau
                elif mn == "in_than_ben":
                    s.material = m_ben
                else:
                    s.material = m_ao_cap
        elif "_tay_" in o.name:
            for s in o.material_slots:
                mn = s.material.name.split(".")[0] if s.material else ""
                s.link = "OBJECT"
                if mn.startswith("in_tay"):
                    s.material = m_tay
                elif mn.startswith("mau_"):
                    s.material = m_da
                else:
                    s.material = m_ao_cap
        elif "_chan_" in o.name:
            for s in o.material_slots:
                mn = s.material.name.split(".")[0] if s.material else ""
                s.link = "OBJECT"
                if mn == "in_chan_day":
                    s.material = m_day
                elif mn.startswith("in_chan"):
                    s.material = m_chan
                else:
                    s.material = m_qu_cap

    # 3. Dán 11 biểu cảm @Gneef lên đầu
    _thay_mat_dau_gneef(arm, expression=expr)

    # 4. Phụ kiện đặc trưng của `ruoi`
    if char_id == "ruoi":
        _gan_phu_kien_ruoi(arm, col)

    # 5. Đặt vị trí, hướng nhìn và dáng diễn xuất tự nhiên
    arm.location = location
    arm.rotation_mode = "XYZ"
    arm.rotation_euler = (0.0, 0.0, rot_z)
    if dang in CAM_XUC:
        dien(arm, dang)
    else:
        dat_dang(arm)
    doi_mat_rig(arm, expr)
    bpy.context.view_layer.update()

    dau_obj = next(o for o in arm.children_recursive if o.type == "MESH" and o.name.endswith("_dau"))
    return {
        "arm": arm,
        "root": arm,
        "head": dau_obj,
        "face": dau_obj,
        "doi_mat": lambda exp: doi_mat_rig(arm, exp),
    }


def kiem_tra_dan_nhan_vat() -> dict:
    """Kiểm tra tính toàn vẹn của 21 nhân vật, 10 kiểu tóc nữ, vật liệu vải và 11 biểu cảm."""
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
    if len(sys.argv) >= 3 and sys.argv[1] == "--gen-outfit":
        sinh_trang_phuc_nhan_vat(sys.argv[2], force=True)
    else:
        res = kiem_tra_dan_nhan_vat()
        sinh_trang_phuc_nhan_vat("ruoi", force=True)
        print(f"OK cast_index.json: {res['so_nhan_vat']} nhan vat, {res['so_toc_nu']} kieu toc nu, {res['so_bieu_cam']} bieu cam @Gneef.")
