# -*- coding: utf-8 -*-
"""Vật liệu thế giới bằng ẢNH PBR THẬT (Poly Haven CC0, tải bằng tai_pbr_polyhaven.py). Chạy trong Blender.
- vl(): 1 lớp ảnh (albedo x AO ảnh x AO khe góc, normal + bump từ displacement, roughness co về khoảng cho trước)
- dat_2_lop(): đất ẩm + thảm lá, trộn theo noise + độ cao lá, lối mòn ít lá
- tre(), tre_kim(): tre xanh chuyển sắc gốc-ngọn, tre vàng ánh kim có phản chiếu môi trường
- mau_suong() + suong(): sương phân lớp sáng-tối theo hướng nhìn, khớp với nền trời
- uv_met(): UV theo mét thật, thớ chạy dọc trục chỉ định (V = dọc thớ)"""
import json, math, random
from pathlib import Path
import bpy
GOC = Path(__file__).resolve().parents[1] / "assets" / "pbr_polyhaven"
BO = json.loads((GOC / "bo.json").read_text(encoding="utf-8"))
NGANG = {"dark_wooden_planks", "bamboo_veneer"}          # ảnh có thớ chạy ngang


def lin(h, g=1.):
    c = [int(h.lstrip("#")[i:i + 2], 16) / 255 for i in (0, 2, 4)]
    return tuple((x / 12.92 if x <= .04045 else ((x + .055) / 1.055) ** 2.4) * g for x in c) + (1.,)


class _N:
    """Trợ thủ dựng node gọn."""
    def __init__(s, nt):
        s.nt = nt

    def __call__(s, kieu, vao=None, **tt):
        n = s.nt.nodes.new(kieu)
        for k, v in tt.items():
            setattr(n, k, v)
        for k, v in (vao or {}).items():
            s.noi(v, n.inputs[k])
        return n

    def noi(s, v, i):
        if isinstance(v, bpy.types.NodeSocket):
            s.nt.links.new(v, i)
        else:
            i.default_value = v

    def toan(s, op, a, b=0., c=None, kep=False):
        n = s("ShaderNodeMath", {0: a, 1: b}, operation=op, use_clamp=kep)
        if c is not None:
            s.noi(c, n.inputs[2])
        return n.outputs[0]

    def mau(s, kieu, f, a, b):
        return s("ShaderNodeMix", {0: f, 6: a, 7: b}, data_type="RGBA", blend_type=kieu).outputs[2]

    def khoang(s, v, a, b, c, d):
        return s("ShaderNodeMapRange", {0: v, 1: a, 2: b, 3: c, 4: d}).outputs[0]

    def dai(s, v, *moc):
        n = s("ShaderNodeValToRGB", {0: v})
        e = n.color_ramp.elements
        while len(e) < len(moc):
            e.new(.5)
        for x, (p, c) in zip(e, moc):
            x.position, x.color = p, c
        return n.outputs[0]


def _moi(ten):
    m = bpy.data.materials.new(ten)
    m.use_nodes = True
    m.node_tree.nodes.clear()
    m["pbr_that"] = True
    return m, _N(m.node_tree)


def _anh(ma, t):
    return bpy.data.images.load(str(GOC / BO[ma]["map"][t]), check_existing=True)


def _bo(N, ma, tile=None, xoay=0.):
    """5 ảnh của một bộ theo UV mét -> dict socket."""
    w, h = tile and (tile, tile * BO[ma]["met"][1] / BO[ma]["met"][0]) or BO[ma]["met"]
    g = xoay + (90 if ma in NGANG else 0)
    mp = N("ShaderNodeMapping", {0: N("ShaderNodeUVMap", uv_map="UVMet").outputs[0], "Rotation": (0, 0, math.radians(g)), "Scale": (1 / w, 1 / h, 1)})
    r = {}
    for t in ("mau", "nor", "nham", "ao", "cao"):
        im = _anh(ma, t)
        im.colorspace_settings.name = "sRGB" if t == "mau" else "Non-Color"
        r[t] = N("ShaderNodeTexImage", {0: mp.outputs[0]}, image=im).outputs[0]
    return r


def _khe(N, mau, suc=.75, xa=.35):
    """AO khe góc: tối dần vào chỗ khuất."""
    ao = N("ShaderNodeAmbientOcclusion", {"Distance": xa}, samples=8).outputs["AO"]
    return N.mau("MULTIPLY", suc, mau, N.dai(ao, (0., (.10, .08, .07, 1)), (.75, (1, 1, 1, 1))))


