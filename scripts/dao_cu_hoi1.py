"""Đạo cụ và nhân vật phụ Hồi 1: người R6, em bé quấn tã, nôi, bánh sinh nhật, số trước ngực.

Mọi thứ dựng tại gốc, mặt quay -Y, rồi đặt chỗ bằng `boi_canh.dat`.
Kích thước người theo đúng khối Ruồi (chân 0-0.70, thân 0.70-1.40, đầu ở R.HEAD_Z).
"""
from __future__ import annotations

import math
from pathlib import Path

import bmesh
import bpy
import numpy as np
from mathutils import Matrix, Vector

import bieu_cam_gneef as F
import boi_canh as B
import ruoi_gneef as R
import toc_ruoi as T

V = Vector
hop, ong, nhua = R.hop, R.ong, R.nhua
CYAN = "#35E6FF"
FONT_SO = r"C:\Windows\Fonts\ariblk.ttf"


def quay(ds, tam, goc, truc):
    """Quay cả nhóm vật quanh điểm `tam`."""
    B.dat(ds, Matrix.Translation(V(tam)) @ Matrix.Rotation(math.radians(goc), 4, truc) @ Matrix.Translation(-V(tam)))


def tru(ten, r, z0, z1, mat, col, bevel=0.01, tam=(0, 0), canh=48):
    bm = bmesh.new()
    bmesh.ops.create_cone(bm, cap_ends=True, segments=canh, radius1=r, radius2=r, depth=z1 - z0,
                          matrix=Matrix.Translation((tam[0], tam[1], (z0 + z1) / 2)))
    if bevel:
        bmesh.ops.bevel(bm, geom=[e for e in bm.edges if e.calc_face_angle(0) > 1.0], offset=bevel, segments=3, profile=0.5, affect="EDGES")
    return R._obj(ten, bm, [mat], col, goc_sac=50)


# ---------------------------------------------------------------- số trước ngực
def so_nguc(col, chuoi, tam, rong, cao, den=1.5, vien=False, cung=True):
    """Số phát sáng cyan, chuỗi bất kỳ. tam = tâm chữ; chữ quay mặt -Y. Trả về danh sách vật."""
    ra = []
    lop = [("loi", CYAN, 3.2, 0.0, 0.000), ("toi", "#05303A", 1.0, 0.045, 0.004), ("sang", "#D4FCFF", 2.4, -0.012, -0.001)]
    if vien:
        lop.append(("vien", CYAN, 1.1, 0.075, 0.008))
    kx = kz = None
    for ten, mau, manh, lech, dy in lop:
        o = B.chu(f"so_{ten}", chuoi, 0.14, B.phat(f"So_{ten}", mau, manh), col, (tam[0], tam[1] + dy, tam[2]), dam=FONT_SO)
        o.data.offset = 0.14 * lech
        if kx is None:
            bpy.context.view_layer.update()
            kx, kz = rong / o.dimensions.x, cao / o.dimensions.y
        o.scale = (kx, kz, 1)
        ra.append(o)
    if cung:
        net = B.phat("So_Cung", CYAN, 2.0)
        for s in (-1, 1):                                  # hai cung mảnh trên/dưới
            p = [(tam[0] + rong * 0.66 * u, tam[1] + 0.002, tam[2] + s * cao * (0.66 + 0.16 * (1 - u * u))) for u in (-1 + i / 12 for i in range(25))]
            ra.append(ong("so_cung", p, rong * 0.0045, net, col, 6))
        hat = B.phat("So_Hat", "#D4FCFF", 2.6)
        for hx, hz, r in ((-0.62, 0.55, 0.012), (-0.68, -0.25, 0.015), (0.65, 0.15, 0.013), (0.58, -0.62, 0.010)):
            x, z, r = tam[0] + hx * rong, tam[2] + hz * cao, r * rong
            ra.append(ong("so_hat", [(x - r, tam[1], z), (x, tam[1], z), (x + r, tam[1], z)], lambda t, r=r: r * (1 - abs(2 * t - 1) * 0.9), hat, col, 8))
    for o in ra:
        o.visible_shadow = False
    ld = bpy.data.lights.new("den_so", "POINT")
    ld.color, ld.energy, ld.shadow_soft_size, ld.use_shadow = (0.30, 0.90, 1.0), den * 2.2, 0.10, False
    d = bpy.data.objects.new("den_so", ld)
    col.objects.link(d)
    d.location = (tam[0], tam[1] - 0.14, tam[2] + 0.04)
    ra.append(d)
    return ra


