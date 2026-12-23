"""Set 3: đầm lầy sương tím + quái vật "Bóng Không Chớp". Dựng procedural, không dùng map hay model ngoài.

Quái quay mặt -Y, đầu ở quanh (0, Y_QUAI, Z_DAU); thân uốn ra sau (+Y). Cầu gỗ chạy dọc x = X_CAU.
"""
from __future__ import annotations

import math
import random

import bmesh
import bpy
from mathutils import Matrix, Vector, noise
from mathutils.bvhtree import BVHTree

import boi_canh as B
import pbr_that as P
import ruoi_gneef as R

V = Vector
Y_QUAI, Z_DAU = 8.0, 1.75
BK = V((2.75, 2.0, 1.75))          # bán kính đầu (ngang ~5.5 m)
X_CAU = 2.3
SUONG_XA, SUONG_GAN = "#283050", "#1A1F36"
SANG_SUONG = 2.6                   # AgX Punchy dìm màu tối: nhân độ sáng để sương đọc đúng tím chàm


# ---------------------------------------------------------------- vật liệu có sương theo khoảng cách
def _suong(m, gan=9.0, xa=34.0, toi_da=0.92):
    """Trộn bề mặt về màu sương theo khoảng cách tới máy (thay sương thể tích)."""
    nt = m.node_tree
    ra = next(n for n in nt.nodes if n.type == "OUTPUT_MATERIAL")
    goc = ra.inputs["Surface"].links[0].from_socket
    cd = nt.nodes.new("ShaderNodeCameraData")
    k = nt.nodes.new("ShaderNodeMapRange")
    k.interpolation_type = "SMOOTHSTEP"
    k.inputs["From Min"].default_value, k.inputs["From Max"].default_value = gan, xa
    k.inputs["To Max"].default_value = toi_da
    e = nt.nodes.new("ShaderNodeEmission")
    e.inputs["Color"].default_value = P.lin(SUONG_XA)
    e.inputs["Strength"].default_value = SANG_SUONG
    mix = nt.nodes.new("ShaderNodeMixShader")
    nt.links.new(cd.outputs["View Distance"], k.inputs["Value"])
    nt.links.new(k.outputs["Result"], mix.inputs[0])
    nt.links.new(goc, mix.inputs[1])
    nt.links.new(e.outputs[0], mix.inputs[2])
    nt.links.new(mix.outputs[0], ra.inputs["Surface"])
    return m


def _nham(ten, hexc, rough, co, sau, phat=0.0, loang=(0.75, 1.15), suong=True):
    """Bề mặt nhám: màu loang + bump hai cỡ hạt theo toạ độ thế giới."""
    if ten in bpy.data.materials:
        return bpy.data.materials[ten]
    m, N = P._moi(ten)
    pos = N("ShaderNodeNewGeometry").outputs["Position"]
    to = N("ShaderNodeTexNoise", {"Vector": pos, "Scale": co, "Detail": 5.0}).outputs[0]
    hat = N("ShaderNodeTexVoronoi", {"Vector": pos, "Scale": co * 3.5}).outputs[0]
    k = N.khoang(to, 0.3, 0.7, *loang)
    c = N.mau("MULTIPLY", 1.0, P.lin(hexc), N("ShaderNodeCombineColor", {0: k, 1: k, 2: k}).outputs[0])
    n = N("ShaderNodeBump", {"Strength": 0.8, "Distance": sau, "Height": hat}).outputs[0]
    n = N("ShaderNodeBump", {"Strength": 0.6, "Distance": sau * 2.5, "Height": to, "Normal": n}).outputs[0]
    b = P._ket(N, c, rough, 0.25, n)
    if phat:
        b.inputs["Emission Color"].default_value = P.lin(hexc)
        b.inputs["Emission Strength"].default_value = phat
    return _suong(m) if suong else m


def _sang(ten, hexc, manh, suong=True):
    if ten in bpy.data.materials:
        return bpy.data.materials[ten]
    m = B.phat(ten, hexc, manh)
    return _suong(m, 14.0, 45.0, 0.7) if suong else m


