"""Bảng 10 mẫu tóc Ruồi, mỗi mẫu 2 góc (chính diện nghiêng nhẹ + nghiêng hẳn).
blender -b --factory-startup --python scripts/duyet_toc.py -- [--chon 1,2]
"""
import math
import subprocess
import sys
from pathlib import Path

GOC = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(GOC / "scripts"))
RA = Path(r"C:\Projects\kenh-ruoiroblox-out")
TAM = RA / "mau_toc"


def dung(so):
    import bpy
    from mathutils import Vector
    import ruoi_gneef as R
    import toc_ruoi as T

    bpy.ops.wm.read_factory_settings(use_empty=True)
    sc = bpy.context.scene
    ruoi = R.tao_ruoi(bieu_cam="cuoi_nhe", toc=so)
    w = bpy.data.worlds.new("w")
    sc.world = w
    w.use_nodes = True
    bg = w.node_tree.nodes["Background"]
    bg.inputs["Color"].default_value = (0.55, 0.50, 0.46, 1)
    bg.inputs["Strength"].default_value = 0.8
    for ten, vt, mau, cs, co in (("key", (-1.8, -2.0, 2.8), (1, .94, .86), 55, 1.2), ("fill", (1.4, -2.2, 1.5), (1, .97, .94), 22, 2.0),
                                 ("rim", (1.4, 1.1, 2.6), (1, .9, .78), 75, .7), ("rim2", (-1.5, 1.0, 2.4), (.8, .88, 1), 45, .7)):
        ld = bpy.data.lights.new(ten, "AREA")
        ld.color, ld.energy, ld.size, ld.use_shadow = mau, cs, co, ten == "key"
        o = bpy.data.objects.new(ten, ld)
        sc.collection.objects.link(o)
        o.location = vt
        o.rotation_euler = (Vector((0, 0, 1.6)) - Vector(vt)).to_track_quat("-Z", "Y").to_euler()
    cam = bpy.data.cameras.new("cam")
    cam.sensor_fit, cam.sensor_height, cam.lens = "VERTICAL", 36.0, 85.0
    cam.dof.use_dof = False
    c = bpy.data.objects.new("cam", cam)
    sc.collection.objects.link(c)
    sc.camera = c
    r = sc.render
    r.engine = "BLENDER_EEVEE"
    r.resolution_x, r.resolution_y = 540, 620
    sc.eevee.taa_render_samples = 16
    sc.view_settings.view_transform = "AgX"
    sc.view_settings.look = "AgX - Punchy"
    sc.view_settings.exposure = 0.7
    dich = Vector((0, 0, 1.615))
    d = 0.96 * cam.lens / cam.sensor_height
    for goc, ph in (("a", 16), ("b", 72)):
        a, b = math.radians(ph), math.radians(6)
        c.location = dich + Vector((math.sin(a) * math.cos(b), -math.cos(a) * math.cos(b), math.sin(b))) * d
        c.rotation_euler = (dich - c.location).to_track_quat("-Z", "Y").to_euler()
        r.filepath = str(TAM / f"t{so:02d}{goc}.png")
        bpy.ops.render.render(write_still=True)
    print(f"[TOC {so}] xong", flush=True)


if __name__ == "__main__":
    tv = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
    chon = [int(x) for x in tv[tv.index("--chon") + 1].split(",")] if "--chon" in tv else list(range(1, 11))
    TAM.mkdir(parents=True, exist_ok=True)
    import toc_ruoi as T
    for i in chon:
        dung(i)
    ten = [k for k, _ in T.KIEU]
    ghep = (
        "from PIL import Image,ImageDraw,ImageFont\n"
        f"t=r'{TAM}';ten={ten!r}\n"
        "W,H,L=540,620,56\n"
        "f=ImageFont.truetype(r'C:\\Windows\\Fonts\\arialbd.ttf',30)\n"
        "g=Image.new('RGB',(W*5+40,(H*2+L)*2+10),(255,255,255));d=ImageDraw.Draw(g)\n"
        "for i in range(10):\n"
        "    x,y=(i%5)*(W+10),(i//5)*(H*2+L+10)\n"
        "    d.text((x+12,y+10),f'{i+1}. {ten[i]}',font=f,fill=(20,20,24))\n"
        "    for k,s in enumerate('ab'):\n"
        "        g.paste(Image.open(t+chr(92)+f't{i+1:02d}{s}.png').convert('RGB'),(x,y+L+k*H))\n"
        f"g.save(r'{RA / 'bang_10_mau_toc.jpg'}',quality=92)\n"
    )
    if all((TAM / f"t{i:02d}b.png").exists() for i in range(1, 11)):
        subprocess.run(["python", "-c", ghep], check=True)
        print("[OK]", RA / "bang_10_mau_toc.jpg")
