"""Bộ kiểm tra tự động toàn bộ DNA @Gneef (5 hạng mục, gồm test thực tế headless Blender 5.3).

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
if str(SCRIPTS_DIR) not in sys.path:
    sys.path.insert(0, str(SCRIPTS_DIR))

from bieu_cam_gneef import TAT_CA_BIEU_CAM, sinh_tat_ca_mat
from nhan_vat_gneef import kiem_tra_dan_nhan_vat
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


def muc_1_kiem_tra_refs() -> None:
    refs_dir = ROOT / "assets" / "refs"
    leftovers = list(refs_dir.rglob("*")) if refs_dir.exists() else []
    assert not leftovers, f"Còn file rác trong assets/refs/: {leftovers}"
    print("[PASS 1/5] assets/refs/ sach 100% (0 file rac).")


def muc_2_kiem_tra_textures_va_mat() -> None:
    tex = sinh_tat_ca_mac_dinh(force=True)
    assert len(tex) == 13, f"Cần đủ 13 bộ texture, hiện có {len(tex)}"
    for kind, (cp, bp) in tex.items():
        with Image.open(cp) as im_c, Image.open(bp) as im_b:
            assert im_c.size == (1024, 1024), f"{kind} color sai kích thước: {im_c.size}"
            assert im_b.size == (1024, 1024), f"{kind} bump sai kích thước: {im_b.size}"

    faces = sinh_tat_ca_mat(force=True)
    assert len(faces) == 9, f"Cần đủ 9 texture mặt, hiện có {len(faces)}"
    for name, fp in faces.items():
        with Image.open(fp) as im_f:
            assert im_f.size == (1024, 1024), f"Mặt {name} sai kích thước: {im_f.size}"
    print(f"[PASS 2/5] Sinh du {len(tex)}/13 bo texture (color+bump) + {len(faces)}/9 mat 1024x1024 khong loi.")


def muc_3_kiem_tra_21_nhan_vat() -> None:
    res = kiem_tra_dan_nhan_vat()
    assert res["so_nhan_vat"] == 21
    assert res["so_toc_nu"] == 10
    assert res["so_bieu_cam"] == len(TAT_CA_BIEU_CAM) == 9
    print(f"[PASS 3/5] 21/21 nhan vat hop le (10 kieu toc nu, {len(GENERATORS)} loai vai, 9 bieu cam).")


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

# Xóa scene mặc định
bpy.ops.object.select_all(action="SELECT")
bpy.ops.object.delete(use_global=False)

tao_san_vuon_ngoai_o(size=18.0)
tao_duong_pho_gneef(length=36.0, loc=(0.0, -14.0, 0.0))
ruoi = tao_nhan_vat_gneef("ruoi", location=(0.0, 0.0, 0.0))
nam03 = tao_nhan_vat_gneef("nam_03", location=(1.4, 0.0, 0.0))
light_info = ban_ngay_gneef()
cam = dat_camera_gneef("close_75", subject_pos=(0.0, 0.0, 0.0), gan_fill=True, light_preset="ban_ngay_gneef")

assert cam.data.dof.use_dof is False, "DOF phai tat cung!"
assert bpy.context.scene.render.resolution_x == 1080 and bpy.context.scene.render.resolution_y == 1920
if hasattr(ruoi["face"], "visible_shadow"):
    assert ruoi["face"].visible_shadow is False, "Face khong duoc do bong!"
fill = bpy.data.objects.get("Gneef_FrontFill")
assert fill is not None and fill.parent == cam, "Gneef_FrontFill phai di theo camera!"
ruoi["doi_mat"]("vui_tuoi")
ruoi["doi_mat"]("soc_cuc_dai")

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
    muc_1_kiem_tra_refs()
    muc_2_kiem_tra_textures_va_mat()
    muc_3_kiem_tra_21_nhan_vat()
    muc_4_py_compile()
    muc_5_test_headless_blender()
    print("=== TAT CA 5/5 HANG MUC DAT CHUAN @GNEEF ===")


if __name__ == "__main__":
    main()