# ---------------------------------------------------------------- nền trời, nước, cầu, lau, cây
def _troi():
    w = bpy.data.worlds.new("troi_dam")
    bpy.context.scene.world = w
    w.use_nodes = True
    nt = w.node_tree
    nt.nodes.clear()
    tc = nt.nodes.new("ShaderNodeTexCoord")
    z = nt.nodes.new("ShaderNodeSeparateXYZ")
    k = nt.nodes.new("ShaderNodeMapRange")
    k.inputs["From Min"].default_value, k.inputs["From Max"].default_value = 0.02, 0.55
    mix = nt.nodes.new("ShaderNodeMix")
    mix.data_type = "RGBA"
    mix.inputs[6].default_value, mix.inputs[7].default_value = P.lin(SUONG_XA), P.lin(SUONG_GAN)
    bg = nt.nodes.new("ShaderNodeBackground")
    bg.inputs["Strength"].default_value = SANG_SUONG
    ra = nt.nodes.new("ShaderNodeOutputWorld")
    nt.links.new(tc.outputs["Generated"], z.inputs[0])
    nt.links.new(z.outputs[2], k.inputs["Value"])
    nt.links.new(k.outputs["Result"], mix.inputs[0])
    nt.links.new(mix.outputs[2], bg.inputs["Color"])
    nt.links.new(bg.outputs[0], ra.inputs["Surface"])


def _nuoc(col):
    m, N = P._moi("Nuoc_Den")
    pos = N("ShaderNodeNewGeometry").outputs["Position"]
    song = N("ShaderNodeTexNoise", {"Vector": pos, "Scale": 1.8, "Detail": 2.0}).outputs[0]
    gon = N("ShaderNodeTexNoise", {"Vector": pos, "Scale": 18.0, "Detail": 2.0}).outputs[0]
    n = N("ShaderNodeBump", {"Strength": 0.35, "Distance": 0.05, "Height": song}).outputs[0]
    n = N("ShaderNodeBump", {"Strength": 0.5, "Distance": 0.008, "Height": gon, "Normal": n}).outputs[0]
    P._ket(N, P.lin("#080D16"), 0.10, 0.9, n)
    _suong(m, 14.0, 55.0, 0.95)
    B.khoi("mat_nuoc", (0, 20, -0.05), (120, 100, 0.10), m, col, 0.0)
    pr = bpy.data.lightprobes.new("guong_nuoc", "PLANE")
    o = bpy.data.objects.new("guong_nuoc", pr)
    col.objects.link(o)
    o.location, o.scale = (0, 12, 0.012), (30, 30, 1)


def _cau(col):
    rd = random.Random(11)
    go = [_suong(B.go(f"Cau_Muc_{i}", h, (0.75, 0.9), 0.6)) for i, h in enumerate(("#4A3A30", "#362C28", "#544436"))]
    y = -12.0
    while y < -0.8:
        w = rd.uniform(0.26, 0.36)
        dai = rd.uniform(1.45, 1.7)
        q = Matrix.Rotation(math.radians(rd.uniform(-3, 3)), 4, "Z") @ Matrix.Rotation(math.radians(rd.uniform(-2.5, 2.5)), 4, "Y")
        B.khoi("van_cau", (X_CAU + rd.uniform(-0.05, 0.05), y, 0.30 + rd.uniform(-0.015, 0.015)), (dai, w - 0.04, 0.07), go[rd.randrange(3)], col, 0.012, truc=0, xoay=q)
        y += w
    for sx in (-1, 1):
        B.khoi("dam_cau", (X_CAU + sx * 0.60, -6.4, 0.22), (0.10, 11.2, 0.10), go[1], col, 0.01, truc=1)
        for k in range(8):
            cao = rd.uniform(0.55, 0.95)
            B.khoi("coc_cau", (X_CAU + sx * 0.80, -11.4 + k * 1.5, cao / 2 - 0.1), (0.14, 0.14, cao + 0.2), go[1], col, 0.03, truc=2,
                   xoay=Matrix.Rotation(math.radians(rd.uniform(-6, 6)), 4, "Y"))


