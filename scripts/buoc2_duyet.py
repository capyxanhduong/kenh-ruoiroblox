"""Bước 2: 4 ô duyệt bối cảnh 1 và 2, ghép lưới 1440x2560.
blender -b --factory-startup --python scripts/buoc2_duyet.py -- [--o 1,2,3,4] [--nhap]
"""
import math
import subprocess
import sys
import time
from pathlib import Path

GOC = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(GOC / "scripts"))
RA = Path(r"C:\Projects\kenh-ruoiroblox-out")
TAM = RA / "buoc2_o"

# ô: (bối cảnh, tiêu cự, vị trí máy, điểm nhìn, exposure, glare)
O = {
    1: ("ngay", 28, (0.40, -2.66, 1.74), (0.18, 1.05, 1.17), 0.50, 0.6),
    2: ("ngay", 70, (1.05, -0.55, 1.34), (0.93, 1.42, 0.845), 0.45, 0.3),
    3: ("dem", 29, (-0.02, -2.42, 2.62), (0.00, 0.80, 0.76), 0.90, 0.8),
    4: ("dem", 80, None, None, 0.35, 0.8),
}


def dung(so_o, nhap):
    import bpy
    from mathutils import Vector
    import boi_canh as B
    import so_nguc_gneef as S

    bpy.ops.wm.read_factory_settings(use_empty=True)
    sc = bpy.context.scene
    canh, lens, vt, nhin, ex, glare = O[so_o]
    ruoi = B.phong_ngay() if canh == "ngay" else B.phong_dem()
    if vt is None:                                        # cận Ruồi: đầu + ngực, máy lệch nhẹ khỏi hướng mặt
        huong, cho = ruoi["huong"], ruoi["cho"]
        h = huong.copy()
        h.rotate(__import__("mathutils").Euler((0, 0, math.radians(9))))
        nhin = cho + Vector((0, 0, 1.345))
        vt = nhin + h * (1.19 * lens / 36.0) + Vector((0, 0, 0.07))
    vt, nhin = Vector(vt), Vector(nhin)

    cam = bpy.data.cameras.new("cam")
    cam.sensor_fit, cam.sensor_height, cam.lens = "VERTICAL", 36.0, lens
    cam.dof.use_dof = False
    c = bpy.data.objects.new("cam", cam)
    sc.collection.objects.link(c)
    sc.camera = c
    c.location = vt
    c.rotation_euler = (nhin - vt).to_track_quat("-Z", "Y").to_euler()

    r = sc.render
    r.engine = "BLENDER_EEVEE"
    r.resolution_x, r.resolution_y = (540, 960) if nhap else (720, 1280)
    sc.eevee.taa_render_samples = 12
    sc.eevee.shadow_ray_count, sc.eevee.shadow_step_count = 3, 10
    sc.view_settings.view_transform = "AgX"
    sc.view_settings.look = "AgX - Punchy"
    sc.view_settings.exposure = ex
    S.bat_glare(sc, manh=glare)
    r.image_settings.file_format = "PNG"
    r.filepath = str(TAM / f"o{so_o}.png")
    t0 = time.time()
    bpy.ops.render.render(write_still=True)
    print(f"[O{so_o}] render {time.time() - t0:.2f}s", flush=True)


if __name__ == "__main__":
    tv = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
    nhap = "--nhap" in tv
    TAM.mkdir(parents=True, exist_ok=True)
    for i in ([int(x) for x in tv[tv.index("--o") + 1].split(",")] if "--o" in tv else [1, 2, 3, 4]):
        dung(i, nhap)
    ghep = (
        "from PIL import Image\n"
        f"t=r'{TAM}'\n"
        "g=Image.new('RGB',(1440,2560))\n"
        "[g.paste(Image.open(t+chr(92)+f'o{i+1}.png').convert('RGB').resize((720,1280),1),((i%2)*720,(i//2)*1280)) for i in range(4)]\n"
        "from PIL import ImageDraw\n"
        "d=ImageDraw.Draw(g);d.rectangle([717,0,722,2559],fill=(255,255,255));d.rectangle([0,1277,1439,1282],fill=(255,255,255))\n"
        f"g.save(r'{RA / 'buoc2_duyet_boi_canh_1_2.jpg'}',quality=93)\n"
    )
    if all((TAM / f"o{i}.png").exists() for i in (1, 2, 3, 4)):
        subprocess.run(["python", "-c", ghep], check=True)
        print("[OK]", RA / "buoc2_duyet_boi_canh_1_2.jpg")
