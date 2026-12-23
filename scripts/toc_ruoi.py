"""10 mẫu tóc cho Ruồi. Khối phồng tròn (vòm ôm đầu) + lọn vát to, mặt phẳng rõ cạnh như video @Gneef.

Toạ độ chuẩn: bán kính đầu = 1, tâm đầu = 0, mặt nhìn +Y (lật lại khi xuất). x < 0 sau lật là bên phải màn hình.
Mốc dọc: đỉnh sọ 0.89 | gọng kính 0.45 | mắt 0.13. Đỉnh tóc theo video ~1.8, nửa rộng ~1.5.
"""
from __future__ import annotations

import math
import random

import bmesh

import ruoi_gneef as R

V = R.V
TAU = 2 * math.pi


def _muot(k):
    k = max(0.0, min(1.0, k))
    return k * k * (3 - 2 * k)


class Toc:
    def __init__(s, dau, seed):
        s.H, s.bm, s.r = R._Da(dau), bmesh.new(), random.Random(seed)
        s.i = 0

    def u(s, a=0.1):
        return s.r.uniform(-a, a)

    def vom(s, tran=0.74, mai=-0.14, gay=-0.58, ben=0.30, dinh=0.62, sau=0.42, mep=0.05, n=48, m=10):
        """Vòm tóc: mép chân tóc (trán/mai/gáy) + độ phồng hai bên, đỉnh, sau gáy."""
        def chan(x, y):
            rang = s.rang * abs(math.sin(x * 10.5 + 0.7))          # mép trán răng cưa, không thẳng như băng đô
            if y > 0.72:
                return tran + rang
            k = _muot((0.72 - y) / 0.34)
            g = _muot((-0.35 - y) / 0.45)
            return tran + rang * (1 - k) + (mai - tran) * k + (gay - mai) * g

        vs = []
        for j in range(m + 1):
            h = []
            for i in range(n):
                x, y = math.cos(TAU * i / n), math.sin(TAU * i / n)
                e0 = math.atan(chan(x, y))
                t = j / m
                el = e0 + (math.pi / 2 - e0) * t
                phong = ben + (sau - ben) * max(0, -y) - (ben - 0.12) * max(0, y) ** 3
                off = mep + (phong - mep) * _muot(t * 2.6)
                off = off + (dinh - off) * _muot((math.sin(el) - 0.45) / 0.55)
                h.append(s.bm.verts.new(s.H.p((x * math.cos(el), y * math.cos(el), math.sin(el) + 1e-4), off)))
            vs.append(h)
        for a, b in zip(vs, vs[1:]):
            for i in range(n):
                s.bm.faces.new((a[i], a[(i + 1) % n], b[(i + 1) % n], b[i])).material_index = 0

    def duong(s, P, rong, day, dau=0.6, canh=4, nhon=1.6):
        """Một lọn theo đường điểm cho sẵn."""
        s.i += 1
        rong, day = rong * 1.18, day * 1.15
        n, vong = len(P), []
        for i, p in enumerate(P):
            t = i / (n - 1)
            T = (P[min(i + 1, n - 1)] - P[max(i - 1, 0)]).normalized()
            ra = V((p.x, p.y, p.z - 0.1))
            ra = (ra - T * ra.dot(T)).normalized()
            ng = T.cross(ra).normalized()
            k = min(1, dau + (1 - dau) * min(1, t / 0.25) ** 0.7) * max(0.04, 1 - max(0, (t - 0.4) / 0.6) ** nhon)
            vong.append([s.bm.verts.new(p + ng * (math.cos(TAU * j / canh) * rong * k) + ra * (math.sin(TAU * j / canh) * day * k)) for j in range(canh)])
        for a, b in zip(vong, vong[1:]):
            for j in range(canh):
                s.bm.faces.new((a[j], a[(j + 1) % canh], b[(j + 1) % canh], b[j])).material_index = s.i % 2
        for v in (vong[0][::-1], vong[-1]):
            s.bm.faces.new(v).material_index = s.i % 2

    def lon(s, A, M, B, off, rong=0.28, day=0.14, doan=7, **k):
        """Lọn ôm đầu từ hướng A qua M tới B; off = độ phồng (gốc, giữa, ngọn) — ngọn lớn = vểnh đuôi."""
        P = []
        for i in range(doan + 1):
            t = i / doan
            P.append(s.H.p(R._bz(A, M, B, t), off[0] * (1 - t) ** 2 + off[1] * 2 * t * (1 - t) + off[2] * t * t))
        s.duong(P, rong, day, **k)

    def vanh(s, n, z0, z1, off, rong=0.28, day=0.14, tu=0.40, xoay=0.0, lech=0.10, dai=0.10, goc=0.3, **k):
        """Một vành lọn quanh đầu (chừa mặt: y < tu), rủ từ z0 xuống z1."""
        for i in range(n):
            a = TAU * (i + 0.5) / n + s.u(lech)
            x, y = math.cos(a), math.sin(a)
            if y > tu:
                continue
            b = a + xoay
            s.lon((x * goc, y * goc, z0), (x, y, (z0 + z1) / 2 + 0.25), (math.cos(b), math.sin(b), z1 + s.u(dai)), off, rong, day, **k)

    nham = False
    rang = 0.09

    def xuat(s, col):
        for v in s.bm.verts:
            v.co = V((-v.co.x * R.HEAD_R, -v.co.y * R.HEAD_R, R.HEAD_Z + v.co.z * R.HEAD_R))
        mats = [R.nhua("Ruoi_Toc", "#1C1C20", 0.38, 0.4), R.nhua("Ruoi_Toc_Dam", "#17171C", 0.46, 0.3)]
        if s.nham:
            mats = [R.nhua("Ruoi_Dinh", "#141417", 0.62, 0.22), R.nhua("Ruoi_Dinh_Dam", "#141417", 0.62, 0.22)]
        return R._obj("ruoi_toc", s.bm, mats, col, smooth=True, goc_sac=30)

    def ahoge(s, z=1.55):
        cp = [V((0.05, -0.05, z)), V((0.02, -0.08, z + 0.55)), V((0.25, 0.02, z + 0.75)), V((0.55, 0.10, z + 0.50))]
        s.duong([cp[0] * (1 - t) ** 3 + cp[1] * 3 * t * (1 - t) ** 2 + cp[2] * 3 * t * t * (1 - t) + cp[3] * t ** 3 for t in (i / 12 for i in range(13))],
                0.10, 0.07, 0.9)