def _lau(col, tam, so, seed, cao=(0.6, 1.5)):
    rd = random.Random(seed)
    la = _nham("Lau_Toi", "#233028", 0.8, 6.0, 0.004)
    bong = _nham("Lau_Bong", "#4A2E20", 0.9, 20.0, 0.004)
    for i in range(so):
        g = V((tam[0] + rd.uniform(-0.35, 0.35), tam[1] + rd.uniform(-0.35, 0.35), -0.05))
        h = rd.uniform(*cao)
        d = V((rd.uniform(-0.28, 0.28), rd.uniform(-0.2, 0.2), 0))
        duong = [g + V((0, 0, h * t)) + d * t * t for t in (0, 0.35, 0.7, 1.0)]
        R.ong("lau", duong, lambda t: 0.018 * (1 - t) + 0.002, la, col, 4)
        if i % 4 == 0:
            R.ong("bong_lau", [duong[-1] + V((0, 0, z)) for z in (-0.02, 0.02, 0.14, 0.18)], lambda t: 0.012 + 0.024 * math.sin(math.pi * t), bong, col, 8)


def _nhanh(col, mat, goc, huong, dai, day, bac, rd, canh=6, gai=False):
    """Cành gãy khúc, chia nhánh đệ quy."""
    huong = huong.normalized()
    lech = V((rd.uniform(-1, 1), rd.uniform(-0.6, 0.6), rd.uniform(-0.3, 0.8))) * 0.28
    giua = goc + (huong + lech).normalized() * dai * 0.5
    ngon = giua + (huong - lech * 0.5 + V((0, 0, 0.15))).normalized() * dai * 0.5
    R.ong("canh", [goc, giua, ngon], lambda t: day * (1 - (0.75 if gai else 0.55) * t), mat, col, canh)
    if bac <= 0:
        return
    for k in range(3 if gai else 2):
        tu = giua if k == 0 else ngon
        h = huong + V((rd.uniform(-1, 1), rd.uniform(-0.5, 0.5), rd.uniform(-0.1, 0.9)))
        _nhanh(col, mat, tu, h, dai * rd.uniform(0.55, 0.75), day * 0.55, bac - 1, rd, canh, gai)


def _cay_kho(col):
    mat = _nham("Cay_Kho", "#14111C", 0.95, 4.0, 0.02)
    rd = random.Random(23)
    cho = [(-9, 17), (-5.5, 24), (-13, 27), (6.5, 25), (10, 19), (13, 30), (-2.5, 31), (3, 34), (-8, 36), (9.5, 38), (-16, 15), (16, 22), (-7.5, 11), (8.5, 3)]
    for x, y in cho:
        h = rd.uniform(3.5, 6.0)
        g = V((x, y, -0.2))
        d = V((rd.uniform(-0.12, 0.12), 0, 1)).normalized()
        R.ong("than_cay", [g + d * h * t for t in (0, 0.3, 0.65, 1.0)], lambda t: 0.30 * (1 - 0.6 * t), mat, col, 8)
        for t in (0.55, 0.8, 1.0):
            _nhanh(col, mat, g + d * h * t, V((rd.choice((-1, 1)) * rd.uniform(0.5, 1), rd.uniform(-0.3, 0.3), rd.uniform(0.2, 0.9))), h * 0.34, 0.09, 1, rd, 5)


def _dom_dom(col):
    rd = random.Random(31)
    mat = _sang("Dom_Dom", "#FFE57A", 7.0, False)
    bm = bmesh.new()
    bmesh.ops.create_icosphere(bm, subdivisions=2, radius=1.0)
    me = bpy.data.meshes.new("dom_dom")
    bm.to_mesh(me)
    bm.free()
    me.materials.append(mat)
    for i in range(60):
        o = bpy.data.objects.new(f"dom_{i}", me)
        col.objects.link(o)
        y = rd.uniform(-7.0, 5.5) if i < 44 else rd.uniform(9.0, 20.0)
        rong = 1.6 + (y + 8) * 0.30
        x = rd.uniform(-rong, rong) + 0.8
        o.location = (x, y, rd.uniform(0.35, 3.6))
        o.scale = (rd.uniform(0.012, 0.026),) * 3
        o.visible_shadow = False