def _ket(N, mau, nham, spec, nor=None, kim=0.):
    vao = {"Base Color": mau, "Roughness": nham, "Specular IOR Level": spec, "Metallic": kim}
    if nor is not None:
        vao["Normal"] = nor
    b = N("ShaderNodeBsdfPrincipled", vao)
    N("ShaderNodeOutputMaterial", {0: b.outputs[0]})
    return b


def vl(ten, ma, tint="#FFFFFF", gain=1., bao_hoa=1., nham=(.55, .78), spec=.35, nor=1., bump=.5, tile=None, khe=.75):
    if ten in bpy.data.materials:
        return bpy.data.materials[ten]
    m, N = _moi(ten)
    a = _bo(N, ma, tile)
    c = N("ShaderNodeHueSaturation", {"Saturation": bao_hoa, "Color": a["mau"]}).outputs[0]
    c = N.mau("MULTIPLY", 1., c, lin(tint, gain))
    c = N.mau("MULTIPLY", .9, c, a["ao"])
    rd = N("ShaderNodeObjectInfo").outputs["Random"]
    c = N("ShaderNodeHueSaturation", {"Value": N.khoang(rd, 0, 1, .86, 1.12), "Color": c}).outputs[0]
    n = N("ShaderNodeNormalMap", {0: nor, 1: a["nor"]}, uv_map="UVMet").outputs[0]
    n = N("ShaderNodeBump", {"Strength": bump, "Distance": .012, "Height": a["cao"], "Normal": n}).outputs[0]
    _ket(N, _khe(N, c, khe), N.khoang(a["nham"], .3, .95, *nham), spec, n)
    return m


def dat_2_lop(ten, dat, la, tint_dat, tint_la, x_loi=None, rong=.9, phu=.5):
    """dat/la: mã bộ ảnh; tint: (hex, gain). x_loi: tâm lối mòn theo X thế giới. phu: độ phủ lá 0..1."""
    if ten in bpy.data.materials:
        return bpy.data.materials[ten]
    m, N = _moi(ten)
    a, b = _bo(N, dat), _bo(N, la, xoay=37)
    p = N("ShaderNodeNewGeometry").outputs["Position"]
    n1 = N("ShaderNodeTexNoise", {"Vector": p, "Scale": .8, "Detail": 5.}).outputs[0]
    k = N.toan("ADD", n1, N.toan("MULTIPLY", N.toan("SUBTRACT", b["cao"], .5), .45))
    k = N.toan("ADD", k, phu - .5)
    if x_loi is not None:
        x = N("ShaderNodeSeparateXYZ", {0: p}).outputs[0]
        d = N.toan("ABSOLUTE", N.toan("SUBTRACT", x, x_loi))
        k = N.toan("ADD", k, N.khoang(d, rong * .5, rong * 1.8, -.26, .14))
    k = N.khoang(k, .44, .58, 0, 1)
    ca = N.mau("MULTIPLY", 1., N.mau("MULTIPLY", 1., a["mau"], lin(*tint_dat)), a["ao"])
    cb = N.mau("MULTIPLY", 1., N.mau("MULTIPLY", 1., b["mau"], lin(*tint_la)), b["ao"])
    c = N.mau("MIX", k, ca, cb)
    n2 = N("ShaderNodeTexNoise", {"Vector": p, "Scale": .33, "Detail": 2.}).outputs[0]
    c = N("ShaderNodeHueSaturation", {"Value": N.khoang(n2, .3, .7, .72, 1.25), "Color": c}).outputs[0]
    r = N("ShaderNodeMix", {0: k, 2: N.khoang(a["nham"], .3, .95, .42, .74), 3: N.khoang(b["nham"], .3, .95, .60, .86)}).outputs[0]
    h = N("ShaderNodeMix", {0: k, 2: N.toan("MULTIPLY", a["cao"], .7), 3: N.toan("ADD", N.toan("MULTIPLY", b["cao"], .6), .4)}).outputs[0]
    n = N("ShaderNodeNormalMap", {0: 1.1, 1: N.mau("MIX", k, a["nor"], b["nor"])}, uv_map="UVMet").outputs[0]
    n = N("ShaderNodeBump", {"Strength": .7, "Distance": .03, "Height": h, "Normal": n}).outputs[0]
    _ket(N, _khe(N, c, .8, .45), r, .35, n)
    return m


