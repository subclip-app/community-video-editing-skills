"""seam_check_mp4.py: check the loop seam of a video Subclip exported. Optional, creator-run.

python seam_check_mp4.py <export.mp4> [--out <folder>]

Adapted for Subclip from the creator's seam_check.py (Perfect Loop by Theo, @theoardley, MIT).
The original renders draw(t) in headless Chrome and checks the PNG frames. In Subclip the picture
comes from export_video, so this version reads the exported MP4 instead:

1. The seam: the mean pixel change from the last frame to frame 0 must be no bigger than twice the
   median change between neighbouring frames, or no bigger than 1.5x the steps right next to it
   (the second rule lets a loop that starts mid-motion on purpose pass). Same rule as the original.
2. The first and last frames: their mean difference is reported, so you can see how far the last
   frame is from the start pose (it should be about one ordinary frame step, not zero: frame 0
   follows the last frame, it does not repeat it).
Writes <out>/joins.png (the last 2 and first 2 frames side by side) and <out>/report.md.
Needs numpy, Pillow and an ffmpeg on PATH. Frames are read one at a time, at half size.
Exit code 1 on FAIL.
"""
import argparse, statistics, subprocess, sys, json
from pathlib import Path

import numpy as np
from PIL import Image


def probe(mp4):
    r = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries",
                        "stream=width,height", "-of", "json", str(mp4)], capture_output=True, text=True, check=True)
    s = json.loads(r.stdout)["streams"][0]
    return s["width"], s["height"]


def frames(mp4, w, h):
    cmd = ["ffmpeg", "-v", "error", "-i", str(mp4), "-vf", f"scale={w}:{h}", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"]
    pr = subprocess.Popen(cmd, stdout=subprocess.PIPE)
    size = w * h * 3
    while True:
        buf = pr.stdout.read(size)
        if len(buf) < size:
            break
        yield np.frombuffer(buf, np.uint8).reshape(h, w, 3).astype(np.int16)
    pr.wait()


def main():
    ap = argparse.ArgumentParser(); ap.add_argument("mp4"); ap.add_argument("--out", default=None); a = ap.parse_args()
    mp4 = Path(a.mp4).resolve()
    out = Path(a.out).resolve() if a.out else mp4.parent / "seam-check"
    out.mkdir(parents=True, exist_ok=True)
    W, H = probe(mp4)
    w, h = W // 2 // 2 * 2, H // 2 // 2 * 2
    steps, first, firsts, prev, lasts, n = [], None, [], None, [], 0
    for f in frames(mp4, w, h):
        if first is None:
            first = f
        if len(firsts) < 2:
            firsts.append(f)
        if prev is not None:
            steps.append(float(np.abs(f - prev).mean()))
        prev = f
        lasts = (lasts + [f])[-2:]
        n += 1
    if n < 10:
        sys.exit("could not decode enough frames")
    seam = float(np.abs(first - prev).mean())
    med, mx = statistics.median(steps), max(steps)
    near = (steps[-1] + steps[0]) / 2
    ok = seam <= 2 * med + 1e-9 or seam <= 1.5 * near + 1e-9
    rep = [f"# Seam check: {'PASS' if ok else 'FAIL'}\n",
           f"- file: {mp4.name}, {n} frames at {W}x{H} (checked at {w}x{h})",
           f"- seam (last -> first): {seam:.3f}; median step {med:.3f}; biggest step {mx:.3f}; "
           f"steps beside it {steps[-1]:.3f} / {steps[0]:.3f} -> {'PASS' if ok else 'FAIL'}",
           "- look at joins.png: the last 2 frames then the first 2 must read as one smooth motion"]
    strip = lasts + firsts
    im = np.concatenate([s[::2, ::2] for s in strip], axis=1).clip(0, 255).astype(np.uint8)
    Image.fromarray(im).save(out / "joins.png")
    (out / "report.md").write_text("\n".join(rep) + "\n", encoding="utf-8")
    print("\n".join(rep))
    sys.exit(0 if ok else 1)


if __name__ == "__main__":
    main()
