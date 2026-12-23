"""Tập 1 "Đừng Chớp Mắt" — video nháp Hồi 1: S01-S12, mỗi shot 48 frame @ 24fps, hard cut.

blender -b --factory-startup --python scripts/render_hoi1.py -- --draft --phan 0/2
    --phan 0/2 | 1/2   : S01-S06 | S07-S12
    --mau 1,24,48      : chỉ render vài frame của mỗi shot để soát (ra hoi1_mau/)
    --o 1,2            : chỉ các shot này
Bối cảnh, đạo cụ, ánh sáng, LookDev dựng nguyên từ duyet_hoi1.py; file này chỉ thêm chuyển động.
"""
import math
import sys
import time
from pathlib import Path

GOC = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(GOC / "scripts"))
import duyet_hoi1 as H  # noqa: E402

RA = Path(r"C:\Projects\kenh-ruoiroblox-out")
N = 48
TAU = math.tau

# góc máy theo bảng đạo diễn (yaw, pitch, roll của may()); shot không ghi ở đây giữ góc đã duyệt.
# pitch dương = máy ở cao hơn điểm nhìn.
GOC_MAY = {1: dict(pitch=2), 2: dict(yaw=8), 5: dict(yaw=0, pitch=3), 6: dict(pitch=-4), 7: dict(yaw=-6),
           8: dict(roll=5), 9: dict(yaw=-12, pitch=-6), 11: dict(yaw=0), 12: dict(pitch=2)}

NGUOI, BE, BANH, RUOI = [], [], [], []
SO_DAU = [None]          # số em bé lúc mở shot (ghi đè số của ảnh tĩnh)


def moc_neo(col, ten):
    """Vật rỗng đi cùng nhóm: sau mọi phép đặt, matrix_world của nó = hệ trục gốc của nhân vật."""
    o = bpy.data.objects.new(ten, None)
    col.objects.link(o)
    return o


def gan_hook():
    D, R = H.D, H.R
    nguoi0, be0, banh0, ruoi0, may0 = D.nguoi, D.em_be, D.banh_sinh_nhat, R.tao_ruoi, H.may

    def nguoi(col, ten, *a, **k):
        n = nguoi0(col, ten, *a, **k)
        n["neo"] = moc_neo(col, "neo_" + ten)
        n["than"].append(n["neo"])
        NGUOI.append(n)
        return n

    def em_be(col, bieu_cam, mau_ao, mau_mu="#57C7C0", so=None, rong_so=0.34, cao_so=0.085):
        if so and SO_DAU[0]:
            so = SO_DAU[0]
        ds = be0(col, bieu_cam, mau_ao, mau_mu, so, rong_so, cao_so)
        neo = moc_neo(col, "neo_be")
        ds.append(neo)
        BE.append(dict(ds=ds, neo=neo, mau=mau_ao))
        return ds

    def banh(col):
        ds = banh0(col)
        neo = moc_neo(col, "neo_banh")
        ds.append(neo)
        BANH.append(dict(ds=ds, neo=neo))
        return ds

    def tao_ruoi(*a, **k):
        if H.SHOT_DANG == 1:
            # S01: người giữa mặc xanh xám (không phải Ruồi). Vật liệu tạo sẵn đúng tên nên tao_ruoi dùng lại, không sửa file khoá.
            xam, dam, da = "#6C879C", "#2E3947", R.DA_RENDER
            cao = R.LIMB_H
            R.vai("Ruoi_Hoodie", [(0, dam, True), (R.SPLIT_Z - 0.006, "#101217", True), (R.SPLIT_Z + 0.006, xam, True)])
            R.vai("Ruoi_TayAo", [(0, da, False), (cao + 0.012, "#101217", True), (cao + 0.075, dam, True), (R.SPLIT_Z - 0.006, "#101217", True), (R.SPLIT_Z + 0.006, xam, True)])
            R.vai("Ruoi_VaiVang", [(0, xam, True)])
            R.vai("Ruoi_Giay", [(0, xam, False), (0.34 * R.GIAY_H, "#F9FAFB", False)])
        r = ruoi0(*a, **k)
        RUOI.append(r)
        return r

    def may(nhin, rong, lens, yaw=0.0, pitch=0.0, roll=0.0):
        g = dict(yaw=yaw, pitch=pitch, roll=roll)
        g.update(GOC_MAY.get(H.SHOT_DANG, {}))
        if H.SHOT_DANG == 1:                 # S01: máy sát hơn, mở ở 44mm
            nhin, rong, lens, g["pitch"] = (-0.06, 0.45, 1.01), 2.04, 44, 9
        may0(nhin, rong, lens, **g)

    D.nguoi, D.em_be, D.banh_sinh_nhat, R.tao_ruoi, H.may = nguoi, em_be, banh, tao_ruoi, may


