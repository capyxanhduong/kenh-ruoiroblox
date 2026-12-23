"""Hậu kỳ 1 lệnh chuẩn DNA @Gneef: 1080x1920 (hoặc --draft 360x640), 24fps, phụ đề 1-2 chữ, -15 LUFS.

Hỗ trợ đầu vào là file video (.mp4) hoặc chuỗi ảnh render từ Blender 5.3 (vd: frame_%04d.png).

Phụ đề chuẩn @Gneef (`--srt`):
- Tự động tách từng câu thành cụm 1-2 chữ hiện nhanh theo nhịp nói.
- Font không chân siêu đậm màu trắng viền đen dày, căn giữa ngang ở vị trí 65-70% từ trên xuống.

Ví dụ:
    python scripts/ghep_final.py render_raw.mp4 --voice voice.mp3 --music nhac.mp3 --srt sub.srt --name tap01
    python scripts/ghep_final.py out_frames/frame_%04d.png --voice voice.mp3 --draft --name tap01_nhap
Video ra: C:\\Projects\\kenh-ruoiroblox-out\\<name>.mp4
"""
from __future__ import annotations

import argparse
import json
import re
import shutil
import subprocess
import tempfile
from pathlib import Path
from typing import List, Tuple

OUT_DIR = Path(__file__).resolve().parents[1].parent / "kenh-ruoiroblox-out"
FINAL_RES = (1080, 1920)
DRAFT_RES = (360, 640)
FPS_OUT = 24


def has_audio(path: Path) -> bool:
    if "%" in str(path) or not path.exists():
        return False
    out = subprocess.run(
        ["ffprobe", "-v", "error", "-select_streams", "a", "-show_entries", "stream=index", "-of", "json", str(path)],
        capture_output=True,
        check=True,
        text=True,
    ).stdout
    return bool(json.loads(out).get("streams"))


def _parse_srt_time(ts: str) -> float:
    h, m, s_ms = ts.strip().split(":")
    s, ms = s_ms.replace(".", ",").split(",")
    return int(h) * 3600 + int(m) * 60 + int(s) + int(ms) / 1000.0


