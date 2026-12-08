"""timing_from_captions.py STORY : STORY/captions.json + STORY/script.json -> STORY/timing.json

Added for the Subclip adaptation (based on the helper of the same name in the stickman-whatif-studio adaptation).
It replaces the Kokoro + faster-whisper step (kit/voice.py) of the original kit. The narration is made and placed
in Subclip, transcribed there with transcribe_project (local Whisper), and the caption words are saved to
STORY/captions.json. This script lines those words up with the script's own words (a misheard or missing word keeps
the script's spelling and gets a time between its neighbours) and writes the timing.json that build.py reads:
T["id"]["start"], T["id"]["end"], T.word("id", "word") and T.end (voice_end + 1.0 s).

captions.json: the read_project_section result for the captions lane, or just its captions list:
  [{"text": "If", "startMs": 40, "endMs": 160}, ...]   (startMs/endMs in project milliseconds)
Words are split on spaces, as the original voice.py did, so "de-icer" stays one word for T.word("gas", "de-icer").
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
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    story = sys.argv[1]
    spec = json.load(open(os.path.join(story, "script.json"), encoding="utf-8"))
    heard = load_words(os.path.join(story, "captions.json"))
    said = []  # (line index, spoken word as written)
    for i, line in enumerate(spec["lines"]):
        for w in line["text"].split():
            if norm(w):
                said.append((i, w))
    # Whisper may split "de-icer" into two tokens; compare on the joined letters
    times = [None] * len(said)
    sm = difflib.SequenceMatcher(a=[norm(w) for _, w in said], b=[h["n"] for h in heard], autojunk=False)
    for tag, a0, a1, b0, b1 in sm.get_opcodes():
        if tag == "equal" or (tag == "replace" and a1 - a0 == b1 - b0):
            for k in range(a1 - a0):
                times[a0 + k] = (heard[b0 + k]["s"], heard[b0 + k]["e"])
        elif tag == "replace" and "".join(norm(w) for _, w in said[a0:a1]) == "".join(h["n"] for h in heard[b0:b1]):
            # the same letters, split differently: share the heard span by word length
            s, e = heard[b0]["s"], heard[b1 - 1]["e"]
            lens = [len(norm(w)) for _, w in said[a0:a1]]; tot = sum(lens); t = s
            for k, n in enumerate(lens):
                d = (e - s) * n / tot; times[a0 + k] = (t, t + d); t += d
    missing = [said[k][1] for k, t in enumerate(times) if t is None]
    k = 0
    while k < len(times):  # words the transcript missed: share the gap between the known neighbours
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
    n = len(said)
    json.dump({"voice_end": round(end, 3), "engine": "subclip-local-speech",
               "words_per_minute": round(n / max(1e-3, end - lines[0]["start"]) * 60), "lines": lines},
              open(os.path.join(story, "timing.json"), "w", encoding="utf-8"), indent=1)
    print(f"TIMING DONE: {n} words, voice {lines[0]['start']:.2f} to {end:.2f} s, video ends at {end + 1.0:.2f} s")
    if missing:
        print("not heard by the transcript, timed between neighbours:", ", ".join(missing))


if __name__ == "__main__":
    main()
