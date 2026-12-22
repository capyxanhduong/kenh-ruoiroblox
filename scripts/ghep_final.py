"""Hậu kỳ 1 lệnh: cắt từ sau chớp xanh #00FF00, cắt giữa 9:16, 1080x1920, 24fps, -15 LUFS.

python scripts/ghep_final.py <ban_quay_obs> [--voice v.mp3] [--music m.mp3] [--name tap01]
Video ra: ..\\kenh-ruoiroblox-out\\<name>.mp4
"""
import argparse
import json
import subprocess
import sys
from pathlib import Path

OUT_DIR = Path(__file__).resolve().parents[1].parent / "kenh-ruoiroblox-out"
FPS_SCAN = 30


def find_sync(video, scan_seconds=90):
    """Trả về giây đầu tiên ngay sau chớp xanh."""
    proc = subprocess.run(
        ["ffmpeg", "-v", "error", "-t", str(scan_seconds), "-i", str(video),
         "-vf", f"fps={FPS_SCAN},crop=ih*9/16:ih,scale=8:8", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"],
        capture_output=True, check=True)
    data, size, seen = proc.stdout, 8 * 8 * 3, False
    for i in range(len(data) // size):
        frame = data[i * size:(i + 1) * size]
        r, g, b = (sum(frame[c::3]) / 64 for c in range(3))
        green = g > 180 and r < 90 and b < 90
        if seen and not green:
            return i / FPS_SCAN
        seen = seen or green
    return None


def has_audio(path):
    out = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "a", "-show_entries", "stream=index",
                          "-of", "json", str(path)], capture_output=True, check=True, text=True).stdout
    return bool(json.loads(out).get("streams"))


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("video", type=Path)
    ap.add_argument("--voice", type=Path)
    ap.add_argument("--music", type=Path)
    ap.add_argument("--name")
    ap.add_argument("--duration", type=float, help="giữ N giây sau mốc sync")
    args = ap.parse_args()

    start = find_sync(args.video)
    if start is None:
        sys.exit("Không thấy chớp xanh #00FF00 trong 90 giây đầu.")
    cmd = ["ffmpeg", "-y", "-v", "error", "-ss", f"{start:.3f}", "-i", str(args.video)]
    video = "[0:v]crop='trunc(ih*9/16/2)*2':ih,scale=1080:1920:flags=lanczos,fps=24,setsar=1[v]"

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

    graph = video
    if audio:
        graph += f";{audio}loudnorm=I=-15:TP=-1.5:LRA=11,aresample=48000,apad[a]"
    cmd += ["-filter_complex", graph, "-map", "[v]"]
    if audio:
        cmd += ["-map", "[a]", "-c:a", "aac", "-b:a", "192k", "-shortest"]
    if args.duration:
        cmd += ["-t", str(args.duration)]
    OUT_DIR.mkdir(exist_ok=True)
    out = OUT_DIR / f"{args.name or args.video.stem}.mp4"
    cmd += ["-c:v", "libx264", "-crf", "18", "-preset", "medium", "-pix_fmt", "yuv420p",
            "-movflags", "+faststart", str(out)]
    subprocess.run(cmd, check=True)
    print(f"OK sync={start:.2f}s -> {out}")


if __name__ == "__main__":
    main()