def _fmt_ass_time(sec: float) -> str:
    sec = max(0.0, sec)
    h = int(sec // 3600)
    m = int((sec % 3600) // 60)
    s = int(sec % 60)
    cs = int(round((sec - int(sec)) * 100))
    if cs >= 100:
        cs = 99
    return f"{h}:{m:02d}:{s:02d}.{cs:02d}"


def tach_cum_1_2_chu(text: str) -> List[str]:
    """Tách câu thoại thành từng cụm 1-2 chữ ngắn gọn kiểu @Gneef."""
    words = [w for w in re.split(r"\s+", text.strip()) if w]
    if not words:
        return []
    chunks: List[str] = []
    i = 0
    while i < len(words):
        if i + 1 < len(words) and len(words[i]) + len(words[i + 1]) <= 11:
            chunks.append(f"{words[i]} {words[i + 1]}")
            i += 2
        else:
            chunks.append(words[i])
            i += 1
    return chunks


def doc_srt_thanh_cum(srt_path: Path) -> List[Tuple[float, float, str]]:
    """Đọc file .srt và chia đều thời gian cho từng cụm 1-2 chữ."""
    raw = srt_path.read_text(encoding="utf-8-sig")
    blocks = re.split(r"\r?\n\r?\n+", raw.strip())
    events: List[Tuple[float, float, str]] = []
    for blk in blocks:
        lines = [ln.strip() for ln in blk.splitlines() if ln.strip()]
        if len(lines) < 2:
            continue
        time_line = lines[1] if "-->" in lines[1] else lines[0]
        if "-->" not in time_line:
            continue
        t0_s, t1_s = time_line.split("-->")
        t0, t1 = _parse_srt_time(t0_s), _parse_srt_time(t1_s)
        text = " ".join(lines[2:] if "-->" in lines[1] else lines[1:])
        chunks = tach_cum_1_2_chu(text)
        if not chunks or t1 <= t0:
            continue
        step = (t1 - t0) / len(chunks)
        for idx, ch in enumerate(chunks):
            events.append((t0 + idx * step, t0 + (idx + 1) * step, ch.upper()))
    return events


def tao_file_ass_gneef(srt_path: Path, ass_path: Path, res_w: int = 1080, res_h: int = 1920) -> Path:
    """Sinh file .ass chuẩn @Gneef: 1-2 chữ, trắng siêu đậm, viền đen dày, vị trí 67.5%."""
    events = doc_srt_thanh_cum(srt_path)
    sub_pos_y = int(res_h * 0.675)
    scale = res_w / 1080.0
    font_size = max(24, int(round(102 * scale)))
    outline = max(3, int(round(10 * scale)))
    shadow = max(1, int(round(3 * scale)))

    header = (
        "[Script Info]\n"
        "ScriptType: v4.00+\n"
        f"PlayResX: {res_w}\n"
        f"PlayResY: {res_h}\n"
        "WrapStyle: 2\n"
        "ScaledBorderAndShadow: yes\n\n"
        "[V4+ Styles]\n"
        "Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, "
        "Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, "
        "Alignment, MarginL, MarginR, MarginV, Encoding\n"
        f"Style: GneefSub,Arial Black,{font_size},&H00FFFFFF,&H00FFFFFF,&H00000000,&H64000000,"
        f"-1,0,0,0,100,100,0,0,1,{outline},{shadow},5,20,20,20,1\n\n"
        "[Events]\n"
        "Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text\n"
    )
    lines = [header]
    for t0, t1, txt in events:
        safe = txt.replace("{", "(").replace("}", ")")
        lines.append(
            f"Dialogue: 0,{_fmt_ass_time(t0)},{_fmt_ass_time(t1)},GneefSub,,0,0,0,,"
            f"{{\\an5\\pos({res_w // 2},{sub_pos_y})}}{safe}\n"
        )
    ass_path.write_text("".join(lines), encoding="utf-8")
    return ass_path


def _escape_ffmpeg_path(p: Path) -> str:
    """Escape đường dẫn Windows cho bộ lọc `ass=` của ffmpeg."""
    s = str(p.resolve()).replace("\\", "/")
    return s.replace(":", "\\:")


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("video", type=Path, help="Video .mp4 hoặc mẫu chuỗi ảnh Blender (vd: frames/f_%04d.png)")
    ap.add_argument("--voice", type=Path, help="File giọng đọc (.mp3/.wav)")
    ap.add_argument("--music", type=Path, help="File nhạc nền (.mp3/.wav)")
    ap.add_argument("--srt", type=Path, help="File phụ đề .srt (tự tách 1-2 chữ chuẩn @Gneef)")
    ap.add_argument("--name", help="Tên file xuất (mặc định theo tên input)")
    ap.add_argument("--fps", type=int, default=FPS_OUT, help="FPS đầu vào khi dùng chuỗi ảnh (mặc định 24)")
    ap.add_argument("--duration", type=float, help="Giới hạn thời lượng xuất (giây)")
    ap.add_argument("--draft", action="store_true", help="Xuất bản nháp Cửa 2 (360x640) thay vì 1080x1920")
    args = ap.parse_args()

    res_w, res_h = DRAFT_RES if args.draft else FINAL_RES
    tmp_dir: Path | None = None
    try:
        cmd = ["ffmpeg", "-y", "-v", "error"]
        if "%" in str(args.video):
            cmd += ["-framerate", str(args.fps)]
        cmd += ["-i", str(args.video)]

        v_chain = (
            f"[0:v]scale={res_w}:{res_h}:force_original_aspect_ratio=increase,"
            f"crop={res_w}:{res_h},fps={FPS_OUT},setsar=1"
        )

        if args.srt:
            tmp_dir = Path(tempfile.mkdtemp(prefix="gneef_sub_"))
            tmp_ass = tao_file_ass_gneef(args.srt, tmp_dir / "gneef.ass", res_w=res_w, res_h=res_h)
            v_chain += f",ass='{_escape_ffmpeg_path(tmp_ass)}'"
        v_chain += "[v]"

        audio_in, n = [], 1
        for path, volume in ((args.voice, 1.0), (args.music, 0.18)):
            if path:
                cmd += ["-i", str(path)]
                audio_in.append(f"[{n}:a]volume={volume}[a{n}]")
                n += 1

        if audio_in:
            labels = "".join(f"[a{i}]" for i in range(1, n))
            audio = ";".join(audio_in) + f";{labels}amix=inputs={n - 1}:duration=longest:normalize=0,"
        elif has_audio(args.video):
            audio = "[0:a]"
        else:
            audio = None

        graph = v_chain
        if audio:
            graph += f";{audio}loudnorm=I=-15:TP=-1.5:LRA=11,aresample=48000,apad[a]"

        cmd += ["-filter_complex", graph, "-map", "[v]"]
        if audio:
            cmd += ["-map", "[a]", "-c:a", "aac", "-b:a", "192k", "-shortest"]
        if args.duration:
            cmd += ["-t", str(args.duration)]

        OUT_DIR.mkdir(parents=True, exist_ok=True)
        default_name = args.video.stem if "%" not in str(args.video) else "gneef_final"
        if args.draft and not args.name:
            default_name += "_draft"
        out = OUT_DIR / f"{args.name or default_name}.mp4"
        cmd += [
            "-c:v", "libx264", "-crf", "22" if args.draft else "18",
            "-preset", "veryfast" if args.draft else "medium",
            "-pix_fmt", "yuv420p", "-movflags", "+faststart", str(out),
        ]
        subprocess.run(cmd, check=True)
        mode = "DRAFT" if args.draft else "FINAL"
        print(f"OK @Gneef {mode} ({res_w}x{res_h} @ {FPS_OUT}fps, -15 LUFS) -> {out}")
    finally:
        if tmp_dir and tmp_dir.exists():
            shutil.rmtree(tmp_dir, ignore_errors=True)


if __name__ == "__main__":
    main()
