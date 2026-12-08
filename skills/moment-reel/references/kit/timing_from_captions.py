"""timing_from_captions.py REEL [TOTAL] : REEL/captions.json + REEL/script.json -> REEL/build/timing.json + REEL/build/caption_pages.json

Added for the Subclip adaptation. It replaces narrate.py (Kokoro voice + faster-whisper timing) and import_voice.py of the
original kit, and reuses their matching and chunking rules. The narration is made and placed in Subclip, transcribed there
with transcribe_project (local), and the caption words are saved to REEL/captions.json. This script:

- lines those words up with the script's own `say` words in order (a misheard or split word keeps the script's spelling,
  "114,580" heard for "one-hundred-fourteen-thousand-five-hundred-eighty" is spread over the matched span, and a missed word
  gets a time between its neighbours);
- cuts the caption chunks: the `|` marks in `say` when a line has them, else 2-4 words with narrate.py's rules (3 is best,
  end at punctuation and pauses, never end on "the", "of", "with" and the like, never split a name);
- writes build/timing.json in the format plan.py reads (fps, total, words with say/show/s/e, chunks with s/e/text);
- writes build/caption_pages.json: {"pages": [{"wordIds": [...]}, ...]}, one page per chunk, made of the Subclip caption
  word ids, ready for arrange_dynamic_caption_pages, so every caption page changes with the picture.

captions.json: the read_project_section result for the captions lane, or just its caption list:
  [{"id": "w1", "text": "He", "startMs": 50, "endMs": 210}, ...]   (project milliseconds)
TOTAL: the Subclip project length in seconds (default: the last word's end + 0.9 s, the original's tail).
Plain Python 3, no packages."""
import difflib, json, os, re, sys

FPS = 30
WEAK = set("a an the of to in into onto on at by for from with about over under and but or so as than his her its their our your my".split())


def norm(w):
    return re.sub(r"[^a-z0-9]", "", w.lower())


def cap_text(w):
    return w.strip().strip("\"'").rstrip(".,;:").strip("\"'")


def load_heard(path):
    d = json.load(open(path, encoding="utf-8"))
    if isinstance(d, dict):
        for key in ("sections", "subtitleData"):
            if isinstance(d.get(key), dict):
                d = d[key]
        d = d.get("captions", d)
    out = []
    for c in d:
        n = norm(str(c.get("text", "")))
        if n:
            out.append({"id": c.get("id"), "n": n, "s": c["startMs"] / 1000.0, "e": c["endMs"] / 1000.0})
    if not out:
        sys.exit("no caption words in %s" % path)
    return out


def chunk_line(words):
    """narrate.py's chunker: 2-4 word chunks with the lowest cost (3 words best, end at punctuation and pauses, never end on
    a weak word or between two capitalised words)."""
    n = len(words)
    if n <= 1:
        return [list(range(n))]
    cap = lambda w: w[:1].isupper()

    def cost(i, j):
        k = j - i + 1
        if k > 4:
            return 1e9
        c = {1: 8.0, 2: 0.8, 3: 0.0, 4: 0.4}[k]
        for m in range(i, j):
            if re.search(r"[.,;:!?]$", words[m]["say"]):
                c += 3.0
        if j < n - 1:
            w, nx = words[j]["say"], words[j + 1]["say"]
            punct = bool(re.search(r"[.,;:!?]$", w))
            if punct:
                c -= 0.8
            elif norm(w) in WEAK:
                c += 3.0
            if not punct and cap(w) and cap(nx) and j > 0:
                c += 3.0
            if words[j + 1]["s"] - words[j]["e"] > 0.22:
                c -= 0.6
        if words[j]["e"] - words[i]["s"] > 1.9:
            c += 1.0
        return c
    best, back = [0.0] + [1e18] * n, [0] * (n + 1)
    for j in range(1, n + 1):
        for i in range(max(0, j - 4), j):
            v = best[i] + cost(i, j - 1)
            if v < best[j]:
                best[j], back[j] = v, i
    out, j = [], n
    while j > 0:
        out.append(list(range(back[j], j)))
        j = back[j]
    return out[::-1]


