"""timeline_from_captions.py PROJECT : PROJECT/script.json + clips.json + captions.json -> PROJECT/build/timeline.json

Added for the Subclip adaptation. It replaces the original's narrate.py / import_voice.py + timeline.py step (Kokoro,
faster-whisper, trimming and laying the lines end to end). In Subclip each line is voiced and placed on the timeline,
the project is transcribed locally, and this script writes the timeline.json that guess.js and the scenes read
(G.L, G.Lend, G.w, G.held, TIMELINE.title_start, TIMELINE.duration), in the original's format.

clips.json: where each line sits on the Subclip timeline, from the audio lane (read_project_section):
  {"L1": [0.15, 3.42], "L2": [3.63, 1.10], "J1": [9.80, 1.60], ...}      line id -> [startTime, duration] in seconds
captions.json: the read_project_section result for the captions lane, or just its caption list:
  [{"id": "w1", "text": "coffee", "startMs": 210, "endMs": 540}, ...]
script.json: the original format ("lines" with id and say, or id and sing; "hold"; "title", "title_at", "title_len",
  "tail"). Sung lines get no word times, as in the original (a cue on a sung line is its start).

Held words: a line's "hold": "word" is looked up among that line's heard words (a spelled-out "suuupersonic" is usually
heard as "supersonic"); its span becomes the line's "held" entry, so G.held() and G.stretch() spread its letters.
The title card: with "title_at": "L2" it starts where the gap after L2 begins; leave that gap (title_len, about 0.9 s)
free of voice on the timeline. With "title_at": "start" it runs from 0.
Plain Python 3, no packages."""
import difflib, json, os, re, sys


def norm(w):
    return re.sub(r"[^a-z0-9']", "", str(w).lower().replace("’", "'")).strip("'")


def load_heard(path):
    d = json.load(open(path, encoding="utf-8"))
    if isinstance(d, dict):
        for key in ("sections", "subtitleData"):
            if isinstance(d.get(key), dict):
                d = d[key]
        d = d.get("captions", d)
    return [{"s": c["startMs"] / 1000.0, "e": c["endMs"] / 1000.0, "w": str(c.get("text", "")).strip()} for c in d if norm(c.get("text", ""))]


def script_lines(S):
    """common.py's script_lines (from the original): the lines, plus the optional call to action as a last line "CTA"."""
    lines = list(S.get("lines") or [])
    cta = S.get("cta")
    if cta:
        toks = cta.split()
        held = next((t for t in toks if re.search(r"([a-z])\1\1", t.lower())), toks[0] if toks else "")
        word = re.sub(r"([a-z])\1{2,}", r"\1", re.sub(r"[^a-z']", "", held.lower()))
        lines.append({"id": "CTA", "say": cta, "hold": word, "cta": True})
    return lines


def main():
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    P = os.path.abspath(sys.argv[1])
    S = json.load(open(os.path.join(P, "script.json"), encoding="utf-8"))
    clips = json.load(open(os.path.join(P, "clips.json"), encoding="utf-8"))
    heard = load_heard(os.path.join(P, "captions.json"))
    title_len = float(S.get("title_len", 0.9))
    title_at = S.get("title_at", "start")
    title_start = 0.0 if title_at == "start" else None
    lines, words_all, warn = [], [], []
    for L in script_lines(S):
        if L["id"] not in clips:
            sys.exit("clips.json has no %s: put every voiced line on the timeline and list its start and duration" % L["id"])
        start, dur = [float(v) for v in clips[L["id"]]]
        rec = {"id": L["id"], "start": round(start, 3), "dur": round(dur, 3)}
        if "sing" in L:
            rec.update(sing=True, len=round(max(dur + 0.25, float(L.get("min_len", 1.5))), 3),
                       text=re.sub(r"\[[^\]]*\]", "", L["sing"]).strip(), notes=[])
        else:
            ws = [[round(h["s"], 3), round(h["e"], 3), h["w"]] for h in heard if start - 0.05 <= h["s"] < start + dur + 0.05]
            if not ws:
                warn.append("%s: no caption words between %.2f and %.2f s" % (L["id"], start, start + dur))
            said = [norm(w) for w in L["say"].split() if norm(w)]
            held = []
            hold = L.get("hold")
            if hold:
                hw = norm(hold if isinstance(hold, str) else hold[0])
                best = max(ws, key=lambda w: difflib.SequenceMatcher(None, norm(w[2]), hw).ratio(), default=None)
                if best and difflib.SequenceMatcher(None, norm(best[2]), hw).ratio() >= 0.6:
                    held = [[best[0], best[1], best[2]]]
                else:
                    warn.append("%s: hold word %r not heard (heard: %s)" % (L["id"], hold, " ".join(w[2] for w in ws)))
            rec.update(held=held, heard=" ".join(w[2] for w in ws), text=L["say"], words=ws, said=said)
            words_all += [[w[0], w[1], norm(w[2]), L["id"]] for w in ws if norm(w[2])]
        lines.append(rec)
        if L["id"] == title_at:
            title_start = round(start + (rec["len"] if rec.get("sing") else dur) + float(S.get("gap", 0.06)), 3)
    last = max(l["start"] + (l["len"] if l.get("sing") else l["dur"]) for l in lines)
    total = round(last + float(S.get("tail", 1.2)), 3)
    tl = {"title": S.get("title", ""), "title_len": title_len, "title_start": title_start, "duration": total, "lines": lines, "words": words_all}
    os.makedirs(os.path.join(P, "build"), exist_ok=True)
    json.dump(tl, open(os.path.join(P, "build", "timeline.json"), "w", encoding="utf-8"), indent=1, ensure_ascii=False)
    n = sum(len(l.get("said", [])) for l in lines)
    spoken = sum(l["dur"] for l in lines if not l.get("sing")) or 1
    print("%.1f s total, %d words, %.0f wpm over the whole video, %.0f wpm while speaking -> build/timeline.json" % (total, n, n / total * 60, n / spoken * 60))
    for l in lines:
        print("  %-4s %6.2f  %s" % (l["id"], l["start"], "(sung) " + l["text"] if l.get("sing") else l["heard"]))
    for w in warn:
        print("WARN", w)


if __name__ == "__main__":
    main()
