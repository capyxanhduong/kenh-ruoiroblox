"""Hậu kỳ 1 lệnh chuẩn 6 Mảng: 1080x1920 (hoặc --draft 360x640), 30fps, -14 LUFS, phụ đề 2-4 chữ có tô ĐỎ.

Hỗ trợ đầu vào là file video (.mp4) hoặc chuỗi ảnh render từ Blender 5.3 (vd: frame_%04d.png).

Phụ đề chuẩn Mảng 6 (`--srt`):
- Giữ nguyên chữ thường đúng chính tả (KHÔNG ép viết hoa toàn bộ).
- Tự ngắt cụm có nghĩa 2–4 chữ trên ĐÚNG 1 DÒNG duy nhất, hiện thẳng không phóng/nhảy.
- Font không chân siêu đậm trắng tinh, viền đen gọn + bóng mềm, chân chữ ở 70% từ trên xuống.
- Tô ĐỎ rực (#FF1E1E) các từ bọc trong `*...*` (hoặc `**...**`) trong file .srt, hoặc truyền `--tu-do "từ 1,từ 2"`.

Âm thanh 3 lớp chuẩn Mảng 6:
- Lớp 1: `--voice voice.mp3`
- Lớp 2 & 3: `--music nhac.mp3` (đơn giản) HOẶC `--audio-plan audio.json` (nhiều đoạn BGM đổi theo chặng,
  các mốc ngắt nhạc 0.5s `duck`, và danh sách tiếng động `sfx` theo mốc giây).

Ví dụ:
    python scripts/ghep_final.py render.mp4 --voice voice.mp3 --music nhac.mp3 --srt sub.srt --name tap01
    python scripts/ghep_final.py render.mp4 --voice voice.mp3 --audio-plan audio.json --srt sub.srt --name tap01
    python scripts/ghep_final.py frames/f_%04d.png --voice voice.mp3 --srt sub.srt --draft --name tap01_nhap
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
from typing import Dict, List, Optional, Tuple

OUT_DIR = Path(__file__).resolve().parents[1].parent / "kenh-ruoiroblox-out"
FINAL_RES = (1080, 1920)
DRAFT_RES = (360, 640)
FPS_OUT = 30
LUFS_TARGET = -14.0
TP_TARGET = -1.3

# ASS màu BGR (&H00BBGGRR): Trắng #FFFFFF, Đỏ rực #FF1E1E -> &H001E1EFF
ASS_WHITE = "&H00FFFFFF&"
ASS_RED = "&H001E1EFF&"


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


def _tokenize_with_red(text: str, extra_red: Optional[List[str]] = None) -> List[Tuple[str, bool]]:
    """Tách câu thành danh sách (từ, is_red), giữ nguyên chữ thường/hoa gốc và nhận diện *từ đỏ* / **từ đỏ**."""
    cleaned = re.sub(r"\s+", " ", text.strip())
    if not cleaned:
        return []

    # Nếu có extra_red (từ --tu-do), tự động bọc *...* quanh các cụm khớp không phân biệt hoa thường
    if extra_red:
        for kw in sorted((k.strip() for k in extra_red if k.strip()), key=len, reverse=True):
            pat = re.compile(rf"(?<!\*)\b({re.escape(kw)})\b(?!\*)", flags=re.IGNORECASE | re.UNICODE)
            cleaned = pat.sub(r"*\1*", cleaned)

    tokens: List[Tuple[str, bool]] = []
    # Tìm các đoạn bọc trong **...** hoặc *...*
    pos = 0
    for m in re.finditer(r"\*\*([^*]+)\*\*|\*([^*]+)\*", cleaned):
        if m.start() > pos:
            for w in cleaned[pos:m.start()].strip().split():
                tokens.append((w, False))
        inner = (m.group(1) or m.group(2) or "").strip()
        for w in inner.split():
            tokens.append((w, True))
        pos = m.end()
    if pos < len(cleaned):
        for w in cleaned[pos:].strip().split():
            tokens.append((w, False))

    # Gắn dấu câu đứng lẻ (vd dấu "," hoặc "!" ngay sau cụm *từ đỏ*) vào từ liền trước
    merged: List[Tuple[str, bool]] = []
    for w, is_red in tokens:
        if merged and re.fullmatch(r"[,.;:!?]+", w):
            pw, pr = merged[-1]
            merged[-1] = (pw + w, pr)
        else:
            merged.append((w, is_red))
    return merged


def tach_cum_2_4_chu(tokens: List[Tuple[str, bool]], max_chars: int = 19, max_words: int = 4) -> List[List[Tuple[str, bool]]]:
    """Ngắt cụm có nghĩa 2–4 chữ trên đúng 1 dòng, ưu tiên giữ nguyên cụm từ khóa tô ĐỎ trên cùng 1 dòng."""
    if not tokens:
        return []
    chunks: List[List[Tuple[str, bool]]] = []
    cur: List[Tuple[str, bool]] = []
    cur_len = 0

    for i, tok in enumerate(tokens):
        word, is_red = tok
        wlen = len(word)
        add_len = wlen + (1 if cur else 0)

        # Nếu sắp vào 1 cụm từ ĐỎ nhiều từ và cả cụm đỏ không vừa dòng hiện tại -> xuống cụm mới trước để giữ nguyên cụm đỏ
        if cur and is_red and (i == 0 or not tokens[i - 1][1]):
            j = i
            red_len = 0
            while j < len(tokens) and tokens[j][1]:
                red_len += len(tokens[j][0]) + (1 if j > i else 0)
                j += 1
            red_words = j - i
            if red_words <= max_words and red_len <= max_chars and (
                len(cur) + red_words > max_words or cur_len + 1 + red_len > max_chars
            ):
                chunks.append(cur)
                cur = []
                cur_len = 0
                add_len = wlen

        if cur and (len(cur) >= max_words or cur_len + add_len > max_chars):
            chunks.append(cur)
            cur = [tok]
            cur_len = wlen
        else:
            cur.append(tok)
            cur_len += add_len
        # Ngắt tự nhiên ngay sau dấu phẩy / chấm / chấm than / chấm hỏi nếu đã có ít nhất 2 từ
        if len(cur) >= 2 and word[-1:] in (",", ".", "!", "?", ";", ":"):
            chunks.append(cur)
            cur = []
            cur_len = 0

    if cur:
        # Tránh để mồ côi 1 từ quá ngắn ở cuối nếu gộp được vào cụm trước mà vẫn <= 4 từ & <= 21 ký tự
        if len(cur) == 1 and chunks and len(chunks[-1]) < max_words:
            prev_len = sum(len(w) for w, _ in chunks[-1]) + len(chunks[-1]) - 1
            if prev_len + 1 + len(cur[0][0]) <= max_chars + 2:
                chunks[-1].extend(cur)
                cur = []
        if cur:
            chunks.append(cur)
    return chunks


def _tokens_to_ass(chunk: List[Tuple[str, bool]]) -> str:
    """Chuyển 1 cụm token (từ, is_red) thành chuỗi ASS có tô đỏ đúng từng từ nhấn, bỏ dấu câu/ngoặc kép thừa."""
    parts: List[str] = []
    prev_red = False
    for idx, (raw_w, is_red) in enumerate(chunk):
        w = raw_w.replace("{", "(").replace("}", ")").replace('"', "").replace("“", "").replace("”", "")
        if not w:
            continue
        # Bỏ dấu phẩy/chấm cuối cụm cho sạch mắt giống kênh mẫu (giữ lại ? ! nếu có)
        if idx == len(chunk) - 1 and len(w) > 1 and w[-1] in (",", ".", ";", ":"):
            w = w[:-1]
        if is_red != prev_red:
            color_tag = f"{{\\c{ASS_RED}}}" if is_red else f"{{\\c{ASS_WHITE}}}"
            parts.append(color_tag + w)
            prev_red = is_red
        else:
            parts.append(w)
    if prev_red and parts:
        parts[-1] += f"{{\\c{ASS_WHITE}}}"
    return " ".join(parts)


def doc_srt_thanh_cum(srt_path: Path, extra_red: Optional[List[str]] = None) -> List[Tuple[float, float, str]]:
    """Đọc file .srt và chia thời gian theo độ dài chữ cho từng cụm 2–4 chữ có tô đỏ."""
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
        tokens = _tokenize_with_red(text, extra_red=extra_red)
        chunks = tach_cum_2_4_chu(tokens)
        if not chunks or t1 <= t0:
            continue
        # Chia thời gian tỷ lệ theo số từ trong mỗi cụm để khớp giọng đọc tự nhiên hơn
        weights = [max(1, len(c)) for c in chunks]
        total_w = sum(weights)
        cur_t = t0
        for c, wt in zip(chunks, weights):
            dt = (t1 - t0) * (wt / total_w)
            events.append((cur_t, cur_t + dt, _tokens_to_ass(c)))
            cur_t += dt
    return events


def tao_file_ass_chuan(
    srt_path: Path,
    ass_path: Path,
    res_w: int = 1080,
    res_h: int = 1920,
    font_name: str = "Arial Black",
    extra_red: Optional[List[str]] = None,
) -> Path:
    """Sinh file .ass chuẩn Mảng 6: chữ thường to đậm 2–4 từ/1 dòng, trắng + từ đỏ, chân chữ 70% Y, hiện thẳng."""
    events = doc_srt_thanh_cum(srt_path, extra_red=extra_red)
    sub_bottom_y = int(round(res_h * 0.70))
    scale = res_w / 1080.0
    font_size = max(32, int(round(120 * scale)))
    outline = max(3, int(round(9 * scale)))
    shadow = max(1, int(round(4 * scale)))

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
        f"Style: RuoiSub,{font_name},{font_size},&H00FFFFFF,&H00FFFFFF,&H00000000,&H88000000,"
        f"-1,0,0,0,100,100,0,0,1,{outline},{shadow},2,24,24,20,1\n\n"
        "[Events]\n"
        "Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text\n"
    )
    lines = [header]
    for t0, t1, ass_txt in events:
        lines.append(
            f"Dialogue: 0,{_fmt_ass_time(t0)},{_fmt_ass_time(t1)},RuoiSub,,0,0,0,,"
            f"{{\\an2\\pos({res_w // 2},{sub_bottom_y})}}{ass_txt}\n"
        )
    ass_path.write_text("".join(lines), encoding="utf-8")
    return ass_path


# Giữ tên hàm cũ để tương thích ngược nếu script ngoài có import
tao_file_ass_gneef = tao_file_ass_chuan


def _escape_ffmpeg_path(p: Path) -> str:
    """Escape đường dẫn cho bộ lọc `ass=` của ffmpeg (hỗ trợ cả Windows và Linux)."""
    s = str(p.resolve()).replace("\\", "/")
    return s.replace(":", "\\:")


def _build_audio_plan_filters(
    plan_path: Path, cmd: List[str], next_idx: int
) -> Tuple[List[str], List[str], int]:
    """Đọc audio.json (nhiều đoạn BGM + vùng ngắt nhạc duck + danh sách SFX) thành filter graph."""
    plan = json.loads(plan_path.read_text(encoding="utf-8"))
    base_dir = plan_path.parent
    chains: List[str] = []
    mix_labels: List[str] = []

    ducks = plan.get("duck", [])
    duck_expr = ""
    for dk in ducks:
        ds, de, dv = float(dk["start"]), float(dk["end"]), float(dk.get("volume", 0.0))
        duck_expr += f",volume=enable='between(t,{ds:.3f},{de:.3f})':volume={dv:.3f}"

    bgm_labels: List[str] = []
    for seg in plan.get("bgm", []):
        fp = Path(seg["file"])
        if not fp.is_absolute():
            fp = base_dir / fp
        if not fp.exists():
            continue
        st = float(seg.get("start", 0.0))
        en = float(seg.get("end", st + 30.0))
        dur = max(0.1, en - st)
        vol = float(seg.get("volume", 0.16))
        fi = float(seg.get("fade_in", 0.25))
        fo = float(seg.get("fade_out", 0.35))
        delay_ms = int(round(st * 1000))

        cmd += ["-stream_loop", "-1", "-t", f"{dur:.3f}", "-i", str(fp)]
        idx = next_idx
        next_idx += 1
        lbl = f"[bgm{idx}]"
        f_parts = ["asetpts=PTS-STARTPTS", f"volume={vol:.3f}"]
        if fi > 0:
            f_parts.append(f"afade=t=in:st=0:d={min(fi, dur / 2):.3f}")
        if fo > 0:
            f_parts.append(f"afade=t=out:st={max(0.0, dur - fo):.3f}:d={min(fo, dur / 2):.3f}")
        if delay_ms > 0:
            f_parts.append(f"adelay={delay_ms}|{delay_ms}")
        chains.append(f"[{idx}:a]" + ",".join(f_parts) + lbl)
        bgm_labels.append(lbl)

    if bgm_labels:
        if len(bgm_labels) == 1:
            if duck_expr:
                chains.append(f"{bgm_labels[0]}anull{duck_expr}[bgm_all]")
                mix_labels.append("[bgm_all]")
            else:
                mix_labels.append(bgm_labels[0])
        else:
            joined = "".join(bgm_labels)
            chains.append(
                f"{joined}amix=inputs={len(bgm_labels)}:duration=longest:normalize=0{duck_expr}[bgm_all]"
            )
            mix_labels.append("[bgm_all]")

    for fx in plan.get("sfx", []):
        fp = Path(fx["file"])
        if not fp.is_absolute():
            fp = base_dir / fp
        if not fp.exists():
            continue
        t_at = max(0.0, float(fx.get("time", 0.0)))
        vol = float(fx.get("volume", 0.85))
        delay_ms = int(round(t_at * 1000))

        cmd += ["-i", str(fp)]
        idx = next_idx
        next_idx += 1
        lbl = f"[sfx{idx}]"
        f_parts = [f"volume={vol:.3f}"]
        if delay_ms > 0:
            f_parts.append(f"adelay={delay_ms}|{delay_ms}")
        chains.append(f"[{idx}:a]" + ",".join(f_parts) + lbl)
        mix_labels.append(lbl)

    return chains, mix_labels, next_idx


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("video", type=Path, help="Video .mp4 hoặc mẫu chuỗi ảnh Blender (vd: frames/f_%04d.png)")
    ap.add_argument("--voice", type=Path, help="File giọng đọc (.mp3/.wav)")
    ap.add_argument("--music", type=Path, help="File nhạc nền đơn (.mp3/.wav)")
    ap.add_argument("--audio-plan", type=Path, help="File JSON kế hoạch âm thanh 3 lớp (nhiều BGM + duck + SFX)")
    ap.add_argument("--srt", type=Path, help="File phụ đề .srt (tự ngắt 2-4 chữ, hỗ trợ *từ đỏ*)")
    ap.add_argument("--tu-do", default="", help="Danh sách từ khóa tô ĐỎ bổ sung, ngăn bằng dấu phẩy")
    ap.add_argument("--font", default="Arial Black", help="Tên font phụ đề (mặc định: Arial Black)")
    ap.add_argument("--name", help="Tên file xuất (mặc định theo tên input)")
    ap.add_argument("--out-dir", type=Path, default=OUT_DIR, help="Thư mục lưu file xuất")
    ap.add_argument("--fps", type=int, default=FPS_OUT, help=f"FPS xuất & đầu vào chuỗi ảnh (mặc định {FPS_OUT})")
    ap.add_argument("--duration", type=float, help="Giới hạn thời lượng xuất (giây)")
    ap.add_argument("--draft", action="store_true", help="Xuất bản nháp Cửa 2 (360x640) thay vì 1080x1920")
    args = ap.parse_args()

    res_w, res_h = DRAFT_RES if args.draft else FINAL_RES
    extra_red = [w.strip() for w in args.tu_do.split(",") if w.strip()] if args.tu_do else None
    tmp_dir: Optional[Path] = None
    try:
        cmd = ["ffmpeg", "-y", "-v", "error"]
        if "%" in str(args.video):
            cmd += ["-framerate", str(args.fps)]
        cmd += ["-i", str(args.video)]

        v_chain = (
            f"[0:v]scale={res_w}:{res_h}:force_original_aspect_ratio=increase,"
            f"crop={res_w}:{res_h},fps={args.fps},setsar=1"
        )

        if args.srt:
            tmp_dir = Path(tempfile.mkdtemp(prefix="ruoi_sub_"))
            tmp_ass = tao_file_ass_chuan(
                args.srt,
                tmp_dir / "ruoi.ass",
                res_w=res_w,
                res_h=res_h,
                font_name=args.font,
                extra_red=extra_red,
            )
            v_chain += f",ass='{_escape_ffmpeg_path(tmp_ass)}'"
        v_chain += "[v]"

        audio_chains: List[str] = []
        mix_labels: List[str] = []
        n = 1
        if args.voice:
            cmd += ["-i", str(args.voice)]
            audio_chains.append(f"[{n}:a]volume=1.0[a{n}]")
            mix_labels.append(f"[a{n}]")
            n += 1
        if args.audio_plan:
            p_chains, p_labels, n = _build_audio_plan_filters(args.audio_plan, cmd, n)
            audio_chains.extend(p_chains)
            mix_labels.extend(p_labels)
        elif args.music:
            cmd += ["-stream_loop", "-1", "-i", str(args.music)]
            audio_chains.append(f"[{n}:a]volume=0.16[a{n}]")
            mix_labels.append(f"[a{n}]")
            n += 1

        if mix_labels:
            if len(mix_labels) == 1:
                audio = ";".join(audio_chains) + f";{mix_labels[0]}"
            else:
                labels = "".join(mix_labels)
                mix_dur = "first" if (args.voice and args.music and not args.audio_plan) else "longest"
                audio = ";".join(audio_chains) + f";{labels}amix=inputs={len(mix_labels)}:duration={mix_dur}:normalize=0,"
        elif has_audio(args.video):
            audio = "[0:a]"
        else:
            audio = None

        graph = v_chain
        if audio:
            graph += f";{audio}loudnorm=I={LUFS_TARGET}:TP={TP_TARGET}:LRA=7,aresample=48000[a]"

        cmd += ["-filter_complex", graph, "-map", "[v]"]
        if audio:
            cmd += ["-map", "[a]", "-c:a", "aac", "-b:a", "192k", "-shortest"]
        if args.duration:
            cmd += ["-t", str(args.duration)]

        args.out_dir.mkdir(parents=True, exist_ok=True)
        default_name = args.video.stem if "%" not in str(args.video) else "ruoi_final"
        if args.draft and not args.name:
            default_name += "_draft"
        out = args.out_dir / f"{args.name or default_name}.mp4"
        cmd += [
            "-c:v", "libx264", "-crf", "22" if args.draft else "18",
            "-preset", "veryfast" if args.draft else "medium",
            "-pix_fmt", "yuv420p", "-movflags", "+faststart", str(out),
        ]
        subprocess.run(cmd, check=True)
        mode = "DRAFT" if args.draft else "FINAL"
        print(f"OK Ruoi {mode} ({res_w}x{res_h} @ {args.fps}fps, {LUFS_TARGET} LUFS) -> {out}")
    finally:
        if tmp_dir and tmp_dir.exists():
            shutil.rmtree(tmp_dir, ignore_errors=True)


if __name__ == "__main__":
    main()