# ---------------------------------------------------------------- tiện ích chuyển động
def em(a, b, f, f0, f1, kieu="bez"):
    u = min(1.0, max(0.0, (f - f0) / (f1 - f0)))
    if kieu == "bez":
        u = u * u * (3 - 2 * u)
    elif kieu == "out":
        u = 1 - (1 - u) ** 3
    return a + (b - a) * u


def khoa(f, moc):
    """Nội suy bezier qua các mốc [(frame, giá trị), ...]."""
    if f <= moc[0][0]:
        return moc[0][1]
    for (f0, a), (f1, b) in zip(moc, moc[1:]):
        if f <= f1:
            return em(a, b, f, f0, f1)
    return moc[-1][1]


def tho(f, pha=0.0):
    return 0.008 * math.sin(TAU * ((f - 1) / 28 + pha))


def T(x=0.0, y=0.0, z=0.0):
    return Matrix.Translation((x, y, z))


def xoay(neo, tam, goc, truc):
    """Ma trận thế giới: quay `goc` độ quanh trục `truc` qua điểm `tam`, tính trong hệ của nhân vật."""
    P = neo
    return P @ T(*tam) @ Matrix.Rotation(math.radians(goc), 4, truc) @ T(*(-V(tam))) @ P.inverted()


def mat_chop(ten):
    """Mặt chớp mắt: chỉ lấy dải mắt của `nham_mat_u_u`, giữ miệng + lông mày của mặt `ten`."""
    khoa_mat = f"Chop_{ten}"
    if khoa_mat in bpy.data.materials:
        return bpy.data.materials[khoa_mat]
    F = H.D.F

    def doc(t):
        im = bpy.data.images.load(str(F.ensure_face(t)), check_existing=False)
        w, h = im.size
        px = np.empty(w * h * 4, dtype=np.float32)
        im.pixels.foreach_get(px)
        return px.reshape(h, w, 4)
    px, nham = doc(ten), doc("nham_mat_u_u")
    h = px.shape[0]
    a, b = int((1 - 0.53) * h), int((1 - 0.345) * h)            # hàng ảnh Blender đếm từ dưới lên
    px[a:b] = nham[a:b]
    thu_muc = H.D.FACES_DIR
    thu_muc.mkdir(parents=True, exist_ok=True)
    im = bpy.data.images.new(khoa_mat, px.shape[1], h, alpha=True)
    im.pixels.foreach_set(px.ravel())
    im.filepath_raw, im.file_format = str(thu_muc / f"chop_{ten}.png"), "PNG"
    im.save()
    m = F.tao_vat_lieu_mat_gneef(ten).copy()
    m.name = khoa_mat
    next(n for n in m.node_tree.nodes if n.type == "TEX_IMAGE").image = bpy.data.images.load(im.filepath_raw, check_existing=False)
    return m


class Nhom:
    """Giữ ma trận gốc của một nhóm vật; mỗi frame cộng dồn phép biến đổi rồi ghi một lần."""

    def __init__(s, ds, neo):
        s.ds = [o for o in ds]
        s.goc = {o: o.matrix_world.copy() for o in s.ds}
        s.P = neo.matrix_world.copy()
        inv = s.P.inverted()
        s.tam = {o: inv @ (o.matrix_world @ (sum((V(c) for c in o.bound_box), V()) / 8 if o.type not in {"LIGHT", "EMPTY"} else V())) for o in s.ds}
        s.d = {}

    def moi(s):
        s.d = {o: Matrix() for o in s.ds}

    def ap(s, M, ds=None):
        for o in (s.ds if ds is None else ds):
            if o in s.d:
                s.d[o] = M @ s.d[o]

    def ghi(s):
        for o in s.ds:
            o.matrix_world = s.d[o] @ s.goc[o]


