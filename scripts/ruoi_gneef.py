"""Nhân vật chính Ruồi (15 tuổi) — R6 blocky, chân:thân:đầu = 38:38:24, 1 stud = 0.35m, cao 1.84m. Ruồi nhìn -Y, đế giày ở z=0.

Vải: ảnh PBR thật hessian_230 (giữ sớ + normal + roughness, nhuộm màu) qua `pbr_that`.
Tóc: lọn vát nhọn + nền ôm da đầu (kỹ thuật `tap6_nhan_vat.lon/om/mu_oc` của kenh-duongroblox2).
Mặt: 10 mặt `bieu_cam_gneef` trên vỏ cong ôm đầu (BLENDED, không đổ bóng).
"""
from __future__ import annotations

import math
import random

import bmesh
import bpy
from mathutils import Matrix, Vector
from mathutils.bvhtree import BVHTree

import pbr_that as P
from bieu_cam_gneef import ensure_face

V = Vector
STUD = 0.35
TW, TD = 2 * STUD, STUD                      # thân
LIMB_H = TORSO_H = 2 * STUD                  # tay = thân = chân (chủ kênh chốt); cao chân : thân : đầu = 38 : 38 : 24
HEAD_H, HEAD_R = 1.25 * STUD, 1.28 * STUD / 2     # 0.625 x 0.64 bề ngang thân (chủ kênh chốt: to hơn số đo một chút)
HEAD_Z = LIMB_H + TORSO_H + HEAD_H * 0.46    # tâm đầu
BEVEL = 0.016
# Số đo lấy từ video @Gneef, xem quy-trinh/so-do-gneef.md
FACE_W = 0.743                               # bề rộng ảnh mặt (m) -> 2 mắt cách 0.160m
FACE_DZ = -0.025                             # hạ tâm ảnh mặt so với tâm đầu
EYE_Z = HEAD_Z + FACE_DZ + 0.07 * FACE_W
GIAY_H = 0.21 * LIMB_H
TOC_NUA_RONG, TOC_DINH = 0.305, 1.93          # tóc rộng 0.87 thân, đỉnh cao 0.78 thân trên vai
SPLIT_Z = LIMB_H + TORSO_H * 0.58            # 42% trên vàng, 58% dưới đen than

VANG, THAN, QUAN, DA = "#FACC15", "#1F2229", "#3B4552", "#FFE0B2"
DA_RENDER = "#FFCF8E"                          # albedo ấm hơn để qua AgX vẫn ra da #FFE0B2


# ---------------------------------------------------------------- vật liệu
def nhua(ten, hexc, rough=0.5, spec=0.25, kim=0.0, phat=0.0):
    if ten in bpy.data.materials:
        return bpy.data.materials[ten]
    m = bpy.data.materials.new(ten)
    m.use_nodes = True
    b = m.node_tree.nodes["Principled BSDF"]
    b.inputs["Base Color"].default_value = P.lin(hexc)
    b.inputs["Roughness"].default_value = rough
    b.inputs["Specular IOR Level"].default_value = spec
    b.inputs["Metallic"].default_value = kim
    if phat:
        b.inputs["Emission Color"].default_value = P.lin(hexc)
        b.inputs["Emission Strength"].default_value = phat
    return m