# ---------------------------------------------------------------- 10 kiểu
def mai_cheo(t):
    """Giống nhân vật trong video: phồng tròn, mái vắt chéo che nhẹ một bên, đuôi vểnh."""
    t.vom(dinh=0.76, ben=0.36, sau=0.50)
    for x0, x1, z1 in ((-0.55, 0.00, 0.62), (-0.60, 0.35, 0.50), (-0.55, 0.65, 0.34), (-0.45, 0.95, 0.20), (-0.30, 1.05, 0.55)):
        t.lon((x0, 0.25, 1), (x0 * 0.4 + x1 * 0.3, 1, 1.05), (x1, 0.9, z1), (0.45, 0.55, 0.20), 0.30, 0.13)
    for x1, z1 in ((-0.95, 0.30), (-0.70, 0.62)):
        t.lon((-0.55, 0.20, 1), (-0.9, 0.7, 0.95), (x1, 0.8, z1), (0.45, 0.50, 0.28), 0.26, 0.13)
    t.vanh(11, 1.0, -0.05, (0.40, 0.55, 0.45), 0.32, 0.15, tu=0.35, xoay=0.15)
    t.vanh(9, 0.7, -0.45, (0.25, 0.42, 0.40), 0.27, 0.12, tu=0.05)
    for a in (0.3, 1.9, 3.6, 5.0):
        d = (math.cos(a), math.sin(a) - 0.3)
        t.lon((0, -0.2, 1), (d[0] * 0.5, d[1] * 0.5, 1), (d[0], d[1], 0.8), (0.55, 0.80, 0.85), 0.20, 0.11)


def roi_ahoge(t):
    """Rối xù, mái nhọn lởm chởm, một sợi ahoge."""
    t.vom(tran=0.72, dinh=0.70, ben=0.34)
    for i in range(7):
        x = -0.9 + 0.3 * i + t.u(0.08)
        t.lon((x * 0.5, 0.2, 1), (x, 0.95, 1.05), (x + t.u(0.22), 1, 0.55 + t.u(0.12)), (0.40, 0.48 + t.u(0.08), 0.18), 0.23, 0.12)
    for n, z0, z1, off, xo in ((12, 1.0, 0.35, (0.40, 0.62, 0.72), 0.35), (11, 0.9, -0.15, (0.35, 0.52, 0.55), -0.30), (9, 0.6, -0.50, (0.22, 0.38, 0.45), 0.2)):
        t.vanh(n, z0, z1, off, 0.25, 0.13, tu=0.35, xoay=xo, lech=0.2, dai=0.18)
    t.ahoge()


def nam_tron(t):
    """Úp nấm tròn trịa, mái bằng ngang trán, mượt và gọn."""
    t.vom(tran=0.70, mai=-0.10, gay=-0.45, ben=0.36, dinh=0.55, sau=0.44, n=40, m=12)
    for i in range(11):
        x = -1.0 + 0.2 * i
        t.lon((x * 0.45, 0.1, 1), (x * 0.9, 0.9, 1.1), (x, 1, 0.56 - 0.10 * x * x), (0.56, 0.52, 0.16), 0.17, 0.10, nhon=3.5)
    t.vanh(20, 1.0, -0.12, (0.54, 0.58, 0.22), 0.24, 0.11, tu=0.45, lech=0.02, dai=0.03, nhon=3.5)