# ---------------------------------------------------------------- Bóng Không Chớp
def _khoi_da(col, ten, tam, bk, mat, sub=5, lon=0.10, seed=0):
    """Khối đá: cầu chia nhỏ, kéo theo bk, đắp nhiễu cho gồ ghề."""
    bm = bmesh.new()
    bmesh.ops.create_icosphere(bm, subdivisions=sub, radius=1.0)
    for v in bm.verts:
        d = v.co.normalized()
        k = 1 + lon * noise.noise(d * 2.3 + V((seed, 0, 0))) + lon * 0.45 * noise.noise(d * 6.0 + V((0, seed, 0)))
        s = V([math.copysign(abs(c) ** 0.82, c) for c in d])           # vuông vai hơn cầu
        v.co = V((s.x * bk.x, s.y * bk.y, s.z * bk.z)) * k + V(tam)
    o = R._obj(ten, bm, [mat], col, goc_sac=38)
    return o


def _bvh(o):
    return BVHTree.FromPolygons([v.co.copy() for v in o.data.vertices], [tuple(p.vertices) for p in o.data.polygons])


def _mat_truoc(bvh, x, z, nho=0.0):
    """Điểm trên mặt trước đầu tại (x, z), nhô ra `nho` mét."""
    hit = bvh.ray_cast(V((x, Y_QUAI - 10, z)), V((0, 1, 0)))[0]
    y = hit.y if hit else Y_QUAI
    return V((x, y - nho, z))


def _vay(col, goc, len_, cao, day, mat, huong=V((0, 0.35, 1))):
    """Vây gai: chóp dẹt ngả ra sau."""
    h = V(huong).normalized()
    doc = V((0, 1, 0))
    day_ = [V(goc) + V((-day, 0, 0)), V(goc) + doc * len_ / 2, V(goc) + V((day, 0, 0)), V(goc) - doc * len_ / 2]
    bm = bmesh.new()
    a = [bm.verts.new(p) for p in day_]
    d = bm.verts.new(V(goc) + h * cao)
    for i in range(4):
        bm.faces.new((a[i], a[(i + 1) % 4], d))
    bm.faces.new(a[::-1])
    R._obj("vay", bm, [mat], col, smooth=False).visible_shadow = False