class NguoiDong(Nhom):
    def __init__(s, n):
        super().__init__(H.D.tat_ca(n), n["neo"])
        s.n = n
        s.tren = n["than"] + n["dau"] + n["tayR"] + n["tayL"]

    def dau(s, cui=0.0, quay=0.0, nghieng=0.0):
        for goc, truc in ((cui, "X"), (nghieng, "Y"), (quay, "Z")):
            if goc:
                s.ap(xoay(s.P, (0, 0, 1.40), goc, truc), s.n["dau"])

    def tay(s, ben, truoc=0.0, ngang=0.0):
        sg = -1 if ben == "R" else 1
        if truoc:
            s.ap(xoay(s.P, (sg * 0.525, 0, 1.31), -truoc, "X"), s.n["tay" + ben])
        if ngang:
            s.ap(xoay(s.P, (sg * 0.525, 0, 1.31), -sg * ngang, "Y"), s.n["tay" + ben])

    def chan(s, ben, them):
        s.ap(xoay(s.P, (0, 0, 0.70), -them, "X"), s.n["chan" + ben])

    def mat(s, ten, chop=False):
        s.n["dau"][1].data.materials[0] = mat_chop(ten) if chop else H.D.F.tao_vat_lieu_mat_gneef(ten)


class BeDong(Nhom):
    def __init__(s, b, chuoi=None):
        super().__init__(b["ds"], b["neo"])

        def loc(*dau):
            return [o for o in s.ds if o.name.startswith(dau)]
        s.dau_ds = loc("dau_be", "ruoi_mat", "mu", "vanh_mu", "num_mu")
        s.mat_o = loc("ruoi_mat")[0]
        tay = loc("be_tay", "be_ban_tay")
        s.tay_ds = {"R": [o for o in tay if s.tam[o].x < 0], "L": [o for o in tay if s.tam[o].x > 0]}
        s.chu = [o for o in s.ds if o.type == "FONT" and o.name.startswith("so_")]
        s.den = [o for o in s.ds if o.type == "LIGHT"]
        s.phat = []                                   # vật liệu số riêng cho bé này, để chớp độc lập
        for o in s.ds:
            if o.name.startswith("so_"):
                m = o.data.materials[0].copy()
                o.data.materials[0] = m
                for nd in m.node_tree.nodes:
                    for ten in ("Strength", "Emission Strength"):
                        i = nd.inputs.get(ten)
                        if i is not None and i.default_value > 0:
                            s.phat.append((i, i.default_value))
        s.den_goc = [d.data.energy for d in s.den]
        if chuoi:
            s.so(chuoi)

    def dau(s, cui=0.0, quay=0.0, nghieng=0.0):
        for goc, truc in ((cui, "X"), (nghieng, "Y"), (quay, "Z")):
            if goc:
                s.ap(xoay(s.P, (0, 0, 0.35), goc, truc), s.dau_ds)

    def tay(s, ben, xoe=0.0):
        sg = -1 if ben == "R" else 1
        if xoe:
            s.ap(xoay(s.P, (sg * 0.11, -0.01, 0.31), -sg * xoe, "Y"), s.tay_ds[ben])

    def mat(s, ten):
        s.mat_o.data.materials[0] = H.D.mat_lieu_be(ten)

    def so(s, chuoi):
        for o in s.chu:
            if o.data.body != chuoi:
                o.data.body = chuoi

    def chop(s, k):
        for i, v in s.phat:
            i.default_value = v * k
        for d, v in zip(s.den, s.den_goc):
            d.data.energy = v * k


def chop_so(f, f_doi, dinh=2.0):
    """Hệ số sáng quanh khung số tụt: 2 frame lên đỉnh, 2 frame xuống."""
    return {0: 1 + (dinh - 1) * 0.7, 1: dinh, 2: 1 + (dinh - 1) * 0.5}.get(f - f_doi, 1.0)


class May:
    def __init__(s):
        s.o = bpy.context.scene.camera
        s.vt, s.q = s.o.location.copy(), s.o.rotation_euler.to_quaternion()
        s.lens = s.o.data.lens

    def dat(s, tien=0.0, z=0.0, pan=0.0, ngang_doc=0.0, lens=None, rung=(0, 0, 0)):
        huong = s.q @ V((0, 0, -1))
        s.o.location = s.vt + huong * tien + V((0, 0, z)) + V(rung)
        q = Matrix.Rotation(math.radians(pan), 4, "Z").to_quaternion() @ s.q @ Matrix.Rotation(math.radians(ngang_doc), 4, "X").to_quaternion()
        s.o.rotation_euler = q.to_euler()
        s.o.data.lens = lens or s.lens


