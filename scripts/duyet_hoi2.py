"""Tập 1 "Đừng Chớp Mắt" — lưới duyệt 10 ảnh tĩnh Hồi 2 (S13-S22).
blender -b --factory-startup --python scripts/duyet_hoi2.py -- [--o 13,14,...]
"""
import math
import subprocess
import sys
import time
from pathlib import Path

GOC = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(GOC / "scripts"))
import duyet_hoi1 as H  # noqa: E402  (máy ảnh và đếm tam giác dùng chung)

RA = Path(r"C:\Projects\kenh-ruoiroblox-out")
TAM = RA / "hoi2_o"
FILE = RA / "tap01_hoi2_duyet_canh.jpg"
SO = list(range(13, 23))


def _nap():
    global bpy, Matrix, V, B, C, D, E, R
    H._nap()
    bpy, Matrix, V = H.bpy, H.Matrix, H.V
    B, C, D, R = H.B, H.C, H.D, H.R
    import boi_canh_dam_lay as E


# ---------------------------------------------------------------- tiện ích
def an_tuong_truoc(ca_tran=False):
    """Máy lùi ra sau tường trước (hoặc lên trên trần): ẩn riêng với máy, ánh sáng giữ nguyên."""
    bpy.context.view_layer.update()
    ten = {"tuong_truoc"} | ({"tran"} if ca_tran else set())
    for o in bpy.context.scene.objects:
        if o.type == "MESH" and o.name.split(".")[0] in ten:
            o.visible_camera = False


def mat_me(n, ten):
    n["dau"][1].data.materials[0] = D.F.tao_vat_lieu_mat_gneef(ten)


def so_ruoi(r, chuoi):
    for o in r["so"]:
        if o.type == "FONT":
            o.data.body = chuoi


def chia_me(n, ben, M, dich):
    """Chĩa cả cánh tay của người khối (chưa xoay tay) về điểm `dich`. M = ma trận đặt người."""
    s = -1 if ben == "R" else 1
    p = M @ V((s * 0.525, 0, 1.31))
    hien = (M.to_3x3() @ V((0, 0, -1))).normalized()
    q = hien.rotation_difference((V(dich) - p).normalized()).to_matrix().to_4x4()
    B.dat(n["tay" + ben], Matrix.Translation(p) @ q @ Matrix.Translation(-p))


def chia_ruoi(r, ben, dich):
    """Chĩa tay Ruồi (xương) về điểm `dich` trong thế giới."""
    arm = r["arm"]
    bpy.context.view_layer.update()
    pb = arm.pose.bones["tay_tren." + ben]
    d = arm.matrix_world.inverted() @ V(dich) - pb.head
    q = (pb.tail - pb.head).rotation_difference(d).to_matrix().to_4x4()
    pb.matrix = Matrix.Translation(pb.head) @ q @ Matrix.Translation(-pb.head) @ pb.matrix
    bpy.context.view_layer.update()


def nam_tay_ruoi(r, ben, dau, cuoi):
    """Đặt hẳn cả tay Ruồi nằm từ điểm `dau` (vai áo) về phía `cuoi` (cổ tay)."""
    arm = r["arm"]
    chia_ruoi(r, ben, arm.matrix_world @ arm.pose.bones["tay_tren." + ben].head + (V(cuoi) - V(dau)))
    pb = arm.pose.bones["tay_tren." + ben]
    pb.matrix = Matrix.Translation(arm.matrix_world.inverted() @ V(dau) - pb.head) @ pb.matrix
    bpy.context.view_layer.update()


def may_dat(vt, nhin, lens, roll=0.0):
    vt, nhin = V(vt), V(nhin)
    q = (nhin - vt).to_track_quat("-Z", "Y").to_matrix().to_4x4() @ Matrix.Rotation(math.radians(roll), 4, "Z")
    H._cam(vt, q.to_euler(), lens)


def an_dom_gan(d, may_o, gan=7.0):
    """Đom đóm sát máy thành đốm to che hình: ẩn."""
    for o in d["col"].objects:
        if o.name.startswith("dom_") and (o.location - may_o).length < gan:
            o.hide_render = True


# ---------------------------------------------------------------- 10 shot: trả về (exposure, glare)
def s13():
    r = B.phong_dem(co_me=False)
    an_tuong_truoc()
    col = r["col"]
    so_ruoi(r, "49,998")
    ghe = B.ghe(col, r["go_ghe"], 0.525)                   # lưng ghế lớn chắn góc dưới phải
    B.dat(ghe, Matrix.Translation((1.14, -0.80, 0)) @ Matrix.Rotation(math.radians(158), 4, "Z"))
    n = D.me(col, "buon_ba")
    M = Matrix.Translation((0.98, 0.08, 0)) @ Matrix.Rotation(math.radians(-8), 4, "Z")
    D.dang(n, (0, 0, 0), (0, 0, 0), cui=8, nghieng=4)
    D.dat_nguoi(n, (0.98, 0.08, 0), -8)
    for ben, x in (("R", 0.80), ("L", 1.20)):
        chia_me(n, ben, M, (x, -0.80, 0.86))
    H.may((0.27, 0.45, 1.10), 1.98, 35, 22, 14)
    return 0.35, 0.45


