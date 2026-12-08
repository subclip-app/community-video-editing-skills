"""Resumable chunked render. Each chunk of about 30 frames runs in a fresh headless Blender process, because
one long animation render slowly leaks memory. Frames already on disk are skipped, so you can stop it at any
time and run the same command again.

python3 render_chunks.py --blend work/scene.blend --frames 1-720 --step 4    # every 4th frame: motion check
python3 render_chunks.py --blend work/scene.blend --frames 1-720             # fill in everything still missing
python3 render_chunks.py --blend work/scene.blend --frames 1-720 --dry-run   # count and estimate only

Options: --out work/frames, --chunk 30, --log work/render_log.jsonl, --blender PATH (or the BLENDER environment
variable; default: `blender` on PATH, or the macOS app bundle). Each finished frame is logged as one JSON line
with its seconds, and after every chunk the script prints the average and an estimate for what is left.
"""
import argparse
import json
import os
import shutil
import subprocess
import time

HERE = os.path.dirname(os.path.abspath(__file__))


def find_blender(arg):
    for cand in (arg, os.environ.get("BLENDER"), shutil.which("blender"),
                 "/Applications/Blender.app/Contents/MacOS/Blender"):
        if cand and os.path.exists(cand):
            return cand
    raise SystemExit("Blender not found: pass --blender or set BLENDER")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--blend", required=True)
    ap.add_argument("--frames", default="1-720", help="first-last, inclusive")
    ap.add_argument("--step", type=int, default=1)
    ap.add_argument("--chunk", type=int, default=30)
    ap.add_argument("--out", default="work/frames")
    ap.add_argument("--log", default="work/render_log.jsonl")
    ap.add_argument("--blender", default=None)
    ap.add_argument("--dry-run", action="store_true")
    a = ap.parse_args()
    first, last = (int(x) for x in a.frames.split("-"))
    os.makedirs(a.out, exist_ok=True)
    os.makedirs(os.path.dirname(os.path.abspath(a.log)), exist_ok=True)
    todo = [f for f in range(first, last + 1, a.step) if not os.path.exists(os.path.join(a.out, f"f_{f:04d}.png"))]
    print(f"{len(todo)} frames to render", flush=True)
    if a.dry_run or not todo:
        return
    blender = find_blender(a.blender)
    log = open(a.log, "a")
    done_sec, done_n, t_all = 0.0, 0, time.time()
    for i in range(0, len(todo), a.chunk):
        chunk = todo[i:i + a.chunk]
        t0 = time.time()
        p = subprocess.Popen([blender, "-b", a.blend, "-P", os.path.join(HERE, "render_frames.py"), "--", a.out]
                             + [str(f) for f in chunk], stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True)
        for line in p.stdout:
            if line.startswith("FRAME_DONE"):
                _, f, sec = line.split()
                log.write(json.dumps({"frame": int(f), "sec": float(sec), "step": a.step}) + "\n")
                log.flush()
            elif line.startswith("RENDER_DEVICE") and i == 0:
                print(line.strip(), flush=True)
        p.wait()
        dt = time.time() - t0
        done_sec += dt
        done_n += len(chunk)
        left = len(todo) - done_n
        print(f"chunk {chunk[0]}..{chunk[-1]} ({len(chunk)} frames) {dt:.0f}s = {dt / len(chunk):.2f}s/frame, "
              f"rc={p.returncode}, about {left * done_sec / done_n / 60:.0f} min left", flush=True)
        if p.returncode != 0:
            raise SystemExit("Blender exited with an error; fix it and run the same command again to resume")
    print(f"TOTAL {time.time() - t_all:.0f}s", flush=True)


if __name__ == "__main__":
    main()