def vai(ten, vung, tile=0.17, xoay=0.0, chat_lieu="min"):
    """Vật liệu trang phục theo vùng z. vung = [(z_từ, hex, là_vải)] tăng dần theo z.

    Mặc định `chat_lieu="min"` (chuẩn Mảng 4: quần áo nhân vật mịn sạch, màu tươi rõ để bật khỏi bối cảnh).
    Truyền `chat_lieu="vai_bo"` nếu đạo cụ nền (vd: bao gạo) cần vân vải bố PBR `hessian_230`.
    """
    if ten in bpy.data.materials:
        return bpy.data.materials[ten]
    m, N = P._moi(ten)
    z = N("ShaderNodeSeparateXYZ", {0: N("ShaderNodeTexCoord").outputs["Object"]}).outputs[2]
    mau, la_vai = P.lin(vung[0][1]), float(vung[0][2])
    for z0, hexc, v in vung[1:]:
        k = N.toan("GREATER_THAN", z, z0)
        mau = N.mau("MIX", k, mau, P.lin(hexc))
        la_vai = N("ShaderNodeMix", {0: k, 2: la_vai, 3: float(v)}).outputs[0]

    if chat_lieu == "vai_bo":
        a = P._bo(N, "hessian_230", tile, xoay)
        lum = N("ShaderNodeRGBToBW", {0: a["mau"]}).outputs[0]
        dam = N.khoang(lum, 0.10, 0.32, 0.55, 1.40)
        he = N("ShaderNodeMix", {0: la_vai, 2: 1.0, 3: dam}).outputs[0]
        c = N.mau("MULTIPLY", 1.0, mau, N("ShaderNodeCombineColor", {0: he, 1: he, 2: he}).outputs[0])
        n = N("ShaderNodeNormalMap", {0: N.toan("MULTIPLY", la_vai, 2.0), 1: a["nor"]}, uv_map="UVMet").outputs[0]
        n = N("ShaderNodeBump", {"Strength": N.toan("MULTIPLY", la_vai, 0.9), "Distance": 0.004, "Height": a["cao"], "Normal": n}).outputs[0]
        rough = N("ShaderNodeMix", {0: la_vai, 2: 0.45, 3: N.khoang(a["nham"], 0.3, 0.95, 0.72, 0.95)}).outputs[0]
        P._ket(N, c, rough, 0.18, n)
        return m

    # Chuẩn sạch mịn: quần áo hơi lì (0.58), giày/da mịn hơn (0.42), không làm sần tối màu áo
    rough = N("ShaderNodeMix", {0: la_vai, 2: 0.42, 3: 0.58}).outputs[0]
    P._ket(N, mau, rough, 0.18, None)
    return m


# ---------------------------------------------------------------- hình khối
def _obj(ten, bm, mats, col, smooth=True, goc_sac=40):
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    for f in bm.faces:
        f.smooth = smooth
    for e in bm.edges:
        if len(e.link_faces) == 2 and e.calc_face_angle(0) > math.radians(goc_sac):
            e.smooth = False
    me = bpy.data.meshes.new(ten)
    bm.to_mesh(me)
    bm.free()
    for m in mats:
        me.materials.append(m)
    o = bpy.data.objects.new(ten, me)
    col.objects.link(o)
    return o


def hop(ten, tam, kt, mat, col, bevel=BEVEL, xoay=None, uv=False):
    bm = bmesh.new()
    bmesh.ops.create_cube(bm, size=1.0)
    bmesh.ops.scale(bm, vec=V(kt), verts=bm.verts)
    if bevel:
        bmesh.ops.bevel(bm, geom=list(bm.edges), offset=min(bevel, min(kt) * 0.45), segments=3, profile=0.5, affect="EDGES")
    M = Matrix.Translation(V(tam)) @ (xoay if xoay is not None else Matrix.Identity(4))
    bmesh.ops.transform(bm, matrix=M, verts=bm.verts)
    o = _obj(ten, bm, [mat], col)
    if uv:
        P.uv_met(o, truc=2)
    return o


def ong(ten, diem, r, mat, col, canh=10, kin=False, dep=1.0):
    """Ống theo đường điểm; r = số hoặc hàm r(t). dep = hệ số dẹt theo hướng Y."""
    pts = [V(p) for p in diem]
    n = len(pts)
    bm = bmesh.new()
    vong = []
    for i, p in enumerate(pts):
        a, b = (pts[(i - 1) % n], pts[(i + 1) % n]) if kin else (pts[max(i - 1, 0)], pts[min(i + 1, n - 1)])
        T = (b - a).normalized()
        up = V((0, 1, 0)) if abs(T.y) < 0.95 else V((0, 0, 1))
        x = T.cross(up).normalized()
        y = T.cross(x).normalized()
        rr = r(i / (n - 1)) if callable(r) else r
        vong.append([bm.verts.new(p + x * (math.cos(2 * math.pi * j / canh) * rr) + y * (math.sin(2 * math.pi * j / canh) * rr * dep)) for j in range(canh)])
    cap = zip(vong, vong[1:] + ([vong[0]] if kin else []))
    for a, b in cap:
        for j in range(canh):
            bm.faces.new((a[j], a[(j + 1) % canh], b[(j + 1) % canh], b[j]))
    if not kin:
        bm.faces.new(vong[0][::-1])
        bm.faces.new(vong[-1])
    return _obj(ten, bm, [mat], col, goc_sac=55)


