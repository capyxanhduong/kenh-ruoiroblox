"""Thay nhân vật trong ảnh mẫu bằng Ruồi (đúng máy, đúng khung, đúng tư thế) rồi ghép 1:1. Chỉ để so nội bộ.

python scripts/thay_vao_anh.py <anh_can.png> <anh_toan_than.png>
Toạ độ điểm mốc và đa giác là pixel trên ảnh chụp màn hình 1170x2532.
"""
import json
import math
import subprocess
import sys
from pathlib import Path

GOC = Path(__file__).resolve().parents[1]
RA = Path(r"C:\Projects\kenh-ruoiroblox-out")
TAM = RA / "so_1_1"
BLENDER = r"C:\Program Files\Blender Foundation\Blender 5.3\blender.exe"
W, H = 1170, 2532


def k2(p):  # toạ độ trên tờ phóng to ảnh toàn thân
    return (200 + p[0] / 1.6, 700 + p[1] / 1.6)


def k1(p):  # toạ độ trên tờ phóng to ảnh cận
    return (p[0] / 0.9, 550 + p[1] / 0.9)


DU_LIEU = {
    "can": dict(
        k=k1, mat="cuoi_nhe", tay_bi_che=False,
        than={"TL": (300, 465), "BL": (272, 910), "BR": (748, 955), "BRs": (805, 902)},
        chan_R={"TL": (262, 918), "TR": (528, 955), "BL": (242, 1365), "BR": (450, 1430), "BRs": (530, 1350)},
        chan_L={"TL": (530, 935), "TR": (750, 962), "BL": (530, 1410), "BR": (757, 1447), "TRs": (808, 912), "BRs": (815, 1350)},
        mieng=(478, 425),
        tay_R=[(38, 478), (90, 470), (295, 455), (330, 465), (330, 705), (300, 720), (60, 737), (50, 720)],
        tay_L=[(535, 432), (690, 430), (900, 440), (1053, 470), (1053, 715), (900, 730), (750, 750), (520, 695), (520, 600)],
        xoa=[[(295, 450), (560, 440), (800, 740), (795, 900), (812, 910), (818, 1350), (760, 1448), (535, 1412), (525, 1340), (450, 1432), (242, 1368), (262, 912), (272, 905), (283, 720), (300, 710)],
             [(285, 272), (300, 240), (340, 140), (440, 65), (530, 52), (580, 80), (650, 68), (700, 150), (742, 230), (722, 290), (748, 298), (722, 330), (752, 387), (720, 418), (670, 422), (670, 440), (540, 440), (520, 500), (400, 500), (385, 420), (360, 412), (355, 370), (315, 342), (316, 278)]],
        # chữ và nút của ứng dụng: giữ nguyên đè lên Ruồi (hộp theo pixel ảnh gốc)
        chu=[(465, 1540, 700, 1665)], nut=[], tron=[(361, 1951, 583, 2044, 46)], trang=[(48, 2066, 352, 2128), (163, 1970, 345, 2032)], dich_dau=320,
    ),
    "toan_than": dict(
        k=k2, mat="cuoi_tit", tay_bi_che=True,
        than={"TL": (372, 470), "TR": (765, 480), "BL": (372, 880), "BR": (752, 912), "BRs": (842, 868)},
        chan_R={"TL": (350, 882), "TR": (528, 915), "BL": (345, 1272), "BR": (515, 1318), "TRs": (558, 900), "BRs": (590, 1265)},
        chan_L={"TL": (588, 908), "TR": (772, 920), "BL": (592, 1305), "BR": (775, 1332), "TRs": (855, 878), "BRs": (857, 1272)},
        mieng=(550, 365),
        tay_R=[(243, 373), (345, 397), (455, 448), (372, 500), (372, 770), (330, 835), (235, 828), (90, 735), (90, 715), (160, 560)],
        tay_L=[(762, 488), (800, 440), (938, 390), (1000, 410), (1045, 520), (1130, 790), (1128, 805), (1080, 830), (872, 890), (855, 850), (800, 700), (765, 560)],
        xoa=[[(370, 455), (480, 440), (770, 450), (842, 700), (842, 868), (862, 875), (862, 1274), (780, 1337), (600, 1310), (590, 1270), (515, 1322), (343, 1277), (346, 873), (372, 868)],
             [(428, 195), (455, 138), (595, 72), (628, 90), (700, 133), (772, 122), (778, 170), (802, 195), (838, 320), (802, 330), (810, 370), (782, 380), (802, 422), (778, 452), (730, 468), (480, 468), (470, 382), (428, 322), (426, 255)]],
        chu=[], nut=[], tron=[], trang=[], dich_dau=250,
    ),
}


