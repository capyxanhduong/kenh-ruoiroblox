"""Bước 2: bối cảnh 1 (phòng ban ngày ấm) và bối cảnh 2 (phòng ngủ ban đêm có Mẹ ngủ).

Gỗ: ảnh PBR bamboo_veneer nhuộm màu. Vải: hessian_230 (`ruoi_gneef.vai`). Vữa: nhiễu + bump.
Máy nhìn theo +Y, tường sau ở +Y. Mọi khối đều bo cạnh.
"""
from __future__ import annotations

import math
import random

import bmesh
import bpy
import numpy as np
from mathutils import Matrix, Vector

import pbr_that as P
import ruoi_gneef as R
import so_nguc_gneef as S
import toc_ruoi as T

V = Vector
hop, ong, nhua = R.hop, R.ong, R.nhua


# ---------------------------------------------------------------- vật liệu
def go(ten, hexc, nham=(0.42, 0.52), tile=0.9):
    """Gỗ PBR: vân + pháp tuyến từ ảnh thật, màu trung bình đúng bằng hexc."""
    if ten in bpy.data.materials:
        return bpy.data.materials[ten]
    m, N = P._moi(ten)
    a = P._bo(N, "bamboo_veneer", tile)
    im = P._anh("bamboo_veneer", "mau")
    px = np.empty(len(im.pixels), dtype=np.float32)
    im.pixels.foreach_get(px)
    tb = float(np.mean((px.reshape(-1, 4)[:, :3] ** 2.2) @ np.array([0.2126, 0.7152, 0.0722], dtype=np.float32)))
    he = N.toan("DIVIDE", N("ShaderNodeRGBToBW", {0: a["mau"]}).outputs[0], tb)
    he = N.toan("MAXIMUM", N.toan("MULTIPLY_ADD", N.toan("SUBTRACT", he, 1.0), 2.2, 1.0), 0.45)      # tăng tương phản vân
    rd = N("ShaderNodeObjectInfo").outputs["Random"]
    he = N.toan("MULTIPLY", he, N.khoang(rd, 0, 1, 0.80, 1.18))                                      # mỗi thanh một sắc độ
    c = N.mau("MULTIPLY", 1.0, P.lin(hexc), N("ShaderNodeCombineColor", {0: he, 1: he, 2: he}).outputs[0])
    n = N("ShaderNodeNormalMap", {0: 0.8, 1: a["nor"]}, uv_map="UVMet").outputs[0]
    n = N("ShaderNodeBump", {"Strength": 0.35, "Distance": 0.004, "Height": a["cao"], "Normal": n}).outputs[0]
    P._ket(N, c, N.khoang(a["nham"], 0.2, 0.8, *nham), 0.35, n)
    return m


def vua(ten, hexc, rough=0.85):
    """Vữa sơn: loang nhẹ + hạt nhỏ nổi."""
    if ten in bpy.data.materials:
        return bpy.data.materials[ten]
    m, N = P._moi(ten)
    pos = N("ShaderNodeNewGeometry").outputs["Position"]
    loang = N("ShaderNodeTexNoise", {"Vector": pos, "Scale": 1.3, "Detail": 4.0}).outputs[0]
    hat = N("ShaderNodeTexNoise", {"Vector": pos, "Scale": 55.0, "Detail": 3.0}).outputs[0]
    k = N.khoang(loang, 0.3, 0.7, 0.93, 1.05)
    c = N.mau("MULTIPLY", 1.0, P.lin(hexc), N("ShaderNodeCombineColor", {0: k, 1: k, 2: k}).outputs[0])
    n = N("ShaderNodeBump", {"Strength": 0.5, "Distance": 0.006, "Height": hat}).outputs[0]
    P._ket(N, c, rough, 0.2, n)
    return m


def vai(ten, hexc, tile=0.17):
    return R.vai(ten, [(-100, hexc, True), (-99, hexc, True)], tile)


def phat(ten, hexc, manh):
    return S._phat(ten, hexc, manh)


def kinh_trong(ten, alpha=0.08):
    if ten in bpy.data.materials:
        return bpy.data.materials[ten]
    m = nhua(ten, "#DDF0FF", 0.04, 0.9)
    m.surface_render_method = "BLENDED"
    m.node_tree.nodes["Principled BSDF"].inputs["Alpha"].default_value = alpha
    return m


# ---------------------------------------------------------------- khối
def col_cua(ten):
    c = bpy.data.collections.new(ten)
    bpy.context.scene.collection.children.link(c)
    return c


def khoi(ten, tam, kt, mat, col, bevel=0.008, truc=None, xoay=None):
    o = hop(ten, tam, kt, mat, col, bevel, xoay=xoay)
    if mat.get("pbr_that"):
        P.uv_met(o, truc=truc)
    return o


def lang_tru(ten, da_giac, y0, y1, mat, col, bevel=0.0):
    """Đa giác trong mặt XZ, đùn theo Y."""
    bm = bmesh.new()
    a = [bm.verts.new((x, y0, z)) for x, z in da_giac]
    b = [bm.verts.new((x, y1, z)) for x, z in da_giac]
    n = len(a)
    bm.faces.new(a)
    bm.faces.new(b[::-1])
    for i in range(n):
        bm.faces.new((a[i], a[(i + 1) % n], b[(i + 1) % n], b[i]))
    if bevel:
        bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
        bmesh.ops.bevel(bm, geom=list(bm.edges), offset=bevel, segments=2, profile=0.5, affect="EDGES")
    o = R._obj(ten, bm, [mat], col, smooth=bool(bevel))
    if mat.get("pbr_that"):
        P.uv_met(o)
    return o


def mem(o, muc=2):
    md = o.modifiers.new("mem", "SUBSURF")
    md.levels = md.render_levels = muc
    for p in o.data.polygons:
        p.use_smooth = True
    for e in o.data.edges:
        e.use_edge_sharp = False
    return o


def dat(ds, M):
    """Đưa cả nhóm vật (dựng ở gốc) tới vị trí M."""
    bpy.context.view_layer.update()
    for o in ds:
        o.matrix_world = M @ o.matrix_world
    bpy.context.view_layer.update()


# ---------------------------------------------------------------- phòng
def san_van(col, rong, sau, mat, nen, seed=3):
    rd = random.Random(seed)
    khoi("san_nen", (0, 0, -0.03), (rong, sau, 0.04), nen, col, 0.0)
    w, khe = 0.17, 0.004
    n = int(rong / w) + 1
    for i in range(n):
        x = -rong / 2 + w * (i + 0.5)
        y = -sau / 2 - rd.uniform(0, 0.9)
        while y < sau / 2:
            L = rd.uniform(0.8, 1.7)
            a, b = max(y, -sau / 2), min(y + L, sau / 2)
            if b - a > 0.03:
                khoi(f"van_{i}_{y:.2f}", (x, (a + b) / 2, -0.012), (w - khe, b - a - khe, 0.024), mat, col, 0.004, truc=1)
            y += L