def tre(ten, goc, giua, ngon, cao=9., nham=(.34, .52)):
    """Tre: chuyển sắc theo chiều cao (toạ độ vật), quanh đốt có phấn nhạt + vành sẫm (thuộc tính 'dot')."""
    if ten in bpy.data.materials:
        return bpy.data.materials[ten]
    m, N = _moi(ten)
    a = _bo(N, "bamboo_veneer", .5)
    z = N("ShaderNodeSeparateXYZ", {0: N("ShaderNodeTexCoord").outputs["Object"]}).outputs[2]
    c = N.dai(N.toan("DIVIDE", z, cao), (0., lin(goc)), (.32, lin(giua)), (1., lin(ngon)))
    van = N("ShaderNodeHueSaturation", {"Saturation": .25, "Value": 1.45, "Color": a["mau"]}).outputs[0]
    c = N.mau("MULTIPLY", .85, c, van)
    d = N("ShaderNodeAttribute", attribute_name="dot").outputs["Fac"]
    c = N.mau("MIX", N.toan("MULTIPLY", N.khoang(d, .25, .8, 0, 1), .45), c, lin("#C9D8A8"))
    c = N.mau("MIX", N.toan("MULTIPLY", N.khoang(d, .85, 1., 0, 1), .75), c, lin("#5B5A2C"))
    rd = N("ShaderNodeObjectInfo").outputs["Random"]
    c = N("ShaderNodeHueSaturation", {"Hue": N.khoang(rd, 0, 1, .485, .515), "Value": N.khoang(rd, 0, 1, .72, 1.18), "Color": c}).outputs[0]
    n = N("ShaderNodeBump", {"Strength": .25, "Distance": .004, "Height": a["cao"]}).outputs[0]
    _ket(N, _khe(N, c, .6), N.khoang(a["nham"], .2, .8, *nham), .4, n)
    return m


def tre_kim(ten, goc="#C08C2C", ngon="#FFE08C", cao=6., kim=.90, nham=(.16, .22), phan_chieu=1.0, hdri="bamboo_tunnel_1k.hdr"):
    """Tre vàng ánh kim: Metallic 0.88-0.92, Roughness 0.16-0.22, cộng phản chiếu môi trường từ HDRI thật."""
    if ten in bpy.data.materials:
        return bpy.data.materials[ten]
    m, N = _moi(ten)
    a = _bo(N, "bamboo_veneer", .5)
    tc = N("ShaderNodeTexCoord")
    z = N("ShaderNodeSeparateXYZ", {0: tc.outputs["Object"]}).outputs[2]
    c = N.dai(N.toan("DIVIDE", z, cao), (0., lin(goc)), (.25, lin("#EDBE58")), (1., lin(ngon)))
    d = N("ShaderNodeAttribute", attribute_name="dot").outputs["Fac"]
    c = N.mau("MIX", N.toan("MULTIPLY", N.khoang(d, .8, 1., 0, 1), .7), c, lin("#8A5A1C"))
    r = N.khoang(a["nham"], .2, .8, *nham)
    n = N("ShaderNodeBump", {"Strength": .12, "Distance": .003, "Height": a["cao"]}).outputs[0]
    b = _ket(N, _khe(N, c, .5), r, .5, n, kim)
    env = N("ShaderNodeTexEnvironment", {0: tc.outputs["Reflection"]}, image=bpy.data.images.load(str(GOC / hdri), check_existing=True))
    e = N.mau("MULTIPLY", 1., env.outputs[0], c)
    e = N("ShaderNodeMix", {0: 1., 6: e, 7: (1.6, 1.6, 1.6, 1)}, data_type="RGBA", blend_type="DARKEN").outputs[2]      # chặn cháy sáng
    N.noi(e, b.inputs["Emission Color"])
    b.inputs["Emission Strength"].default_value = phan_chieu
    return m