def _dau(mat, col):
    """Đầu trụ bầu tròn, bo cạnh trên/dưới."""
    bm = bmesh.new()
    n, bo, h = 72, 0.075, HEAD_H / 2
    prof = []
    for i in range(9):                                   # đáy -> thân
        a = -math.pi / 2 + i / 8 * math.pi / 2
        prof.append((HEAD_R - bo + bo * math.cos(a), -h + bo + bo * math.sin(a)))
    prof += [(HEAD_R + 0.004, 0.0)]
    for i in range(9):
        a = i / 8 * math.pi / 2
        prof.append((HEAD_R - bo + bo * math.cos(a), h - bo + bo * math.sin(a)))
    vong = [[bm.verts.new((math.cos(2 * math.pi * j / n) * r, math.sin(2 * math.pi * j / n) * r, HEAD_Z + z)) for j in range(n)] for r, z in prof]
    for a, b in zip(vong, vong[1:]):
        for j in range(n):
            bm.faces.new((a[j], a[(j + 1) % n], b[(j + 1) % n], b[j]))
    bm.faces.new(vong[0][::-1])
    bm.faces.new(vong[-1])
    return _obj("ruoi_dau", bm, [mat], col, goc_sac=60), prof


def _vo_mat(prof, col, bieu_cam, phu_hieu=None):
    """Vỏ cong ôm mặt trước, UV theo mét (chiếu trụ)."""
    bm = bmesh.new()
    uvl = bm.loops.layers.uv.new("UVMap")
    n, goc = 56, math.radians(105)
    hang = []
    for r, z in prof:
        hang.append([(bm.verts.new(((r + 0.0015) * math.sin(t), -(r + 0.0015) * math.cos(t), HEAD_Z + z)), t, z)
                     for t in (-goc + 2 * goc * j / n for j in range(n + 1))])
    for a, b in zip(hang, hang[1:]):
        for j in range(n):
            q = (a[j], a[j + 1], b[j + 1], b[j])
            f = bm.faces.new([x[0] for x in q])
            for lp, (_, t, z) in zip(f.loops, q):
                lp[uvl].uv = (0.5 + t * HEAD_R / FACE_W, 0.5 + (z - FACE_DZ) / FACE_W)
    m = bpy.data.materials.new("Ruoi_Mat2D")
    m.use_nodes = True
    m.surface_render_method = "BLENDED"
    nt = m.node_tree
    b = nt.nodes["Principled BSDF"]
    b.inputs["Roughness"].default_value = 0.45
    b.inputs["Specular IOR Level"].default_value = 0.1
    t = nt.nodes.new("ShaderNodeTexImage")
    t.name, t.extension = "Gneef_FaceTex", "CLIP"
    t.image = bpy.data.images.load(str(ensure_face(bieu_cam, phu_hieu=phu_hieu)), check_existing=True)
    nt.links.new(t.outputs["Color"], b.inputs["Base Color"])
    nt.links.new(t.outputs["Alpha"], b.inputs["Alpha"])
    o = _obj("ruoi_mat", bm, [m], col)
    o.visible_shadow = False
    return o


def doi_mat(ruoi, bieu_cam, phu_hieu=None):
    ruoi["mat"].data.materials[0].node_tree.nodes["Gneef_FaceTex"].image = bpy.data.images.load(
        str(ensure_face(bieu_cam, phu_hieu=phu_hieu)), check_existing=True
    )


# ---------------------------------------------------------------- tóc (toạ độ chuẩn: bán kính đầu = 1, tâm = 0, mặt +Y)
class _Da:
    def __init__(s, o):
        P_ = [v.co for v in o.data.vertices]
        s.b = BVHTree.FromPolygons([V((-p.x, -p.y, p.z - HEAD_Z)) / HEAD_R for p in P_], [tuple(f.vertices) for f in o.data.polygons])

    def p(s, q, off=0.0):
        d = V(q).normalized()
        h = s.b.ray_cast(d * 4, -d)
        return (h[0] if h[0] else d) + d * off


def _lon(bm, P_, rong, day, mi=0, dau=0.5, canh=5):
    """Lọn tóc: gốc đầy, ngọn vát nhọn, mặt dẹt hướng ra ngoài đầu."""
    rong, day = rong * 1.2, day * 1.15
    n, vong = len(P_), []
    for i, p in enumerate(P_):
        t = i / (n - 1)
        T = (P_[min(i + 1, n - 1)] - P_[max(i - 1, 0)]).normalized()
        ra = V((p.x, p.y, p.z - 0.1))
        ra = (ra - T * ra.dot(T)).normalized()
        ng = T.cross(ra).normalized()
        k = min(1, dau + (1 - dau) * min(1, t / 0.22) ** 0.7) * max(0.03, 1 - max(0, (t - 0.35) / 0.65) ** 1.7)
        vong.append([bm.verts.new(p + ng * (math.cos(2 * math.pi * j / canh) * rong * k) + ra * (math.sin(2 * math.pi * j / canh) * day * k)) for j in range(canh)])
    for a, b in zip(vong, vong[1:]):
        for j in range(canh):
            bm.faces.new((a[j], a[(j + 1) % canh], b[(j + 1) % canh], b[j])).material_index = mi
    for v in (vong[0][::-1], vong[-1]):
        bm.faces.new(v).material_index = mi


