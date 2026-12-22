"""Sinh cast_library/cast_index.json từ CastLibrary.luau và FaceRig2D.luau."""
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
cast_src = (ROOT / "src/shared/CastLibrary.luau").read_text(encoding="utf-8")
face_src = (ROOT / "src/shared/FaceRig2D.luau").read_text(encoding="utf-8")

faces = re.findall(r'\{ "(\w+)", "\w+", "\w+" \}', face_src)
assert len(faces) == 36, len(faces)

pattern = re.compile(
    r'^\t(\w+) = def\("([^"]+)", (\d+), "(\w+)", "(#\w+)", o\(([^)]*)\), \{([^}]*)\}(?:, \{(.*?)\})?\),$',
    re.M)
cast = []
for cid, name, age, hair, hair_color, outfit, acc, extra in pattern.findall(cast_src):
    colors = re.findall(r"#\w+", outfit)
    scale = re.search(r"scale = ([\d.]+)", extra)
    face = re.search(r"face = (\d+)", extra)
    cast.append({
        "id": cid,
        "ten": name,
        "tuoi": int(age),
        "nhom": "chinh" if cid == "ruoi" else ("nam" if cid.startswith("nam") else "nu"),
        "toc": {"kieu": hair, "mau": hair_color},
        "mau": dict(zip(["shirtColor", "accentColor", "pantsColor", "shoeColor", "soleColor"], colors)),
        "phu_kien": re.findall(r'"(\w+)"', acc),
        "scale": float(scale.group(1)) if scale else 1,
        "face_mac_dinh": int(face.group(1)) if face else 25,
    })
assert len(cast) == 21, len(cast)
assert len({c["toc"]["kieu"] for c in cast if c["nhom"] == "nu"}) == 10

# mọi phụ kiện và kiểu tóc được khai báo phải tồn tại trong code
hair_src = (ROOT / "src/shared/HairLibrary.luau").read_text(encoding="utf-8")
for c in cast:
    assert re.search(rf"^\t{c['toc']['kieu']} = function", hair_src, re.M), c["toc"]["kieu"]
    for a in c["phu_kien"]:
        assert re.search(rf"^ACC\.{a} = ", cast_src, re.M), a

# Cutlist chỉ dùng kiểu lia, động tác, biểu cảm có thật
moves = set(re.findall(r"^\t(\w+) = function\(u, ctx\)", (ROOT / "src/shared/CameraMoves.luau").read_text(encoding="utf-8"), re.M))
actions = set(re.findall(r"^\t(\w+) = function\(t\)", (ROOT / "src/shared/ActionsR6.luau").read_text(encoding="utf-8"), re.M))
assert len(moves) == 10 and len(actions) == 20, (len(moves), len(actions))
for path in (ROOT / "src/shared").glob("Cutlist_*.luau"):
    text = path.read_text(encoding="utf-8")
    for m in re.findall(r'move = "(\w+)"', text):
        assert m in moves, (path.name, m)
    for field, allowed in (("action", actions), ("face", set(faces))):
        for body in re.findall(rf"\b{field} = \{{([^}}]*)\}}", text):
            for value in re.findall(r'"(\w+)"', body):
                assert value in allowed, (path.name, field, value)

index = {"da": "#FFE0B2", "so_nhan_vat": len(cast), "bieu_cam": faces, "dong_tac": sorted(actions),
         "kieu_lia": sorted(moves), "nhan_vat": cast}
out = ROOT / "cast_library/cast_index.json"
out.write_text(json.dumps(index, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
print("OK", out.name, len(cast), "nhân vật,", len(faces), "biểu cảm,", len(actions), "động tác,", len(moves), "kiểu lia")
