"""Ảnh riêng Ruồi trên nền trơn: trước, 3/4, nghiêng, sau.
blender -b --factory-startup --python scripts/anh_nhan_vat.py
"""
import math
import subprocess
import sys
from pathlib import Path

import bpy
from mathutils import Vector

GOC = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(GOC / "scripts"))
import ruoi_gneef as R

RA = Path(r"C:\Projects\kenh-ruoiroblox-out")
TAM = RA / "nhan_vat"
TAM.mkdir(parents=True, exist_ok=True)

bpy.ops.wm.read_factory_settings(use_empty=True)
sc = bpy.context.scene
R.tao_ruoi(bieu_cam="cuoi_nhe")
w = bpy.data.worlds.new("w")
sc.world = w
w.use_nodes = True
bg = w.node_tree.nodes["Background"]
bg.inputs["Color"].default_value = (0.60, 0.60, 0.62, 1)
bg.inputs["Strength"].default_value = 0.9
tam = Vector((0, 0, 1.0))
den = []
for ten, vt, mau, cs, co in (("key", (-1.8, -2.4, 3.0), (1, .95, .88), 80, 1.6), ("fill", (2.0, -2.2, 1.4), (.96, .97, 1), 35, 2.4),
                             ("rim", (1.6, 1.6, 2.8), (1, .92, .82), 90, .9)):
    ld = bpy.data.lights.new(ten, "AREA")
    ld.color, ld.energy, ld.size, ld.use_shadow = mau, cs, co, ten == "key"
    o = bpy.data.objects.new(ten, ld)
    sc.collection.objects.link(o)
    den.append((o, Vector(vt) - tam))

cam = bpy.data.cameras.new("cam")
cam.sensor_fit, cam.sensor_height, cam.lens = "VERTICAL", 36.0, 85.0
cam.dof.use_dof = False
c = bpy.data.objects.new("cam", cam)
sc.collection.objects.link(c)
sc.camera = c
r = sc.render
r.engine = "BLENDER_EEVEE"
r.resolution_x, r.resolution_y = 900, 1400
r.film_transparent = True
r.image_settings.color_mode = "RGBA"
sc.eevee.taa_render_samples = 24
sc.view_settings.view_transform = "AgX"
sc.view_settings.look = "AgX - Punchy"
sc.view_settings.exposure = 0.7

d = 2.75 * cam.lens / cam.sensor_height
for i, ph in enumerate((0, 35, 90, 180)):
    a, b = math.radians(ph), math.radians(4)
    c.location = tam + Vector((math.sin(a) * math.cos(b), -math.cos(a) * math.cos(b), math.sin(b))) * d
    c.rotation_euler = (tam - c.location).to_track_quat("-Z", "Y").to_euler()
    for o, lech in den:                      # đèn đi theo máy để góc nào cũng sáng rõ
        v = lech.copy()
        v.rotate(__import__("mathutils").Euler((0, 0, a)))
        o.location = tam + v
        o.rotation_euler = (-v).to_track_quat("-Z", "Y").to_euler()
    r.filepath = str(TAM / f"g{i}.png")
    bpy.ops.render.render(write_still=True)

ghep = (
    "from PIL import Image,ImageDraw,ImageFont\n"
    f"t=r'{TAM}'\n"
    "g=Image.new('RGB',(3600,1490),(236,236,238));d=ImageDraw.Draw(g)\n"
    "f=ImageFont.truetype(r'C:\\Windows\\Fonts\\arialbd.ttf',40)\n"
    "for i,n in enumerate(['Trước','Chéo 3/4','Nghiêng','Sau']):\n"
    "    a=Image.open(t+chr(92)+f'g{i}.png').convert('RGBA');g.paste(a,(i*900,0),a)\n"
    "    d.text((i*900+450,1430),n,font=f,fill=(40,40,44),anchor='mm')\n"
    f"g.save(r'{RA / 'ruoi_nen_trong.jpg'}',quality=94)\n"
)
subprocess.run(["python", "-c", ghep], check=True)
print("[OK]", RA / "ruoi_nen_trong.jpg")