def be_theo_ao(mau):
    return next(b for b in BE if b["mau"] == mau)


# ---------------------------------------------------------------- 12 shot: trả về hàm cap(f)
def tach_so(ds):
    """Vật liệu số riêng cho một người; trả về (chữ, [(ô cường độ, gốc)], [(đèn, gốc)])."""
    chu = [o for o in ds if o.type == "FONT" and o.name.startswith("so_")]
    phat, loi = [], None
    for o in ds:
        if o.name.startswith("so_") and o.type in {"FONT", "MESH", "CURVE"}:
            m = o.data.materials[0].copy()
            o.data.materials[0] = m
            for nd in m.node_tree.nodes:
                for ten in ("Strength", "Emission Strength"):
                    i = nd.inputs.get(ten)
                    if i is not None and i.default_value > 0:
                        phat.append((i, i.default_value))
                        if o.name.startswith("so_loi"):
                            loi = i
    den = [(o.data, o.data.energy) for o in ds if o.type == "LIGHT" and o.name.startswith("den_so")]
    return dict(chu=chu, phat=phat, loi=loi, den=den)


def chop_nhom(g, k, loi=None):
    for i, v in g["phat"]:
        i.default_value = v * k
    for d, v in g["den"]:
        d.energy = v * k
    if loi:
        g["loi"].default_value = loi


def a01(cam):
    anh, ong = (NguoiDong(n) for n in NGUOI)
    r = RUOI[0]
    r["arm"].location.x -= 0.06                              # kéo người giữa về giữa khung
    y0 = r["arm"].location.y
    so_giua = tach_so(list(r["arm"].children))
    so_anh, so_ong = tach_so(anh.ds), tach_so(ong.ds)
    for nd in (anh, ong):                                    # nâng số hai người sau lên khỏi đầu người giữa
        for o in nd.ds:
            if o.name.startswith(("so_", "den_so")):
                nd.goc[o] = T(z=0.17) @ nd.goc[o]

    def cap(f):
        u = em(0, 1, f, 1, 14, "out")                          # lao về phía máy trong 14 frame đầu
        vung = math.sin(TAU * (f - 1) / 14) if f <= 15 else 0.0
        nghi = em(1, 0, f, 12, 24)                             # hạ biên độ về dáng đứng sau cú lao
        H.R.dat_tu_the(r, tay_phai=(-44 * vung - 16 * nghi, 10, 0), tay_trai=(44 * vung + 16 * nghi, 10, 0),
                       chan_phai=(28 * vung + 6, 0, 0), chan_trai=(-28 * vung - 4, 0, 0))
        r["arm"].location.y = y0 - 0.28 * u - 0.04 * em(0, 1, f, 16, N)
        r["arm"].pose.bones["than"].location.y += (tho(f) + 0.03 * abs(vung)) / 0.652
        H.R.doi_mat(r, "nham_mat_u_u" if 8 <= f <= 10 else "o_do" if 11 <= f <= 18 else "cuoi_nhe")
        for o in so_giua["chu"]:
            o.data.body = "897,320" if f >= 10 else "897,321"
        chop_nhom(so_giua, {10: 2.4, 11: 2.4, 12: 1.8, 13: 1.4}.get(f, 1.0), {10: 16.0, 11: 16.0, 12: 10.0, 13: 6.0}.get(f))
        for o in so_ong["chu"]:
            o.data.body = "3,045" if f >= 30 else "3,046"
        chop_nhom(so_ong, chop_so(f, 30, 1.8))
        chop_nhom(so_anh, chop_so(f, 20, 1.45) * chop_so(f, 38, 1.45))
        for n, pha, s, dx in ((anh, 0.3, 1, 0.18), (ong, 0.65, -1, -0.16)):    # hai người sau xích vào giữa
            n.moi()
            n.ap(T(x=dx, y=0.12))
            n.ap(T(z=tho(f, pha)), n.tren)
            n.dau(quay=s * 4 * math.sin(TAU * (f - 1) / 48 + pha * 6))
            n.ghi()
        lens = 44 if f < 10 else em(44, 50, f, 10, 16, "out")
        cam.dat(tien=em(0, 0.04, f, 1, 10) + em(0, 0.16, f, 16, N), lens=lens)
    return cap