def tuong_co_lo(col, rong, cao, y, lo, mat, day=0.2):
    """Tường sau có lỗ. lo = (tâm x, z đáy, rộng, z chân vòm hoặc đỉnh, vòm?)."""
    cx, z0, w, z1, vom = lo[:5]
    cv = lo[5] if len(lo) > 5 else w / 2
    x0, x1 = cx - w / 2, cx + w / 2
    for ds in ([(-rong / 2, 0), (x0, 0), (x0, cao), (-rong / 2, cao)], [(x1, 0), (rong / 2, 0), (rong / 2, cao), (x1, cao)],
               [(x0, 0), (x1, 0), (x1, z0), (x0, z0)]):
        lang_tru("tuong", ds, y, y + day, mat, col)
    n = 48 if vom else 1
    r = w / 2
    dinh = lambda x: z1 + (cv * math.sqrt(max(0.0, 1.0 - ((x - cx) / r) ** 2)) if vom else 0.0)
    for i in range(n):
        xa, xb = x0 + w * i / n, x0 + w * (i + 1) / n
        lang_tru("tuong_vom", [(xa, dinh(xa)), (xb, dinh(xb)), (xb, cao), (xa, cao)], y, y + day, mat, col)
    return dinh


def phong(col, rong, sau, cao, tuong, chan, lo):
    y = sau / 2
    dinh = tuong_co_lo(col, rong, cao, y, lo, tuong)
    for s in (-1, 1):
        khoi("tuong_ben", (s * (rong / 2 + 0.1), 0, cao / 2), (0.2, sau, cao), tuong, col, 0.0)
        khoi("chan_ben", (s * (rong / 2 - 0.012), 0, 0.07), (0.024, sau, 0.14), chan, col, 0.008)
    khoi("tuong_truoc", (0, -y - 0.1, cao / 2), (rong, 0.2, cao), tuong, col, 0.0)
    khoi("tran", (0, 0, cao + 0.1), (rong, sau, 0.2), tuong, col, 0.0)
    khoi("chan_sau", (0, y - 0.012, 0.07), (rong, 0.024, 0.14), chan, col, 0.008)
    khoi("chan_sau_go", (0, y - 0.018, 0.147), (rong, 0.036, 0.016), chan, col, 0.005)
    return dinh


def khung_cua(col, lo, y, mat, dinh, nan_x, nan_z):
    cx, z0, w, z1, vom = lo[:5]
    x0, x1, r = cx - w / 2, cx + w / 2, w / 2
    cv = lo[5] if len(lo) > 5 else r
    for x in (x0 + 0.035, x1 - 0.035):
        khoi("khung_dung", (x, y + 0.06, (z0 + z1) / 2), (0.075, 0.12, z1 - z0), mat, col, 0.012)
    khoi("be_cua", (cx, y + 0.01, z0 + 0.02), (w + 0.16, 0.24, 0.055), mat, col, 0.014)
    if vom:
        n = 40
        for i in range(n):
            a, b = math.pi * i / n, math.pi * (i + 1) / n
            q = [(cx + (r - d) * math.cos(t), z1 + (cv - d) * math.sin(t)) for d, t in ((0, a), (0, b), (0.075, b), (0.075, a))]
            lang_tru("khung_vom", q, y, y + 0.12, mat, col)
        khoi("nan_chan_vom", (cx, y + 0.075, z1), (w - 0.08, 0.045, 0.045), mat, col, 0.008)
    else:
        khoi("khung_tren", (cx, y + 0.06, z1 - 0.035), (w, 0.12, 0.075), mat, col, 0.012)
    for dx in nan_x:
        top = (dinh(cx + dx) - 0.05) if vom else z1 - 0.05
        khoi("nan_dung", (cx + dx, y + 0.075, (z0 + top) / 2), (0.034, 0.04, top - z0), mat, col, 0.006)
    for z in nan_z:
        khoi("nan_ngang", (cx, y + 0.075, z), (w - 0.08, 0.04, 0.032), mat, col, 0.006)
    g = lang_tru("kinh", [(x0, z0), (x1, z0), (x1, z1)] + [(cx + r * math.cos(t), z1 + cv * math.sin(t)) for t in (math.pi * i / 40 for i in range(1, 40)) if vom]
                 + [(x0, z1)], y + 0.098, y + 0.102, kinh_trong("Kinh_Cua", 0.05), col)
    g.visible_shadow = False


def troi_ngoai(col, lo, y, duoi, tren, manh):
    cx, z0, w, z1 = lo[:4]
    m, N = P._moi("Troi_Ngoai")
    z = N("ShaderNodeSeparateXYZ", {0: N("ShaderNodeNewGeometry").outputs["Position"]}).outputs[2]
    c = N.dai(N.khoang(z, z0, z1 + 0.6, 0, 1), (0.0, P.lin(duoi)), (0.75, P.lin(tren)))
    e = N("ShaderNodeEmission", {0: c, 1: manh})
    N("ShaderNodeOutputMaterial", {0: e.outputs[0]})
    o = lang_tru("troi", [(cx - w, 0.0), (cx + w, 0.0), (cx + w, z1 + 1.4), (cx - w, z1 + 1.4)], y + 0.55, y + 0.56, m, col)
    o.visible_shadow = False


def rem(col, x_ngoai, chieu, y, z_tren, rong, mat, cao_buoc=1.15, nep=1.0):
    """Rèm xếp li, vén sang bên. chieu = +1 nếu rèm nằm bên phải mép ngoài (rèm trái)."""
    nx, nz = 90, 46
    bm = bmesh.new()
    vs = []
    for j in range(nz + 1):
        z = 0.06 + (z_tren - 0.06) * j / nz
        if z > cao_buoc:
            k = (z - cao_buoc) / (z_tren - cao_buoc)
            w = rong * (0.42 + 0.58 * k ** 1.6)
        else:
            w = rong * (0.42 + 0.20 * ((cao_buoc - z) / cao_buoc) ** 0.7)
        sau = (0.045 + 0.030 * (w / rong)) * nep
        vs.append([bm.verts.new((x_ngoai + chieu * w * i / nx, y + sau * math.sin(i / nx * math.tau * 6) + 0.012 * math.sin(i / nx * math.tau * 2.3 + z * 3), z))
                   for i in range(nx + 1)])
    for a, b in zip(vs, vs[1:]):
        for i in range(nx):
            bm.faces.new((a[i], a[i + 1], b[i + 1], b[i]))
    o = R._obj("rem", bm, [mat], col, goc_sac=80)
    P.uv_met(o, truc=2)
    md = o.modifiers.new("day", "SOLIDIFY")
    md.thickness = 0.008
    w = rong * 0.44
    ong("day_buoc", [(x_ngoai + chieu * w * (0.5 - 0.53 * math.cos(t)), y + 0.095 * math.sin(t), cao_buoc) for t in (math.tau * i / 40 for i in range(40))],
        0.020, mat_day(mat), col, 8, kin=True)


def mat_day(mat):
    return nhua("Day_Buoc", "#C9A14A", 0.4, 0.4, kim=0.7)