# ---------------------------------------------------------------- đầu, tóc, râu
def dau(col, da, bieu_cam):
    o, prof = R._dau(da, col)
    m = R._vo_mat(prof, col, bieu_cam)
    m.data.materials[0] = F.tao_vat_lieu_mat_gneef(bieu_cam)
    return [o, m]


def _nhuom_toc(o, mau, dam):
    ms = [nhua(f"Toc_{mau[1:]}", mau, 0.55, 0.3), nhua(f"Toc_{dam[1:]}", dam, 0.6, 0.2)]
    for i in range(len(o.data.materials)):
        o.data.materials[i] = ms[min(i, 1)]
    return o


def toc_bob(col, o_dau):
    t = T.Toc(o_dau, 31)
    t.nham, t.rang = True, 0.0
    t.vom(tran=0.70, mai=-0.50, gay=-0.62, ben=0.22, dinh=0.22, sau=0.22, mep=0.06, n=96, m=20)

    def cong(a, c, e, n=18):
        return [V(a) * (1 - u) ** 2 + V(c) * 2 * u * (1 - u) + V(e) * u * u for u in (i / n for i in range(n + 1))]
    for s in (-1, 1):
        t.duong(cong((s * 0.04, 0.55, 1.05), (s * 0.55, 1.10, 0.95), (s * 0.92, 0.72, 0.22)), 0.24, 0.10, 0.6, 10, 2.5)      # mái rẽ hai bên trán
        t.duong(cong((s * 0.80, 0.30, 0.55), (s * 1.30, 0.30, -0.35), (s * 0.78, 0.55, -0.72)), 0.30, 0.16, 0.6, 10, 2.5)    # vai tóc tròn cuộn vào
    return _nhuom_toc(t.xuat(col), "#6B4226", "#573520")


def toc_re_ngoi(col, o_dau):
    t = T.Toc(o_dau, 17)
    t.nham, t.rang = True, 0.0
    t.vom(tran=0.72, mai=-0.05, gay=-0.55, ben=0.11, dinh=0.18, sau=0.12, mep=0.03, n=96, m=20)
    for s in (-1, 1):                                     # hai mái chảy từ đường ngôi giữa
        for k, (x1, z1) in enumerate(((0.92, 0.34), (0.62, 0.58))):
            g = [(s * 0.06, 0.45 - 0.2 * k, 1.04), (s * 0.45, 0.98, 1.02), (s * x1, 0.90, z1)]
            P_ = [V(g[0]) * (1 - u) ** 2 + V(g[1]) * 2 * u * (1 - u) + V(g[2]) * u * u for u in (i / 14 for i in range(15))]
            t.duong(P_, 0.20, 0.09, 0.6, 10, 2.5)
    return _nhuom_toc(t.xuat(col), "#3B261B", "#2F1E15")


def rau_quai_non(col):
    """Vỏ râu ôm quai hàm, chừa miệng; lên cao dần về hai mai."""
    mat = nhua("Rau_Bac", "#B9BCC2", 0.85, 0.1)
    bm = bmesh.new()
    nt, nz, goc = 48, 8, math.radians(112)
    hang = []
    for j in range(nz + 1):
        h = []
        for i in range(nt + 1):
            t = -goc + 2 * goc * i / nt
            k = min(1.0, max(0.0, (abs(t) - math.radians(34)) / math.radians(44)))
            tren = -0.158 + 0.20 * k * k * (3 - 2 * k)
            z = -0.232 + (tren + 0.232) * j / nz
            r = R.HEAD_R + 0.012 + 0.010 * math.sin(t * 23) * math.sin(j * 1.9) - (0.05 if j == 0 else 0.0)
            h.append(bm.verts.new((r * math.sin(t), -r * math.cos(t), R.HEAD_Z + z)))
        hang.append(h)
    for a, b in zip(hang, hang[1:]):
        for i in range(nt):
            bm.faces.new((a[i], a[i + 1], b[i + 1], b[i]))
    o = R._obj("rau", bm, [mat], col, goc_sac=80)
    md = o.modifiers.new("day", "SOLIDIFY")
    md.thickness, md.offset = 0.012, 0.0
    return o


