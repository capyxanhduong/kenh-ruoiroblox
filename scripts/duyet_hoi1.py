"""Tập 1 "Đừng Chớp Mắt" — lưới duyệt 12 ảnh tĩnh Hồi 1 (S01-S12).
blender -b --factory-startup --python scripts/duyet_hoi1.py -- [--o 1,2,...]
"""
import math
import subprocess
import sys
import time
from pathlib import Path

GOC = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(GOC / "scripts"))
RA = Path(r"C:\Projects\kenh-ruoiroblox-out")
TAM = RA / "hoi1_o"
FILE = RA / "tap01_hoi1_duyet_canh.jpg"
TI_LE = 9 / 16


def _nap():
    global bpy, Matrix, V, B, C, D, R, S
    import bpy
    from mathutils import Matrix, Vector as V
    import boi_canh as B
    import chat_kenh as C
    import dao_cu_hoi1 as D
    import ruoi_gneef as R
    import so_nguc_gneef as S


def may(nhin, rong, lens, yaw=0.0, pitch=0.0, roll=0.0):
    """Đặt máy sao cho khung tại điểm nhìn rộng `rong` mét."""
    nhin = V(nhin)
    d = rong / TI_LE * lens / 36.0
    a, b = math.radians(yaw), math.radians(pitch)
    vt = nhin + V((math.sin(a) * math.cos(b), -math.cos(a) * math.cos(b), math.sin(b))) * d
    q = (nhin - vt).to_track_quat("-Z", "Y").to_matrix().to_4x4() @ Matrix.Rotation(math.radians(roll), 4, "Z")
    _cam(vt, q.to_euler(), lens)


def may_tren(y, rong, z_nhin, lens):
    """Top-down thẳng đứng: đỉnh khung = +Y."""
    _cam(V((0, y, z_nhin + rong / TI_LE * lens / 36.0)), (0, 0, 0), lens)


def _cam(vt, xoay, lens):
    cam = bpy.data.cameras.new("cam")
    cam.sensor_fit, cam.sensor_height, cam.lens = "VERTICAL", 36.0, lens
    cam.dof.use_dof = False
    c = bpy.data.objects.new("cam", cam)
    bpy.context.scene.collection.objects.link(c)
    bpy.context.scene.camera = c
    c.location, c.rotation_euler = vt, xoay


def phong():
    col, soi = B.nen_ngay()
    bpy.context.view_layer.update()
    for o in bpy.context.scene.objects:          # máy được lùi ra sau tường trước
        if o.name.startswith("tuong_truoc"):
            o.visible_camera = False
    return col, soi


def san_nhin_xuong():
    """Nền top-down: sàn gỗ tối ấm + thảm dệt + đèn vàng chiếu xiên."""
    col = B.col_cua("TOP")
    B.san_van(col, 4.0, 5.0, B.go("Go_San_Toi", "#6B472C", (0.34, 0.40)), R.nhua("Khe_San", "#22150C", 0.9, 0.05))
    B.tham(col, 0.04, 0.0, 1.10, 2.30)
    B.nen_troi((0.42, 0.34, 0.28, 1), 0.55)
    B.den("am_xien", "AREA", (-1.7, 0.9, 1.9), (0, 0, 0.4), B.mau_tuyen("#FFB464"), 62, 0.6, True)
    B.den("am_phu", "AREA", (1.3, -0.7, 2.4), (0, 0, 0.4), B.mau_tuyen("#FFEBD6"), 24, 2.0)
    return col


def nguoi_so(col, n, chuoi, rong=0.56, cao=0.14, z=1.02, den=1.5, vien=False):
    n["than"] += D.so_nguc(col, chuoi, (0, -0.205, z), rong, cao, den, vien)
    return n


# ---------------------------------------------------------------- 12 shot
def s01():
    col, _ = phong()
    a = nguoi_so(col, D.thanh_nien(col), "412,633")
    D.dang(a, (0, 3, 0), (0, 3, 0))
    D.dat_nguoi(a, (-0.76, 0.95, 0), 5)
    o = nguoi_so(col, D.ong_gia(col), "3,046", 0.48)
    D.dang(o, (0, 3, 0), (0, 3, 0))
    D.dat_nguoi(o, (0.76, 0.95, 0), -5, 0.978)
    r = R.tao_ruoi(bieu_cam="cuoi_nhe")
    R.dat_tu_the(r, tay_phai=(-16, 10, 0), tay_trai=(16, 10, 0), chan_phai=(18, 0, 0), chan_trai=(-10, 0, 0))
    so = D.so_nguc(col, "897,321", (0, -0.215, 1.02), 0.64, 0.165, 1.5)
    B.dat(so, Matrix.Translation((0, 0.0, 0)))
    for x in so:
        w = x.matrix_world.copy()
        x.parent, x.parent_type, x.parent_bone = r["arm"], "BONE", "than"
        bpy.context.view_layer.update()
        x.matrix_world = w
    r["arm"].location, r["arm"].scale = (0, -0.05, 0.0), (0.652,) * 3
    may((0.05, 0.6, 0.90), 2.75, 32, -13, 7)
    return 0.18


