"""captions_to_words.py CAPTIONS.json WORDS.json [OFFSET_S] : Subclip caption words -> the words.json import_voice.py reads.

Added for the Subclip adaptation (same file in riddle-studio). It replaces the faster-whisper step: the narration is made and placed in Subclip,
transcribed there with transcribe_project (local), and the captions lane is saved as CAPTIONS.json. This writes
[{"w": "cloud", "t0": 0.1, "t1": 0.4}, ...] in seconds, so

    PY scripts/import_voice.py --audio build/voice_mix.wav --words build/words.json

builds build/vo.wav and build/timing.json exactly as the original kit expects (plan.py, sound.py and the renderer
read them unchanged).

CAPTIONS.json: the read_project_section result for the captions lane, or just its list of words:
  [{"text": "The", "startMs": 340, "endMs": 500}, ...]   (project milliseconds)
OFFSET_S: seconds to subtract from every time, when the voice WAV you pass to import_voice.py starts later than 0
on the timeline (default 0). Plain Python 3, no packages.
"""
import json, sys


def caption_list(d):
    """Find the list of caption words inside a read_project_section result (or accept the list itself)."""
    if isinstance(d, list):
        if d and isinstance(d[0], dict) and "startMs" in d[0]:
            return d
        for x in d:
            got = caption_list(x)
            if got:
                return got
        return []
    if isinstance(d, dict):
        for key in ("captions", "words", "subtitleData", "sections", "lanes", "items"):
            if key in d:
                got = caption_list(d[key])
                if got:
                    return got
        for v in d.values():
            if isinstance(v, (dict, list)):
                got = caption_list(v)
                if got:
                    return got
    return []


def main():
    if len(sys.argv) < 3:
        sys.exit(__doc__)
    src, dst = sys.argv[1], sys.argv[2]
    off = float(sys.argv[3]) if len(sys.argv) > 3 else 0.0
    words = caption_list(json.load(open(src, encoding="utf-8")))
    if not words:
        sys.exit("no caption words with startMs/endMs found in %s" % src)
    out = []
    for c in sorted(words, key=lambda c: c["startMs"]):
        w = str(c.get("text", "")).strip()
        if not w:
            continue
        out.append({"w": w, "t0": round(max(0.0, c["startMs"] / 1000.0 - off), 3), "t1": round(max(0.0, c["endMs"] / 1000.0 - off), 3)})
    json.dump(out, open(dst, "w", encoding="utf-8"), indent=1)
    print("%d words, %.2f to %.2f s -> %s" % (len(out), out[0]["t0"], out[-1]["t1"], dst))


if __name__ == "__main__":
    main()