# ---------------------------------------------------------------- người lớn R6
def nguoi(col, ten, bieu_cam, ao, tay_ao, quan, giay="#E9E6DF"):
    """Người khối R6. Trả về dict các nhóm vật + 'all'."""
    da = nhua("Phu_Da", "#FFD2A0", 0.52, 0.2, phat=0.09)
    v_ao, v_tay, v_quan = B.vai(f"{ten}_Ao", ao), B.vai(f"{ten}_Tay", tay_ao), B.vai(f"{ten}_Quan", quan, 0.12)
    v_giay = B.vai(f"{ten}_Giay", giay, 0.1)
    n = {"than": [], "dau": [], "tayR": [], "tayL": [], "chanR": [], "chanL": []}
    n["than"].append(B.khoi(f"{ten}_than", (0, 0, 1.05), (0.70, 0.35, 0.70), v_ao, col, 0.016, truc=2))
    for s, ben in ((-1, "R"), (1, "L")):
        n[f"tay{ben}"] += [B.khoi(f"{ten}_tay", (s * 0.527, 0, 1.12), (0.348, 0.35, 0.56), v_tay, col, 0.016, truc=2),
                           hop(f"{ten}_ban_tay", (s * 0.527, 0, 0.77), (0.344, 0.346, 0.14), da, col, 0.016)]
        n[f"chan{ben}"] += [B.khoi(f"{ten}_chan", (s * 0.176, 0, 0.40), (0.348, 0.35, 0.594), v_quan, col, 0.016, truc=2),
                            B.khoi(f"{ten}_giay", (s * 0.176, -0.014, 0.055), (0.35, 0.38, 0.11), v_giay, col, 0.028, truc=2)]
    n["dau"] += dau(col, da, bieu_cam)
    n["ten"] = ten
    return n


def _them(n, nhom, ds):
    n[nhom] += ds
    return ds


def me(col, bieu_cam="cuoi_nhe"):
    n = nguoi(col, "Me", bieu_cam, "#A8773B", "#A8773B", "#5B7286", "#D9D3C6")
    _them(n, "dau", [toc_bob(col, n["dau"][0])])
    trong = B.vai("Me_Somi", "#F3E9DA", 0.12)
    _them(n, "than", [B.lang_tru("me_somi", [(-0.11, 1.398), (0.11, 1.398), (0.035, 0.74), (-0.035, 0.74)], -0.1775, -0.1755, trong, col)])
    for s in (-1, 1):
        _them(n, "than", [ong("me_ve", [(s * 0.125, -0.180, 1.40), (s * 0.075, -0.181, 1.12), (s * 0.040, -0.180, 0.74)], 0.014, B.vai("Me_Ve", "#8C6030"), col, 8, dep=0.4)])
    return n


def thanh_nien(col, bieu_cam="cuoi_nhe"):
    n = nguoi(col, "Anh", bieu_cam, "#8E2430", "#1B1C22", "#C7AE86", "#2B2C33")
    _them(n, "dau", [toc_re_ngoi(col, n["dau"][0])])
    _them(n, "than", [ong("anh_co", [(-0.11, -0.178, 1.398), (0, -0.182, 1.33), (0.11, -0.178, 1.398)], 0.015, B.vai("Anh_Co", "#1B1C22"), col, 8)])
    return n


def ong_gia(col, bieu_cam="cuoi_nhe"):
    n = nguoi(col, "Ong", bieu_cam, "#5A3D28", "#D8CDBA", "#4A4F59", "#2C2E34")
    _them(n, "dau", [rau_quai_non(col)])
    soc = B.vai("Ong_Caro", "#B08B5E", 0.1)
    for x in (-0.26, -0.13, 0.13, 0.26):                  # kẻ caro trên gile
        _them(n, "than", [B.khoi("caro_d", (x, -0.1765, 1.05), (0.012, 0.003, 0.68), soc, col, 0.0)])
    for z in (0.80, 0.95, 1.10, 1.25):
        _them(n, "than", [B.khoi("caro_n", (0, -0.1772, z), (0.68, 0.003, 0.012), soc, col, 0.0)])
    _them(n, "than", [B.lang_tru("ong_somi", [(-0.12, 1.398), (0.12, 1.398), (0, 1.17)], -0.1795, -0.1785, B.vai("Ong_Somi", "#E6DCC9"), col)])
    return n