def la(ten, *mau, nham=.5):
    """Lá: sắc độ đổi theo vị trí + từng cây, sấp ngửa sáng tối khác nhau."""
    if ten in bpy.data.materials:
        return bpy.data.materials[ten]
    m, N = _moi(ten)
    g = N("ShaderNodeNewGeometry")
    n = N("ShaderNodeTexNoise", {"Vector": g.outputs["Position"], "Scale": 2.3, "Detail": 2.}).outputs[0]
    c = N.dai(n, *[(.34 + .32 * i / max(1, len(mau) - 1), lin(x)) for i, x in enumerate(mau)])
    rd = N("ShaderNodeObjectInfo").outputs["Random"]
    c = N("ShaderNodeHueSaturation", {"Value": N.khoang(rd, 0, 1, .8, 1.15), "Color": c}).outputs[0]
    c = N.mau("MULTIPLY", N.toan("MULTIPLY", g.outputs["Backfacing"], .5), c, (.55, .62, .4, 1))
    _ket(N, c, nham, .3)
    return m


# ---------- sương ----------
def mau_suong(ten, moc, soi=(.78, 1.25), tan=(6., 6., .7)):
    """Nhóm node: hướng nhìn -> màu nền. moc = [(độ cao -1..1, hex)]; soi = vệt sáng-tối dọc theo phương ngang."""
    if ten in bpy.data.node_groups:
        return bpy.data.node_groups[ten]
    g = bpy.data.node_groups.new(ten, "ShaderNodeTree")
    g.interface.new_socket("Huong", in_out="INPUT", socket_type="NodeSocketVector")
    g.interface.new_socket("Mau", in_out="OUTPUT", socket_type="NodeSocketColor")
    N = _N(g)
    v = N("ShaderNodeVectorMath", {0: N("NodeGroupInput").outputs[0]}, operation="NORMALIZE").outputs[0]
    z = N("ShaderNodeSeparateXYZ", {0: v}).outputs[2]
    c = N.dai(N.khoang(z, -1, 1, 0, 1), *[((a + 1) / 2, lin(h)) for a, h in moc])
    n = N("ShaderNodeTexNoise", {"Vector": N("ShaderNodeMapping", {0: v, "Scale": tan}).outputs[0], "Scale": 1., "Detail": 3.}).outputs[0]
    k = N.khoang(n, .32, .68, *soi)
    c = N("ShaderNodeHueSaturation", {"Value": k, "Color": c}).outputs[0]
    N("NodeGroupOutput", {0: c})
    return g


def suong(mat, ten, nhom, d0, d1, mx):
    """Bản sao vật liệu, hoà dần vào màu nền theo khoảng cách. nhom = nhóm mau_suong."""
    if ten in bpy.data.materials:
        return bpy.data.materials[ten]
    m = mat.copy()
    m.name = ten
    N = _N(m.node_tree)
    out = next(n for n in m.node_tree.nodes if n.bl_idname == "ShaderNodeOutputMaterial" and n.inputs[0].is_linked)
    src = out.inputs[0].links[0].from_socket
    h = N("ShaderNodeVectorMath", {0: N("ShaderNodeNewGeometry").outputs["Incoming"], "Scale": -1.}, operation="SCALE").outputs[0]
    g = N("ShaderNodeGroup", node_tree=nhom)
    N.noi(h, g.inputs[0])
    f = N.khoang(N("ShaderNodeCameraData").outputs["View Distance"], d0, d1, 0., mx)
    mxs = N("ShaderNodeMixShader", {0: f, 1: src, 2: N("ShaderNodeEmission", {0: g.outputs[0]}).outputs[0]})
    N.noi(mxs.outputs[0], out.inputs[0])
    return m


# ---------- UV mét ----------
def uv_met(o, truc=None, seed=None):
    """UV hộp theo mét thật; V chạy dọc trục thớ (mặc định: cạnh dài nhất). Mỗi vật lệch ngẫu nhiên để không lặp."""
    me = o.data
    if "UVMet" in me.uv_layers:
        return
    if truc is None:
        tr = [max(v.co[i] for v in me.vertices) - min(v.co[i] for v in me.vertices) for i in range(3)]
        truc = tr.index(max(tr))
    rd = random.Random(seed or o.name)
    du, dv = rd.uniform(0, 5), rd.uniform(0, 5)
    lop = me.uv_layers.new(name="UVMet")
    uv = [0.] * (2 * len(me.loops))
    for p in me.polygons:
        a = max(range(3), key=lambda i: abs(p.normal[i]))
        con = [i for i in range(3) if i != a]
        v = truc if truc in con else con[1]
        u = con[0] if con[1] == v else con[1]
        for li in p.loop_indices:
            co = me.vertices[me.loops[li].vertex_index].co
            uv[2 * li], uv[2 * li + 1] = co[u] + du, co[v] + dv
    lop.data.foreach_set("uv", uv)