def _me_be(col, mat_me, mat_be, mau_ao, x_me, x_be, z_be, y_be=-0.34):
    m = D.me(col, mat_me)
    D.dang(m, (32, 3, 46), (32, 3, 46), cui=4)
    D.dat_nguoi(m, (x_me, 0.55, 0))
    be = D.em_be(col, mat_be, mau_ao, so="1,000,000", rong_so=0.37, cao_so=0.092)
    B.dat(be, Matrix.Translation((x_be, 0.55 + y_be, z_be)))
    return m, be


def s02():
    col, _ = phong()
    _me_be(col, "cuoi_nhe", "cuoi_tit", "#2FB7A8", 0.0, 0.0, 0.70)
    may((0, 0.30, 1.27), 1.20, 50, -13, 3)
    return 0.18


def _hai_noi(col, duoi):
    D.be_trong_noi(col, 0.49, "cuoi_nhe", "#F4A9C0", "#57C7C0", "1,000,000" if duoi == 3 else "999,998")
    if duoi == 3:
        D.be_trong_noi(col, -0.49, "o_do", "#2FB7A8", "#A8DCEB", "1,000,000")
    else:
        D.be_trong_noi(col, -0.49, "nham_mat_u_u", "#FACC15", "#57C7C0", "999,996")


def s03():
    _hai_noi(san_nhin_xuong(), 3)
    may_tren(0.0, 1.19, 0.50, 35)
    return 0.18


def s04():
    col = san_nhin_xuong()
    D.be_trong_noi(col, 0.0, "o_do", "#2FB7A8", "#A8DCEB", "999,999")
    may_tren(0.0, 0.86, 0.55, 55)
    return 0.18


def s05():
    col, _ = phong()
    B.dat(D.ghe_banh(col), Matrix.Translation((-0.2, 0.98, 0)))
    o = D.ong_gia(col, "buon_ba")
    o["than"] += D.so_nguc(col, "0", (0, -0.21, 1.04), 0.23, 0.29, 3.0, vien=True, cung=False)
    o["than"] += D.hao_quang(col, (0, -0.212, 1.04), 0.175, 0.195)
    D.dang(o, (36, 2, 0), (36, 2, 0), chan_phai=90, chan_trai=90, cui=-4)
    D.dat_nguoi(o, (-0.2, 0.92, -0.02), 0, 0.978)
    may((-0.2, 0.80, 1.24), 1.40, 55, -15, 7)
    return 0.18


def s06():
    col, _ = phong()
    a = nguoi_so(col, D.thanh_nien(col), "412,632")
    D.dang(a, (-30, 10, 0), (48, 10, 0), chan_phai=30, chan_trai=-26)
    D.dat_nguoi(a, (0, 0.55, 0.015), 8)
    may((0, 0.45, 1.05), 1.40, 45, -13, -3)
    return 0.18


def s07():
    col, _ = phong()
    _me_be(col, "cuoi_nhe", "lo_lang_gon_song", "#FACC15", -0.06, 0.12, 0.72)
    may((0.05, 0.30, 1.31), 1.05, 50, -11, 3)
    return 0.18


def s08():
    col, _ = phong()
    m = D.me(col, "buon_ba")
    D.dang(m, (34, 3, 46), (34, 3, 46), cui=10)
    D.dat_nguoi(m, (0.02, 0.27, 0))
    be = D.em_be(col, "can_rang_nham_mat", "#FACC15", so="999,998", rong_so=0.33, cao_so=0.088)
    B.dat(be, Matrix.Translation((0.04, -0.06, 0.655)))
    may((0.04, -0.12, 1.21), 0.74, 65, -9, 7, 8)
    return 0.18


def s09():
    col, _ = phong()
    m = D.me(col, "buon_ba")
    D.dang(m, (40, 4, 22), (40, 4, 22), cui=13, nghieng=-5)
    D.dat_nguoi(m, (0, 0.6, 0))
    be = D.em_be(col, "nham_mat_u_u", "#FACC15")
    B.dat(be, Matrix.Translation((0.30, 0.14, 0.34)))
    may((0.03, 0.42, 1.42), 0.88, 65, -20, -7)
    return 0.18


def s10():
    _hai_noi(san_nhin_xuong(), 10)
    may_tren(0.0, 1.19, 0.50, 35)
    return 0.18


def s11():
    col, _ = phong()
    r = R.tao_ruoi(bieu_cam="o_do")
    S.tao_so_nguc("dem", arm=r["arm"])
    R.dat_tu_the(r, tay_phai=(16, 10, 0), tay_trai=(16, 10, 0), chan_phai=(76, 0, 0), chan_trai=(76, 0, 0), vi_tri=(-0.40, 2.88, -0.06))   # ngồi trên sofa
    B.dat(D.banh_sinh_nhat(col), Matrix.Translation((-0.40, 1.90, 0.0)) @ Matrix.Scale(1.2, 4))
    may((-0.38, 2.68, 1.02), 1.40, 45, -11, 13)
    return 0.18