def dang(n, tay_phai=(0, 6, 0), tay_trai=(0, 6, 0), chan_phai=0, chan_trai=0, cui=0, nghieng=0):
    """tay = (đưa trước, dang ngang, khép vào) độ; chân = đưa trước; cui/nghieng đầu."""
    for ben, s, (truoc, ngang, vao) in (("R", -1, tay_phai), ("L", 1, tay_trai)):
        tam = V((s * 0.525, 0, 1.31))
        M = (Matrix.Rotation(math.radians(-s * vao), 4, "Z") @ Matrix.Rotation(math.radians(-truoc), 4, "X")
             @ Matrix.Rotation(math.radians(-s * ngang), 4, "Y"))
        B.dat(n[f"tay{ben}"], Matrix.Translation(tam) @ M @ Matrix.Translation(-tam))
    for ben, g in (("R", chan_phai), ("L", chan_trai)):
        quay(n[f"chan{ben}"], (0, 0, 0.70), -g, "X")
    if cui or nghieng:
        B.dat(n["dau"], Matrix.Translation((0, 0, 1.40)) @ Matrix.Rotation(math.radians(cui), 4, "X")
              @ Matrix.Rotation(math.radians(nghieng), 4, "Y") @ Matrix.Translation((0, 0, -1.40)))
    return n


def tat_ca(n):
    return [o for k in ("than", "dau", "tayR", "tayL", "chanR", "chanL") for o in n[k]]


def dat_nguoi(n, vi_tri, huong=0.0, ti_le=1.0):
    B.dat(tat_ca(n), Matrix.Translation(V(vi_tri)) @ Matrix.Rotation(math.radians(huong), 4, "Z") @ Matrix.Scale(ti_le, 4))
    return n


# ---------------------------------------------------------------- em bé quấn tã (~0.78m)
def dai_quan(col, ten, z0, z1, rong, noi_, mat, a=0.155, b=0.100, r=0.085):
    """Dải vải dẹt quấn chéo nửa trước khối tã (mặt cắt chữ nhật bo góc), dốc từ z0 sang z1."""
    cx, cy, rr = a - r, b - r, r + noi_
    diem = [(-cx - rr, cy + 0.02)]
    diem += [(-cx + rr * math.cos(t), -cy + rr * math.sin(t)) for t in (math.pi * (1 + 0.5 * i / 8) for i in range(9))]
    diem += [(cx + rr * math.cos(t), -cy + rr * math.sin(t)) for t in (math.pi * (1.5 + 0.5 * i / 8) for i in range(9))]
    diem += [(cx + rr, cy + 0.02)]
    bm = bmesh.new()
    hang = []
    for x, y in diem:
        u = min(1.0, max(0.0, (x + a) / (2 * a)))
        z = z0 + (z1 - z0) * u
        hang.append((bm.verts.new((x, y, z - rong / 2)), bm.verts.new((x, y, z + rong / 2))))
    for p, q in zip(hang, hang[1:]):
        bm.faces.new((p[0], q[0], q[1], p[1]))
    o = R._obj(ten, bm, [mat], col, goc_sac=80)
    R.P.uv_met(o, truc=0)
    md = o.modifiers.new("day", "SOLIDIFY")
    md.thickness, md.offset = 0.006, 0.0
    return o

def _mu_len(col, mau, z_tam):
    """Mũ len chỏm tròn, vành dày."""
    len_ = B.vai(f"Mu_{mau[1:]}", mau, 0.12)
    trang = B.vai("Mu_Vanh", "#F1ECE2", 0.10)
    bm = bmesh.new()
    n, r0, z0, h = 48, 0.180, z_tam + 0.108, 0.105
    vong = [[bm.verts.new((math.cos(math.tau * j / n) * r0 * math.cos(a), math.sin(math.tau * j / n) * r0 * math.cos(a), z0 + h * math.sin(a))) for j in range(n)]
            for a in (math.radians(84) * i / 8 for i in range(9))]
    for a, b in zip(vong, vong[1:]):
        for j in range(n):
            bm.faces.new((a[j], a[(j + 1) % n], b[(j + 1) % n], b[j]))
    bm.faces.new(vong[-1])
    o = R._obj("mu", bm, [len_], col, goc_sac=80)
    R.P.uv_met(o, truc=2)
    vanh = ong("vanh_mu", [(0.178 * math.cos(math.tau * i / 160), 0.178 * math.sin(math.tau * i / 160), z0) for i in range(160)],
               lambda u: 0.028 + 0.006 * abs(math.sin(u * math.pi * 30)), trang, col, 12, kin=True)
    num = tru("num_mu", 0.032, z0 + h - 0.008, z0 + h + 0.036, trang, col, 0.015)
    return [o, vanh, num]


