"""Capture the screen page once per film frame with a headless browser. Plain Python 3, no packages.

    python3 capture_screen.py --plan shots.json --page screen/screen.html --out work/screen
    python3 capture_screen.py --plan shots.json --page screen/screen.html --out work/screen_preview --times 2.2,3.4,5.6

Writes 00000.png, 00001.png ... where the number is the film frame (frame = round(seconds * fps)).
Set CHROME to your Chrome or Chromium binary if it is not found. One browser start per frame is slow
but needs nothing installed; for long films drive one page with a browser automation library instead.
Original example code for the blender-scene-from-code skill. MIT licence.
"""
import argparse
import concurrent.futures
import json
import os
import pathlib
import shutil
import subprocess
import tempfile

CANDIDATES = [
    os.environ.get("CHROME", ""),
    "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome",
    "/Applications/Chromium.app/Contents/MacOS/Chromium",
    shutil.which("google-chrome") or "", shutil.which("chromium") or "", shutil.which("chromium-browser") or "",
]


def capture(browser, page_url, seconds, start, target, size):
    with tempfile.TemporaryDirectory() as profile:              # a throwaway profile: never touches the real one
        subprocess.run([
            browser, "--headless=new", "--disable-gpu", "--hide-scrollbars", "--no-first-run",
            "--force-device-scale-factor=1", "--user-data-dir=" + profile,
            "--window-size=%d,%d" % size, "--screenshot=" + str(target),
            "%s?t=%.5f&start=%.3f" % (page_url, seconds, start),
        ], check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, timeout=120)
    return target


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--plan", required=True)
    parser.add_argument("--page", required=True)
    parser.add_argument("--out", required=True)
    parser.add_argument("--times", help="comma separated film seconds for preview stills")
    parser.add_argument("--size", default="1280x800")
    parser.add_argument("--jobs", type=int, default=4)
    args = parser.parse_args()

    browser = next((path for path in CANDIDATES if path and os.path.exists(path)), None)
    if browser is None:
        raise SystemExit("No Chrome or Chromium found. Set CHROME to the browser binary.")
    plan = json.loads(pathlib.Path(args.plan).read_text(encoding="utf-8"))
    fps = plan["fps"]
    start = plan["events"]["lid_open"][1]                       # the screen wakes when the lid has opened
    size = tuple(int(x) for x in args.size.split("x"))
    out = pathlib.Path(args.out).resolve()
    out.mkdir(parents=True, exist_ok=True)
    page_url = pathlib.Path(args.page).resolve().as_uri()

    if args.times:
        jobs = [(float(t), out / ("t%06.2f.png" % float(t))) for t in args.times.split(",")]
    else:
        last = int(round(plan["duration"] * fps))
        jobs = [(frame / fps, out / ("%05d.png" % frame)) for frame in range(last + 1)]
    jobs = [job for job in jobs if not job[1].exists()]         # rerun to fill gaps only

    with concurrent.futures.ThreadPoolExecutor(args.jobs) as pool:
        futures = [pool.submit(capture, browser, page_url, t, start, path, size) for t, path in jobs]
        for count, future in enumerate(concurrent.futures.as_completed(futures), 1):
            future.result()
            if count % 24 == 0:
                print("captured", count, "of", len(jobs), flush=True)
    print("CAPTURED", len(jobs), "new files ->", out, flush=True)


main()