def _bz(a, b, c, t):
    return V(a) * (1 - t) ** 2 + V(b) * 2 * t * (1 - t) + V(c) * t * t


def _om(bm, H, A, M, B, off, rong, day, mi=0, doan=11):
    P_ = []
    for i in range(doan + 1):
        t = i / doan
        P_.append(H.p(_bz(A, M, B, t), off[0] * (1 - t) ** 2 + off[1] * 2 * t * (1 - t) + off[2] * t * t))
    _lon(bm, P_, rong, day, mi)


def _chan_toc(x, y):
    """Mép chân tóc: trán cao 0.70, mai 0.05, gáy -0.55."""
    if y > 0.55:
        return 0.76 + 0.09 * abs(math.sin(x * 11.0))
    k = max(0, min(1, (0.55 - y) / 0.30))
    z = 0.78 + (0.05 - 0.78) * k * k * (3 - 2 * k)
    g = max(0, min(1, (-0.35 - y) / 0.45))
    return z + (-0.55 - 0.05) * g * g * (3 - 2 * g)


def _toc(dau, col):
    H, bm, r = _Da(dau), bmesh.new(), random.Random(11)
    u = r.uniform
    # nền ôm khít da đầu
    n, m, vs = 56, 12, []
    for j in range(m + 1):
        h = []
        for i in range(n):
            x, y = math.cos(2 * math.pi * i / n), math.sin(2 * math.pi * i / n)
            el0 = math.atan(_chan_toc(x, y))
            el = el0 + (math.pi / 2 - el0) * j / m
            h.append(bm.verts.new(H.p((x * math.cos(el), y * math.cos(el), math.sin(el) + 1e-4), 0.045 * min(1, 0.3 + j * 0.5))))
        vs.append(h)
    for a, b in zip(vs, vs[1:]):
        for i in range(n):
            bm.faces.new((a[i], a[(i + 1) % n], b[(i + 1) % n], b[i])).material_index = 1
    # hông + gáy
    for s in (-1, 1):
        for j, y in enumerate((0.46, 0.22, -0.04, -0.30, -0.56, -0.80)):
            _om(bm, H, (s * 0.8, y, 1), (s * 1.1, y + 0.05, 0.5), (s, y + u(-0.02, 0.10), (-0.05 if y > 0 else -0.35) + u(-0.12, 0.06)), (0.10, 0.17, 0.07), 0.17, 0.085, j % 2)
    for i in range(10):
        x = -0.86 + 1.72 * i / 9
        _om(bm, H, (x * 0.7, -0.8, 1), (x, -1.1, 0.25), (x * 1.0, -1, -0.50 - u(0, 0.16)), (0.11, 0.18, 0.06), 0.16, 0.09, i % 2)
    # đỉnh rối: lọn từ xoáy sau toả ra mọi phía, ngọn vểnh
    xoay = (0.10, -0.25)
    for i in range(22):
        a = 2 * math.pi * i / 22 + u(-0.08, 0.08)
        d = V((math.cos(a), math.sin(a)))
        goc = H.p((xoay[0] + d.x * 0.12, xoay[1] + d.y * 0.12, 1), 0.07)
        giua = H.p((d.x * 0.65, d.y * 0.65, 0.95), 0.30 + u(-0.04, 0.10))
        ngon = H.p((d.x + u(-0.2, 0.2), d.y * (0.8 if d.y > 0 else 1), 0.62 + u(-0.08, 0.2)), 0.20 + u(0, 0.14))
        _lon(bm, [_bz(goc, giua, ngon, t / 11) for t in range(12)], 0.21, 0.105, i % 2)
    # mái nhọn: vắt chéo, chừa lông mày (ngọn dừng quanh z 0.52-0.66)
    for i, (x0, x1, z1) in enumerate(((-0.55, -0.98, 0.10), (-0.35, -0.70, 0.36), (-0.20, -0.36, 0.52), (-0.02, -0.04, 0.38),
                                      (0.18, 0.30, 0.54), (0.30, 0.62, 0.34), (0.50, 0.94, 0.12), (0.05, 0.40, 0.72))):
        _om(bm, H, (x0 * 0.5, 0.15, 1), (x0 * 1.0, 0.85, 1.05), (x1, 1, z1), (0.09, 0.30 + u(-0.03, 0.05), 0.07), 0.19, 0.095, i % 2)
    for i in range(13):                                  # mái ngắn so le phá mép chân tóc
        x = -0.90 + 1.80 * i / 12 + u(-0.05, 0.05)
        _om(bm, H, (x * 0.6, 0.45, 1), (x * 0.95, 0.9, 1.0), (x + u(-0.16, 0.16), 1, 0.64 + u(-0.07, 0.09)), (0.08, 0.17, 0.06), 0.13, 0.07, i % 2)
    for i in range(18):                                  # lớp phồng tròn quanh đầu, đuôi vểnh ra
        a = 2 * math.pi * i / 18 + u(-0.1, 0.1)
        x, y = math.cos(a), math.sin(a)
        if y > 0.45:
            continue
        _lon(bm, [_bz(H.p((x * 0.3, y * 0.3, 1), 0.10), H.p((x, y, 0.85), 0.42), H.p((x, y, 0.05 + u(-0.15, 0.2)), 0.30 + u(0, 0.1)), t / 11) for t in range(12)], 0.20, 0.11, i % 2)
    # nở khối: giữ nguyên ngọn mái (z<0.5), kéo phần đỉnh và hai bên tới số đo
    rong = max(abs(v.co.x) for v in bm.verts)
    cao = max(v.co.z for v in bm.verts)
    kx = TOC_NUA_RONG / HEAD_R / rong
    kz = ((TOC_DINH - HEAD_Z) / HEAD_R - 0.5) / (cao - 0.5)
    for v in bm.verts:
        v.co.x *= kx
        v.co.y *= kx if v.co.y < 0 else min(kx, 1.08)
        if v.co.z > 0.5:
            v.co.z = 0.5 + (v.co.z - 0.5) * kz
    # ahoge
    dinh = max(v.co.z for v in bm.verts)
    g = H.p((0.05, -0.05, 1), 0.10)
    g.z = dinh - 0.12
    cp = [g, g + V((-0.02, -0.02, 0.45)), g + V((0.18, 0.08, 0.66)), g + V((0.42, 0.15, 0.50))]
    P_ = [cp[0] * (1 - t) ** 3 + cp[1] * 3 * t * (1 - t) ** 2 + cp[2] * 3 * t * t * (1 - t) + cp[3] * t ** 3 for t in (i / 16 for i in range(17))]
    _lon(bm, P_, 0.085, 0.055, 0, 0.9, 8)
    for v in bm.verts:
        v.co = V((-v.co.x * HEAD_R, -v.co.y * HEAD_R, HEAD_Z + v.co.z * HEAD_R))
    return _obj("ruoi_toc", bm, [nhua("Ruoi_Toc", "#1C1C20", 0.40, 0.35), nhua("Ruoi_Toc_Dam", "#141418", 0.48, 0.25)], col, goc_sac=50)