# ---- bộ mặt em bé 512x512 (toạ độ ảnh 0..1, gốc trên-trái)
FACES_DIR = Path(__file__).resolve().parents[1] / "assets" / "faces_gneef"
MAT_BE = {"cuoi_nhe": "baby_vui", "cuoi_tit": "baby_cuoi", "o_do": "baby_ngac", "lo_lang_gon_song": "baby_meu",
          "can_rang_nham_mat": "baby_nhan", "nham_mat_u_u": "baby_ngu"}


def _ve_mat_be(ten, n=512):
    g = (np.arange(n, dtype=np.float32) + 0.5) / n
    X, Y = np.meshgrid(g, g)
    anh = np.zeros((n, n, 4), dtype=np.float32)
    px = 1.0 / n

    def to(do_phu, mau):
        a = np.clip(do_phu, 0, 1)[..., None]
        moi = a + anh[..., 3:] * (1 - a)
        anh[..., :3] = (np.array(mau, np.float32) / 255 * a + anh[..., :3] * anh[..., 3:] * (1 - a)) / np.maximum(moi, 1e-6)
        anh[..., 3:] = moi

    def elip(cx, cy, rx, ry, mau, alpha=1.0, mem=0.0):
        d = (np.sqrt(((X - cx) / rx) ** 2 + ((Y - cy) / ry) ** 2) - 1) * min(rx, ry)
        to(alpha * np.clip(0.5 - d / max(px, mem), 0, 1), mau)

    def net(diem, day, mau):
        d = np.full(X.shape, 9.0, np.float32)
        for (ax, ay), (bx, by) in zip(diem, diem[1:]):
            vx, vy = bx - ax, by - ay
            t = np.clip(((X - ax) * vx + (Y - ay) * vy) / (vx * vx + vy * vy + 1e-9), 0, 1)
            d = np.minimum(d, np.hypot(X - ax - vx * t, Y - ay - vy * t))
        to(0.5 - (d - day / 2) / px, mau)

    def cong(p0, c, p1):
        return [tuple((1 - t) ** 2 * p0[k] + 2 * t * (1 - t) * c[k] + t * t * p1[k] for k in (0, 1)) for t in (i / 20 for i in range(21))]

    muc, hong, moi, trang = (30, 22, 24), (255, 120, 130), (122, 40, 46), (255, 255, 255)
    ex, ey, my = (0.372, 0.628), 0.490, 0.598
    for x in (0.292, 0.708):
        elip(x, 0.578, 0.060, 0.038, hong, 0.55, 0.030)
    if ten in ("baby_vui", "baby_ngac", "baby_meu"):
        for x in ex:
            elip(x, ey, 0.056, 0.063, muc)
            elip(x + 0.019, ey - 0.023, 0.019, 0.019, trang)
            elip(x - 0.022, ey + 0.026, 0.008, 0.008, trang, 0.9)
    elif ten == "baby_cuoi":
        for x in ex:
            net(cong((x - 0.060, ey + 0.020), (x, ey - 0.070), (x + 0.060, ey + 0.020)), 0.022, muc)
    elif ten == "baby_ngu":
        for x in ex:
            net(cong((x - 0.062, ey - 0.008), (x, ey + 0.066), (x + 0.062, ey - 0.008)), 0.020, muc)
    else:                                                  # nhăn mặt: mắt nheo > <
        for x, s in ((ex[0], 1), (ex[1], -1)):
            net([(x - s * 0.052, ey - 0.042), (x + s * 0.040, ey), (x - s * 0.052, ey + 0.040)], 0.022, muc)
    if ten == "baby_vui":
        net(cong((0.458, my - 0.006), (0.5, my + 0.062), (0.542, my - 0.006)), 0.018, muc)
    elif ten == "baby_cuoi":
        elip(0.5, my + 0.012, 0.048, 0.040, moi)
        elip(0.5, my + 0.030, 0.028, 0.017, (236, 120, 132))
    elif ten == "baby_ngac":
        elip(0.5, my + 0.016, 0.032, 0.036, muc)
        elip(0.5, my + 0.018, 0.020, 0.024, moi)
    elif ten == "baby_meu":
        net([(0.445 + 0.110 * i / 40, my + 0.018 + 0.011 * math.sin(i / 40 * math.tau * 2)) for i in range(41)], 0.017, muc)
    elif ten == "baby_nhan":
        elip(0.5, my + 0.030, 0.040, 0.030, muc)
        elip(0.5, my + 0.034, 0.027, 0.019, moi)
    else:
        net(cong((0.470, my + 0.004), (0.5, my + 0.040), (0.530, my + 0.004)), 0.015, muc)
    return anh