def thanh_rem(col, x0, x1, y, z):
    den = nhua("Thanh_Den", "#17181B", 0.45, 0.4, kim=0.8)
    ong("thanh", [(x0, y, z), ((x0 + x1) / 2, y, z), (x1, y, z)], 0.018, den, col, 14)
    for x, s in ((x0, -1), (x1, 1)):
        ong("num", [(x + s * d, y, z) for d in (0, 0.02, 0.05, 0.075)], lambda t: 0.018 + 0.022 * math.sin(math.pi * t), den, col, 14)
        khoi("ma_thanh", (x - s * 0.08, y + 0.05, z), (0.025, 0.11, 0.05), den, col, 0.006)
    for i in range(14):
        x = x0 + (x1 - x0) * (i + 0.5) / 14
        if abs(x - (x0 + x1) / 2) < (x1 - x0) * 0.22:
            continue
        ong("khoen", [(x, y + 0.027 * math.cos(t), z + 0.027 * math.sin(t)) for t in (math.tau * k / 20 for k in range(20))], 0.005, den, col, 6, kin=True)


# ---------------------------------------------------------------- nội thất
def ban(col, mat, rong=1.15, sau=0.60, cao=0.70):
    ds = [khoi("mat_ban", (0, 0, cao - 0.025), (rong, sau, 0.05), mat, col, 0.010, truc=0)]
    for sx in (-1, 1):
        for sy in (-1, 1):
            ds.append(khoi("chan_ban", (sx * (rong / 2 - 0.06), sy * (sau / 2 - 0.06), (cao - 0.05) / 2), (0.065, 0.065, cao - 0.05), mat, col, 0.010, truc=2))
    for sy in (-1, 1):
        ds.append(khoi("diem_ban", (0, sy * (sau / 2 - 0.06), cao - 0.10), (rong - 0.18, 0.028, 0.095), mat, col, 0.006, truc=0))
    return ds


def ghe(col, mat, cao=0.525):
    """Ghế tựa, mặt trước quay -Y."""
    ds = [khoi("mat_ghe", (0, 0.015, cao - 0.028), (0.50, 0.44, 0.056), mat, col, 0.012, truc=0)]
    for sx in (-1, 1):
        ds.append(khoi("chan_truoc", (sx * 0.20, -0.16, (cao - 0.056) / 2), (0.055, 0.055, cao - 0.056), mat, col, 0.010, truc=2))
        ds.append(khoi("chan_sau", (sx * 0.20, 0.225, (cao + 0.50) / 2), (0.055, 0.055, cao + 0.50), mat, col, 0.012, truc=2))
    for z, h in ((cao + 0.44, 0.10), (cao + 0.24, 0.06)):
        ds.append(khoi("tua", (0, 0.228, z), (0.36, 0.030, h), mat, col, 0.010, truc=0))
    return ds


def sach_va_coc(col, x, y, z):
    rd = random.Random(5)
    giay = nhua("Giay_Trang", "#EFE9DC", 0.8, 0.1)
    cao = z
    for i, mau in enumerate(("#2F5D8C", "#C4763B", "#4E7A52")):
        h, g = 0.034 + 0.008 * rd.random(), rd.uniform(-9, 9)
        q = Matrix.Rotation(math.radians(g), 4, "Z")
        bia = nhua(f"Bia_{i}", mau, 0.55, 0.25)
        khoi("ruot", (x + 0.006, y, cao + h / 2), (0.205, 0.265, h - 0.010), giay, col, 0.003, xoay=q)
        for dz in (0.004, h - 0.004):
            khoi("bia", (x, y, cao + dz), (0.225, 0.285, 0.008), bia, col, 0.003, xoay=q)
        khoi("gay", ((V((x, y, cao + h / 2)) + q @ V((-0.108, 0, 0)))[:]), (0.012, 0.285, h), bia, col, 0.004, xoay=q)
        cao += h
    cx, cy = x - 0.26, y - 0.10
    thuy = kinh_trong("Coc_ThuyTinh", 0.22)
    bm = bmesh.new()
    bmesh.ops.create_cone(bm, cap_ends=False, segments=32, radius1=0.038, radius2=0.047, depth=0.12, matrix=Matrix.Translation((cx, cy, z + 0.062)))
    R._obj("coc", bm, [thuy], col).visible_shadow = False
    bm = bmesh.new()
    bmesh.ops.create_cone(bm, cap_ends=True, segments=32, radius1=0.035, radius2=0.040, depth=0.065, matrix=Matrix.Translation((cx, cy, z + 0.036)))
    n = R._obj("nuoc", bm, [kinh_trong("Coc_Nuoc", 0.35)], col)
    n.visible_shadow = False
    ong("mieng_coc", [(cx + 0.047 * math.cos(t), cy + 0.047 * math.sin(t), z + 0.122) for t in (math.tau * i / 32 for i in range(32))], 0.0028, nhua("Coc_Mieng", "#E6F4FF", 0.05, 1.0), col, 6, kin=True)


def chu(ten, noi, co, mat, col, vi_tri, rong=None, day=0.0, dam=r"C:\Windows\Fonts\arialbd.ttf"):
    c = bpy.data.curves.new(ten, "FONT")
    c.body, c.size, c.align_x, c.align_y = noi, co, "CENTER", "CENTER"
    c.font = bpy.data.fonts.load(dam, check_existing=True)
    c.extrude = day
    c.materials.append(mat)
    o = bpy.data.objects.new(ten, c)
    col.objects.link(o)
    o.location, o.rotation_euler = vi_tri, (math.radians(90), 0, 0)
    o.visible_shadow = False
    if rong:
        bpy.context.view_layer.update()
        k = min(1.0, rong / o.dimensions.x)
        o.scale = (k, k, 1)
    return o