def main():
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    reel = os.path.abspath(sys.argv[1])
    spec = json.load(open(os.path.join(reel, "script.json"), encoding="utf-8"))
    heard = load_heard(os.path.join(reel, "captions.json"))

    words, lines, marks = [], [], []
    for i, ln in enumerate(spec["lines"]):
        sw = ln["say"].replace("|", " | ").split()
        show = ln.get("show", "").replace("|", " ").split() or [w for w in sw if w != "|"]
        m, lw = [], []
        for tok in sw:
            if tok == "|":
                m.append(len(lw))
                continue
            k = len(lw)
            lw.append({"i": len(words) + k, "line": i, "say": tok, "show": cap_text(show[k]) if k < len(show) else ""})
        marks.append(sorted(set([0] + m)) if m else [])
        words += lw
        lines.append({"i": i, "say": ln["say"].replace("|", " ").replace("  ", " ").strip(), "words": [w["i"] for w in lw]})

    A = [norm(w["say"]) for w in words]
    B = [h["n"] for h in heard]
    s, e, owner = [None] * len(words), [None] * len(words), [None] * len(heard)
    for tag, i1, i2, j1, j2 in difflib.SequenceMatcher(None, A, B, autojunk=False).get_opcodes():
        if tag == "equal":
            for k in range(i2 - i1):
                s[i1 + k], e[i1 + k] = heard[j1 + k]["s"], heard[j1 + k]["e"]
                owner[j1 + k] = i1 + k
        elif tag == "replace":
            t0, t1 = heard[j1]["s"], heard[j2 - 1]["e"]
            for k in range(i2 - i1):
                s[i1 + k] = t0 + (t1 - t0) * k / (i2 - i1)
                e[i1 + k] = t0 + (t1 - t0) * (k + 1) / (i2 - i1)
            for k in range(j2 - j1):
                owner[j1 + k] = i1 + min(i2 - i1 - 1, k * (i2 - i1) // (j2 - j1))
    known = [k for k in range(len(words)) if s[k] is not None]
    if not known:
        sys.exit("no caption word matches script.json: is it the same script?")
    placed = []
    for k in range(len(words)):
        if s[k] is None:
            prev = max([j for j in known if j < k], default=None)
            nxt = min([j for j in known if j > k], default=None)
            t0 = e[prev] if prev is not None else 0.0
            t1 = s[nxt] if nxt is not None else t0 + 0.3
            gap = [j for j in range(len(words)) if (prev is None or j > prev) and (nxt is None or j < nxt)]
            n, idx = len(gap), gap.index(k)
            s[k], e[k] = t0 + (t1 - t0) * idx / n, t0 + (t1 - t0) * (idx + 1) / n
            placed.append(words[k]["say"])
    for k, w in enumerate(words):
        w["s"], w["e"] = round(s[k], 3), round(e[k], 3)
    last_end = max(w["e"] for w in words)
    total = float(sys.argv[2]) if len(sys.argv) > 2 else last_end + 0.9
    total = round(-(-total * FPS // 1) / FPS, 4)
    for ln in lines:
        ws = [words[k] for k in ln["words"]]
        ln["start"], ln["end"] = ws[0]["s"], ws[-1]["e"]

    chunks, chunk_of_word = [], {}
    for ln, m in zip(lines, marks):
        lw = [words[k] for k in ln["words"]]
        groups = [list(range(x, y)) for x, y in zip(m, m[1:] + [len(lw)]) if y > x] if m else chunk_line(lw)
        for grp in groups:
            ws = [lw[k] for k in grp]
            for w in ws:
                chunk_of_word[w["i"]] = len(chunks)
            chunks.append({"i": len(chunks), "line": ln["i"], "words": [w["i"] for w in ws],
                           "text": " ".join(w["show"] for w in ws if w["show"]), "s": ws[0]["s"], "e": ws[-1]["e"]})
    for c, n in zip(chunks, chunks[1:]):
        c["e"] = round(min(n["s"], c["e"] + 0.5) if n["s"] - c["e"] > 0.9 else n["s"], 3)
    chunks[-1]["e"] = round(min(total, chunks[-1]["e"] + 0.5), 3)
    chunks[0]["s"] = 0.0

    wpm = round(len(words) / max(1e-3, total) * 60)
    timing = {"fps": FPS, "total": total, "engine": "subclip", "voice": "subclip", "speed": 1.0,
              "words_n": len(words), "wpm": wpm, "lines": lines, "words": words, "chunks": chunks}
    os.makedirs(os.path.join(reel, "build"), exist_ok=True)
    json.dump(timing, open(os.path.join(reel, "build", "timing.json"), "w", encoding="utf-8"), indent=1)

    # caption pages: every Subclip caption word once, in order, grouped by the chunk its script word belongs to
    pages, cur, cur_chunk, last_owner = [], [], None, 0
    for k, h in enumerate(heard):
        o = owner[k] if owner[k] is not None else last_owner
        last_owner = o
        c = chunk_of_word.get(o, cur_chunk)
        if cur and c != cur_chunk:
            pages.append({"wordIds": cur})
            cur = []
        cur_chunk = c
        if h["id"] is not None:
            cur.append(str(h["id"]))
    if cur:
        pages.append({"wordIds": cur})
    pages = [p for p in pages if p["wordIds"]]
    json.dump({"pages": pages}, open(os.path.join(reel, "build", "caption_pages.json"), "w", encoding="utf-8"), indent=1)

    for ln in lines:
        print("  line %2d: %s" % (ln["i"], " | ".join(c["text"] for c in chunks if c["line"] == ln["i"])))
    print("TIMING DONE: %.2f s, %d words, %d words a minute, %d caption chunks, %d caption pages" % (total, len(words), wpm, len(chunks), len(pages)))
    print("-> build/timing.json, build/caption_pages.json")
    if placed:
        print("not heard in the transcript, timed between neighbours:", ", ".join(placed))
    long = [c for c in chunks if c["e"] - c["s"] > 2.0]
    if long:
        print("WARN chunks held over 2 s (the picture needs something new):", ", ".join('%d "%s"' % (c["i"], c["text"]) for c in long[:6]))
    if any(h["id"] is None for h in heard):
        print("WARN some caption words have no id: read the captions lane again with ids before arranging pages")


if __name__ == "__main__":
    main()