def mat_lieu_be(bieu_cam):
    ten = MAT_BE[bieu_cam]
    if f"Be_Face_{ten}" in bpy.data.materials:
        return bpy.data.materials[f"Be_Face_{ten}"]
    FACES_DIR.mkdir(parents=True, exist_ok=True)
    duong = FACES_DIR / f"{ten}.png"
    im = bpy.data.images.new(ten, 512, 512, alpha=True)
    im.pixels.foreach_set(_ve_mat_be(ten)[::-1].ravel().astype(np.float32))
    im.filepath_raw, im.file_format = str(duong), "PNG"
    im.save()
    m = F.tao_vat_lieu_mat_gneef("cuoi_nhe").copy()
    m.name = f"Be_Face_{ten}"
    t = next(n for n in m.node_tree.nodes if n.type == "TEX_IMAGE")
    t.image = bpy.data.images.load(str(duong), check_existing=False)
    return m


def dau_be(col, da, bieu_cam):
    """Đầu bầu tròn (bo góc lớn), tâm ở (0,0,HEAD_Z)."""
    r, h, bo = R.HEAD_R, R.HEAD_H / 2, 0.135
    prof = [(r - bo + bo * math.cos(a), -h + bo + bo * math.sin(a)) for a in (math.radians(-88 + 88 * i / 10) for i in range(11))]
    prof += [(r + 0.010, -0.020)]
    prof += [(r - bo + bo * math.cos(a), h - bo + bo * math.sin(a)) for a in (math.radians(88 * i / 10) for i in range(11))]
    bm = bmesh.new()
    n = 64
    vong = [[bm.verts.new((rr * math.sin(math.tau * j / n), -rr * math.cos(math.tau * j / n), R.HEAD_Z + z)) for j in range(n)] for rr, z in prof]
    for a, b in zip(vong, vong[1:]):
        for j in range(n):
            bm.faces.new((a[j], a[(j + 1) % n], b[(j + 1) % n], b[j]))
    bm.faces.new(vong[0][::-1])
    bm.faces.new(vong[-1])
    o = R._obj("dau_be", bm, [da], col, goc_sac=60)
    m = R._vo_mat(prof, col, "cuoi_nhe")
    m.data.materials[0] = mat_lieu_be(bieu_cam)
    return [o, m]


def em_be(col, bieu_cam, mau_ao, mau_mu="#57C7C0", so=None, rong_so=0.34, cao_so=0.085):
    """Sơ sinh: đầu to, thân nhỏ. Đế z=0, cao ~0.74m, mặt -Y."""
    da = nhua("Phu_Da", "#FFD2A0", 0.52, 0.2, phat=0.09)
    ao = B.vai(f"Be_{mau_ao[1:]}", mau_ao, 0.12)
    ta = B.vai("Be_Ta", "#EFE7D6", 0.17)
    ds = [B.khoi("be_ta", (0, 0, 0.100), (0.205, 0.145, 0.200), ta, col, 0.068, truc=2),
          B.khoi("be_than", (0, 0, 0.262), (0.220, 0.145, 0.175), ao, col, 0.055, truc=2)]
    bang = B.vai("Be_Bang", "#F6EFDF", 0.17)
    for k, (z0, z1) in enumerate(((0.048, 0.092), (0.100, 0.052), (0.082, 0.132), (0.148, 0.102), (0.135, 0.172))):
        ds.append(dai_quan(col, f"be_bang_{k}", z0, z1, 0.032, 0.0028 + 0.0010 * k, bang, a=0.1025, b=0.0725, r=0.058))
    for s in (-1, 1):
        q = Matrix.Rotation(math.radians(-s * 26), 4, "Y")
        ds.append(B.khoi("be_tay", (s * 0.135, -0.010, 0.252), (0.062, 0.080, 0.130), ao, col, 0.028, truc=2, xoay=q))
        ds.append(hop("be_ban_tay", (s * 0.166, -0.010, 0.186), (0.055, 0.070, 0.050), da, col, 0.024, xoay=q))
    z_dau, k_dau = 0.485, 0.78
    d = dau_be(col, da, bieu_cam)
    B.dat(d, Matrix.Translation((0, 0, z_dau)) @ Matrix.Scale(k_dau, 4) @ Matrix.Translation((0, 0, -R.HEAD_Z)))
    ds += d + _mu_len(col, mau_mu, z_dau)
    if so:
        ds += so_nguc(col, so, (0, -0.100, 0.255), rong_so, cao_so, den=0.55)
    return ds