def lich_ban(col, M):
    """Lịch để bàn '3 THÁNG': đế chữ A, gáy lò xo, mặt giấy trắng ngà, dải đỏ."""
    de = nhua("Lich_De", "#2A2422", 0.55, 0.3)
    giay = nhua("Lich_Giay", "#F7F2E6", 0.85, 0.05, phat=0.06)
    do = nhua("Lich_Do", "#C83232", 0.6, 0.15, phat=0.08)
    muc = nhua("Lich_Muc", "#0E0E10", 0.9, 0.0)
    lo = nhua("Lich_LoXo", "#C9CDD3", 0.25, 0.5, kim=0.95)
    W, H, nghieng = 0.40, 0.29, math.radians(16)
    truoc = Matrix.Rotation(-nghieng, 4, "X")           # đỉnh ngả ra sau
    cao = H * math.cos(nghieng)
    lech = H * math.sin(nghieng)
    mat_truoc = [khoi("de_truoc", (0, 0, H / 2), (W + 0.02, 0.012, H), de, col, 0.004),
                 khoi("giay", (0, -0.009, H / 2 - 0.006), (W - 0.012, 0.005, H - 0.030), giay, col, 0.002),
                 khoi("dai_do", (0, -0.0125, H - 0.064), (W - 0.012, 0.003, 0.070), do, col, 0.001),
                 chu("chu_lon", "3 THÁNG", 0.12, muc, col, (0, -0.0135, 0.146), W * 0.80, 0.0008, r"C:\Windows\Fonts\ariblk.ttf")]
    xam = nhua("Lich_Xam", "#A9A49C", 0.85, 0.05)
    for k in (-1, 0, 1):                                  # 3 ô lịch tháng nhỏ
        cx = k * 0.122
        mat_truoc.append(khoi("o_dau", (cx, -0.0118, 0.083), (0.100, 0.0016, 0.009), xam, col, 0.0))
        for hang in range(4):
            for cot in range(7):
                mat_truoc.append(khoi("o_ngay", (cx - 0.0435 + cot * 0.0145, -0.0118, 0.066 - hang * 0.0135), (0.0095, 0.0016, 0.0085), xam, col, 0.0))
    la_ = nhua("Lich_La", "#3F7D46", 0.8, 0.05)
    for k, (x, z, g) in enumerate(((-0.170, 0.176, 40), (-0.150, 0.189, -10), (0.170, 0.176, -40), (0.150, 0.189, 10), (-0.180, 0.103, -35), (0.180, 0.103, 35))):
        q = Matrix.Rotation(math.radians(g), 4, "Y")
        mat_truoc.append(khoi("tt_la", (x, -0.0118, z), (0.022, 0.0016, 0.009), la_, col, 0.0007, xoay=q))
    for x, z in ((-0.172, 0.190), (-0.160, 0.104), (0.172, 0.190), (0.160, 0.104), (-0.182, 0.119), (0.182, 0.119)):
        mat_truoc.append(khoi("tt_cham", (x, -0.0118, z), (0.008, 0.0016, 0.008), do, col, 0.0030))
    dat(mat_truoc, Matrix.Translation((0, -lech, 0.012)) @ truoc)
    sau = [khoi("de_sau", (0, 0, H / 2), (W + 0.02, 0.012, H), de, col, 0.004)]
    dat(sau, Matrix.Translation((0, lech, 0.012)) @ Matrix.Rotation(nghieng, 4, "X"))
    khac = [khoi("de_day", (0, 0, 0.009), (W + 0.02, 2 * lech + 0.02, 0.018), de, col, 0.005)]
    for i in range(15):
        x = -W / 2 + 0.025 + (W - 0.05) * i / 14
        khac.append(ong(f"loxo_{i}", [(x, 0.017 * math.cos(t), cao + 0.006 + 0.017 * math.sin(t)) for t in (math.tau * k / 18 for k in range(18))], 0.0035, lo, col, 6, kin=True))
    dat(mat_truoc + sau + khac, M)


# ---------------------------------------------------------------- giường, gối, chăn
def giuong(col, mat_go, x0, x1, y, rong):
    cx, L = (x0 + x1) / 2, x1 - x0
    khoi("thanh_giuong", (cx, y, 0.24), (L + 0.08, rong + 0.08, 0.18), mat_go, col, 0.020, truc=0)
    for sx in (x0, x1):
        for sy in (-1, 1):
            khoi("tru", (sx, y + sy * rong / 2, 0.20), (0.11, 0.11, 0.40), mat_go, col, 0.018, truc=2)
    khoi("dau_giuong", (x0 - 0.06, y, 0.62), (0.09, rong + 0.10, 0.78), mat_go, col, 0.030, truc=1)
    khoi("chan_giuong", (x1 + 0.06, y, 0.38), (0.08, rong + 0.10, 0.34), mat_go, col, 0.025, truc=1)
    khoi("dem", (cx, y, 0.43), (L - 0.02, rong - 0.02, 0.22), vai("Dem_Vai", "#C9CCD4", 0.2), col, 0.075)


def goi(col, x, y, z):
    o = khoi("goi", (x, y, z), (0.46, 0.80, 0.19), vai("Goi_Vai", "#D9DCE4", 0.16), col, 0.085)
    mem(o, 2)


# ---------------------------------------------------------------- chữ ngủ
def zzz(col, goc):
    m = phat("Zzz_Phat", "#CFE6FF", 1.2)
    for i, (dx, dz, co) in enumerate(((0.10, 0.34, 0.11), (0.24, 0.50, 0.16), (0.43, 0.71, 0.23))):
        o = chu(f"z{i}", "Z" if i == 2 else "z", co, m, col, (goc.x + dx, goc.y - 0.05, goc.z + dz), day=0.006, dam=r"C:\Windows\Fonts\ariblk.ttf")
        o.rotation_euler = (math.radians(90), math.radians(-9 + 7 * i), 0)


# ---------------------------------------------------------------- hai bối cảnh
def den(ten, loai, vt, nhin, mau, cs, co=1.0, bong=False):
    ld = bpy.data.lights.new(ten, loai)
    ld.color, ld.energy, ld.use_shadow = mau, cs, bong
    if loai == "AREA":
        ld.size = co
    elif loai == "SUN":
        ld.angle = math.radians(co)
    else:
        ld.shadow_soft_size = co
    o = bpy.data.objects.new(ten, ld)
    bpy.context.scene.collection.objects.link(o)
    o.location = vt
    o.rotation_euler = (V(nhin) - V(vt)).to_track_quat("-Z", "Y").to_euler()
    return o


def vet_trang(col, nguon, dich, rong=0.34, cao=0.46, k=0.36):
    """Đèn spot + tấm chắn hình khung cửa 4 ô (máy không thấy) -> vệt trăng vuông vức trên sàn."""
    sp = den("trang_vet", "SPOT", nguon, dich, mau_tuyen("#7EA8FF"), 1100, 0.015, True)
    sp.data.spot_size, sp.data.spot_blend = math.radians(46), 0.1
    q = (dich - nguon).to_track_quat("-Z", "Y").to_matrix().to_4x4()
    M = Matrix.Translation(nguon.lerp(dich, k)) @ q
    R_, W, H, t = 1.6, rong / 2, cao / 2, 0.022 / 2
    for x0, x1, y0, y1 in ((-R_, -W, -R_, R_), (W, R_, -R_, R_), (-W, W, H, R_), (-W, W, -R_, -H), (-t, t, -H, H), (-W, W, -t, t)):
        o = khoi("chan_sang", ((x0 + x1) / 2, (y0 + y1) / 2, 0), (x1 - x0, y1 - y0, 0.004), nhua("Chan_Sang", "#000000", 1.0, 0.0), col, 0.0)
        dat([o], M)
        o.visible_camera = False


def nen_troi(mau, manh):
    w = bpy.data.worlds.new("w")
    bpy.context.scene.world = w
    w.use_nodes = True
    bg = w.node_tree.nodes["Background"]
    bg.inputs["Color"].default_value = mau
    bg.inputs["Strength"].default_value = manh


def mau_tuyen(h):
    return P.lin(h)[:3]


def go_san():
    """Sàn gỗ nâu mật ong, bóng satin."""
    m = go("Go_San", "#A06E45", (0.34, 0.34))
    next(n for n in m.node_tree.nodes if n.type == "BSDF_PRINCIPLED").inputs["Specular IOR Level"].default_value = 0.45
    return m