def hai_mai(t):
    """Rẽ ngôi giữa, hai mái vòm chữ M ôm trán (phong cách nam Hàn)."""
    t.vom(tran=0.82, dinh=0.52)
    for s in (-1, 1):
        for i, (xb, zb, o) in enumerate(((0.55, 0.62, 0.30), (0.85, 0.42, 0.28), (1.05, 0.15, 0.30), (1.05, 0.60, 0.42))):
            t.lon((s * 0.04, 0.45 - 0.18 * i, 1), (s * (0.45 + 0.1 * i), 0.95 - 0.12 * i, 1.25), (s * xb, 0.85 - 0.2 * i, zb), (0.30, 0.72 - 0.04 * i, o), 0.30, 0.14, doan=9)
        for i in range(4):
            y = 0.1 - 0.28 * i
            t.lon((s * 0.05, y, 1), (s * 0.8, y, 1.1), (s, y - 0.1, -0.10 - 0.08 * i), (0.45, 0.60, 0.34), 0.30, 0.13)
    t.vanh(10, 0.8, -0.45, (0.30, 0.45, 0.34), 0.28, 0.13, tu=-0.45)


def vuot_dung(t):
    """Mái vuốt dựng phồng lên trên rồi hất ra sau (quiff), trán thoáng."""
    t.vom(tran=0.78, ben=0.22, dinh=0.48)
    for i in range(7):
        x = -0.72 + 0.24 * i
        t.lon((x * 0.9, 0.95, 0.72), (x, 1.05, 2.3), (x * 0.8 + 0.25, -0.45, 1.0), (0.08, 0.95 - 0.25 * abs(x), 0.45), 0.24, 0.17, doan=10)
    for s in (-1, 1):
        for i in range(3):
            t.lon((s * 0.75, 0.75 - 0.25 * i, 0.85 - 0.1 * i), (s * 1.1, -0.1, 0.8 - 0.3 * i), (s * 0.7, -1, 0.35 - 0.35 * i), (0.10, 0.34, 0.24), 0.24, 0.10)
    t.vanh(9, 1.0, -0.40, (0.40, 0.45, 0.24), 0.28, 0.12, tu=-0.45)


def dinh_nhon(t):
    """Chỏm nhọn tua tủa, cá tính, năng động."""
    t.vom(tran=0.74, mai=-0.05, ben=0.22, dinh=0.45)
    for vang, el, n, cao in ((0, 0.45, 12, 0.60), (1, 0.85, 9, 0.75), (2, 1.25, 5, 0.85)):
        for i in range(n):
            a = TAU * (i + 0.5 * vang) / n + t.u(0.12)
            d = V((math.cos(a) * math.cos(el), math.sin(a) * math.cos(el), math.sin(el)))
            if d.y > 0.55 and d.z < 0.75:
                continue
            g = t.H.p(d, 0.20)
            h = (d + V((0, -0.25, 0.35))).normalized()
            L = cao + t.u(0.12)
            t.duong([R._bz(g - d * 0.1, g + d * L * 0.65, g + h * L, k / 7) for k in range(8)], 0.27, 0.19, 0.95, nhon=1.0)
    for i in range(6):
        x = -0.75 + 0.3 * i
        t.lon((x * 0.6, 0.35, 1), (x, 0.95, 1.05), (x + 0.12, 1, 0.66 + t.u(0.08)), (0.35, 0.42, 0.28), 0.19, 0.11)


def xoan(t):
    """Xoăn bồng: nhiều lọn uốn móc câu, đầu tròn đầy."""
    t.vom(tran=0.72, dinh=0.45, ben=0.24, sau=0.34)
    N = 70
    for i in range(N):
        z = 1 - 1.35 * (i + 0.5) / N
        a = i * 2.39996
        rr = math.sqrt(max(0.0, 1 - z * z))
        d = V((math.cos(a) * rr, math.sin(a) * rr, z)).normalized()
        if (d.y > 0.45 and d.z < 0.62) or (d.y > 0.0 and d.z < 0.0):
            continue
        g = t.H.p(d, 0.26 + 0.16 * max(0, d.z))
        x = d.cross(V((0.2, 0.1, 1))).normalized()
        y = d.cross(x).normalized()
        q, pha = 0.23 + t.u(0.04), t.r.uniform(0, TAU)
        P = [g + (x * math.cos(pha + k * 0.55) + y * math.sin(pha + k * 0.55)) * q * (1 - k / 16) + d * (0.03 * k) for k in range(11)]
        t.duong(P, 0.17, 0.14, 0.7, 6, 2.0)


