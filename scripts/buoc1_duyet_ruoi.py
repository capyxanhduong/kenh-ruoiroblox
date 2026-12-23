"""Bước 1: render 4 ô duyệt Ruồi rồi ghép lưới 2x2.
blender -b --factory-startup --python scripts/buoc1_duyet_ruoi.py -- [--nhap] [--o 1,2,3,4]
"""
import math
import subprocess
import sys
import time
from pathlib import Path

GOC = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(GOC / "scripts"))
RA = Path(r"C:\Projects\kenh-ruoiroblox-out")
TAM = RA / "buoc1_o"

# nền (trên, dưới) | sàn | đèn: (tên, loại, vị trí, màu, công suất, cỡ) | exposure | mặt | số | mồ hôi
O = {
    1: dict(troi=("#F6E2C4", "#FFF3E0"), san="#D9B58A", mat="cuoi_nhe", so=None, ex=0.75,
            den=[("key", "AREA", (-2.2, -2.6, 3.0), (1, .93, .84), 95, 1.6), ("fill", "AREA", (1.8, -3.0, 1.4), (1, .96, .92), 38, 2.5), ("rim", "AREA", (1.6, 1.8, 2.8), (1, .9, .75), 110, 1.0)], the_gioi=.55),
    2: dict(troi=("#F3D9B4", "#FFEFD8"), san=None, mat="cuoi_nhe", so="dem", ex=0.62,
            den=[("key", "AREA", (-1.6, -2.0, 2.6), (1, .93, .84), 48, 1.2), ("fill", "AREA", (1.2, -2.2, 1.5), (1, .97, .94), 18, 2.0), ("rim", "AREA", (1.2, 1.2, 2.4), (1, .9, .75), 60, .8)], the_gioi=.55),
    3: dict(troi=("#050B1F", "#17305A"), san=None, mat="lo_lang_gon_song", so="dem", ex=0.40, mo_hoi=True,
            den=[("key", "AREA", (-1.8, -1.8, 2.4), (.50, .68, 1.0), 26, 1.0), ("fill", "AREA", (0.3, -2.4, 1.6), (1, .92, .86), 28, 1.6), ("rim", "AREA", (1.2, 1.1, 2.3), (.35, .65, 1.0), 90, .7)], the_gioi=.6),
    4: dict(troi=("#120205", "#4A0A12"), san=None, mat="khoc_nuoc_mat", so="vo_cuc", ex=0.40,
            den=[("key", "AREA", (-1.8, -1.8, 2.4), (1.0, .55, .42), 24, 1.0), ("fill", "AREA", (0.3, -2.4, 1.6), (1, .92, .86), 28, 1.6), ("rim", "AREA", (1.2, 1.1, 2.3), (1.0, .18, .15), 90, .7)], the_gioi=.6),
}


# 2 khung so sánh: khớp máy với khung video #205 (toàn thân) và #202 (cận)
O["s1"] = dict(O[1], so="vo_cuc", mat="o_do", vc=(2.73, (0, 0, 1.21), 0, 3))
O["s2"] = dict(O[2], so="vo_cuc", mat="o_do", vc=(1.89, (0, 0, 1.183), 0, 3))