def chau_cay(col, x, y, cao=1.30, seed=1):
    """Chậu đất nung + cụm lá. cao = chiều cao cả cây."""
    rd = random.Random(seed)
    dat_nung = nhua("Chau_DatNung", "#A85532", 0.85, 0.15)
    la = [nhua("La_Dam", "#2F6B3A", 0.7, 0.2), nhua("La_Sang", "#4E8F45", 0.7, 0.2)]
    h = min(0.38, cao * 0.42)
    r = h * 0.52
    ong("chau", [(x, y, z) for z in (0.0, h * 0.5, h * 0.92, h * 0.93, h)], lambda t: r * (0.72 + 0.28 * min(1, t * 1.15)) + (0.022 if t > 0.7 else 0.0), dat_nung, col, 28)
    ong("dat", [(x, y, h - 0.02), (x, y, h + 0.008)], r * 0.95, nhua("Dat_Trong", "#3A281C", 0.95, 0.05), col, 24)
    n = int(34 + cao * 26)
    for i in range(n):
        u = rd.random() ** 0.8
        goc = rd.uniform(0, math.tau)
        z = h + 0.04 + u * (cao - h - 0.16)
        ban = (0.10 + 0.22 * math.sin(math.pi * min(0.95, u * 0.8 + 0.12))) * min(1.0, cao / 1.1)
        goc_ = V((x, y, h + 0.02 + u * (cao - h) * 0.55))
        ngon = V((x + ban * math.cos(goc), y + ban * math.sin(goc) * 0.6, z))
        giua = goc_.lerp(ngon, 0.55) + V((0, 0, 0.07))
        ong("canh", [goc_, giua, ngon], 0.006, la[0], col, 5)
        d = (ngon - giua).normalized()
        ong("la", [ngon + d * k for k in (-0.03, 0.02, 0.07, 0.12)], lambda t: max(0.003, 0.055 * math.sin(math.pi * min(1, t * 0.9 + 0.05))), la[i % 2], col, 8, dep=0.18)


def sofa(col, y_tam=2.22, rong=1.0):
    """Sofa xanh mòng két tựa cao, tay vịn dày, lưng sát tường sau."""
    truoc = set(col.objects)
    m = vai("Sofa_Teal", "#1E5B63", 0.15)
    g = go("Go_Chan_Sofa", "#6B4526", (0.4, 0.5), 0.5)
    khoi("sofa_de", (0, y_tam, 0.23), (2.30, 0.84, 0.22), m, col, 0.05, truc=0)
    khoi("sofa_lung", (0, y_tam + 0.33, 0.73), (2.30, 0.22, 0.82), m, col, 0.10, truc=0)
    for i in (-1, 0, 1):
        khoi("sofa_nem", (i * 0.645, y_tam - 0.06, 0.395), (0.64, 0.68, 0.14), m, col, 0.055, truc=0)
        khoi("sofa_goi", (i * 0.645, y_tam + 0.18, 0.76), (0.62, 0.17, 0.56), m, col, 0.075, truc=0)
    for s in (-1, 1):
        khoi("sofa_tay", (s * 1.11, y_tam - 0.03, 0.45), (0.28, 0.90, 0.54), m, col, 0.12, truc=1)
        for sy in (-0.34, 0.34):
            khoi("sofa_chan", (s * 1.08, y_tam + sy, 0.06), (0.09, 0.09, 0.12), g, col, 0.015, truc=2)
    dat([o for o in col.objects if o not in truoc], Matrix.Diagonal((rong, 1.0, 1.0, 1.0)))


def rem_khep(col, x0, x1, y, z0, z1, mat, nep=5):
    """Rèm buông thẳng, xếp li sâu, từ x0 đến x1."""
    bm = bmesh.new()
    nx, nz = 20 * nep, 24
    vs = [[bm.verts.new((x0 + (x1 - x0) * i / nx, y + 0.055 * math.sin(i / nx * math.tau * nep) * (1.0 - 0.3 * j / nz), z0 + (z1 - z0) * j / nz))
           for i in range(nx + 1)] for j in range(nz + 1)]
    for a, b in zip(vs, vs[1:]):
        for i in range(nx):
            bm.faces.new((a[i], a[i + 1], b[i + 1], b[i]))
    o = R._obj("rem_khep", bm, [mat], col, goc_sac=80)
    P.uv_met(o, truc=2)
    o.modifiers.new("day", "SOLIDIFY").thickness = 0.010


def lam_go(col, mat, truc, co_dinh, a, b, huong, cao=1.10):
    """Ốp lam gỗ chân tường. truc = trục chạy dọc tường ('x' hoặc 'y'); huong = chiều lồi vào phòng."""
    def dat_(ten, t, z, dai, day, cao_, lui):
        v = co_dinh + huong * lui
        tam, kt = ((t, v, z), (dai, day, cao_)) if truc == "x" else ((v, t, z), (day, dai, cao_))
        khoi(ten, tam, kt, mat, col, 0.008, truc=2 if cao_ > dai else (0 if truc == "x" else 1))
    n = int(round((b - a) / 0.17))
    buoc = (b - a) / n
    for i in range(n):
        dat_("lam", a + buoc * (i + 0.5), cao / 2, buoc - 0.022, 0.030, cao, 0.015)
    dat_("lam_nen", (a + b) / 2, cao / 2, b - a, 0.008, cao, 0.004)
    dat_("lam_mu", (a + b) / 2, cao + 0.025, b - a, 0.075, 0.050, 0.036)
    dat_("lam_chan", (a + b) / 2, 0.065, b - a, 0.055, 0.130, 0.027)


def ke_sach(col, x, y, mat, rong=0.95, cao=2.25, sau=0.32, seed=5):
    """Kệ sách mặt trước -Y, tâm đáy (x, y)."""
    rd = random.Random(seed)
    mau = [nhua(f"Sach_{i}", h, 0.75, 0.15) for i, h in enumerate(("#6E2326", "#2F4A33", "#5A3A22", "#343A55", "#8A6A3A", "#4A2130"))]
    for s in (-1, 1):
        khoi("ke_hong", (x + s * rong / 2, y, cao / 2), (0.055, sau, cao), mat, col, 0.010, truc=2)
    khoi("ke_lung", (x, y + sau / 2 - 0.012, cao / 2), (rong, 0.024, cao), mat, col, 0.004, truc=2)
    tang = [0.08, 0.52, 0.96, 1.40, 1.84]
    for z in tang + [cao]:
        khoi("ke_dot", (x, y, z), (rong + 0.05, sau + 0.02, 0.045), mat, col, 0.010, truc=0)
    for k, z in enumerate(tang):
        t = x - rong / 2 + 0.06
        while t < x + rong / 2 - 0.09:
            w, h = rd.uniform(0.035, 0.070), rd.uniform(0.24, 0.36)
            if rd.random() < 0.12:
                t += 0.09
                continue
            khoi("sach", (t + w / 2, y - 0.03, z + 0.023 + h / 2), (w - 0.006, 0.22, h), rd.choice(mau), col, 0.006)
            khoi("sach_gay", (t + w / 2, y - 0.141, z + 0.023 + h * 0.72), (w - 0.016, 0.004, 0.018), nhua("Sach_Nhu", "#C9A45C", 0.4, 0.5), col, 0.0)
            t += w


def khung_tranh(col, tam, rong, cao, mat, mau, truc="x"):
    """Khung tranh gỗ trên tường sau (truc='x') hoặc tường bên (truc='y')."""
    x, y, z = tam
    lop = [("tranh_khung", rong, cao, 0.040, mat, 0.0), ("tranh_giay", rong - 0.09, cao - 0.09, 0.008, nhua("Tranh_Giay", "#D8C9AC", 0.9, 0.05), 0.022),
           ("tranh_hinh", (rong - 0.09) * 0.62, (cao - 0.09) * 0.46, 0.006, nhua(f"Tranh_{mau[1:]}", mau, 0.85, 0.05), 0.028)]
    for ten, w, h, d, m, lui in lop:
        dz = -0.03 if ten == "tranh_hinh" else 0.0
        tam_, kt = ((x, y - lui, z + dz), (w, d, h)) if truc == "x" else ((x - lui, y, z + dz), (d, w, h))
        khoi(ten, tam_, kt, m, col, 0.006, truc=2)