def _me_bong(cam, phan_dien):
    me = NguoiDong(NGUOI[0])
    be = BeDong(BE[0])

    def cap(f):
        me.moi()
        be.moi()
        phan_dien(f, me, be)
        me.ghi()
        be.ghi()
    return cap


def a02(cam):
    def dien(f, me, be):
        lac = khoa(f, [(1, 3), (24, -3), (48, 2.5)])
        M = T(z=tho(f)) @ xoay(me.P, (0, 0, 0.70), lac, "Y")
        me.ap(M, me.tren)
        me.dau(cui=khoa(f, [(1, 1), (24, 6), (48, 4)]))
        be.ap(M)
        be.dau(cui=khoa(f, [(1, 0), (16, 5), (26, 0), (36, -5), (48, 0)]))
        vay = 10 * math.sin(TAU * (f - 1) / 24)
        be.tay("R", vay)
        be.tay("L", vay)
        cam.dat(tien=em(0, 0.12, f, 1, N), pan=1.5 * math.sin(TAU * (f - 1) / 48))
    return _me_bong(cam, dien)


def a03(cam):
    tren, duoi = BeDong(be_theo_ao("#F4A9C0")), BeDong(be_theo_ao("#2FB7A8"))

    def cap(f):
        for b in (tren, duoi):
            b.moi()
        tren.ap(T(z=tho(f)))
        tren.dau(quay=4 * math.sin(TAU * (f - 1) / 47))
        tren.tay("R", 6 * math.sin(TAU * (f - 1) / 30))
        tren.tay("L", -6 * math.sin(TAU * (f - 1) / 30))
        duoi.ap(T(z=tho(f, 0.5)))
        duoi.dau(cui=khoa(f, [(18, 0), (22, -6), (26, 0)]))
        xoe = khoa(f, [(18, 0), (22, 8), (30, 0)])
        duoi.tay("R", xoe)
        duoi.tay("L", xoe)
        tren.ghi()
        duoi.ghi()
        cam.dat(z=-0.10 * (f - 1) / (N - 1))
    return cap


def a04(cam):
    be = BeDong(BE[0])

    def cap(f):
        be.moi()
        be.ap(T(z=tho(f)))
        be.dau(cui=khoa(f, [(21, 0), (23, 3), (27, 0)]))
        be.ghi()
        be.mat("nham_mat_u_u" if 22 <= f <= 25 else "o_do")
        be.so("999,999" if f >= 24 else "1,000,000")
        be.chop(chop_so(f, 24))
        cam.dat(z=-0.08 * min(1.0, (f - 1) / 21), lens=em(55, 59, f, 24, 34, "out"))
    return cap


def a05(cam):
    ong = NguoiDong(NGUOI[0])
    so = [(nd.inputs["Strength"], nd.inputs["Strength"].default_value) for m in bpy.data.materials if m.name.startswith(("So_loi", "So_HaoQuang"))
          for nd in m.node_tree.nodes if nd.type == "EMISSION"]
    so += [(nd.inputs["Emission Strength"], nd.inputs["Emission Strength"].default_value) for m in bpy.data.materials
           if m.name.startswith(("So_loi", "So_HaoQuang")) for nd in m.node_tree.nodes if nd.type == "BSDF_PRINCIPLED"]

    def cap(f):
        ong.moi()
        ong.ap(T(z=khoa(f, [(1, 0), (6, 0.01), (14, -0.015)]) + tho(f) * 0.5), ong.tren)
        ru = em(0, 1, f, 16, 44)
        ong.dau(cui=18 * ru)
        ong.tay("R", -4 * ru)
        ong.tay("L", -4 * ru)
        ong.ghi()
        k = khoa(f, [(1, 1.0), (16, 1.5), (48, 0.9)])
        for i, v in so:
            i.default_value = v * k
        cam.dat(tien=em(0, 0.16, f, 1, N, "out"))
    return cap