# ---------------------------------------------------------------- nôi (tâm gốc, dài theo Y, đầu về +Y)
def noi(col, y_tam=0.0):
    go = B.go("Noi_Go", "#DDB783", (0.45, 0.55), 0.6)
    dem = B.vai("Noi_Dem", "#F4F1EA", 0.13)
    bong = B.vai("Noi_Bong", "#FBF9F4", 0.06)
    ds = [B.khoi("noi_day", (0, 0, 0.215), (0.78, 0.90, 0.07), go, col, 0.014, truc=1),
          B.khoi("noi_dem", (0, 0, 0.300), (0.72, 0.84, 0.10), dem, col, 0.045, truc=2),
          B.khoi("noi_goi", (0, 0.235, 0.362), (0.50, 0.28, 0.085), B.vai("Noi_Goi", "#FBF8F1", 0.12), col, 0.042, truc=2)]
    for sx in (-1, 1):
        for sy in (-1, 1):
            ds.append(tru("noi_tru", 0.030, 0.0, 0.50, go, col, 0.012, (sx * 0.40, sy * 0.46), 20))
            R.P.uv_met(ds[-1], truc=2)
        ds.append(B.khoi("noi_thanh_doc", (sx * 0.40, 0, 0.445), (0.040, 0.90, 0.045), go, col, 0.016, truc=1))
        ds.append(B.khoi("noi_thanh_ngang", (0, sx * 0.46, 0.445), (0.78, 0.040, 0.045), go, col, 0.016, truc=0))
    cau = [(s * 0.335, -0.395 + 0.0608 * i) for s in (-1, 1) for i in range(14)] + [(x * 0.0655, -0.405) for x in range(-4, 5)]
    for i, (x, y) in enumerate(cau):
        bm = bmesh.new()
        bmesh.ops.create_icosphere(bm, subdivisions=3, radius=0.034, matrix=Matrix.Translation((x, y, 0.372)))
        ds.append(R._obj("noi_pom", bm, [bong], col, goc_sac=80))
    B.dat(ds, Matrix.Translation((0, y_tam, 0)))
    return ds


def be_trong_noi(col, y_tam, bieu_cam, mau_ao, mau_mu, so):
    """Nôi + bé nằm ngửa lọt thỏm, chăn bông đắp tới ngực."""
    noi(col, y_tam)
    be = em_be(col, bieu_cam, mau_ao, mau_mu, so, rong_so=0.36, cao_so=0.090)
    # nằm ngửa: mặt trước -> +Z, đầu -> +Y
    B.dat(be, Matrix.Translation((0, y_tam - 0.375, 0.432)) @ Matrix.Rotation(math.radians(-90), 4, "X"))
    mau = B.vai("Noi_Chan", "#7FA9CC", 0.30)
    chan = B.khoi("noi_chan", (0, y_tam - 0.292, 0.425), (0.54, 0.215, 0.185), mau, col, 0.085, truc=1)
    chi = B.vai("Noi_Chi", "#E8EFF5", 0.1)
    for y in (y_tam - 0.345, y_tam - 0.255):             # hai đường chỉ chần mảnh
        ong("noi_chi", [(-0.255, y, 0.480), (-0.200, y, 0.516), (0.0, y, 0.520), (0.200, y, 0.516), (0.255, y, 0.480)], 0.004, chi, col, 8)
    B.khoi("noi_gap", (0, y_tam - 0.188, 0.505), (0.52, 0.052, 0.036), B.vai("Noi_Gap", "#EFE9DC", 0.14), col, 0.016, truc=0)
    return be + [chan]