def den_cay(col, x, y, cao=1.62):
    """Đèn cây chụp vải sáng vàng ấm."""
    den_ = nhua("Den_Sat", "#2A2420", 0.45, 0.5)
    ong("den_de", [(x, y, 0.0), (x, y, 0.035)], 0.17, den_, col, 32)
    ong("den_than", [(x, y, 0.03), (x, y, cao - 0.12)], 0.018, den_, col, 12)
    chup = phat("Den_Chup", "#FFB464", 1.7)
    o = ong("den_chup", [(x, y, cao - 0.20 + 0.34 * i / 6) for i in range(7)], lambda t: 0.23 - 0.09 * t, chup, col, 32)
    o.visible_shadow = False
    den("den_cay", "POINT", (x, y - 0.05, cao - 0.02), (x, y - 1, cao), mau_tuyen("#FFB464"), 38, 0.18, True)


def tham(col, x, y, rong=2.9, sau=2.4):
    khoi("tham_vien", (x, y, 0.004), (rong, sau, 0.008), vai("Tham_Vien", "#B08A5A", 0.30), col, 0.003)
    khoi("tham_nen", (x, y, 0.006), (rong - 0.20, sau - 0.20, 0.008), vai("Tham_Nen", "#6E342A", 0.34), col, 0.003)
    khoi("tham_chi", (x, y, 0.0075), (rong - 0.42, sau - 0.42, 0.007), vai("Tham_Vien", "#B08A5A", 0.30), col, 0.002)
    khoi("tham_loi", (x, y, 0.009), (rong - 0.50, sau - 0.50, 0.007), vai("Tham_Loi", "#5C2C26", 0.34), col, 0.002)


def nen_ngay():
    """Set 1: góc phòng ấm. Cửa sổ vòm lệch trái, rèm khép ~75%; sofa, đèn cây, kệ sách bên phải. Trả về (col, gỗ sồi)."""
    col = col_cua("BC1")
    rong, sau, cao = 5.2, 5.5, 3.9
    dx, dy = -0.6, 0.75                                    # tường phải x = 2.0, tường sau y = 3.5
    lo = (-1.45, 1.20, 1.70, 2.20, True, 0.70)
    soi = go("Go_Soi", "#B9834F")
    san_van(col, rong, sau, go_san(), nhua("Khe_San", "#2A1B10", 0.9, 0.05))
    tuong = vua("Vua_Tram", "#A8947C")
    nau = go("Go_Lam", "#4E3622", (0.40, 0.52), 0.6)
    trang = go("Go_Khung", "#7A5A3C", (0.40, 0.52), 0.6)
    dinh = phong(col, rong, sau, cao, tuong, nau, lo)
    y = sau / 2
    cx, w = lo[0], lo[2]
    khung_cua(col, lo, y, trang, dinh, (-0.42, 0.0, 0.42), (1.70, 2.20))
    troi_ngoai(col, lo, y, "#FFD9A0", "#FFD9A0", 1.35)
    teal = vai("Rem_Teal_Dam", "#143D44", 0.22)
    rem_khep(col, cx - w / 2 - 0.14, cx - 0.19, y - 0.13, 0.04, 3.05, teal, 6)
    rem_khep(col, cx + 0.19, cx + w / 2 + 0.14, y - 0.13, 0.04, 3.05, teal, 6)
    thanh_rem(col, cx - w / 2 - 0.20, cx + w / 2 + 0.20, y - 0.13, 3.10)
    dat(list(col.objects), Matrix.Translation((dx, dy, 0)))
    X, Y = rong / 2 + dx, y + dy
    lam_go(col, nau, "x", Y, -rong / 2 + dx, X, -1)
    lam_go(col, nau, "y", X, -sau / 2 + dy, Y, -1)
    lam_go(col, nau, "y", -rong / 2 + dx, -sau / 2 + dy, Y, 1)
    truoc = set(col.objects)
    sofa(col, Y - 0.50)
    dat([o for o in col.objects if o not in truoc], Matrix.Translation((-0.40, 0, 0)))
    den_cay(col, 0.93, Y - 0.42)
    ke_sach(col, 1.50, Y - 0.22, nau)
    khung_tranh(col, (-0.62, Y - 0.025, 1.82), 0.46, 0.56, trang, "#3E6B62")
    khung_tranh(col, (0.14, Y - 0.025, 1.70), 0.38, 0.44, trang, "#8E4A32")
    khung_tranh(col, (X - 0.025, 2.20, 1.80), 0.52, 0.62, trang, "#40516E", "y")
    chau_cay(col, -1.95, Y - 0.45, 1.45, 3)
    chau_cay(col, 1.72, 2.35, 0.95, 4)
    tham(col, -0.05, 1.05)
    # ánh sáng xiên: đèn vàng cam bên phải là nguồn chính, vệt chiều qua khe rèm, viền tóc; không fill thẳng mặt
    nen_troi((0.34, 0.31, 0.30, 1), 0.60)
    den("vet_chieu", "SPOT", (cx + dx - 0.55, Y + 1.5, 3.5), (-0.55, 1.2, 0.0), mau_tuyen("#FFD9A0"), 520, 0.05, True)
    den("key", "AREA", (1.75, -0.55, 2.25), (-0.15, 0.7, 0.95), mau_tuyen("#FFC488"), 96, 0.7, True)
    den("phu", "AREA", (-2.3, -0.3, 1.5), (0, 0.7, 1.0), mau_tuyen("#F4F2F0"), 36, 2.0)
    den("tran", "AREA", (-0.2, 1.2, 3.6), (-0.2, 1.2, 0), (1.0, 0.95, 0.90), 40, 2.6)
    den("rim", "AREA", (-1.5, 2.2, 2.7), (0, 0.7, 1.35), mau_tuyen("#FFD9A0"), 40, 0.6)
    den("rim2", "AREA", (1.3, 1.9, 2.5), (0, 0.6, 1.3), mau_tuyen("#FFB464"), 22, 0.5)
    return col, soi


def phong_ngay():
    col, soi = nen_ngay()
    bx, by = 1.18, 1.55
    dat(ban(col, soi, 1.30, 0.65, 0.76), Matrix.Translation((bx, by, 0)))
    dat(ghe(col, soi, 0.46), Matrix.Translation((bx + 0.22, by + 0.55, 0)) @ Matrix.Rotation(math.radians(12), 4, "Z"))
    sach_va_coc(col, bx + 0.36, by + 0.06, 0.76)
    lich_ban(col, Matrix.Translation((bx - 0.30, by - 0.14, 0.76)) @ Matrix.Rotation(math.radians(-10), 4, "Z"))
    ruoi = R.tao_ruoi(bieu_cam="cuoi_nhe")
    ruoi["arm"].location, ruoi["arm"].rotation_euler = (-0.16, 0.55, 0), (0, 0, math.radians(6))
    return ruoi