def a06(cam):
    anh = NguoiDong(NGUOI[0])

    def cap(f):
        pha = TAU * (f - 1) / 48
        c = math.cos(pha)
        anh.moi()
        anh.chan("R", 34 * c - 30)
        anh.chan("L", -34 * c + 26)
        anh.tay("R", -28 * c + 30)
        anh.tay("L", 28 * c - 48)
        anh.ap(T(z=0.035 * abs(math.sin(pha))), anh.tren)
        anh.ap(T(y=0.22 - 0.45 * (f - 1) / (N - 1)))
        anh.ghi()
        anh.mat("nham_mat_u_u" if 30 <= f <= 32 else "cuoi_nhe")
        cam.dat(tien=-0.14 * (f - 1) / (N - 1))
    return cap


def a07(cam):
    def dien(f, me, be):
        M = T(z=tho(f)) @ xoay(me.P, (0, 0, 0.70), 2 * math.sin(TAU * (f - 1) / 40), "Y")
        me.ap(M, me.tren)
        me.dau(cui=4)
        be.ap(M)
        run = math.sin(TAU * (f - 18) / 8) if 18 <= f <= 38 else 0.0
        be.dau(quay=5 * run)
        co = khoa(f, [(16, 0), (22, -10), (36, -10), (44, 0)])
        be.tay("R", co)
        be.tay("L", co)
        cam.dat(tien=em(0, 0.14, f, 1, N))
    return _me_bong(cam, dien)


def a08(cam):
    def dien(f, me, be):
        me.ap(T(z=tho(f)), me.tren)
        be.ap(T(z=tho(f, 0.2) * 0.5))
        if 12 <= f <= 17:
            be.dau(cui=khoa(f, [(12, 0), (14, -7), (17, 0)]), quay=(0, 4, -4)[f % 3])
        if 26 <= f <= 34:
            be.dau(cui=khoa(f, [(26, 0), (28, -9), (34, -2)]), quay=(0, 5, -5)[f % 3])
        if f >= 35:
            be.dau(cui=em(-2, 4, f, 35, N))
        be.mat("can_rang_nham_mat" if 12 <= f <= 17 or f >= 26 else "lo_lang_gon_song")
        be.so("999,998" if f >= 28 else "999,999" if f >= 14 else "1,000,000")
        be.chop(chop_so(f, 14) * chop_so(f, 28, 2.15))
        rung = (0.004 * (1 if f % 2 else -1), 0, 0.004 * (-1 if f % 2 else 1)) if f in (14, 15, 16, 28, 29, 30) else (0, 0, 0)
        cam.dat(tien=em(0, 0.08, f, 1, N, "out"), rung=rung)
    return _me_bong(cam, dien)


def a09(cam):
    def dien(f, me, be):
        me.ap(T(z=tho(f)), me.tren)
        u = em(0, 1, f, 6, 36)
        me.dau(cui=-7 * (1 - u), nghieng=4 * (1 - u))
        me.mat("buon_ba", 24 <= f <= 27)
        cam.dat(tien=em(0, 0.10, f, 1, N))
    return _me_bong(cam, dien)


def a10(cam):
    tren, duoi = BeDong(be_theo_ao("#F4A9C0"), "999,998"), BeDong(be_theo_ao("#FACC15"), "999,998")
    tren.mat("cuoi_tit")

    def cap(f):
        tren.moi()
        duoi.moi()
        tren.ap(T(z=tho(f) * 0.5))
        duoi.dau(cui=khoa(f, [(13, 0), (15, -4), (19, 0), (27, 0), (29, -4), (33, 0)]))
        duoi.so("999,996" if f >= 28 else "999,997" if f >= 14 else "999,998")
        duoi.chop(chop_so(f, 14) * chop_so(f, 28))
        tren.ghi()
        duoi.ghi()
        cam.dat(z=-0.08 * (f - 1) / (N - 1))
    return cap