# ---------------------------------------------------------------- dựng cả người
def _kinh(col):
    g = nhua("Ruoi_GongKinh", "#111114", 0.25, 0.5)
    ra = []
    y_mat = -HEAD_R - 0.014
    xm, rk = 0.082, 0.066
    for s in (-1, 1):
        cx = s * xm
        ra.append(ong(f"ruoi_kinh_{s}", [(cx + rk * math.cos(a), y_mat + 0.020 * (abs(cx + rk * math.cos(a)) / 0.15) ** 2, EYE_Z - 0.002 + rk * math.sin(a))
                                        for a in (2 * math.pi * i / 40 for i in range(40))], 0.0050, g, col, 8, kin=True))
        ra.append(ong(f"ruoi_cang_{s}", [(s * 0.147, y_mat + 0.019, EYE_Z + 0.008), (s * 0.188, -0.135, EYE_Z + 0.012), (s * 0.214, -0.055, EYE_Z + 0.012), (s * 0.218, 0.03, EYE_Z - 0.005)], 0.0045, g, col, 8))
    ra.append(ong("ruoi_cau_kinh", [(-0.016, y_mat, EYE_Z + 0.010), (0, y_mat - 0.004, EYE_Z + 0.020), (0.016, y_mat, EYE_Z + 0.010)], 0.0042, g, col, 8))
    return ra


