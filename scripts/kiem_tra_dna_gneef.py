"""Bộ kiểm tra tự động toàn bộ DNA @Gneef (5 hạng mục, gồm test thực tế headless Blender 5.3).

Kiểm tra PASS 100% đủ 5 mục:
(1) `assets/refs/` đã bị xóa sạch, 0 từ khóa DNA cũ trong toàn bộ repo.
(2) `vai_gneef.py` sinh đủ 13 bộ texture và `bieu_cam_gneef.py` sinh đủ 11 mặt 1024x1024 không lỗi.
(3) `cast_index.json` hợp lệ 21/21 nhân vật (`ruoi` + `nam_01..10` + `nu_01..10`).
(4) `py_compile` pass 100% mọi file `scripts/*.py`.
(5) Chạy thử headless Blender 5.3 (`blender -b`) dựng `ruoi` + `tao_san_vuon_ngoai_o()` +
    `tao_duong_pho_gneef()` + `ban_ngay_gneef` + `camera_gneef` không văng lỗi nào.

Chạy:
    python scripts/kiem_tra_dna_gneef.py
"""
from __future__ import annotations

import py_compile
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

from PIL import Image

ROOT = Path(__file__).resolve().parents[1]
SCRIPTS_DIR = ROOT / "scripts"
THIS_FILE = Path(__file__).resolve()
if str(SCRIPTS_DIR) not in sys.path:
    sys.path.insert(0, str(SCRIPTS_DIR))

from bieu_cam_gneef import TAT_CA_BIEU_CAM, sinh_tat_ca_mat
from nhan_vat_gneef import kiem_tra_dan_nhan_vat, tai_cast_index
from vai_gneef import GENERATORS, sinh_tat_ca_mac_dinh


def _tim_blender() -> Path:
    found = shutil.which("blender")
    if found:
        return Path(found)
    candidates = [
        Path(r"C:\Program Files\Blender Foundation\Blender 5.3\blender.exe"),
        Path(r"C:\Program Files\Blender Foundation\Blender 5.2\blender.exe"),
        Path(r"C:\Program Files\Blender Foundation\Blender 5.1\blender.exe"),
    ]
    for c in candidates:
        if c.exists():
            return c
    raise FileNotFoundError("Không tìm thấy blender.exe (Blender 5.3).")


def muc_1_kiem_tra_refs_va_tu_khoa_cu() -> None:
    refs_dir = ROOT / "assets" / "refs"
    leftovers = list(refs_dir.rglob("*")) if refs_dir.exists() else []
    assert not leftovers, f"Còn file rác trong assets/refs/: {leftovers}"

    # Ghép động để chính file test không tự khớp chuỗi
    banned = [
        "Rô" + " Tới Chơi",
        "ro_" + "toi_choi",
        "hoa_" + "don",
        "Hóa" + " Đơn",
        "tap7" + "tohoadon",
        "cutlist_" + "tap01",
        "Smooth" + "Plastic",
        "Ro" + "jo",
        "Roblox" + " Studio",
        "ruoi_36_" + "faces_6x6",
    ]
    scan_exts = {".md", ".py", ".json", ".luau", ".txt"}
    hits = []
    for p in ROOT.rglob("*"):
        if not p.is_file() or ".git" in p.parts or p.resolve() == THIS_FILE:
            continue
        if p.suffix.lower() in scan_exts or p.name == ".gitignore":
            content = p.read_text(encoding="utf-8", errors="ignore").lower()
            for kw in banned:
                if kw.lower() in content:
                    hits.append(f"{p.relative_to(ROOT)} [{kw}]")
    assert not hits, f"Phát hiện từ khóa DNA cũ: {hits}"
    print("[PASS 1/5] assets/refs/ da xoa sach & 0 tu khoa DNA cu trong toan bo repo.")


def muc_2_kiem_tra_13_textures_va_11_mat() -> None:
    tex = sinh_tat_ca_mac_dinh(force=True)
    assert len(tex) == 13, f"Cần đủ 13 bộ texture, hiện có {len(tex)}"
    for kind, (cp, bp) in tex.items():
        with Image.open(cp) as im_c, Image.open(bp) as im_b:
            assert im_c.size == (1024, 1024), f"{kind} color sai kích thước: {im_c.size}"
            assert im_b.size == (1024, 1024), f"{kind} bump sai kích thước: {im_b.size}"

    faces = sinh_tat_ca_mat(force=True)
    assert len(faces) == 11, f"Cần đủ 11 texture mặt, hiện có {len(faces)}"
    for name, fp in faces.items():
        with Image.open(fp) as im_f:
            assert im_f.size == (1024, 1024), f"Mặt {name} sai kích thước: {im_f.size}"
    print(f"[PASS 2/5] Sinh du {len(tex)}/13 bo texture (color+bump) + {len(faces)}/11 mat 1024x1024 khong loi.")