def quai_vat(col, trang_thai_mat="nghi"):
    """Bóng Không Chớp. trang_thai_mat = "nghi" (mắt trắng lạnh trừng trừng) | "san_moi" (vàng cam, ngươi dọc).
    Mắt KHÔNG có mí: không bao giờ nhắm. Trả về dict {"mat": tâm hai mắt}."""
    da = _nham("Da_Quai", "#B8C4D0", 0.92, 1.6, 0.035, loang=(0.62, 1.18))
    da_toi = _nham("Da_Quai_Toi", "#6E7A8C", 0.95, 2.4, 0.03)
    gai = _sang("Gai_Cyan", "#2EE8FF", 6.0)
    gan = _sang("Gan_Cyan", "#2EE8FF", 3.0)
    C = V((0, Y_QUAI, Z_DAU))
    dau = _khoi_da(col, "quai_dau", C, BK, da, 6, 0.09, 3)
    bvh = _bvh(dau)
    _khoi_da(col, "quai_nguc", C + V((0, 0.55, -1.55)), V((2.05, 1.55, 1.25)), da, 5, 0.12, 8)
    _khoi_da(col, "quai_ham", C + V((0, -0.35, -1.02)), V((2.25, 1.55, 0.55)), da_toi, 5, 0.08, 5)

    # thân uốn khúc ra sau, nửa chìm; vây gai dọc sống lưng
    duong = [(0.0, Y_QUAI + 1.2, 1.55, 1.75), (-0.2, Y_QUAI + 3.2, 0.95, 1.55), (-0.3, Y_QUAI + 5.0, 0.55, 1.45), (0.2, Y_QUAI + 6.8, 0.75, 1.35),
             (0.9, Y_QUAI + 8.4, 0.35, 1.15), (1.3, Y_QUAI + 10.0, 0.45, 0.90), (1.2, Y_QUAI + 11.6, 0.05, 0.60)]
    than = [_bvh(_khoi_da(col, f"quai_than_{i}", V((x, y, z)), V((r * 1.05, 1.35, r)), da, 4, 0.12, 12 + i)) for i, (x, y, z, r) in enumerate(duong)]
    song = [(0.0, Y_QUAI - 0.2, Z_DAU + BK.z * 0.99), (0.0, Y_QUAI + 1.0, Z_DAU + 1.58)] + [(x, y, z + r * 0.98) for x, y, z, r in duong]
    song.insert(2, (0.0, Y_QUAI + 1.6, 3.15))
    diem = []
    for a, b in zip(song, song[1:]):
        n = max(1, int((V(b) - V(a)).length / 0.55))
        diem += [V(a).lerp(V(b), i / n) for i in range(n)]
    for i, p in enumerate(diem):
        u = i / len(diem)
        cao = (0.45 + 0.65 * math.sin(math.pi * min(1.0, u * 1.25 + 0.08))) * (1.0 if i % 2 == 0 else 0.62)
        _vay(col, p - V((0, 0, 0.10)), 0.42, cao, 0.085, gai)
    for s in (-1, 1):                                       # gân sáng chạy dọc sườn
        for i, (x, y, z, r) in enumerate(duong):            # nét gân ngắn ôm sát mặt đá từng đốt
            pts = []
            for k in range(9):
                yy = y - 0.75 + 1.5 * k / 8
                zz = z + r * (0.10 + 0.14 * math.sin(k * 0.55 + i * 1.7))
                hit = than[i].ray_cast(V((x + s * 6, yy, zz)), V((-s, 0, 0)))[0]
                if hit:
                    pts.append(hit + V((s * 0.015, 0, 0)))
            if len(pts) > 2:
                R.ong("gan_suon", pts, lambda t: 0.004 + 0.022 * math.sin(math.pi * t), gan, col, 6)

    # sừng: hai cụm nhánh cây khô gai góc trên đỉnh đầu
    sung = _nham("Sung", "#5A5058", 0.9, 5.0, 0.02)
    rd = random.Random(41)
    for s in (-1, 1):
        g = V((s * 1.35, Y_QUAI - 0.15, Z_DAU + 1.28))
        for h, dai, day in (((s * 0.55, -0.1, 1.0), 1.5, 0.27), ((s * 1.1, 0.1, 0.55), 1.15, 0.19), ((s * 0.05, 0.3, 1.0), 0.95, 0.16)):
            _nhanh(col, sung, g, V(h), dai, day, 2, rd, 7, True)

    # mắt: hốc tối, tròng phát sáng, con ngươi đứng im
    san = trang_thai_mat == "san_moi"
    trong = _sang("Mat_San" if san else "Mat_Nghi", "#FFB800" if san else "#A8D8EA", 12.0 if san else 1.8, False)
    den = B.nhua("Nguoi_Mat", "#020203", 0.25, 0.1)
    vien = _nham("Hoc_Mat", "#323A4A", 0.95, 4.0, 0.02)
    tam_mat = []
    for s in (-1, 1):
        p = _mat_truoc(bvh, s * 1.12, Z_DAU + 0.42, 0.02)
        _khoi_da(col, "quai_hoc", p + V((0, 0.10, 0)), V((0.70, 0.22, 0.58)), vien, 4, 0.05, 50 + s)
        _khoi_da(col, "quai_mat", p + V((0, -0.06, 0)), V((0.53, 0.20, 0.45)), trong, 4, 0.0)
        ng = V((0.055, 0.05, 0.36)) if san else V((0.15, 0.05, 0.16))
        _khoi_da(col, "quai_nguoi", p + V((-s * 0.03, -0.262, 0)), ng, den, 3, 0.0)
        # gờ mày đá đè lên trên mắt (không che tròng)
        R.ong("go_may", [_mat_truoc(bvh, s * x, Z_DAU + z, 0.10) for x, z in ((0.35, 0.93), (0.85, 1.11), (1.45, 1.08), (2.0, 0.80))],
              lambda t: 0.09 + 0.09 * math.sin(math.pi * t), da_toi, col, 10)
        tam_mat.append(p)

    # miệng ngang khổng lồ khép hờ, môi đỏ thẫm
    do = _nham("Mieng_Do", "#6E141C", 0.55, 5.0, 0.015, phat=0.55)
    hong = B.nhua("Mieng_Toi", "#08020A", 0.9, 0.0)

    def vong(dz, nho, nuot=1.0, n=40):
        ra = []
        for i in range(n + 1):
            u = -1 + 2 * i / n
            x = u * 2.15 * nuot
            z = Z_DAU - 0.52 + 0.22 * u ** 2 + dz * (1 - u ** 4)
            ra.append(_mat_truoc(bvh, x, z, nho))
        return ra

    for k in range(5):
        R.ong("mieng_trong", vong(-0.13 + 0.065 * k, 0.015), 0.055, hong, col, 6)
    R.ong("moi_tren", vong(0.19, 0.09), lambda t: 0.03 + 0.085 * math.sin(math.pi * t), do, col, 10)
    R.ong("moi_duoi", vong(-0.19, 0.08), lambda t: 0.03 + 0.10 * math.sin(math.pi * t), do, col, 10)
    nanh = _nham("Nanh", "#C9C2B4", 0.6, 9.0, 0.006)
    for i, p in enumerate(vong(0.11, 0.09, 0.86, 10)):
        cao = 0.26 if i % 2 == 0 else 0.15
        R.ong("nanh", [p, p + V((0, -0.015, -cao))], lambda t: 0.055 * (1 - t) + 0.004, nanh, col, 6)

    # đường gân rãnh phát sáng trên má
    for s in (-1, 1):
        for duong_ in (((1.62, 0.20), (1.92, -0.02), (1.98, -0.30), (2.30, -0.52)), ((1.92, -0.02), (2.25, 0.02), (2.48, 0.22)),
                       ((0.42, 0.70), (0.30, 1.02), (0.40, 1.30)), ((1.98, -0.30), (2.02, -0.66), (1.85, -0.92))):
            pts = []
            for (xa, za), (xb, zb) in zip(duong_, duong_[1:]):
                pts += [_mat_truoc(bvh, s * (xa + (xb - xa) * i / 6), Z_DAU + za + (zb - za) * i / 6, 0.015) for i in range(6)]
            R.ong("gan_ma", pts, lambda t: 0.030 * (1 - 0.7 * t) + 0.006, gan, col, 6)
    return {"mat": tam_mat}