# ---------------------------------------------------------------- bánh sinh nhật "13" (đế z=0, mặt -Y)
def banh_sinh_nhat(col):
    teal = B.vai("Don_Teal", "#1E6B7B", 0.12)
    kem = nhua("Banh_Kem", "#FFF6E6", 0.55, 0.25, phat=0.05)
    do = nhua("Banh_Do", "#D2262F", 0.35, 0.4, phat=0.05)
    trang = nhua("Nen_Trang", "#FFFFFF", 0.4, 0.3, phat=0.25)
    ds = [tru("don_mat", 0.27, 0.355, 0.40, teal, col, 0.014),
          tru("don_chan", 0.055, 0.02, 0.36, teal, col, 0.01),
          tru("don_de", 0.17, 0.0, 0.035, teal, col, 0.012),
          tru("dia", 0.235, 0.40, 0.414, trang, col, 0.005),
          tru("banh_1", 0.200, 0.414, 0.534, kem, col, 0.022),
          tru("banh_2", 0.140, 0.534, 0.624, kem, col, 0.018)]
    for r, z, n, cham in ((0.188, 0.536, 26, 0.0135), (0.130, 0.626, 18, 0.0125)):
        for i in range(n):
            t = math.tau * i / n
            ds.append(ong("cham", [(r * math.cos(t) + d, r * math.sin(t), z) for d in (-cham, 0, cham)],
                          lambda u, c=cham: c * (1 - abs(2 * u - 1) * 0.8), do, col, 10))
    for so_, x in (("1", -0.052), ("3", 0.052)):
        for ten, mat, lech, y in (("do", do, 0.0, -0.012), ("vien", trang, 0.075, 0.0)):
            o = B.chu(f"nen_{ten}", so_, 0.17, mat, col, (x, y, 0.695), day=0.009, dam=FONT_SO)
            o.data.offset = 0.17 * lech * 0.5
            ds.append(o)
        ds.append(ong("bac", [(x, -0.006, 0.755), (x, -0.006, 0.772)], 0.003, nhua("Nen_Bac", "#333333", 0.8), col, 6))
        ds.append(ong("lua", [(x, -0.006, 0.768 + h) for h in (0, 0.012, 0.028, 0.046, 0.062)],
                      lambda u: max(0.002, 0.021 * math.sin(math.pi * min(1, u * 0.85 + 0.12)) * (1 - u * 0.45)), B.phat("Lua_Nen", "#FFB52E", 5.0), col, 12))
    ld = bpy.data.lights.new("den_nen", "POINT")
    ld.color, ld.energy, ld.shadow_soft_size, ld.use_shadow = (1.0, 0.62, 0.22), 2.0, 0.06, False
    d = bpy.data.objects.new("den_nen", ld)
    col.objects.link(d)
    d.location = (0, -0.10, 0.83)
    ds.append(d)
    return ds


# ---------------------------------------------------------------- ghế bành gỗ dày (mặt trước -Y, mặt ngồi z=0.50)
def ghe_banh(col):
    g = B.go("Go_GheBanh", "#7A4A26", (0.40, 0.50), 0.7)
    dem = B.vai("Ghe_Dem", "#8C3B2E", 0.12)
    ds = [B.khoi("gb_ngoi", (0, 0.02, 0.43), (1.72, 0.66, 0.11), g, col, 0.025, truc=0),
          B.khoi("gb_dem", (0, 0.0, 0.490), (1.40, 0.56, 0.055), dem, col, 0.024, truc=0),
          B.khoi("gb_tua", (0, 0.36, 1.02), (1.52, 0.12, 1.12), g, col, 0.035, truc=2),
          B.khoi("gb_tua_dem", (0, 0.288, 1.04), (1.28, 0.05, 0.88), dem, col, 0.022, truc=0),
          B.khoi("gb_mui", (0, 0.36, 1.61), (1.66, 0.17, 0.13), g, col, 0.055, truc=0)]
    for s in (-1, 1):
        ds += [B.khoi("gb_tay", (s * 0.83, -0.01, 0.815), (0.23, 0.80, 0.11), g, col, 0.045, truc=1),
               B.khoi("gb_tru", (s * 0.84, -0.32, 0.585), (0.15, 0.13, 0.36), g, col, 0.030, truc=2),
               B.khoi("gb_van", (s * 0.87, 0.06, 0.62), (0.07, 0.56, 0.30), g, col, 0.018, truc=1)]
        for sy in (-0.25, 0.31):
            ds.append(B.khoi("gb_chan", (s * 0.78, sy, 0.19), (0.14, 0.14, 0.38), g, col, 0.030, truc=2))
    return ds


def hao_quang(col, tam, rx, rz, manh=1.6):
    """Viền sáng cyan mảnh quanh số."""
    vong = [(tam[0] + rx * math.cos(t), tam[1], tam[2] + rz * math.sin(t)) for t in (math.tau * i / 64 for i in range(64))]
    o = ong("hao_quang", vong, 0.0065, B.phat("So_HaoQuang", CYAN, manh), col, 8, kin=True)
    o.visible_shadow = False
    return [o]