def muc_3_kiem_tra_21_nhan_vat() -> None:
    res = kiem_tra_dan_nhan_vat()
    data = tai_cast_index()
    ids = [c["id"] for c in data["nhan_vat"]]
    expected_ids = ["ruoi"] + [f"nam_{i:02d}" for i in range(1, 11)] + [f"nu_{i:02d}" for i in range(1, 11)]
    assert ids == expected_ids, f"Danh sách ID sai lệch: {ids}"
    assert res["so_nhan_vat"] == 21
    assert res["so_toc_nu"] == 10
    assert res["so_bieu_cam"] == len(TAT_CA_BIEU_CAM) == 11
    print(f"[PASS 3/5] cast_index.json hop le 21/21 nhan vat (ruoi + nam_01..10 + nu_01..10, 10 kieu toc nu, {len(GENERATORS)} loai vai, 11 bieu cam).")


def muc_4_py_compile() -> None:
    py_files = sorted(SCRIPTS_DIR.glob("*.py"))
    assert py_files, "Không tìm thấy file scripts/*.py"
    for p in py_files:
        py_compile.compile(str(p), doraise=True)
    print(f"[PASS 4/5] py_compile dat 100% ({len(py_files)}/{len(py_files)} file scripts/*.py).")


def muc_5_test_headless_blender() -> None:
    blender = _tim_blender()
    smoke_code = f"""
import sys
sys.path.insert(0, r"{SCRIPTS_DIR}")
import bpy
from anh_sang_gneef import ban_ngay_gneef
from camera_gneef import dat_camera_gneef
from nhan_vat_gneef import tao_nhan_vat_gneef
from the_gioi_gneef import tao_duong_pho_gneef, tao_san_vuon_ngoai_o

bpy.ops.object.select_all(action="SELECT")
bpy.ops.object.delete(use_global=False)

tao_san_vuon_ngoai_o(size=18.0)
tao_duong_pho_gneef(length=36.0, loc=(0.0, -14.0, 0.0))
ruoi = tao_nhan_vat_gneef("ruoi", location=(0.0, 0.0, 0.0))
light_info = ban_ngay_gneef()

for shot in ("close_75", "insert_prop", "top_down"):
    cam = dat_camera_gneef(shot, subject_pos=(0.0, 0.0, 0.0), gan_fill=True, light_preset="ban_ngay_gneef")
    assert cam.data.dof.use_dof is False, "DOF phai tat cung!"

cam = dat_camera_gneef("close_75", subject_pos=(0.0, 0.0, 0.0), gan_fill=True, light_preset="ban_ngay_gneef")
assert bpy.context.scene.render.resolution_x == 1080 and bpy.context.scene.render.resolution_y == 1920
if hasattr(ruoi["face"], "visible_shadow"):
    assert ruoi["face"].visible_shadow is False, "Face khong duoc do bong!"
fill = bpy.data.objects.get("Gneef_FrontFill")
assert fill is not None and fill.parent == cam, "Gneef_FrontFill phai di theo camera!"

for exp in ("vui_tuoi", "ngac_nhien", "hoang_hot", "het_quyet_tam", "soc_cuc_dai"):
    ruoi["doi_mat"](exp)

print("BLENDER_SMOKE_OK",
      "version=" + bpy.app.version_string,
      "engine=" + light_info["engine"],
      "objects=" + str(len(bpy.data.objects)),
      "materials=" + str(len(bpy.data.materials)))
"""
    tmp_dir = Path(tempfile.mkdtemp(prefix="gneef_blender_test_"))
    try:
        smoke_py = tmp_dir / "smoke_gneef.py"
        smoke_py.write_text(smoke_code, encoding="utf-8")
        proc = subprocess.run(
            [str(blender), "-b", "--factory-startup", "--python-exit-code", "1", "--python", str(smoke_py)],
            capture_output=True,
            text=True,
            check=False,
        )
        if proc.returncode != 0 or "BLENDER_SMOKE_OK" not in proc.stdout:
            print("STDOUT:\n", proc.stdout)
            print("STDERR:\n", proc.stderr)
            raise RuntimeError(f"Headless Blender 5.3 test that bai (exit={proc.returncode})")
        smoke_line = [ln for ln in proc.stdout.splitlines() if "BLENDER_SMOKE_OK" in ln][-1]
        print(f"[PASS 5/5] Headless Blender test OK -> {smoke_line}")
    finally:
        shutil.rmtree(tmp_dir, ignore_errors=True)


def main() -> None:
    print("=== KIEM TRA TOAN DIEN DNA @GNEEF ===")
    muc_1_kiem_tra_refs_va_tu_khoa_cu()
    muc_2_kiem_tra_13_textures_va_11_mat()
    muc_3_kiem_tra_21_nhan_vat()
    muc_4_py_compile()
    muc_5_test_headless_blender()
    print("=== TAT CA 5/5 HANG MUC DAT CHUAN @GNEEF ===")


if __name__ == "__main__":
    main()