def dung(so_o, nhap):
    import bpy
    from mathutils import Vector
    import ruoi_gneef as R
    import so_nguc_gneef as S
    import pbr_that as P

    cf = dict(O[so_o])
    if "vc" in cf:
        cao_, dich_, ph_, ngang_ = cf["vc"]
        cf["vc"] = (cao_, __import__("mathutils").Vector(dich_), ph_, ngang_)
    bpy.ops.wm.read_factory_settings(use_empty=True)
    sc = bpy.context.scene
    ruoi = R.tao_ruoi(bieu_cam=cf["mat"], mo_hoi=cf.get("mo_hoi", False))
    if cf["so"]:
        S.tao_so_nguc(cf["so"], arm=ruoi["arm"])

    w = bpy.data.worlds.new("w")
    sc.world = w
    w.use_nodes = True
    w.node_tree.nodes.clear()
    N = P._N(w.node_tree)
    z = N("ShaderNodeSeparateXYZ", {0: N("ShaderNodeTexCoord").outputs["Generated"]}).outputs[2]
    nen = N.dai(N.khoang(z, -0.35, 0.35, 0, 1), (0.0, P.lin(cf["troi"][1])), (1.0, P.lin(cf["troi"][0])))
    # camera thấy đúng màu nền, còn ánh sáng môi trường chiếu vào vật thì dịu và gần trung tính
    lp = N("ShaderNodeLightPath").outputs["Is Camera Ray"]
    trung = N("ShaderNodeHueSaturation", {"Saturation": 0.35, "Color": nen}).outputs[0]
    mau = N.mau("MIX", lp, trung, nen)
    manh = N("ShaderNodeMix", {0: lp, 2: cf["the_gioi"], 3: 1.0}).outputs[0]
    bg = w.node_tree.nodes.new("ShaderNodeBackground")
    N.noi(mau, bg.inputs["Color"])
    N.noi(manh, bg.inputs["Strength"])
    N.noi(bg.outputs[0], w.node_tree.nodes.new("ShaderNodeOutputWorld").inputs["Surface"])

    if cf["san"]:
        bpy.ops.mesh.primitive_plane_add(size=40)
        bpy.context.object.data.materials.append(R.nhua("San", cf["san"], 0.8, 0.1))

    for ten, loai, vt, mau_d, cs, co in cf["den"]:
        ld = bpy.data.lights.new(ten, loai)
        ld.color, ld.energy, ld.size = mau_d, cs, co
        ld.use_shadow = ten == "key"
        o = bpy.data.objects.new(ten, ld)
        sc.collection.objects.link(o)
        o.location = vt
        o.rotation_euler = (Vector((0, 0, 1.3)) - Vector(vt)).to_track_quat("-Z", "Y").to_euler()

    cam = bpy.data.cameras.new("cam")
    cam.sensor_fit, cam.sensor_height, cam.lens = "VERTICAL", 36.0, 85.0
    cam.dof.use_dof = False
    c = bpy.data.objects.new("cam", cam)
    sc.collection.objects.link(c)
    sc.camera = c
    if so_o in (1, "s1"):
        cao, dich, ph, ngang = 3.20, Vector((0, 0, 1.00)), 30, 7
    else:
        # đo từ cận cảnh @Gneef: thân chiếm 66% bề ngang khung, vai ở 38.5% từ trên xuống
        cao, dich, ph, ngang = 1.89, Vector((0, 0, 1.183)), {2: 9, 3: -13, 4: 11}.get(so_o, 0), 3
    if "vc" in cf:
        cao, dich, ph, ngang = cf["vc"]
    d = cao * cam.lens / cam.sensor_height
    a, b = math.radians(ph), math.radians(ngang)
    c.location = dich + Vector((math.sin(a) * math.cos(b), -math.cos(a) * math.cos(b), math.sin(b))) * d
    c.rotation_euler = (dich - c.location).to_track_quat("-Z", "Y").to_euler()

    r = sc.render
    r.engine = "BLENDER_EEVEE"
    r.resolution_x, r.resolution_y = (540, 960) if nhap else (1080, 1920)
    sc.eevee.taa_render_samples = 8
    sc.eevee.shadow_ray_count, sc.eevee.shadow_step_count = 3, 10
    sc.view_settings.view_transform = "AgX"
    sc.view_settings.look = "AgX - Punchy"
    sc.view_settings.exposure = cf["ex"]
    S.bat_glare(sc, manh=1.0 if so_o in (3, 4) else 0.7)
    r.image_settings.file_format = "PNG"
    r.filepath = str(TAM / f"o{so_o}.png")
    t0 = time.time()
    bpy.ops.render.render(write_still=True)
    print(f"[O{so_o}] render {time.time() - t0:.2f}s", flush=True)


if __name__ == "__main__":
    tv = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
    nhap = "--nhap" in tv
    chon = [int(x) for x in tv[tv.index("--o") + 1].split(",")] if "--o" in tv else [1, 2, 3, 4]
    TAM.mkdir(parents=True, exist_ok=True)
    for i in chon + (["s1", "s2"] if "--so-sanh" in tv else []):
        dung(i, nhap)
    ghep = (
        "from PIL import Image\n"
        f"t=r'{TAM}'\n"
        "a=[Image.open(t+chr(92)+f'o{i}.png').convert('RGB') for i in (1,2,3,4)]\n"
        "w,h=a[0].size\n"
        "g=Image.new('RGB',(w*2+12,h*2+12),(255,255,255))\n"
        "[g.paste(x.resize((w,h)),((i%2)*(w+12),(i//2)*(h+12))) for i,x in enumerate(a)]\n"
        f"g.save(r'{RA / 'buoc1_duyet_ruoi.jpg'}',quality=93)\n"
    )
    if all((TAM / f"o{i}.png").exists() for i in (1, 2, 3, 4)):
        subprocess.run(["python", "-c", ghep], check=True)
        print("[OK]", RA / "buoc1_duyet_ruoi.jpg")
    if "--so-sanh" in tv:
        lam = (
            "from PIL import Image\n"
            f"t=r'{TAM}';v=r'{RA / 'tham_chieu'}'\n"
            "p=[v+'/0205.png',t+'/os1.png',v+'/0202.png',t+'/os2.png']\n"
            "g=Image.new('RGB',(720*4+36,1280),(255,255,255))\n"
            "[g.paste(Image.open(x).convert('RGB').resize((720,1280),1),(i*732,0)) for i,x in enumerate(p)]\n"
            f"g.save(r'{RA / 'so_sanh_gneef.jpg'}',quality=92)\n"
        )
        subprocess.run(["python", "-c", lam], check=True)