def re_ngoi_7_3(t):
    """Rẽ ngôi lệch 7/3, chải gọn, mái vắt một bên — học sinh chỉn chu."""
    t.vom(tran=0.80, mai=-0.10, ben=0.22, dinh=0.46, sau=0.34, n=40, m=12)
    for i in range(6):
        y = 0.82 - 0.30 * i
        t.lon((-0.45, y * 0.8, 1), (0.35, min(1, y + 0.2), 1.35), (1, y * 0.8, 0.45 - 0.10 * i), (0.24, 0.62 - 0.03 * i, 0.24), 0.25, 0.12, doan=9, nhon=2.6)
        t.lon((-0.52, y * 0.8, 1), (-0.9, y, 0.95), (-1, y - 0.1, 0.20 - 0.08 * i), (0.24, 0.42, 0.20), 0.22, 0.10, nhon=2.6)
    t.lon((-0.42, 0.55, 1), (0.25, 1.1, 1.15), (0.95, 0.85, 0.52), (0.25, 0.55, 0.22), 0.20, 0.11, doan=9)
    t.vanh(12, 0.6, -0.42, (0.22, 0.34, 0.20), 0.24, 0.10, tu=-0.3)


def undercut(t):
    """Hai bên cạo sát, đỉnh dày hất chéo — gọn mà ngầu."""
    t.vom(tran=0.78, mai=-0.05, gay=-0.40, ben=0.07, dinh=0.34, sau=0.10, mep=0.02)
    for i in range(6):
        y = 0.70 - 0.28 * i
        t.lon((-0.60, y, 0.85), (0.05, y + 0.25, 1.9), (0.95, y + 0.15, 0.85 - 0.05 * i), (0.10, 0.62, 0.30), 0.27, 0.17, doan=10)
    for i, x in enumerate((-0.35, 0.0, 0.35, 0.68)):
        t.lon((x - 0.35, 0.35, 1), (x, 1.0, 1.55), (x + 0.45, 0.95, 0.72 - 0.06 * i), (0.15, 0.62, 0.20), 0.22, 0.13, doan=9)


def duoi_soi(t):
    """Wolf cut: đỉnh phồng nhiều tầng, gáy dài tỉa nhọn xuống cổ."""
    t.vom(tran=0.72, mai=-0.05, gay=-0.60, ben=0.30, dinh=0.55, sau=0.45)
    for i in range(6):
        x = -0.75 + 0.3 * i
        t.lon((x * 0.3, 0.2, 1), (x, 0.95, 1.1), (x * 1.3, 0.95, 0.50 - 0.28 * x * x), (0.40, 0.50, 0.18), 0.23, 0.12)
    t.vanh(11, 1.0, 0.10, (0.45, 0.62, 0.55), 0.30, 0.15, tu=0.4)
    t.vanh(11, 0.8, -0.55, (0.30, 0.48, 0.48), 0.27, 0.12, tu=0.25, dai=0.12)
    for i in range(9):
        a = math.pi * (1.12 + 0.76 * i / 8)
        x, y = math.cos(a), math.sin(a)
        g = t.H.p((x, y, -0.2), 0.30)
        cuoi = V((x * 1.15, y * 1.25, -1.55 + t.u(0.18)))
        t.duong([R._bz(g, V((x * 1.45, y * 1.5, -0.8)), cuoi, k / 8) for k in range(9)], 0.22, 0.10)


def dau_dinh(t):
    """Đầu đinh trơn đen: một lớp ôm sát đầu, mép chân tóc liền, không có gai hay chỏm."""
    t.nham, t.rang = True, 0.0
    t.vom(tran=0.66, mai=-0.02, gay=-0.62, ben=0.045, dinh=0.10, sau=0.055, mep=0.014, n=128, m=24)


KIEU = [
    ("Mái chéo phồng (giống video)", mai_cheo),
    ("Rối xù ahoge", roi_ahoge),
    ("Úp nấm mái bằng", nam_tron),
    ("Hai mái rẽ ngôi", hai_mai),
    ("Vuốt dựng quiff", vuot_dung),
    ("Chỏm nhọn", dinh_nhon),
    ("Xoăn bồng", xoan),
    ("Rẽ ngôi 7/3 gọn", re_ngoi_7_3),
    ("Undercut hất chéo", undercut),
    ("Wolf cut gáy dài", duoi_soi),
    ("Đầu đinh", dau_dinh),
]


def dung(so, dau, col):
    """so = 1..11 (11 = đầu đinh, mẫu đã chốt cho Ruồi)."""
    t = Toc(dau, 7 + so)
    KIEU[so - 1][1](t)
    return t.xuat(col)