def s14():
    r = B.phong_dem()
    an_tuong_truoc()
    so_ruoi(r, "49,998")
    chia_ruoi(r, "L", (0.30, 0.66, 0.93))
    M = Matrix.Translation((1.03, 0.50, 0)) @ Matrix.Rotation(math.radians(-40), 4, "Z")
    n = r["me"]
    p = M @ V((-0.525, 0, 1.31))                           # tay phải Mẹ đang đưa trước: nắn về tay Ruồi
    goc_tay = n["tayR"][-1].matrix_world @ (sum((V(c) for c in n["tayR"][-1].bound_box), V()) / 8)
    q = (goc_tay - p).normalized().rotation_difference((V((0.34, 0.66, 0.94)) - p).normalized()).to_matrix().to_4x4()
    B.dat(n["tayR"], Matrix.Translation(p) @ q @ Matrix.Translation(-p))
    H.may((0.42, 0.75, 1.17), 2.45, 36, 0, 8)
    return 0.40, 0.45


def s15():
    r = B.phong_dem(co_me=False)
    an_tuong_truoc()
    so_ruoi(r, "49,996")
    R.doi_mat(r, "buon_ba")
    H.may((-0.33, 1.05, 1.24), 1.27, 62, -7, 6)
    return 0.35, 0.45


def s16():
    r = B.phong_dem(co_me=False)
    an_tuong_truoc()
    so_ruoi(r, "49,996")
    R.doi_mat(r, "o_do")
    R.dat_tu_the(r, tay_phai=(30, 12, 0), tay_trai=(30, 12, 0), chan_phai=(90, 0, 0), chan_trai=(90, 0, 0), than=(-40, 0, 0), dau=(24, -20, 0))
    B.den("cyan_cua", "AREA", (-1.45, 0.85, 1.55), (-0.35, 1.40, 1.40), B.mau_tuyen("#35E6FF"), 20, 0.35)
    H.may((-0.33, 1.05, 1.24), 1.27, 62, -7, 6)
    return 0.35, 0.45


def s17():
    E.dam_lay("nghi")
    may_dat((2.55, -8.4, 2.55), (2.10, 6.0, 1.10), 26)
    return 0.25, 0.55


def s18():
    E.dam_lay("nghi")
    may_dat((8.6, 9.6, 0.62), (0.0, 12.4, 1.15), 45, 20)
    return 0.25, 0.55


def s19():
    d = E.dam_lay("nghi")
    for o in d["cau"]:
        o.hide_render = True
    an_dom_gan(d, V((1.7, -5.2, 0.55)))
    may_dat((1.7, -5.2, 0.55), (0.25, E.Y_QUAI - 1.2, 2.95), 55)
    return 0.25, 0.55


def s20():
    d = E.dam_lay("nghi")
    for o in d["cau"]:
        o.hide_render = True
    an_dom_gan(d, V((0, -5.2, 1.55)))
    may_dat((0, -5.2, 1.55), (0, E.Y_QUAI, 1.55), 42)
    return 0.25, 0.55


def s21():
    r = B.phong_dem(ngoi=True, co_me=False)
    an_tuong_truoc()
    so_ruoi(r, "49,988")
    R.doi_mat(r, "o_do")
    B.den("cyan_cam", "POINT", (-0.35, 0.36, 1.22), (-0.35, 0.8, 1.5), B.mau_tuyen("#35E6FF"), 4.0, 0.08)
    H.may((-0.29, 0.80, 1.28), 1.76, 56, -11, 0)
    return 0.35, 0.45