def dam_lay(trang_thai_mat="nghi"):
    """Dựng cả Set 3. Trả về dict {"col", "cau": vật cầu + lau tiền cảnh, "quai"}."""
    col = B.col_cua("DAM")
    _troi()
    _nuoc(col)
    truoc = set(col.objects)
    _cau(col)
    for i, (x, y, n) in enumerate(((0.9, -7.6, 26), (3.9, -6.6, 34), (0.7, -4.4, 30), (4.0, -3.2, 26), (0.9, -1.4, 22), (3.8, -0.4, 30))):
        _lau(col, (x, y), n, 100 + i)
    cau = [o for o in col.objects if o not in truoc]
    for i, (x, y, n) in enumerate(((-6.0, 4.0, 40), (7.0, 9.0, 40), (-8.5, 9.5, 30), (6.2, 16.0, 30), (-4.5, 0.5, 22))):
        _lau(col, (x, y), n, 200 + i, (0.8, 1.8))
    _cay_kho(col)
    _dom_dom(col)
    quai = quai_vat(col, trang_thai_mat)
    B.den("trang", "SUN", (-6, -6, 9), (0, 6, 1), B.mau_tuyen("#A9BCE8"), 4.2, 3.0, True).data.specular_factor = 0.15
    B.den("cau_sang", "AREA", (0.4, -6.0, 3.6), (2.6, -4.5, 0.3), B.mau_tuyen("#B8A8F0"), 320, 2.5).data.specular_factor = 0.3
    B.den("vien", "SUN", (5, 20, 7), (0, 8, 1), B.mau_tuyen("#8E7AE0"), 3.6, 4.0).data.specular_factor = 0.03
    B.den("hat_cyan", "AREA", (0, 3.0, 0.25), (0, 8, 2.2), B.mau_tuyen("#2EE8FF"), 130, 3.0)
    for s in (-1, 1):
        B.den("lung_cyan", "POINT", (s * 2.2, 13.0, 2.6), (0, 13, 0), B.mau_tuyen("#2EE8FF"), 90, 0.5)
    return {"col": col, "cau": cau, "quai": quai}