def tao_ruoi(bieu_cam="cuoi_nhe", location=(0, 0, 0), rot_z=0.0, mo_hoi=False, tay_xoe=14.0, toc=11, kinh=False, scale=1.0, phu_hieu=None):
    """Trả về {'arm', 'mat', 'mo_hoi'}. Mọi bộ phận gắn xương để diễn xuất ở bước sau."""
    col = bpy.data.collections.new("NV_ruoi")
    bpy.context.scene.collection.children.link(col)
    da = nhua("Ruoi_Da", DA_RENDER, 0.52, 0.2, phat=0.16)
    bac = nhua("Ruoi_Bac", "#D1D5DB", 0.22, 0.5, kim=0.9)
    trang = nhua("Ruoi_Trang", "#F4F5F7", 0.6, 0.2)
    den = nhua("Ruoi_Tui", "#15171D", 0.55, 0.25)
    ao = vai("Ruoi_Hoodie", [(0, THAN, True), (SPLIT_Z - 0.006, "#101217", True), (SPLIT_Z + 0.006, VANG, True)])
    tay = vai("Ruoi_TayAo", [(0, DA_RENDER, False), (LIMB_H + 0.012, "#101217", True), (LIMB_H + 0.075, THAN, True), (SPLIT_Z - 0.006, "#101217", True), (SPLIT_Z + 0.006, VANG, True)])
    quan = vai("Ruoi_Quan", [(0, QUAN, True)], tile=0.12, xoay=45)
    giay = vai("Ruoi_Giay", [(0, VANG, False), (0.34 * GIAY_H, "#F9FAFB", False)])
    nhom = {k: [] for k in ("than", "dau", "tay.R", "tay.L", "dui.R", "dui.L")}

    nhom["than"].append(hop("ruoi_than", (0, 0, LIMB_H + TORSO_H / 2), (TW, TD, TORSO_H), ao, col, uv=True))
    for s, ben in ((-1, "R"), (1, "L")):
        nhom[f"tay.{ben}"].append(hop(f"ruoi_tay_{ben}", (s * (TW / 2 + STUD / 2 + 0.001), 0, LIMB_H + TORSO_H / 2), (STUD, TD, TORSO_H), tay, col, uv=True))
        nhom[f"dui.{ben}"].append(hop(f"ruoi_chan_{ben}", (s * (STUD / 2 + 0.001), 0, LIMB_H / 2 + 0.003), (STUD - 0.003, TD, LIMB_H - 0.006), quan, col, uv=True))
        nhom[f"dui.{ben}"].append(hop(f"ruoi_giay_{ben}", (s * (STUD / 2 + 0.001), -0.014, GIAY_H / 2), (STUD, TD + 0.032, GIAY_H), giay, col, 0.030, uv=True))
        nhom[f"dui.{ben}"].append(hop(f"ruoi_co_giay_{ben}", (s * (STUD / 2 + 0.001), -0.033, GIAY_H - 0.012), (STUD - 0.05, TD - 0.03, 0.014), trang, col, 0.006))

    dau, prof = _dau(da, col)
    mat = _vo_mat(prof, col, bieu_cam, phu_hieu=phu_hieu)
    nhom["dau"] += [dau, mat, __import__("toc_ruoi").dung(toc, dau, col) if toc else _toc(dau, col)] + (_kinh(col) if kinh else [])

    t = nhom["than"]
    top, yf = LIMB_H + TORSO_H, -TD / 2
    vang = vai("Ruoi_VaiVang", [(0, VANG, True)])
    # mũ hoodie gọn sau cổ: viền cổ + túi mũ rủ sau lưng
    co = [(0.215 * math.sin(a), 0.165 * math.cos(a) + 0.005, top - 0.022 + 0.055 * math.cos(a / 2) ** 2) for a in (math.radians(-112 + 224 * i / 30) for i in range(31))]
    o = ong("ruoi_co_mu", co, lambda q: 0.004 + 0.028 * math.sin(math.pi * q) ** 0.5, vang, col, 14)
    P.uv_met(o, truc=0)
    t.append(o)
    t.append(hop("ruoi_mu_sau", (0, TD / 2 + 0.035, top - 0.095), (0.36, 0.085, 0.19), vang, col, 0.040, uv=True))
    # cổ chữ V có bo
    bm = bmesh.new()
    bm.faces.new([bm.verts.new(p) for p in ((-0.092, yf - 0.0012, top - 0.002), (0.092, yf - 0.0012, top - 0.002), (0, yf - 0.0012, top - 0.062))])
    t.append(_obj("ruoi_co_v_da", bm, [da], col, smooth=False))
    t.append(ong("ruoi_co_v", [(-0.105, yf - 0.002, top - 0.001), (-0.052, yf - 0.004, top - 0.038), (0, yf - 0.004, top - 0.070), (0.052, yf - 0.004, top - 0.038), (0.105, yf - 0.002, top - 0.001)], 0.012, vang, col, 10, dep=0.5))
    # dây rút + đầu bạc
    for s in (-1, 1):
        dr = [(s * 0.052, yf - 0.004, top - 0.008), (s * 0.058, yf - 0.011, top - 0.07), (s * 0.055, yf - 0.009, top - 0.155)]
        t.append(ong(f"ruoi_day_{s}", dr, 0.0062, trang, col, 8))
        t.append(ong(f"ruoi_dau_day_{s}", [(s * 0.055, yf - 0.009, top - 0.150), (s * 0.055, yf - 0.009, top - 0.183)], 0.0085, bac, col, 8))
    # khoá kéo bạc mảnh
    t.append(hop("ruoi_nep_khoa", (0, yf - 0.001, LIMB_H + (TORSO_H - 0.07) / 2), (0.018, 0.004, TORSO_H - 0.08), nhua("Ruoi_NepKhoa", "#2A2E37", 0.6), col, 0.001))
    for i in range(57):
        t.append(hop(f"ruoi_rang_{i}", (0, yf - 0.0036, LIMB_H + 0.016 + i * 0.0108), (0.0095, 0.0035, 0.0062), bac, col, 0.0012))
    t.append(hop("ruoi_keo", (0, yf - 0.010, top - 0.095), (0.017, 0.008, 0.038), bac, col, 0.003))
    # đường may túi
    may = nhua("Ruoi_DuongMay", "#454B5A", 0.7)
    for s in (-1, 1):
        t.append(ong(f"ruoi_tui_ao_{s}", [(s * 0.300, yf - 0.002, LIMB_H + 0.19), (s * 0.160, yf - 0.002, LIMB_H + 0.19), (s * 0.085, yf - 0.002, LIMB_H + 0.075)], 0.0035, may, col, 6))
    t.append(hop("ruoi_bo_gau", (0, 0, LIMB_H + 0.036), (TW + 0.006, TD + 0.006, 0.070), vai("Ruoi_BoGau", [(0, "#171A20", True)], 0.06), col, 0.008, uv=True))
    # túi đeo chéo: dây từ vai trái nhân vật xuống hông phải, túi nhỏ ôm sát
    for s, y in ((-1, yf - 0.0075), (1, TD / 2 + 0.0075)):
        a, b = V((0.262, y, top + 0.004)), V((-0.270, y, LIMB_H + 0.135))
        d = b - a
        t.append(hop(f"ruoi_quai_{s}", (a + b) / 2, (0.036, 0.009, d.length), den, col, 0.003,
                     xoay=Matrix.Rotation(math.atan2(d.x, d.z), 4, "Y")))
    t.append(hop("ruoi_quai_vai", (0.262, 0, top + 0.006), (0.046, TD + 0.022, 0.010), den, col, 0.003))
    t.append(hop("ruoi_tui", (-0.245, yf - 0.034, LIMB_H + 0.105), (0.170, 0.060, 0.125), den, col, 0.022))
    t.append(hop("ruoi_tui_khoa", (-0.245, yf - 0.0655, LIMB_H + 0.128), (0.130, 0.005, 0.009), bac, col, 0.002))

    giot = None
    if mo_hoi:
        bm = bmesh.new()
        prof_g = [(0.001, -0.028), (0.016, -0.023), (0.021, -0.008), (0.016, 0.010), (0.007, 0.026), (0.001, 0.040)]
        vong = [[bm.verts.new((math.cos(2 * math.pi * j / 20) * r_, math.sin(2 * math.pi * j / 20) * r_, z)) for j in range(20)] for r_, z in prof_g]
        for a, b in zip(vong, vong[1:]):
            for j in range(20):
                bm.faces.new((a[j], a[(j + 1) % 20], b[(j + 1) % 20], b[j]))
        m = nhua("Ruoi_MoHoi", "#5CC8FF", 0.06, 0.8, phat=0.45)
        m.surface_render_method = "BLENDED"
        m.node_tree.nodes["Principled BSDF"].inputs["Alpha"].default_value = 0.82
        giot = _obj("ruoi_mo_hoi", bm, [m], col)
        giot.location = (0.178, -HEAD_R + 0.050, HEAD_Z + 0.060)
        giot.visible_shadow = False
        nhom["dau"].append(giot)

    # khung xương đơn giản, tên trùng rig cũ
    ad = bpy.data.armatures.new("ruoi_rig")
    arm = bpy.data.objects.new("ruoi", ad)
    col.objects.link(arm)
    bpy.context.view_layer.objects.active = arm
    bpy.ops.object.mode_set(mode="EDIT")
    xuong = {"goc": ((0, 0, 0), (0, 0, 0.2), None), "than": ((0, 0, LIMB_H), (0, 0, top), "goc"), "dau": ((0, 0, top), (0, 0, top + HEAD_H), "than"),
             "tay_tren.R": ((-0.525, 0, top - 0.09), (-0.525, 0, LIMB_H), "than"), "tay_tren.L": ((0.525, 0, top - 0.09), (0.525, 0, LIMB_H), "than"),
             "dui.R": ((-0.175, 0, LIMB_H), (-0.175, 0, 0), "goc"), "dui.L": ((0.175, 0, LIMB_H), (0.175, 0, 0), "goc")}
    for ten, (h, tl, cha) in xuong.items():
        b = ad.edit_bones.new(ten)
        b.head, b.tail = h, tl
        if cha:
            b.parent = ad.edit_bones[cha]
    bpy.ops.object.mode_set(mode="OBJECT")
    bpy.context.view_layer.update()
    for k, ds in nhom.items():
        ten = {"tay.R": "tay_tren.R", "tay.L": "tay_tren.L"}.get(k, k)
        for o in ds:
            w = o.matrix_world.copy()
            o.parent, o.parent_type, o.parent_bone = arm, "BONE", ten
            o.matrix_world = w
            bpy.context.view_layer.update()
    for ten, s in (("tay_tren.R", 1), ("tay_tren.L", -1)):
        pb = arm.pose.bones[ten]
        T_ = Matrix.Translation(pb.head)
        pb.matrix = T_ @ Matrix.Rotation(math.radians(s * tay_xoe), 4, "Y") @ T_.inverted() @ pb.matrix
    arm.location, arm.rotation_euler = location, (0, 0, rot_z)
    if scale != 1.0:
        arm.scale = (scale, scale, scale)
    bpy.context.view_layer.update()
    return {"arm": arm, "mat": mat, "mo_hoi": giot}


