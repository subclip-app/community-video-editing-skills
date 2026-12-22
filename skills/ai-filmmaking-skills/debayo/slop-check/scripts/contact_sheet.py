#!/usr/bin/env python3
"""Put the first, middle and last frame of every clip on one sheet, one clip per row, in name order.
Needs ffmpeg and ffprobe. Usage: python contact_sheet.py clips_folder --out sheet.png"""
import argparse, pathlib, shutil, subprocess, sys, tempfile

EXT = {".mp4", ".mov", ".webm", ".mkv", ".m4v"}


def run(cmd):
    r = subprocess.run(cmd, capture_output=True, text=True)
    if r.returncode:
        sys.exit("ffmpeg stopped. " + r.stderr.strip()[-400:])
    return r.stdout.strip()


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("folder")
    p.add_argument("--out", default="sheet.png")
    p.add_argument("--width", type=int, default=420, help="width of each frame")
    p.add_argument("--rows", type=int, default=8, help="clips per sheet")
    o = p.parse_args()
    if not (shutil.which("ffmpeg") and shutil.which("ffprobe")):
        sys.exit("Install ffmpeg first.")
    clips = sorted(f for f in pathlib.Path(o.folder).iterdir() if f.suffix.lower() in EXT)
    if not clips:
        sys.exit("No video clips found in that folder.")
    w = o.width // 2 * 2
    h = round(w * 9 / 16) // 2 * 2
    size = run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries", "stream=width,height",
                "-of", "csv=p=0:s=x", str(clips[0])]).split("x")
    if int(size[1]) > int(size[0]):
        h = round(w * int(size[1]) / int(size[0])) // 2 * 2
    fit = f"scale={w}:{h}:force_original_aspect_ratio=decrease,pad={w}:{h}:(ow-iw)/2:(oh-ih)/2:black,setsar=1"
    out = pathlib.Path(o.out)
    for page, i in enumerate(range(0, len(clips), o.rows)):
        batch = clips[i:i + o.rows]
        with tempfile.TemporaryDirectory() as t:
            n = 0
            for c in batch:
                d = float(run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(c)]))
                for at in (0, d / 2, max(0, d - 0.15)):
                    f = pathlib.Path(t) / f"{n:03}.png"
                    run(["ffmpeg", "-y", "-v", "error", "-ss", f"{at:.3f}", "-i", str(c), "-frames:v", "1", "-vf", fit, str(f)])
                    if not f.exists():
                        sys.exit(f"Could not read a frame from {c.name}.")
                    n += 1
            target = out if page == 0 else out.with_name(f"{out.stem}-{page + 1}{out.suffix}")
            run(["ffmpeg", "-y", "-v", "error", "-i", f"{t}/%03d.png", "-vf",
                 f"tile=3x{len(batch)}:padding=6:margin=6", "-frames:v", "1", str(target)])
            print(f"{target}")
            for r, c in enumerate(batch, 1):
                print(f"  row {r} is {c.name}")


if __name__ == "__main__":
    main()