def vai_soc(ten, dam, nhat, chi, buoc=0.22, tile=0.19):
    """Vải hessian dệt kẻ sọc dọc theo trục Y (chia sọc theo toạ độ X)."""
    if ten in bpy.data.materials:
        return bpy.data.materials[ten]
    m, N = P._moi(ten)
    a = P._bo(N, "hessian_230", tile)
    lum = N("ShaderNodeRGBToBW", {0: a["mau"]}).outputs[0]
    det = N.khoang(lum, 0.10, 0.32, 0.45, 1.50)
    x = N("ShaderNodeSeparateXYZ", {0: N("ShaderNodeTexCoord").outputs["Object"]}).outputs[0]
    u = N.toan("FRACT", N.toan("MULTIPLY_ADD", x, 1.0 / buoc, 40.0))
    c = N.mau("MIX", N.toan("GREATER_THAN", u, 0.52), P.lin(dam), P.lin(nhat))
    c = N.mau("MIX", N.toan("LESS_THAN", N.toan("ABSOLUTE", N.toan("SUBTRACT", u, 0.26)), 0.035), c, P.lin(chi))
    c = N.mau("MULTIPLY", 1.0, c, N("ShaderNodeCombineColor", {0: det, 1: det, 2: det}).outputs[0])
    n = N("ShaderNodeNormalMap", {0: 2.0, 1: a["nor"]}, uv_map="UVMet").outputs[0]
    n = N("ShaderNodeBump", {"Strength": 0.9, "Distance": 0.004, "Height": a["cao"], "Normal": n}).outputs[0]
    P._ket(N, c, N.khoang(a["nham"], 0.3, 0.95, 0.72, 0.95), 0.18, n)
    return m


def chan_ke(col, cx, rong, mat_cat, z_dem):
    """Chăn kẻ phủ chân. mat_cat = [(y, z đỉnh)] từ cuối giường tới mép gập trên bụng."""
    nua = rong / 2
    nx = 60
    ys = []
    for (ya, za), (yb, zb) in zip(mat_cat, mat_cat[1:]):
        ys += [(ya + (yb - ya) * i / 10, za + (zb - za) * i / 10) for i in range(10)]
    ys.append(mat_cat[-1])
    bm = bmesh.new()
    vs = []
    for y, zt in ys:
        h = []
        for j in range(nx + 1):
            v = -1.18 + 2.36 * j / nx                       # |v| > 1: phần rủ
            ru = max(0.0, abs(v) - 1.0) / 0.18
            x = cx + max(-1.0, min(1.0, v)) * nua + math.copysign(0.035 * min(1.0, ru * 2), v) * (1 if ru else 0)
            go_ = (zt - z_dem - 0.03) * max(0.0, 1 - (abs(v) / 1.08) ** 8)
            nep = 0.009 * math.sin(y * 19 + v * 4) + 0.006 * math.sin(v * 14 - y * 7)
            h.append(bm.verts.new((x, y, z_dem + 0.03 + go_ + nep - 0.30 * ru)))
        vs.append(h)
    for a, b in zip(vs, vs[1:]):
        for j in range(nx):
            bm.faces.new((a[j], a[j + 1], b[j + 1], b[j]))
    m = vai_soc("Chan_Soc", "#1B2F66", "#5A7CC4", "#C9D6F2")
    o = R._obj("chan_ke", bm, [m], col, goc_sac=80)
    P.uv_met(o, truc=1)
    md = o.modifiers.new("day", "SOLIDIFY")
    md.thickness, md.offset = 0.030, 0.0
    y, zt = mat_cat[-1]                                      # mép gập: cuộn vải trắng
    ong("mep_gap", [(cx - nua * 0.99 + 2 * nua * 0.99 * i / 24, y, zt - 0.012 - 0.16 * abs(i / 12 - 1) ** 8) for i in range(25)],
        0.030, vai("Mep_Chan", "#D7DDEA", 0.14), col, 12)
    return o


def den_ban(col, tx, ty, go_):
    """Tủ đầu giường + đèn ngủ chụp vải đang bật (nguồn sáng ấm của Set 2)."""
    khoi("tu", (tx, ty, 0.29), (0.44, 0.42, 0.54), go_, col, 0.018, truc=0)
    khoi("mat_tu", (tx, ty, 0.575), (0.50, 0.46, 0.035), go_, col, 0.008, truc=0)
    khoi("ngan", (tx, ty - 0.218, 0.40), (0.36, 0.02, 0.18), go_, col, 0.006, truc=0)
    khoi("num_ngan", (tx, ty - 0.238, 0.40), (0.05, 0.022, 0.022), nhua("Num", "#8D8F96", 0.3, 0.5, kim=0.9), col, 0.008)
    ong("de_den", [(tx, ty, 0.59 + d) for d in (0, 0.02, 0.07, 0.16, 0.26, 0.34)], lambda t: 0.10 - 0.085 * min(1, t * 2.2) + 0.035 * math.sin(math.pi * t),
        nhua("Den_De", "#7A4A2C", 0.3, 0.5), col, 20)
    o = ong("chup", [(tx, ty, 0.88 + d) for d in (0, 0.08, 0.16, 0.25)], lambda t: 0.19 - 0.075 * t, phat("Chup_Sang", "#FFA852", 1.35), col, 32)
    o.visible_shadow = False
    for z, r in ((0.885, 0.192), (1.128, 0.117)):
        ong("vien_chup", [(tx + r * math.cos(math.tau * i / 40), ty + r * math.sin(math.tau * i / 40), z) for i in range(40)], 0.008,
            nhua("Vien_Chup", "#8A4A24", 0.5, 0.3), col, 8, kin=True)
    den("den_ngu", "POINT", (tx, ty, 1.04), (tx, ty - 1, 1.0), mau_tuyen("#FFA852"), 46, 0.10, True)