# ---------------------------------------------------------------- khớp máy + tư thế (numpy)
def khop(ten):
    import numpy as np
    from PIL import Image, ImageDraw

    d = DU_LIEU[ten]
    k = d["k"]

    def rot(rx, ry, rz):
        cx, sx, cy, sy, cz, sz = math.cos(rx), math.sin(rx), math.cos(ry), math.sin(ry), math.cos(rz), math.sin(rz)
        Rx = np.array([[1, 0, 0], [0, cx, -sx], [0, sx, cx]])
        Ry = np.array([[cy, 0, sy], [0, 1, 0], [-sy, 0, cy]])
        Rz = np.array([[cz, -sz, 0], [sz, cz, 0], [0, 0, 1]])
        return Rz @ Ry @ Rx

    def may(p):
        az, el, roll, dist, tx, ty, tz, f, px, py = p
        t = np.array([tx, ty, tz])
        vt = t + dist * np.array([math.sin(az) * math.cos(el), -math.cos(az) * math.cos(el), math.sin(el)])
        zc = (vt - t) / np.linalg.norm(vt - t)                    # máy nhìn theo -Z
        xc = np.cross([0, 0, 1], zc)
        xc /= np.linalg.norm(xc)
        yc = np.cross(zc, xc)
        c, s = math.cos(roll), math.sin(roll)
        xc, yc = c * xc + s * yc, -s * xc + c * yc
        return vt, np.stack([xc, yc, zc], axis=1), f, px, py

    def chieu(p, P):
        vt, R, f, px, py = may(p)
        q = (np.asarray(P) - vt) @ R
        sau = np.maximum(-q[:, 2], 0.05)
        return np.stack([px + f * q[:, 0] / sau, py - f * q[:, 1] / sau], axis=1)

    than3 = {"TL": (-.35, -.175, 1.4), "TR": (.35, -.175, 1.4), "BL": (-.35, -.175, .7), "BR": (.35, -.175, .7), "BRs": (.35, .175, .7)}
    chan_cuc = {"TL": (-.174, -.175, .35), "TR": (.174, -.175, .35), "BL": (-.174, -.175, -.35), "BR": (.174, -.175, -.35),
                "TRs": (.174, .175, .35), "BRs": (.174, .175, -.35)}
    tam_chan = {"R": np.array([-.176, 0, .35]), "L": np.array([.176, 0, .35])}

    def du(x):
        p, chan = x[:10], x[10:].reshape(2, 6)
        r = []
        uv = chieu(p, [than3[n] for n in d["than"]])
        r += list(((uv - np.array([k(v) for v in d["than"].values()])) / 20).ravel())
        for i, s in enumerate("RL"):
            dx, q = chan[i][:3], rot(*chan[i][3:])
            pts = [tam_chan[s] + dx + q @ np.array(chan_cuc[n]) for n in d[f"chan_{s}"]]
            uv = chieu(p, pts)
            r += list(((uv - np.array([k(v) for v in d[f"chan_{s}"].values()])) / 20).ravel())
            r += list(dx / 0.04) + list(chan[i][3:] / math.radians(6))
        az, el, roll, dist, tx, ty, tz, f, px, py = p
        r += [(px - W / 2) / 120, (py - 1150) / 220, (f - 2600) / 900, roll / math.radians(3), tx / 0.3, ty / 0.3]
        return np.array(r)

    x = np.array([0.3, 0.15, 0.0, 4.5, 0, 0, 1.0, 2600, W / 2, 1150] + [0] * 12, float)
    lam = 1.0
    for _ in range(250):                                             # Levenberg-Marquardt
        r = du(x)
        J = np.empty((len(r), len(x)))
        for j in range(len(x)):
            h = 1e-5 * max(1.0, abs(x[j]))
            y = x.copy()
            y[j] += h
            J[:, j] = (du(y) - r) / h
        g = J.T @ r
        A = J.T @ J
        buoc = np.linalg.solve(A + lam * np.diag(np.diag(A) + 1e-6), -g)
        if np.sum(du(x + buoc) ** 2) < np.sum(r ** 2):
            x, lam = x + buoc, lam * 0.4
        else:
            lam *= 6.0
        if lam > 1e9:
            break
    cam, chan = x[:10], x[10:].reshape(2, 6)
    diem = [k(v) for v in d["than"].values()]
    lech = np.linalg.norm(chieu(cam, [than3[n] for n in d["than"]]) - diem, axis=1)
    for i, s in enumerate("RL"):
        q = rot(*chan[i][3:])
        uv = chieu(cam, [tam_chan[s] + chan[i][:3] + q @ np.array(chan_cuc[n]) for n in d[f"chan_{s}"]])
        lech = np.concatenate([lech, np.linalg.norm(uv - [k(v) for v in d[f"chan_{s}"].values()], axis=1)])
    be_than = np.linalg.norm(np.array(k(d["than"]["BR"])) - np.array(k(d["than"]["BL"])))

    # tay: khớp bóng chiếu của khối với đa giác tay gốc
    S = 3                                                            # raster thu nhỏ

    def ve(poly):
        im = Image.new("1", (W // S, H // S), 0)
        ImageDraw.Draw(im).polygon([(a / S, b / S) for a, b in poly], fill=1)
        return np.array(im)

    def bao(pts):
        pts = sorted(map(tuple, pts))
        cheo = lambda o, a, b: (a[0] - o[0]) * (b[1] - o[1]) - (a[1] - o[1]) * (b[0] - o[0])
        ra = []
        for ds in (pts, pts[::-1]):
            h = []
            for q in ds:
                while len(h) > 1 and cheo(h[-2], h[-1], q) <= 0:
                    h.pop()
                h.append(q)
            ra += h[:-1]
        return ra

    khoi = np.array([(a, b, c) for a in (-.175, .175) for b in (-.175, .175) for c in (-.35, .35)])
    mat_truoc = [than3[n] for n in ("TL", "TR", "BR", "BL")]
    che = ve([tuple(v) for v in chieu(cam, mat_truoc)]) if d["tay_bi_che"] else None
    tay = {}
    rng = np.random.default_rng(3)
    for s, sg in (("R", -1), ("L", 1)):
        dich = ve([k(v) for v in d[f"tay_{s}"]])
        if che is not None:
            dich = dich & ~che
        goc_vai = np.array([sg * .525, 0, 1.31])

        def mat(v, dich=dich, goc_vai=goc_vai):
            c, q = v[:3], rot(*v[3:])
            m = ve(bao(chieu(cam, c + khoi @ q.T)))
            if che is not None:
                m = m & ~che
            iou = (m & dich).sum() / max(1, (m | dich).sum())
            vai = c + q @ np.array([0, 0, .26])
            vai2 = c - q @ np.array([0, 0, .26])
            xa = min(np.linalg.norm(vai - goc_vai), np.linalg.norm(vai2 - goc_vai))
            return (1 - iou) + 0.35 * max(0.0, xa - 0.08)

        def nm(v0, buoc, lan):
            n = len(v0)
            S_ = [v0] + [v0 + np.eye(n)[i] * buoc[i] for i in range(n)]
            F = [mat(v) for v in S_]
            for _ in range(lan):
                o = np.argsort(F)
                S_, F = [S_[i] for i in o], [F[i] for i in o]
                tam = np.mean(S_[:-1], axis=0)
                xr = tam + (tam - S_[-1])
                fr = mat(xr)
                if fr < F[0]:
                    xe = tam + 2 * (tam - S_[-1])
                    fe = mat(xe)
                    S_[-1], F[-1] = (xe, fe) if fe < fr else (xr, fr)
                elif fr < F[-2]:
                    S_[-1], F[-1] = xr, fr
                else:
                    xc = tam + 0.5 * (S_[-1] - tam)
                    fc = mat(xc)
                    if fc < F[-1]:
                        S_[-1], F[-1] = xc, fc
                    else:
                        S_ = [S_[0]] + [S_[0] + 0.5 * (v - S_[0]) for v in S_[1:]]
                        F = [F[0]] + [mat(v) for v in S_[1:]]
            i = int(np.argmin(F))
            return S_[i], F[i]

        buoc = np.array([.12, .12, .12, .5, .5, .5])
        ung = []
        for ry in (-100, -75, -45, -20, 20, 45, 75, 100):
            for rx in (-60, -25, 0, 30):
                q = rot(math.radians(rx), math.radians(ry), 0)
                for chieu_ in (1, -1):
                    v = np.concatenate([goc_vai - chieu_ * (q @ np.array([0, 0, .26])), [math.radians(rx), math.radians(ry), rng.uniform(-.4, .4)]])
                    ung.append((mat(v), len(ung), v))
        ung.sort()
        tot = min((nm(v, buoc, 350) for _, _, v in ung[:6]), key=lambda t: t[1])
        tot = nm(tot[0], buoc / 3, 300)
        tay[s] = dict(tam=tot[0][:3].tolist(), R=rot(*tot[0][3:]).tolist(), loi=float(tot[1]))

    # đầu: xoay quanh trục đứng cho miệng khớp ngang
    mx = k(d["mieng"])[0]
    yaw = min((abs(chieu(cam, [(0.224 * math.sin(a), -0.224 * math.cos(a), 1.54)])[0][0] - mx), a) for a in np.radians(np.arange(-50, 51, 1)))[1]
    vt, R, f, px, py = may(cam)
    return dict(may=dict(vt=vt.tolist(), R=R.tolist(), f=float(f), px=float(px), py=float(py)),
                chan={s: dict(tam=(tam_chan[s] + chan[i][:3]).tolist(), R=rot(*chan[i][3:]).tolist()) for i, s in enumerate("RL")},
                tay=tay, dau=float(yaw), mat=d["mat"],
                sai=float(np.mean(lech)), sai_than=float(np.mean(lech) / be_than), goc=[math.degrees(cam[0]), math.degrees(cam[1])])


# ---------------------------------------------------------------- render Ruồi (Blender)
def render(tep, ra):
    import bpy
    from mathutils import Matrix, Vector
    sys.path.insert(0, str(GOC / "scripts"))
    import ruoi_gneef as R

    c = json.loads(Path(tep).read_text(encoding="utf-8"))
    bpy.ops.wm.read_factory_settings(use_empty=True)
    sc = bpy.context.scene
    ruoi = R.tao_ruoi(bieu_cam=c["mat"], tay_xoe=0.0)
    arm = ruoi["arm"]

    def dua(xuong, goc, tam, Rm):
        pb = arm.pose.bones[xuong]
        D = Matrix.Translation(Vector(tam)) @ Matrix(Rm).to_4x4() @ Matrix.Translation(-Vector(goc))
        pb.matrix = D @ pb.matrix
        bpy.context.view_layer.update()

    for s, sg in (("R", -1), ("L", 1)):
        dua(f"dui.{s}", (sg * .176, 0, .35), c["chan"][s]["tam"], c["chan"][s]["R"])
        dua(f"tay_tren.{s}", (sg * (.35 + .175 + .001), 0, 1.05), c["tay"][s]["tam"], c["tay"][s]["R"])
    dua("dau", (0, 0, 1.4), (0, 0, 1.4), Matrix.Rotation(c["dau"], 3, "Z"))

    m = c["may"]
    cam = bpy.data.cameras.new("cam")
    cam.sensor_fit, cam.sensor_height = "VERTICAL", 36.0
    cam.lens = m["f"] * 36.0 / H
    cam.shift_x, cam.shift_y = -(m["px"] - W / 2) / H, (m["py"] - H / 2) / H
    cam.dof.use_dof = False
    ob = bpy.data.objects.new("cam", cam)
    sc.collection.objects.link(ob)
    sc.camera = ob
    M = Matrix(m["R"]).to_4x4()
    M.translation = Vector(m["vt"])
    ob.matrix_world = M

    w = bpy.data.worlds.new("w")
    sc.world = w
    w.use_nodes = True
    bg = w.node_tree.nodes["Background"]
    bg.inputs["Color"].default_value = (0.55, 0.66, 0.85, 1)
    bg.inputs["Strength"].default_value = 0.75
    sun = bpy.data.lights.new("nang", "SUN")
    sun.color, sun.energy, sun.angle = (1.0, 0.95, 0.86), 3.4, math.radians(3)
    o = bpy.data.objects.new("nang", sun)
    sc.collection.objects.link(o)
    o.rotation_euler = Vector((0.45, 0.55, -0.70)).to_track_quat("-Z", "Y").to_euler()

    r = sc.render
    r.engine = "BLENDER_EEVEE"
    r.resolution_x, r.resolution_y = W, H
    r.film_transparent = True
    r.image_settings.color_mode = "RGBA"
    sc.eevee.taa_render_samples = 24
    sc.view_settings.view_transform = "AgX"
    sc.view_settings.look = "AgX - Punchy"
    sc.view_settings.exposure = 0.55
    r.filepath = ra
    bpy.ops.render.render(write_still=True)


# ---------------------------------------------------------------- xoá người gốc, ghép
def ghep(ten, anh, lop, ra):
    import numpy as np
    from PIL import Image, ImageChops, ImageDraw, ImageFilter

    d = DU_LIEU[ten]
    k = d["k"]
    goc = Image.open(anh).convert("RGB")
    mn = Image.new("L", goc.size, 0)
    for poly in d["xoa"] + [d["tay_R"], d["tay_L"]]:
        ImageDraw.Draw(mn).polygon([k(v) for v in poly], fill=255)
    mn = mn.filter(ImageFilter.MaxFilter(15))
    a = np.array(goc, float)
    m = np.array(mn) > 0
    ngau = np.random.default_rng(1)
    nen = a.copy()
    for y in range(a.shape[0]):                                      # lấp theo hàng: soi gương hai mép rồi hoà
        xs = np.flatnonzero(m[y])
        if not len(xs):
            continue
        for run in np.split(xs, np.flatnonzero(np.diff(xs) > 1) + 1):
            x0, x1 = run[0], run[-1]
            n = x1 - x0 + 1
            tr, ph = max(1, x0), max(1, a.shape[1] - 1 - x1)
            i = np.arange(n)
            tam = lambda j, L: np.abs(((j + L - 1) % max(1, 2 * L - 2)) - (L - 1))
            trai = a[y, np.clip(x0 - 1 - tam(i, min(tr, 140)), 0, a.shape[1] - 1)]
            phai = a[y, np.clip(x1 + 1 + tam(n - 1 - i, min(ph, 140)), 0, a.shape[1] - 1)]
            t = ((i + 0.5) / n)[:, None]
            t = np.clip((t - 0.25) / 0.5 + ngau.normal(0, 0.06), 0, 1)
            nen[y, x0:x1 + 1] = trai * (1 - t) + phai * t
    nen = Image.fromarray(nen.clip(0, 255).astype(np.uint8))
    nen = Image.composite(nen.filter(ImageFilter.GaussianBlur(3)), goc, mn)
    # vùng đầu + tóc: chép nguyên mảng rừng bên trái sang (giữ vân lá), viền hoà mềm
    md = Image.new("L", goc.size, 0)
    ImageDraw.Draw(md).polygon([k(v) for v in d["xoa"][1]], fill=255)
    md = md.filter(ImageFilter.MaxFilter(65))
    md_np = np.array(md) > 0
    ys, xs = np.nonzero(md_np)
    src = xs - d["dich_dau"]
    for _ in range(4):
        trung = (src >= 0) & md_np[ys, np.clip(src, 0, a.shape[1] - 1)]
        src = np.where(trung, src - d["dich_dau"], src)
    manh = a.copy()
    manh[ys, xs] = a[ys, np.abs(src)]
    nen = Image.composite(Image.fromarray(manh.astype(np.uint8)), nen, md.filter(ImageFilter.GaussianBlur(5)))
    ruoi = Image.open(lop).convert("RGBA")
    nen.paste(ruoi, (0, 0), ruoi)
    # trả lại chữ và nút của ứng dụng
    giu = Image.new("L", goc.size, 0)
    lum = goc.convert("L")
    for hop in d["chu"]:
        v = lum.crop(hop)
        toi = v.point(lambda p: 255 if p < 70 else 0).filter(ImageFilter.MaxFilter(3))       # viền chữ, nối kín
        loang = Image.new("L", (toi.width + 2, toi.height + 2), 0)
        loang.paste(toi, (1, 1))
        ImageDraw.floodfill(loang, (0, 0), 128)                                                # phần ngoài chữ
        chu_ = loang.crop((1, 1, toi.width + 1, toi.height + 1)).point(lambda p: 0 if p == 128 else 255)
        giu.paste(chu_, hop[:2])
    for x0, y0, x1, y1, r in d["tron"]:
        ImageDraw.Draw(giu).rounded_rectangle((x0, y0, x1, y1), r, fill=255)
    for hop in d["trang"]:
        giu.paste(lum.crop(hop).point(lambda p: 255 if p > 232 else 0), hop[:2])
    nen.paste(goc, (0, 0), giu)
    doi = Image.new("RGB", (W * 2 + 24, H), (255, 255, 255))
    doi.paste(goc, (0, 0))
    doi.paste(nen, (W + 24, 0))
    doi.save(ra, quality=93)


if __name__ == "__main__":
    if "--render" in sys.argv:
        i = sys.argv.index("--render")
        render(sys.argv[i + 1], sys.argv[i + 2])
    else:
        TAM.mkdir(parents=True, exist_ok=True)
        for ten, anh in zip(("can", "toan_than"), sys.argv[1:3]):
            c = khop(ten)
            tep, lop = TAM / f"{ten}.json", TAM / f"{ten}.png"
            tep.write_text(json.dumps(c, indent=1), encoding="utf-8")
            print(f"[{ten}] lệch mốc thân+chân {c['sai']:.1f}px = {c['sai_than'] * 100:.1f}% bề ngang thân | tay {c['tay']['R']['loi']:.2f} {c['tay']['L']['loi']:.2f} | máy {c['goc']}", flush=True)
            lop.unlink(missing_ok=True)
            kq = subprocess.run([BLENDER, "-b", "--factory-startup", "--python", __file__, "--", "--render", str(tep), str(lop)], capture_output=True, text=True, encoding="utf-8", errors="replace")
            if not lop.exists():
                sys.exit(kq.stdout[-3000:])
            ghep(ten, anh, lop, RA / f"so_1_1_{ten}.jpg")
            print("[OK]", RA / f"so_1_1_{ten}.jpg", flush=True)