# ---------------------------------------------------------------- tư thế (xem quy-trinh/ruoi-thong-so.md)
def dat_tu_the(ruoi, tay_phai=(0, 14, 0), tay_trai=(0, 14, 0), chan_phai=(0, 0, 0), chan_trai=(0, 0, 0),
               dau=(0, 0, 0), than=(0, 0, 0), vi_tri=None, huong=None):
    """Đặt tư thế tuyệt đối bằng góc khớp (độ). Gọi lại bao nhiêu lần cũng được.

    tay_* / chan_* = (truoc, ngang, xoay): đưa ra trước, dang sang bên, xoay quanh trục chi.
    dau / than    = (cui, quay, nghieng): cúi về trước, quay sang trái, nghiêng sang trái (trái/phải của Ruồi).
    vi_tri = (x, y, z) gốc dưới chân; huong = góc quay cả người (độ), 0 = nhìn -Y.
    """
    arm = ruoi["arm"]

    def dat(xuong, R_):
        pb = arm.pose.bones[xuong]
        rest = pb.bone.matrix_local
        p_ = Matrix.Translation(pb.bone.head_local)
        pb.matrix_basis = rest.inverted() @ p_ @ R_ @ p_.inverted() @ rest

    def quay(goc, truc):
        return Matrix.Rotation(math.radians(goc), 4, truc)

    for xuong, s, (truoc, ngang, xoay) in (("tay_tren.R", -1, tay_phai), ("tay_tren.L", 1, tay_trai), ("dui.R", -1, chan_phai), ("dui.L", 1, chan_trai)):
        dat(xuong, quay(-truoc, "X") @ quay(-s * ngang, "Y") @ quay(xoay, "Z"))
    for xuong, (cui, q, nghieng) in (("dau", dau), ("than", than)):
        dat(xuong, quay(q, "Z") @ quay(cui, "X") @ quay(nghieng, "Y"))
    if vi_tri is not None:
        arm.location = vi_tri
    if huong is not None:
        arm.rotation_euler = (0, 0, math.radians(huong))
    bpy.context.view_layer.update()
    return ruoi
