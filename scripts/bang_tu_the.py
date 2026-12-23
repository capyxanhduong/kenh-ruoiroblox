"""Bảng kiểm tư thế Ruồi trên nền trơn + in số đo thực.
blender -b --factory-startup --python scripts/bang_tu_the.py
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
TAM = RA / "tu_the"
TAM.mkdir(parents=True, exist_ok=True)

TU_THE = [
    ("Đứng", "cuoi_nhe", {}),
    ("Vẫy tay", "cuoi_tit", dict(tay_phai=(0, 150, 0), dau=(0, 0, -8))),
    ("Chỉ tay", "o_do", dict(tay_trai=(92, 8, 0), dau=(0, 12, 0))),
    ("Đi bộ", "cuoi_nhe", dict(tay_phai=(35, 6, 0), tay_trai=(-35, 6, 0), chan_phai=(-28, 0, 0), chan_trai=(28, 0, 0), than=(6, 0, 0))),
    ("Chạy", "can_rang_nham_mat", dict(tay_phai=(-65, 8, 0), tay_trai=(75, 8, 0), chan_phai=(48, 0, 0), chan_trai=(-45, 0, 0), than=(18, 0, 0), dau=(-10, 0, 0))),
    ("Ngồi", "lo_lang_gon_song", dict(chan_phai=(90, 0, 0), chan_trai=(90, 0, 0), tay_phai=(22, 5, 0), tay_trai=(22, 5, 0), vi_tri=(0, 0, -0.525))),
    ("Giơ hai tay", "hoang_so_trang_mat", dict(tay_phai=(150, 18, 0), tay_trai=(150, 18, 0), dau=(8, 0, 0))),
    ("Buồn cúi đầu", "buon_ba", dict(dau=(24, 0, 0), than=(12, 0, 0), tay_phai=(8, 4, 0), tay_trai=(8, 4, 0))),
]

bpy.ops.wm.read_factory_settings(use_empty=True)
sc = bpy.context.scene
ruoi = R.tao_ruoi()
dg = bpy.context.evaluated_depsgraph_get()
diem = [o.matrix_world @ Vector(c) for o in bpy.data.objects if o.type == "MESH" for c in o.bound_box]
for n in ("ruoi_than", "ruoi_tay_R", "ruoi_chan_R"):
    zs = [(bpy.data.objects[n].matrix_world @ v.co) for v in bpy.data.objects[n].data.vertices]
    print(f"[SO DO] {n} dai {max((a - b).length for a in zs[::7] for b in zs[::7]):.3f} m (cheo)")
print(f"[SO DO] cao {max(p.z for p in diem):.3f} m | dau rong {2 * R.HEAD_R:.3f} cao {R.HEAD_H:.3f} tam z {R.HEAD_Z:.3f}")
w = bpy.data.worlds.new("w")
sc.world = w
w.use_nodes = True
bg = w.node_tree.nodes["Background"]
bg.inputs["Color"].default_value = (0.60, 0.60, 0.62, 1)
bg.inputs["Strength"].default_value = 0.9
tam = Vector((0, 0, 0.98))
for ten, vt, mau, cs, co in (("key", (-1.8, -2.4, 3.0), (1, .95, .88), 80, 1.6), ("fill", (2.0, -2.2, 1.4), (.96, .97, 1), 35, 2.4), ("rim", (1.6, 1.6, 2.8), (1, .92, .82), 90, .9)):
    ld = bpy.data.lights.new(ten, "AREA")
    ld.color, ld.energy, ld.size, ld.use_shadow = mau, cs, co, ten == "key"
    o = bpy.data.objects.new(ten, ld)
    sc.collection.objects.link(o)
    o.location = vt
    o.rotation_euler = (tam - Vector(vt)).to_track_quat("-Z", "Y").to_euler()
cam = bpy.data.cameras.new("cam")
cam.sensor_fit, cam.sensor_height, cam.lens = "VERTICAL", 36.0, 85.0
cam.dof.use_dof = False
c = bpy.data.objects.new("cam", cam)
sc.collection.objects.link(c)
sc.camera = c
a, b = math.radians(30), math.radians(7)
c.location = tam + Vector((math.sin(a) * math.cos(b), -math.cos(a) * math.cos(b), math.sin(b))) * (2.9 * 85 / 36)
c.rotation_euler = (tam - c.location).to_track_quat("-Z", "Y").to_euler()
r = sc.render
r.engine = "BLENDER_EEVEE"
r.resolution_x, r.resolution_y = 700, 900
r.film_transparent = True
r.image_settings.color_mode = "RGBA"
sc.eevee.taa_render_samples = 16
sc.view_settings.view_transform = "AgX"
sc.view_settings.look = "AgX - Punchy"
sc.view_settings.exposure = 0.7
for i, (ten, mat, tt) in enumerate(TU_THE):
    R.doi_mat(ruoi, mat)
    R.dat_tu_the(ruoi, **{"vi_tri": (0, 0, 0), "huong": 0, **tt})
    r.filepath = str(TAM / f"t{i}.png")
    bpy.ops.render.render(write_still=True)
ghep = (
    "from PIL import Image,ImageDraw,ImageFont\n"
    f"t=r'{TAM}';ten={[x[0] for x in TU_THE]!r}\n"
    "g=Image.new('RGB',(2800,1900),(236,236,238));d=ImageDraw.Draw(g)\n"
    "f=ImageFont.truetype(r'C:\\Windows\\Fonts\\arialbd.ttf',40)\n"
    "for i,n in enumerate(ten):\n"
    "    x,y=(i%4)*700,(i//4)*950\n"
    "    a=Image.open(t+chr(92)+f't{i}.png').convert('RGBA');g.paste(a,(x,y),a)\n"
    "    d.text((x+350,y+920),n,font=f,fill=(40,40,44),anchor='mm')\n"
    f"g.save(r'{RA / 'ruoi_tu_the.jpg'}',quality=93)\n"
)
subprocess.run(["python", "-c", ghep], check=True)
print("[OK]", RA / "ruoi_tu_the.jpg")