def phong_dem(ngoi=False, co_me=True):
    """Set 2: phòng ngủ đêm. Ruồi nằm tựa gối (ngoi=True: bật ngồi dậy, chăn tụt xuống bụng);
    Mẹ ngủ gục trên ghế sát mép phải giường (co_me=False: chỉ dựng phòng + giường + Ruồi).
    Trả về dict Ruồi, thêm "col", "so" (số ngực), "go_ghe", "me", "ghe", "cho", "huong"."""
    import dao_cu_hoi1 as D                                  # nạp muộn: dao_cu_hoi1 import boi_canh

    col = col_cua("BC2")
    lo = (-1.12, 0.95, 1.10, 2.40, False)
    rong, sau, cao = 4.6, 5.0, 3.3
    toi = go("Go_Dem", "#6E4A32", (0.42, 0.55))
    lam = go("Go_Lam_Dem", "#53392A", (0.45, 0.6), 0.6)
    san_van(col, rong, sau, go("Go_San_Dem", "#7A5844"), nhua("Khe_San_Dem", "#1C130E", 0.9, 0.0), 8)
    dinh = phong(col, rong, sau, cao, vua("Vua_Dem", "#4A5272"), lam, lo)
    y = sau / 2
    khung = go("Go_Khung_Dem", "#8A6648", (0.42, 0.55), 0.6)
    khung_cua(col, lo, y, khung, dinh, (0.0,), (1.70,))
    troi_ngoai(col, lo, y, "#5B7FD6", "#1E3270", 1.3)
    ong("trang", [(-0.92, y + 0.52, 2.08 + d) for d in (-0.11, -0.095, -0.06, 0, 0.06, 0.095, 0.11)],
        lambda t: max(0.004, 0.11 * math.sin(math.pi * t) ** 0.5), phat("Mat_Trang", "#E8F1FF", 3.0), col, 24, dep=0.15)
    xanh = vai("Rem_Dem", "#31427A", 0.16)
    cx, w = lo[0], lo[2]
    rem(col, cx - w / 2 - 0.22, 1, y - 0.14, 2.60, 0.50, xanh, 1.30)
    rem(col, cx + w / 2 + 0.22, -1, y - 0.14, 2.60, 0.50, xanh, 1.30)
    thanh_rem(col, cx - w / 2 - 0.30, cx + w / 2 + 0.30, y - 0.14, 2.64)
    lam_go(col, lam, "x", y, -rong / 2, rong / 2, -1, 0.92)
    lam_go(col, lam, "y", rong / 2, -sau / 2, y, -1, 0.92)
    lam_go(col, lam, "y", -rong / 2, -sau / 2, y, 1, 0.92)
    ke_sach(col, 1.42, y - 0.22, toi, 0.92, 2.05)
    khung_tranh(col, (-0.12, y - 0.025, 1.98), 0.52, 0.64, khung, "#3E6B62")
    khung_tranh(col, (0.52, y - 0.025, 1.82), 0.36, 0.42, khung, "#8E4A32")
    khung_tranh(col, (rong / 2 - 0.025, 0.9, 1.75), 0.50, 0.60, khung, "#40516E", "y")
    tham(col, 0.55, -0.25, 2.2, 2.0)
    den_ban(col, 0.66, 1.98, toi)

    # giường dọc theo Y, đầu giường ở +Y
    bx, gr, z_dem = -0.35, 1.30, 0.54
    for sx in (-1, 1):
        khoi("thanh_giuong", (bx + sx * (gr / 2 + 0.02), 0.80, 0.26), (0.08, 2.14, 0.22), toi, col, 0.02, truc=1)
        for yy, h in ((-0.27, 0.62), (1.90, 1.55)):
            khoi("tru", (bx + sx * (gr / 2 + 0.03), yy, h / 2), (0.11, 0.11, h), toi, col, 0.022, truc=2)
    khoi("dau_giuong", (bx, 1.93, 0.95), (gr + 0.02, 0.07, 0.95), toi, col, 0.025, truc=0)
    khoi("dau_giuong_mu", (bx, 1.91, 1.44), (gr + 0.16, 0.12, 0.08), toi, col, 0.030, truc=0)
    khoi("chan_giuong", (bx, -0.29, 0.34), (gr + 0.02, 0.07, 0.34), toi, col, 0.02, truc=0)
    khoi("dem", (bx, 0.80, 0.43), (gr - 0.02, 2.10, 0.22), vai("Dem_Vai", "#C9CCD4", 0.2), col, 0.075)
    trang = vai("Goi_Trang", "#EEF0F6", 0.14)
    q = Matrix.Rotation(math.radians(-48), 4, "X")
    mem(khoi("goi_lung", (bx, 1.40, 0.82), (1.06, 0.24, 0.66), trang, col, 0.09, xoay=q), 2)
    mem(khoi("goi_dau", (bx, 1.71, 1.22), (0.86, 0.24, 0.52), trang, col, 0.10, xoay=Matrix.Rotation(math.radians(-18), 4, "X")), 2)

    ruoi = R.tao_ruoi(bieu_cam="lo_lang_gon_song", tay_xoe=8.0)
    so = S.tao_so_nguc("dem", arm=ruoi["arm"])
    for o in bpy.data.collections["NV_ruoi"].objects:        # dây túi chéo đen cắt ngang số: ẩn trong cảnh ngủ
        if o.name.startswith(("ruoi_quai", "ruoi_tui")) and not o.name.startswith("ruoi_tui_ao"):
            o.hide_render = True
    hong = 0.75
    R.dat_tu_the(ruoi, tay_phai=(30, 12, 0) if not ngoi else (22, 14, 0), tay_trai=(30, 12, 0) if not ngoi else (22, 14, 0),
                 chan_phai=(90, 0, 0), chan_trai=(90, 0, 0), than=(0 if ngoi else -40, 0, 0), dau=(0 if ngoi else 26, 0, 0),
                 vi_tri=(bx, hong, z_dem + R.TD / 2 - R.LIMB_H), huong=0)
    mep = [(0.45, 0.91), (0.565, 0.875)] if ngoi else [(0.60, 0.95), (0.74, 0.97)]
    chan_ke(col, bx, gr + 0.04, [(-0.31, 0.50), (-0.27, 0.86), (-0.20, 0.92), (0.20, 0.93)] + mep, z_dem)

    ruoi.update(col=col, so=so, go_ghe=toi, me=None, ghe=None, huong=V((0, -1, 0)), cho=V((bx, hong, 0)))
    if co_me:
        ruoi["me"], ruoi["ghe"] = me_ghe(col, toi, (1.03, 0.50, 0), -40)
        zzz(col, V((0.92, 0.45, 1.66)))
    # ánh sáng 2 tông: đèn ngủ ấm (den_ban) + trăng xanh chàm bên trái; fill mềm để mặt không tối
    nen_troi((*mau_tuyen("#2A3866"), 1), 1.6)
    lanh = mau_tuyen("#5B7FD6")
    den("trang_cua", "AREA", (-2.0, 1.5, 2.3), (-0.4, 0.5, 0.6), lanh, 55, 0.7, True)
    vet_trang(col, V((-2.2, -0.2, 2.8)), V((-1.35, -0.15, 0.0)), 0.55, 0.75)
    den("diu", "AREA", (-0.9, -2.2, 2.2), (-0.2, 0.9, 1.1), (0.72, 0.76, 0.95), 34, 1.8)
    den("am_ke", "AREA", (1.5, 0.2, 2.6), (0.6, 1.6, 0.9), mau_tuyen("#FFA852"), 24, 1.2)
    den("tran", "AREA", (-0.2, 0.6, 3.1), (-0.2, 0.6, 0), (0.55, 0.62, 0.90), 34, 2.4)
    return ruoi


def me_ghe(col, go_, vi_tri, huong):
    """Mẹ (tóc bob, áo khoác nâu) ngồi gục ngủ trên ghế gỗ, ngực số 232,314. Trả về (nhóm Mẹ, ghế)."""
    import dao_cu_hoi1 as D

    M = Matrix.Translation(V(vi_tri)) @ Matrix.Rotation(math.radians(huong), 4, "Z")
    g = ghe(col, go_, 0.525)
    dat(g, M)
    n = D.me(col, "nham_mat_u_u")
    n["than"] += D.so_nguc(col, "232,314", (0, -0.205, 1.03), 0.50, 0.125, den=0.6)
    D.dang(n, (26, 4, 14), (26, 4, 14), chan_phai=88, chan_trai=88, cui=26, nghieng=12)
    D.dat_nguoi(n, vi_tri, huong)
    return n, g