def s12():
    col, _ = phong()
    reu = B.go("Go_Reu", "#3E4A34", (0.42, 0.52))
    B.dat(B.ban(col, reu, 1.30, 0.65, 0.76), Matrix.Translation((0, 0.55, 0)))
    de = B.go("Go_DeLich", "#5A3A22", (0.45, 0.55), 0.5)
    B.khoi("de_lich", (0, 0.33, 0.786), (0.50, 0.22, 0.052), de, col, 0.012, truc=0)
    B.lich_ban(col, Matrix.Translation((0, 0.33, 0.812)))
    mau_thap = B.col_cua("CayBan")
    B.chau_cay(mau_thap, 0.34, 0.66, 0.34, 9)
    B.dat(list(mau_thap.objects), Matrix.Translation((0, 0, 0.76)))
    m = D.me(col, "lo_lang_gon_song")
    D.dang(m, (0, 8, 0), (0, 8, 0), cui=4)
    D.dat_nguoi(m, (0, 1.20, 0))
    may((0, 0.33, 1.19), 0.64, 65, -10, 3)
    return 0.18


SHOT = [s01, s02, s03, s04, s05, s06, s07, s08, s09, s10, s11, s12]


def dem_tris():
    dg = bpy.context.evaluated_depsgraph_get()
    tong = 0
    for o in bpy.context.scene.objects:
        if o.type in {"MESH", "CURVE", "FONT"} and not o.hide_render:
            e = o.evaluated_get(dg)
            me = e.to_mesh()
            me.calc_loop_triangles()
            tong += len(me.loop_triangles)
            e.to_mesh_clear()
    return tong


def dung(i):
    bpy.ops.wm.read_factory_settings(use_empty=True)
    ex = SHOT[i - 1]()
    sc = bpy.context.scene
    r = sc.render
    r.engine = "BLENDER_EEVEE"
    r.resolution_x, r.resolution_y = 540, 960
    sc.eevee.taa_render_samples = 8
    sc.eevee.shadow_ray_count, sc.eevee.shadow_step_count = 3, 10
    sc.view_settings.exposure = ex
    C.van_san_ca_canh()
    C.ap_compositor_kenh(sc, glare=0.40)
    r.image_settings.file_format = "PNG"
    r.filepath = str(TAM / f"s{i:02d}.png")
    bpy.context.view_layer.update()
    tris = dem_tris()
    t0 = time.time()
    bpy.ops.render.render(write_still=True)
    dt = time.time() - t0
    print(f"[S{i:02d}] render {dt:.2f}s | tris {tris}", flush=True)
    return dt, tris


def ghep():
    ma = (
        "from PIL import Image,ImageDraw,ImageFont\n"
        f"t=r'{TAM}'\n"
        "g=Image.new('RGBA',(2160,2880))\n"
        "[g.paste(Image.open(t+chr(92)+f's{i+1:02d}.png').convert('RGBA'),((i%4)*540,(i//4)*960)) for i in range(12)]\n"
        "lop=Image.new('RGBA',g.size,(0,0,0,0));d=ImageDraw.Draw(lop)\n"
        "f=ImageFont.truetype(r'C:\\Windows\\Fonts\\arialbd.ttf',28)\n"
        "for i in range(12):\n"
        "    x,y=(i%4)*540,(i//4)*960\n"
        "    d.rounded_rectangle([x+10,y+10,x+80,y+48],8,fill=(0,0,0,150))\n"
        "    d.text((x+45,y+29),f'S{i+1:02d}',font=f,fill=(255,255,255,255),anchor='mm')\n"
        "g=Image.alpha_composite(g,lop);d=ImageDraw.Draw(g)\n"
        "[d.rectangle([x-2,0,x+1,2879],fill=(255,255,255)) for x in (540,1080,1620)]\n"
        "[d.rectangle([0,y-2,2159,y+1],fill=(255,255,255)) for y in (960,1920)]\n"
        f"g.convert('RGB').save(r'{FILE}',quality=92)\n"
    )
    subprocess.run(["python", "-c", ma], check=True)
    print("[OK]", FILE, flush=True)


if __name__ == "__main__":
    tv = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
    TAM.mkdir(parents=True, exist_ok=True)
    _nap()
    t_dau = time.time()
    so = [int(x) for x in tv[tv.index("--o") + 1].split(",")] if "--o" in tv else list(range(1, 13))
    kq = [dung(i) for i in so]
    print(f"[TONG] render {sum(k[0] for k in kq):.2f}s | ca dung canh {time.time() - t_dau:.1f}s | tris cao nhat {max(k[1] for k in kq)}")
    if all((TAM / f"s{i:02d}.png").exists() for i in range(1, 13)):
        ghep()