def a11(cam):
    r = RUOI[0]
    banh = Nhom(BANH[0]["ds"], BANH[0]["neo"])
    lua = [o for o in banh.ds if o.name.startswith("lua")]

    def cap(f):
        nhun = khoa(f, [(18, 0), (28, 0.022), (36, 0.008)])
        H.R.dat_tu_the(r, tay_phai=(16, 10, 0), tay_trai=(16, 10, 0), chan_phai=(76, 0, 0), chan_trai=(76, 0, 0),
                       dau=(khoa(f, [(1, 6), (16, 6), (36, 0)]), 0, 0))
        r["arm"].pose.bones["than"].location.y += (tho(f) + nhun) / r["arm"].scale.z
        banh.moi()
        buoc = (f - 1) // 4
        for i, o in enumerate(lua):
            z = (1.0, 1.12, 0.90, 1.06, 0.95, 1.10, 0.92)[(buoc + 3 * i) % 7]
            nghieng = (0, 6, -4, 3, -6)[(buoc + 2 * i) % 5]
            x = -0.052 if i == 0 else 0.052
            goc = V((x, -0.006, 0.768))
            banh.ap(banh.P @ T(*goc) @ Matrix.Rotation(math.radians(nghieng), 4, "Y") @ Matrix.Diagonal((1, 1, z, 1)) @ T(*(-goc)) @ banh.P.inverted(), [o])
        banh.ghi()
        cam.dat(tien=em(0, 0.16, f, 1, N))
    return cap


def a12(cam):
    me = NguoiDong(NGUOI[0])

    def cap(f):
        me.moi()
        me.ap(T(z=tho(f, 0.0) * 0.8), me.tren)
        me.dau(quay=khoa(f, [(12, 0), (19, 3), (31, -3), (42, 0)]))
        me.ghi()
        me.mat("lo_lang_gon_song", 28 <= f <= 30)
        cam.dat(tien=em(0, 0.14, f, 1, N), ngang_doc=em(0, 2.5, f, 1, N))
    return cap


DIEN = [a01, a02, a03, a04, a05, a06, a07, a08, a09, a10, a11, a12]
SO_MO_SHOT = {4: "1,000,000", 8: "1,000,000"}


def dung(i, nhap):
    bpy.ops.wm.read_factory_settings(use_empty=True)
    for ds in (NGUOI, BE, BANH, RUOI):
        ds.clear()
    H.SHOT_DANG, SO_DAU[0] = i, SO_MO_SHOT.get(i)
    ex = H.SHOT[i - 1]()
    sc = bpy.context.scene
    r = sc.render
    r.engine = "BLENDER_EEVEE"
    r.resolution_x, r.resolution_y = (360, 640) if nhap else (1080, 1920)
    r.fps = 24
    sc.eevee.taa_render_samples = 4 if nhap else 8
    sc.eevee.shadow_ray_count, sc.eevee.shadow_step_count = 3, 8 if nhap else 10
    sc.view_settings.exposure = ex
    H.C.van_san_ca_canh()
    H.C.ap_compositor_kenh(sc, glare=0.40)
    r.image_settings.file_format = "PNG"
    r.use_persistent_data = True
    bpy.context.view_layer.update()
    return DIEN[i - 1](May())


if __name__ == "__main__":
    tv = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []

    def lay(co, mac_dinh=None):
        return tv[tv.index(co) + 1] if co in tv else mac_dinh

    H._nap()
    import numpy as np
    bpy, Matrix, V = H.bpy, H.Matrix, H.V
    phan, tong = (int(x) for x in lay("--phan", "0/1").split("/"))
    ds_shot = [int(x) for x in lay("--o").split(",")] if "--o" in tv else list(range(phan * 12 // tong + 1, (phan + 1) * 12 // tong + 1))
    mau = [int(x) for x in lay("--mau").split(",")] if "--mau" in tv else None
    thu_muc = RA / ("hoi1_mau" if mau else "hoi1_frames")
    thu_muc.mkdir(parents=True, exist_ok=True)
    H.D.FACES_DIR = RA / "hoi1_mat_be" / f"w{phan}"          # mỗi worker một thư mục, tránh ghi đè lẫn nhau
    gan_hook()
    t0, so_frame = time.time(), 0
    for i in ds_shot:
        t = time.time()
        cap = dung(i, "--draft" in tv)
        for f in mau or range(1, N + 1):
            cap(f)
            bpy.context.scene.render.filepath = str(thu_muc / (f"s{i:02d}_f{f:02d}.png" if mau else f"frame_{(i - 1) * N + f:04d}.png"))
            bpy.ops.render.render(write_still=True)
            so_frame += 1
        print(f"[S{i:02d}] xong {time.time() - t:.1f}s", flush=True)
    print(f"[TONG] phan {phan}/{tong}: {so_frame} frame, {time.time() - t0:.1f}s", flush=True)
