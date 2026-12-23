"""So tỷ lệ: dựng Ruồi mặc trơn trắng, dang tay như ảnh mẫu, ghép cạnh ảnh.
blender -b --factory-startup --python scripts/so_ty_le.py -- <anh_mau.png>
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
ANH = sys.argv[sys.argv.index("--") + 1]

bpy.ops.wm.read_factory_settings(use_empty=True)
sc = bpy.context.scene
R.tao_ruoi(bieu_cam="cuoi_tit", tay_xoe=30.0)
trang = R.nhua("Trang_Tron", "#E9EAEE", 0.6, 0.2)
for o in list(bpy.data.objects):
    if o.type != "MESH":
        continue
    if o.name.startswith(("ruoi_quai", "ruoi_tui", "ruoi_rang", "ruoi_nep", "ruoi_keo", "ruoi_day", "ruoi_dau_day", "ruoi_co_", "ruoi_mu")):
        bpy.data.objects.remove(o)
    elif o.name.startswith(("ruoi_than", "ruoi_tay", "ruoi_chan", "ruoi_giay", "ruoi_bo_gau")):
        o.data.materials[0] = trang
w = bpy.data.worlds.new("w")
sc.world = w
w.use_nodes = True
bg = w.node_tree.nodes["Background"]
bg.inputs["Color"].default_value = (0.16, 0.22, 0.20, 1)
bg.inputs["Strength"].default_value = 1.0
for ten, vt, cs, co in (("key", (-1.8, -2.4, 3.0), 90, 1.4), ("fill", (2.0, -2.2, 1.4), 30, 2.4), ("rim", (1.6, 1.6, 2.8), 70, .9)):
    ld = bpy.data.lights.new(ten, "AREA")
    ld.energy, ld.size, ld.use_shadow = cs, co, ten == "key"
    o = bpy.data.objects.new(ten, ld)
    sc.collection.objects.link(o)
    o.location = vt
    o.rotation_euler = (Vector((0, 0, 1.0)) - Vector(vt)).to_track_quat("-Z", "Y").to_euler()
cam = bpy.data.cameras.new("cam")
cam.sensor_fit, cam.sensor_height, cam.lens = "VERTICAL", 36.0, 55.0
cam.dof.use_dof = False
c = bpy.data.objects.new("cam", cam)
sc.collection.objects.link(c)
sc.camera = c
dich = Vector((0, 0, 1.03))
a, b = math.radians(14), math.radians(11)
c.location = dich + Vector((math.sin(a) * math.cos(b), -math.cos(a) * math.cos(b), math.sin(b))) * (2.75 * cam.lens / cam.sensor_height)
c.rotation_euler = (dich - c.location).to_track_quat("-Z", "Y").to_euler()
r = sc.render
r.engine = "BLENDER_EEVEE"
r.resolution_x, r.resolution_y = 900, 1200
sc.eevee.taa_render_samples = 16
sc.view_settings.view_transform = "AgX"
sc.view_settings.look = "AgX - Punchy"
sc.view_settings.exposure = 0.6
r.filepath = str(RA / "nhan_vat" / "ty_le.png")
bpy.ops.render.render(write_still=True)
ghep = (
    "from PIL import Image\n"
    "import sys\n"
    "a=Image.open(sys.argv[1]).convert('RGB');k=a.width/1170\n"
    "a=a.crop((int(190*k),int(640*k),int(970*k),int(1680*k))).resize((900,1200),1)\n"
    "g=Image.new('RGB',(1812,1200),'white');g.paste(a,(0,0));g.paste(Image.open(sys.argv[2]).convert('RGB'),(912,0))\n"
    "g.save(sys.argv[3],quality=93)\n"
)
subprocess.run(["python", "-c", ghep, ANH, r.filepath, str(RA / "so_ty_le.jpg")], check=True)
print("[OK]", RA / "so_ty_le.jpg")
