"""timing_from_captions.py STORY [VIDEO_END] : STORY/captions.json + STORY/script.json -> STORY/timing.json

Added for the Subclip adaptation. It replaces the Kokoro + faster-whisper step (kit/voice.py) of the original kit.
The narration is made and placed in Subclip, transcribed there with transcribe_project (local Whisper), and the
caption words are saved to STORY/captions.json. This script lines those words up with the script's own words
(so a misheard or missing word keeps the script's spelling and gets a time between its neighbours) and writes the
timing.json that studio.py reads (T.at("word"), T.line(i), T.dur).

captions.json: the read_project_section result for the captions lane, or just its captions list:
  [{"text": "The", "startMs": 340, "endMs": 500}, ...]   (startMs/endMs in project milliseconds)
VIDEO_END: the Subclip project length in seconds (default: last word end + 0.35 s).
Plain Python 3, no packages."""
import difflib, json, os, sys


def norm(w):
    return "".join(ch for ch in w.lower() if ch.isalnum())


def load_words(path):
    d = json.load(open(path, encoding="utf-8"))
    if isinstance(d, dict):
        d = d.get("sections", d).get("subtitleData", d).get("captions", d.get("captions"))
    out = []
    for c in d:
        n = norm(c["text"])
        if n:
            out.append({"n": n, "s": c["startMs"] / 1000.0, "e": c["endMs"] / 1000.0})
    return out


def main():
    story = sys.argv[1]
    spec = json.load(open(os.path.join(story, "script.json"), encoding="utf-8"))
    heard = load_words(os.path.join(story, "captions.json"))
    said = []  # (line index, spoken word)
    for i, line in enumerate(spec["lines"]):
        for w in line["text"].replace("-", " ").split():
            if norm(w):
                said.append((i, w.strip(".,!?;:\"'")))
    times = [None] * len(said)
    sm = difflib.SequenceMatcher(a=[norm(w) for _, w in said], b=[h["n"] for h in heard], autojunk=False)
    for tag, a0, a1, b0, b1 in sm.get_opcodes():
        if tag == "equal" or (tag == "replace" and a1 - a0 == b1 - b0):
            for k in range(a1 - a0):
                times[a0 + k] = (heard[b0 + k]["s"], heard[b0 + k]["e"])
    missing = [said[k][1] for k, t in enumerate(times) if t is None]
    k = 0
    while k < len(times):  # words Whisper missed: share the gap between the known neighbours
        if times[k] is not None:
            k += 1; continue
        j = k
        while j < len(times) and times[j] is None: j += 1
        lo = times[k - 1][1] if k > 0 else 0.0
        hi = times[j][0] if j < len(times) else lo + 0.3 * (j - k)
        step = max(0.05, (hi - lo) / (j - k))
        for m in range(k, j):
            times[m] = (round(lo + step * (m - k), 3), round(lo + step * (m - k + 1), 3))
        k = j
    lines = []
    for i, line in enumerate(spec["lines"]):
        ws = [{"w": w, "s": round(times[k][0], 3), "e": round(times[k][1], 3)} for k, (li, w) in enumerate(said) if li == i]
        extra = {key: v for key, v in line.items() if key not in ("text",)}
        lines.append({"i": i, "text": line["text"], "start": ws[0]["s"], "end": ws[-1]["e"], "words": ws, **extra})
    end = lines[-1]["end"]
    video_end = float(sys.argv[2]) if len(sys.argv) > 2 else end + 0.35
    n = len(said)
    json.dump({"voice_end": round(end, 3), "video_end": round(video_end, 3), "engine": "subclip-local-speech",
               "words_per_minute": round(n / max(1e-3, end - lines[0]["start"]) * 60), "lines": lines},
              open(os.path.join(story, "timing.json"), "w", encoding="utf-8"), indent=1)
    print(f"TIMING DONE: {n} words, voice {lines[0]['start']:.2f} to {end:.2f} s, video {video_end:.2f} s")
    if missing:
        print("not heard by the transcript, timed between neighbours:", ", ".join(missing))


if __name__ == "__main__":
    main()