def s22():
    r = B.phong_dem(co_me=False)
    an_tuong_truoc(ca_tran=True)
    col = r["col"]
    so_ruoi(r, "49,988")
    R.doi_mat(r, "o_do")
    # insert hành động: hai tay áo nằm ép trên chăn, bàn tay Ruồi (vàng) vừa trượt khỏi bàn tay Mẹ (nâu)
    r["arm"].location.y += 0.20                              # đẩy người Ruồi lên, mặt chỉ lấp ló góc trên trái
    bpy.context.view_layer.update()
    nam_tay_ruoi(r, "R", (-0.50, 0.66, 1.12), (-0.22, 0.26, 1.00))
    for o in bpy.data.collections["NV_ruoi"].objects:        # tay còn lại tranh khung với hai tay chính: ẩn
        if o.name == "ruoi_tay_L":
            o.hide_render = True
    vi_tri, huong = (0.80, 0.60, 0), -52
    M = Matrix.Translation(vi_tri) @ Matrix.Rotation(math.radians(huong), 4, "Z")
    B.dat(B.ghe(col, r["go_ghe"], 0.525), M)
    n = D.me(col, "nham_mat_u_u")
    n["than"] += D.so_nguc(col, "232,314", (0, -0.205, 1.03), 0.50, 0.125, den=0.6)
    D.dang(n, (0, 0, 0), (0, 0, 0), chan_phai=88, chan_trai=88, cui=24, nghieng=10)
    D.dat_nguoi(n, vi_tri, huong)
    for o in n["chanR"] + n["chanL"]:                        # chân nằm dưới mép chăn, bỏ cho khung sạch
        o.hide_render = True
    vai = M @ V((-0.525, 0, 1.31))
    dau, cuoi = V((0.74, 0.06, 1.10)), V((0.24, 0.18, 1.00))     # vai áo -> cổ tay trên chăn
    q = (M.to_3x3() @ V((0, 0, -1))).rotation_difference((cuoi - dau).normalized()).to_matrix().to_4x4()
    B.dat(n["tayR"], Matrix.Translation(dau) @ q @ Matrix.Translation(-vai))
    H.may((0.04, 0.54, 0.98), 1.22, 68, 0, 48)
    return 0.35, 0.45


SHOT = {i: globals()[f"s{i}"] for i in SO}


def dung(i):
    bpy.ops.wm.read_factory_settings(use_empty=True)
    ex, glare = SHOT[i]()
    sc = bpy.context.scene
    r = sc.render
    r.engine = "BLENDER_EEVEE"
    r.resolution_x, r.resolution_y = 540, 960
    sc.eevee.taa_render_samples = 8
    sc.eevee.shadow_ray_count, sc.eevee.shadow_step_count = 3, 10
    dam = 17 <= i <= 20
    if dam:
        sc.eevee.use_raytracing = True                      # phản chiếu mặt nước
    sc.view_settings.exposure = ex
    if not dam:
        C.van_san_ca_canh()
    C.ap_compositor_kenh(sc, glare=glare, che_do="dem")
    r.image_settings.file_format = "PNG"
    r.filepath = str(TAM / f"s{i:02d}.png")
    bpy.context.view_layer.update()
    tris = H.dem_tris()
    t0 = time.time()
    bpy.ops.render.render(write_still=True)
    dt = time.time() - t0
    print(f"[S{i:02d}] render {dt:.2f}s | tris {tris}", flush=True)
    return dt, tris


def ghep():
    ma = (
        "from PIL import Image,ImageDraw,ImageFont\n"
        f"t=r'{TAM}'\n"
        "g=Image.new('RGBA',(2700,1920))\n"
        "[g.paste(Image.open(t+chr(92)+f's{i+13}.png').convert('RGBA'),((i%5)*540,(i//5)*960)) for i in range(10)]\n"
        "lop=Image.new('RGBA',g.size,(0,0,0,0));d=ImageDraw.Draw(lop)\n"
        "f=ImageFont.truetype(r'C:\\Windows\\Fonts\\arialbd.ttf',28)\n"
        "for i in range(10):\n"
        "    x,y=(i%5)*540,(i//5)*960\n"
        "    d.rounded_rectangle([x+10,y+10,x+80,y+48],8,fill=(0,0,0,150))\n"
        "    d.text((x+45,y+29),f'S{i+13}',font=f,fill=(255,255,255,255),anchor='mm')\n"
        "g=Image.alpha_composite(g,lop);d=ImageDraw.Draw(g)\n"
        "[d.rectangle([x-2,0,x+1,1919],fill=(255,255,255)) for x in (540,1080,1620,2160)]\n"
        "d.rectangle([0,958,2699,961],fill=(255,255,255))\n"
        f"g.convert('RGB').save(r'{FILE}',quality=92)\n"
    )
    subprocess.run(["python", "-c", ma], check=True)
    print("[OK]", FILE, flush=True)


if __name__ == "__main__":
    tv = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
    TAM.mkdir(parents=True, exist_ok=True)
    _nap()
    t_dau = time.time()
    so = [int(x) for x in tv[tv.index("--o") + 1].split(",")] if "--o" in tv else SO
    kq = {i: dung(i) for i in so}
    print(f"[TONG] render {sum(k[0] for k in kq.values()):.2f}s | ca dung canh {time.time() - t_dau:.1f}s", flush=True)
    for ten, nhom in (("Set 2", (13, 14, 15, 16, 21, 22)), ("Set 3", (17, 18, 19, 20))):
        if any(i in kq for i in nhom):
            print(f"[TRIS] {ten} cao nhat {max(kq[i][1] for i in nhom if i in kq)}", flush=True)
    if all((TAM / f"s{i:02d}.png").exists() for i in SO):
        ghep()
