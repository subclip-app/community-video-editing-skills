"""dark_story_subclip.py: the creator's dark_story.py pipeline, cut down for Subclip. A dark story reel (greyscale
sketches, fast cuts, a narrator, word-by-word captions) from one story.json.

  python dark_story_subclip.py new          STORY [--title "He ..."]  a new story folder with story.json + scenes.js
  python dark_story_subclip.py check_script STORY      word count, length at 200 wpm, quotes, numbers, banned phrases
  python dark_story_subclip.py prompts      STORY      route (b): out/prompts.md, one full image prompt per drawing
  python dark_story_subclip.py prep         STORY      route (b): greyscale pictures (the accent kept) -> build/img/, focus
                                                       points (needs numpy and Pillow)
  python dark_story_subclip.py timing       STORY      STORY/captions.json (Subclip's transcript) -> build/timing.json
  python dark_story_subclip.py plan         STORY      the cuts (2-3 framings per drawing, on word starts) + caption chunks
                                                       -> build/plan.json, build/caption_pages.json
  python dark_story_subclip.py music        STORY      a quiet dark bed made in code (needs numpy) -> build/music.wav,
                                                       build/hits.wav, build/sfx.wav
  python dark_story_subclip.py layer        STORY [--from S] [--to S] [--name N] [--size WxH] [--images images.json]
                                                       one HyperFrames layer source -> build/layers/N.html
  python dark_story_subclip.py board        STORY [--images images.json]   every drawing for 1 s, wide, to look at

Added for the Subclip adaptation. The functions marked "from dark_story.py" are the creator's code, copied with only
the changes their comments name. The original's setup, Kokoro voice, faster-whisper, headless browser, ffmpeg render,
encode and check steps are not here: Subclip makes the voice, the word times, the captions, the picture (the layer
command) and the export. new, check_script, prompts, timing, plan, layer and board need only Python 3.
"""
import difflib, json, math, os, random, re, shutil, sys, wave

try:
    import numpy as np
except ImportError:                    # only prep and music need it
    np = None

HERE = os.path.dirname(os.path.abspath(__file__))
KIT = os.path.join(HERE, "sketch.js")
TEMPLATES = os.path.join(HERE, "templates")

try:                                  # emoji titles on a Windows console
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
except Exception:
    pass

CAP_Y = 0.58                      # caption centre, share of the frame height (55-62 % reads best)
FPS, SR = 30, 48000
EXTS = (".png", ".jpg", ".jpeg", ".webp")

# route (b): the style block that goes into every image prompt, word for word (from dark_story.py)
STYLE = ("Greyscale digital sketch illustration. Loose black ink linework with visible rough construction strokes. Flat grey "
         "fills in 3 to 4 tones, minimal cel shading, no gradients, no texture. Slightly ugly, exaggerated, expressive cartoon "
         "faces: bulging eyes with small pupils, heavy eye bags, sweat drops, clenched teeth, hatch-line blush marks. Dramatic "
         "close-up camera angle. Plain grey background. Vertical 9:16. No text, no letters, no watermark, {colour}.")
BANNED = ["little did he know", "but that's not all", "what happened next", "follow for part", "\u2014", "\u2013"]


def need_numpy(what):
    if np is None:
        sys.exit("%s needs numpy (python -m pip install numpy pillow)" % what)


# ---------------- story (from dark_story.py) ----------------
def load(sd):
    st = json.load(open(os.path.join(sd, "story.json"), encoding="utf-8"))
    shots = []
    for li, line in enumerate(st["lines"]):
        segs = [s.strip() for s in line["say"].split("|")]
        if len(segs) != len(line["shots"]):
            sys.exit("line %d has %d '|' parts but %d shots" % (li + 1, len(segs), len(line["shots"])))
        for k, sh in enumerate(line["shots"]):
            shots.append(dict(sh, line=li, seg=k, text=segs[k]))
    return st, shots


def chars_for(st, item):
    names = item.get("chars")
    if names is None:                                   # every character the prompt names, longest name first
        text, names = item.get("draw", "").lower(), []
        for n in sorted(st.get("characters", {}), key=len, reverse=True):
            if n in text and not any(n in m for m in names):
                names.append(n)
    return [st["characters"][n] for n in names]


def has_accent(st, item):
    return item.get("accent", bool(st.get("accent")) and st["accent"] in item.get("draw", ""))


def prompt_for(st, item):
    colour = ("no colour except the %s, which is the only colour" % st["accent"]) if has_accent(st, item) else "no colour"
    parts = [STYLE.format(colour=colour)]
    cs = chars_for(st, item)
    if cs:
        parts.append("Characters: " + " / ".join(cs) + ".")
    parts.append("Shot: " + item.get("draw", ""))
    return " ".join(parts)


def drawing(sd, sid):
    for e in EXTS:
        p = os.path.join(sd, "drawings", sid + e)
        if os.path.exists(p):
            return p
    return None


def words_of(st):
    return re.sub(r"\s+", " ", " ".join(l["say"].replace("|", " ") for l in st["lines"])).strip().split()



def cmd_new(sd, args):
    if os.path.exists(os.path.join(sd, "story.json")):
        sys.exit("%s already has a story.json" % sd)
    os.makedirs(os.path.join(sd, "drawings"), exist_ok=True)
    t = TEMPLATES
    st = json.load(open(os.path.join(t, "story.json"), encoding="utf-8"))
    st["slug"] = re.sub(r"[^a-z0-9]+", "_", os.path.basename(os.path.normpath(sd)).lower()).strip("_") or "story"
    if "--title" in args:
        st["title"] = args[args.index("--title") + 1]
    json.dump(st, open(os.path.join(sd, "story.json"), "w", encoding="utf-8"), indent=2, ensure_ascii=False)
    shutil.copy(os.path.join(t, "scenes.js"), os.path.join(sd, "scenes.js"))
    print("new story in", sd, "(story.json + scenes.js; see SKILL.md for the rules)")


def cmd_check_script(sd, args):
    """The story rules that can be counted. Prints PASS / LOOK / FAIL lines."""
    st, shots = load(sd)
    text = " ".join(l["say"].replace("|", " ") for l in st["lines"])
    ws = words_of(st)
    rep = []

    def say(level, msg):
        rep.append("%-4s %s" % (level, msg))
    n = len(ws)
    say("PASS" if 210 <= n <= 260 else ("LOOK" if 180 <= n <= 280 else "FAIL"), "%d words = about %.0f s at 200 wpm (210-260 words)" % (n, n / 200 * 60))
    t = st.get("title", "")
    tw = len(re.findall(r"[A-Za-z']+", t))
    emoji = len([c for c in t if ord(c) > 0x2100])
    say("PASS" if t.startswith("He ") or t.startswith("She ") else "LOOK", "title starts 'He ...': %s" % t)
    say("PASS" if 4 <= tw <= 8 and emoji >= 1 else "FAIL", "title: %d words (4-8) + one emoji" % tw)
    first = re.split(r"(?<=[.!?])\s", re.sub(r"\s+", " ", st["lines"][0]["say"].replace("|", " ")).strip())[0]
    say("PASS" if re.match(r"(He|She) \w+", first) else "LOOK", "sentence 1 is the act itself: %s" % first)
    quotes = re.findall(r'"([^"]+)"', text)
    say("PASS" if 1 <= len(quotes) <= 3 else "LOOK", "%d quoted lines (1-3, short): %s" % (len(quotes), " / ".join(quotes)))
    long_q = [q for q in quotes if len(q.split()) > 6]
    if long_q:
        say("LOOK", "long quotes (keep them under 6 words): %s" % long_q)
    nums = re.findall(r"\b(one|two|three|four|five|six|seven|eight|nine|ten|eleven|twelve|twenty|thirty|forty|fifty|sixty|hundred|thousand|\d+)\b", text, re.I)
    say("PASS" if len(nums) >= 3 else "LOOK", "%d specific numbers (3+ make it concrete)" % len(nums))
    say("PASS" if re.search(r"\bwould\b", text) else "LOOK", "a 'He would...' habit")
    digits = re.findall(r"\d", text)
    if digits:
        say("FAIL", "digits in the script: write numbers as words (the voice reads '1986' badly)")
    for b in BANNED:
        if b in text.lower():
            say("FAIL", "banned phrase or long dash: %r" % b)
    if "?" in st["lines"][-1]["say"]:
        say("FAIL", "the last sentence is a question: end on the twist instead")
    sents = [s for s in re.split(r"(?<=[.!?])\s+", text.replace('"', "")) if s.strip()]
    long_s = [s for s in sents if len(s.split()) > 18]
    if long_s:
        say("LOOK", "%d sentences over 18 words (6-15 reads best): %s" % (len(long_s), long_s[0][:80]))
    per = n / max(1, len(shots))
    say("PASS" if 3 <= per <= 6.5 else "LOOK", "%d drawings = one per %.1f words (3-6, so a new picture every 1-2 s)" % (len(shots), per))
    print("\n".join(rep))


# ---------------- prompts (from dark_story.py) ----------------
def cmd_prompts(sd, args):
    st, shots = load(sd)
    os.makedirs(os.path.join(sd, "out"), exist_ok=True)
    os.makedirs(os.path.join(sd, "drawings"), exist_ok=True)
    out = ["# Image prompts: %s" % st.get("title", st["slug"]), "",
           "Make one picture per prompt in any image tool you already have, portrait (9:16 or 2:3). Save each one into "
           "`drawings/` named by its id (`d01.png`, `d02.jpg`, ...). If your tool takes a reference image, give it your first "
           "good picture of each character every time, so they look the same in every shot.", "",
           "## Characters", ""]
    for k, v in st.get("characters", {}).items():
        out.append("- **%s**: %s" % (k, v))
    out += ["", "## Shots", ""]
    for s in shots:
        have = drawing(sd, s["id"])
        out += ["### %s%s" % (s["id"], "  (done)" if have else ""), "", "Words: \"%s\"" % s["text"], "", "```", prompt_for(st, s), "```", ""]
    p = os.path.join(sd, "out", "prompts.md")
    open(p, "w", encoding="utf-8").write("\n".join(out))
    miss = [s["id"] for s in shots if not drawing(sd, s["id"])]
    print("prompts:", p)
    print("%d of %d drawings are in drawings/%s" % (len(shots) - len(miss), len(shots), (": missing " + ", ".join(miss)) if miss else ""))


def bdir(sd, *p):
    d = os.path.join(sd, "build")
    os.makedirs(d, exist_ok=True)
    return os.path.join(d, *p)


def jload(path):
    return json.load(open(path, encoding="utf-8"))


def jsave(path, obj):
    json.dump(obj, open(path, "w", encoding="utf-8"), indent=1, ensure_ascii=False)


def read_wav(path):
    with wave.open(path) as w:
        x = np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(np.float32) / 32768
        return x.reshape(-1, w.getnchannels()), w.getframerate()


def write_wav(path, x, sr):
    x = np.asarray(x, np.float32)
    x = x[:, None] if x.ndim == 1 else x
    with wave.open(path, "wb") as w:
        w.setnchannels(x.shape[1]); w.setsampwidth(2); w.setframerate(sr)
        w.writeframes((np.clip(x, -1, 1) * 32767).astype(np.int16).tobytes())


def norm(w):
    return re.sub(r"[^a-z0-9']", "", w.lower())


# ---------------- prep: greyscale + accent, focus points (from dark_story.py; route b only in Subclip) ----------------
def hue_deg(a):
    r, g, b = a[..., 0], a[..., 1], a[..., 2]
    mx, mn = a.max(2), a.min(2)
    d = mx - mn + 1e-6
    h = np.where(mx == r, ((g - b) / d) % 6, np.where(mx == g, (b - r) / d + 2, (r - g) / d + 4))
    return h * 60, (mx - mn) / (mx + 1e-6)


def saliency(lum):
    """Where the drawing is busiest (faces: eyes, teeth, hair) -> up to two focus points, normalised (x, y)."""
    from PIL import Image, ImageFilter
    h, w = lum.shape
    sm = np.asarray(Image.fromarray((lum * 255).astype(np.uint8)).resize((256, int(256 * h / w)), Image.BILINEAR), np.float32) / 255
    e = np.zeros_like(sm)
    e[:, 1:] += np.abs(np.diff(sm, axis=1)); e[1:, :] += np.abs(np.diff(sm, axis=0))
    e += 0.15 * (sm < 0.18)
    e = np.asarray(Image.fromarray(np.uint8(255 * e / max(e.max(), 1e-6))).filter(ImageFilter.GaussianBlur(14)), np.float32)
    H, W = e.shape
    yy, xx = np.mgrid[0:H, 0:W]
    e *= ((xx > 0.1 * W) & (xx < 0.9 * W) & (yy > 0.08 * H) & (yy < 0.9 * H))
    pts = []
    for _ in range(2):
        k = int(e.argmax()); y, x = divmod(k, W)
        if pts and e[y, x] < 0.55 * pts[0][2]:
            break
        pts.append((x / W, y / H, e[y, x]))
        e *= ((xx - x) ** 2 + (yy - y) ** 2 > (0.28 * W) ** 2)
    return [[round(p[0], 3), round(p[1], 3)] for p in pts]


def cmd_prep(sd, args):
    need_numpy("prep")
    from PIL import Image, ImageFilter
    st, shots = load(sd)
    os.makedirs(bdir(sd, "img"), exist_ok=True)
    miss = [s["id"] for s in shots if not drawing(sd, s["id"])]
    if miss:
        sys.exit("drawings missing in drawings/: " + ", ".join(miss) + "  (route a: draw; route b: prompts, then save the pictures there)")
    ah = st.get("accent_hue", 120)
    focus, sizes = {}, {}
    for s in shots:
        a = np.asarray(Image.open(drawing(sd, s["id"])).convert("RGB"), np.float32) / 255
        lum = a @ np.array([0.299, 0.587, 0.114], np.float32)
        lo, hi = np.percentile(lum, 0.3), np.percentile(lum, 99.7)
        if hi - lo < 0.9:                                   # stretch washed-out drawings a little
            k = min(1.25, 0.95 / max(hi - lo, 1e-3)); lum = np.clip((lum - lo) * k + lo * 0.6, 0, 1); a = np.clip((a - lo) * k + lo * 0.6, 0, 1)
        out = np.repeat(lum[..., None], 3, 2)
        if has_accent(st, s):                               # keep the accent colour, nothing else
            h, sat = hue_deg(a)
            dh = np.abs(((h - ah) + 180) % 360 - 180)
            m = np.clip((sat - 0.22) / 0.2, 0, 1) * np.clip((55 - dh) / 20, 0, 1) * (a.max(2) > 0.2)
            m = np.asarray(Image.fromarray(np.uint8(m * 255)).filter(ImageFilter.GaussianBlur(1.2)), np.float32)[..., None] / 255
            boosted = np.clip(lum[..., None] + (a - lum[..., None]) * 1.25, 0, 1)
            out = out * (1 - m) + boosted * m
        Image.fromarray(np.uint8(np.clip(out, 0, 1) * 255)).save(bdir(sd, "img", s["id"] + ".png"))
        sizes[s["id"]] = [int(out.shape[1]), int(out.shape[0])]                 # Subclip: the layer needs each picture's size
        focus[s["id"]] = s.get("focus") or saliency(lum)
    jsave(bdir(sd, "focus.json"), focus)
    jsave(bdir(sd, "img", "sizes.json"), sizes)
    print("prepped %d drawings" % len(shots))


# ---------------- timing: Subclip's transcript instead of faster-whisper (added for Subclip) ----------------
def load_heard(path):
    d = jload(path)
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


def cmd_timing(sd, args):
    """STORY/captions.json (read_project_section, captions lane: id, text, startMs, endMs) -> build/timing.json in the
    format dark_story.py's voice step wrote: every script word with its shot, line and time, matched in order."""
    st, shots = load(sd)
    heard = load_heard(os.path.join(sd, "captions.json"))
    sw = []
    for si, s in enumerate(shots):
        for w in s["text"].split():
            sw.append({"w": w, "shot": si, "line": s["line"]})
    sm = difflib.SequenceMatcher(a=[norm(w["w"]) for w in sw], b=[h["n"] for h in heard], autojunk=False)
    times, owner = [None] * len(sw), [None] * len(heard)
    for tag, a0, a1, b0, b1 in sm.get_opcodes():
        if tag == "equal":
            for k in range(a1 - a0):
                times[a0 + k] = (heard[b0 + k]["s"], heard[b0 + k]["e"]); owner[b0 + k] = a0 + k
        elif tag == "replace":
            t0, t1 = heard[b0]["s"], heard[b1 - 1]["e"]
            for k in range(a1 - a0):
                times[a0 + k] = (t0 + (t1 - t0) * k / (a1 - a0), t0 + (t1 - t0) * (k + 1) / (a1 - a0))
            for k in range(b1 - b0):
                owner[b0 + k] = a0 + min(a1 - a0 - 1, k * (a1 - a0) // (b1 - b0))
    matched = sum(1 for t in times if t is not None)
    end = max(h["e"] for h in heard)
    missing, i = [], 0
    while i < len(sw):                                      # unmatched words share the gap between their neighbours by length
        if times[i] is None:
            j = i
            while j < len(sw) and times[j] is None:
                j += 1
            missing += [w["w"] for w in sw[i:j]]
            t0_ = times[i - 1][1] if i > 0 else 0.05
            t1_ = times[j][0] if j < len(sw) else min(end, t0_ + 0.3 * (j - i))
            ks = [len(w["w"]) + 2 for w in sw[i:j]]; tot, tt = sum(ks), t0_
            for m, kk in zip(range(i, j), ks):
                d = (t1_ - t0_) * kk / tot; times[m] = (tt, tt + d); tt += d
            i = j
        else:
            i += 1
    last = 0.0
    for w, (s, e) in zip(sw, times):
        s = max(s, last); w["s"], w["e"] = round(s, 3), round(min(max(e, s + 0.05), max(end, s + 0.05)), 3); last = s + 0.02
    last_owner, heard_out = 0, []
    for k, h in enumerate(heard):
        o = owner[k] if owner[k] is not None else last_owner
        last_owner = o
        heard_out.append({"id": h["id"], "word": o})
    jsave(bdir(sd, "timing.json"), {"words": sw, "end": round(end, 3), "matched": matched, "of": len(sw), "heard": heard_out})
    print("timing: %d script words, %d matched to Subclip's %d caption words, voice ends at %.2f s, %.0f wpm" % (
        len(sw), matched, len(heard), end, len(sw) / max(0.1, end - sw[0]["s"]) * 60))
    if missing:
        print("not heard in the transcript, timed between neighbours:", " ".join(missing))


# ---------------- plan: cuts + caption chunks (from dark_story.py) ----------------
LEAD = 0.04                       # pictures and captions change this long before the word starts, on the same frame
WEAK = set("a an the of to in into onto on at by for from with about over under and but or so as than his her its their our your my".split())


def cap_text(w):
    return re.sub(r"[.,;:]+(?=\"?$)", "", w.replace("“", '"').replace("”", '"'))


def chunks_of(words):
    """Caption chunks of 1-3 words, cheapest cut per phrase: 2 words best, never end on a weak word (the, his, was...),
    a lone short word or 3 long ones cost extra. Phrases end at punctuation and where the drawing changes."""
    phrases, cur = [], []
    for i, w in enumerate(words):
        cur.append(i)
        nxt = words[i + 1] if i + 1 < len(words) else None
        if nxt is None or re.search(r"[.,!?;:]\"?$", w["w"]) or nxt["shot"] != w["shot"]:
            phrases.append(cur); cur = []

    def cost(ix):
        ws = [cap_text(words[j]["w"]) for j in ix]
        n, chars = len(ws), len(" ".join(ws))
        c = {1: 0.6 if len(ws[0]) >= 6 else 1.6, 2: 0.0, 3: 0.9}[n] + max(0, chars - 15) * 0.8
        if norm(ws[-1]) in WEAK:
            c += 3.0
        return c
    out = []
    for ph in phrases:
        best = [0.0] + [1e9] * len(ph); back = [0] * (len(ph) + 1)
        for j in range(1, len(ph) + 1):
            for k in (1, 2, 3):
                if j - k >= 0 and best[j - k] + cost(ph[j - k:j]) < best[j]:
                    best[j], back[j] = best[j - k] + cost(ph[j - k:j]), j - k
        cuts, j = [], len(ph)
        while j > 0:
            cuts.append(ph[back[j]:j]); j = back[j]
        out += cuts[::-1]
    res = []
    for k, c in enumerate(out):
        s = max(0.0, words[c[0]]["s"] - LEAD)
        e = words[out[k + 1][0]]["s"] - LEAD if k + 1 < len(out) else words[c[-1]]["e"] + 0.35
        if e - words[c[-1]]["e"] > 0.7:
            e = words[c[-1]]["e"] + 0.35
        res.append({"text": " ".join(cap_text(words[j]["w"]) for j in c), "s": round(s, 3), "e": round(e, 3), "words": list(c)})  # Subclip: + word indexes
    return res


FRAMINGS = {"wide": (1.0, 1.08), "mid": (1.35, 1.43), "close": (1.75, 1.86)}
PATTERNS = {1: [["wide"]], 2: [["wide", "close"], ["close", "wide"], ["mid", "close"]],
            3: [["wide", "mid", "close"], ["close", "wide", "mid"], ["wide", "close", "mid"]],
            4: [["wide", "close", "mid", "close"], ["close", "wide", "close", "mid"]]}


def cmd_plan(sd, args):
    st, shots = load(sd)
    tm = jload(bdir(sd, "timing.json"))
    # Subclip: focus points come from story.json, else from prep (route b), else the middle (with a warning)
    fj = jload(bdir(sd, "focus.json")) if os.path.exists(bdir(sd, "focus.json")) else {}
    focus = {s["id"]: s.get("focus") or fj.get(s["id"]) or [[0.5, 0.42], [0.5, 0.55]] for s in shots}
    nofocus = [s["id"] for s in shots if not s.get("focus") and s["id"] not in fj]
    if nofocus:
        print("WARN no focus points, using the middle: " + ", ".join(nofocus))
    words = tm["words"]
    total = round(words[-1]["e"] + st.get("tail", 0.5), 3)           # hold the last picture half a second, no outro
    cut_len = st.get("cut_seconds", 0.75)
    starts = []
    for si in range(len(shots)):
        ws = [w for w in words if w["shot"] == si]
        starts.append(0.0 if si == 0 else ws[0]["s"] - LEAD)
    caps, cuts = chunks_of(words), []
    for si, s in enumerate(shots):
        rng = random.Random("%s-%s" % (st.get("seed", 3), s["id"]))      # one per shot: fixing a shot never reshuffles the others
        t0, t1 = starts[si], (starts[si + 1] if si + 1 < len(shots) else total)
        n = len(s["pattern"]) if s.get("pattern") else max(1, min(4, int(round((t1 - t0) / cut_len))))
        ws = [w["s"] - LEAD for w in words if w["shot"] == si][1:]
        cs = [c["s"] for c in caps if t0 < c["s"] < t1]               # cut where the caption changes when one fits
        bounds = [t0]
        for k in range(1, n):
            want = t0 + k * (t1 - t0) / n
            ok = [t for t in cs if t >= bounds[-1] + 0.42 and t <= t1 - 0.42 and abs(t - want) < 0.3] or                  [t for t in ws if t >= bounds[-1] + 0.42 and t <= t1 - 0.42]
            if ok:
                bounds.append(min(ok, key=lambda t: abs(t - want)))
        bounds.append(t1)
        pat = list(rng.choice(PATTERNS[len(bounds) - 1]))
        if s.get("pattern"):
            pat = (list(s["pattern"]) + pat)[:len(bounds) - 1]
        if si + 1 == len(shots):
            pat[-1] = "close"                                 # the last picture ends tight
        f = focus[s["id"]]
        for k, kind in enumerate(pat):
            z0, z1 = FRAMINGS[kind]
            p = f[0] if kind == "close" or len(f) < 2 else (f[1] if kind == "mid" else f[0])
            if kind == "wide":
                c = [0.5 + (f[0][0] - 0.5) * 0.5, 0.5 + (f[0][1] - 0.5) * 0.5]
            else:
                c = list(p)
            drift = [rng.uniform(-0.03, 0.03), rng.uniform(-0.02, 0.02)]
            if rng.random() < 0.3 and kind != "close":       # some cuts pan instead of pushing in
                z0 = z1 = (z0 + z1) / 2 + 0.06; drift = [rng.choice([-1, 1]) * 0.07, 0]
            cuts.append({"shot": s["id"], "t0": round(bounds[k], 3), "t1": round(bounds[k + 1], 3), "kind": kind,
                         "z": [z0, z1], "c0": [c[0] - drift[0] / 2, c[1] - drift[1] / 2], "c1": [c[0] + drift[0] / 2, c[1] + drift[1] / 2],
                         "drips": rng.random() < st.get("drip_share", 0.6), "seed": rng.randrange(1 << 30),
                         "keep": f[0] if kind != "close" else None})
    line_starts = [next(w["s"] for w in words if w["line"] == li) for li in range(len(st["lines"]))]
    plan = {"slug": st["slug"], "total": total, "fps": FPS, "font": st.get("caption_font", "sans"), "cuts": cuts, "captions": caps, "line_starts": line_starts,
            "voice_end": words[-1]["e"]}
    jsave(bdir(sd, "plan.json"), plan)
    # Subclip: one caption page per chunk, made of Subclip's caption word ids, for arrange_dynamic_caption_pages
    chunk_of = {wi: k for k, c in enumerate(caps) for wi in c["words"]}
    pages, cur, cur_k = [], [], None
    for h in tm.get("heard", []):
        k = chunk_of.get(h["word"], cur_k)
        if cur and k != cur_k:
            pages.append({"wordIds": cur}); cur = []
        cur_k = k
        if h.get("id") is not None:
            cur.append(str(h["id"]))
    if cur:
        pages.append({"wordIds": cur})
    jsave(bdir(sd, "caption_pages.json"), {"pages": pages})
    print("%d drawings -> %d cuts over %.1f s = %.0f cuts/min, %d caption chunks" % (len(shots), len(cuts), total, len(cuts) / total * 60, len(plan["captions"])))


# ---------------- music: a quiet dark bed, made here (from dark_story.py) ----------------
NOTES = {"C": 0, "C#": 1, "D": 2, "D#": 3, "E": 4, "F": 5, "F#": 6, "G": 7, "G#": 8, "A": 9, "A#": 10, "B": 11}


def fft_band(x, lo, hi, sr=SR):
    X = np.fft.rfft(x)
    f = np.fft.rfftfreq(len(x), 1 / sr)
    g = np.ones_like(f)
    if lo:
        g *= 1 / (1 + (lo / np.maximum(f, 1e-3)) ** 4)
    if hi:
        g *= 1 / (1 + (f / hi) ** 4)
    return np.fft.irfft(X * g, len(x)).astype(np.float32)


def _sfx_taps(rng):                                       # three knocks on glass
    out = np.zeros(int(0.75 * SR), np.float32)
    for k in range(3):
        t = np.arange(int(0.16 * SR)) / SR
        tap = (np.sin(2 * np.pi * 2300 * t) + 0.6 * np.sin(2 * np.pi * 3420 * t) + 0.35 * np.sin(2 * np.pi * 5150 * t)) * np.exp(-t * 48)
        tap += fft_band(rng.standard_normal(len(t)).astype(np.float32), 1200, 7000) * np.exp(-t * 260) * 0.8
        i0 = int(k * 0.24 * SR); out[i0:i0 + len(t)] += tap * (1 - 0.15 * k)
    return out


def _sfx_scrape(rng):                                     # nails dragged down glass
    t = np.arange(int(1.3 * SR)) / SR
    x = fft_band(rng.standard_normal(len(t)).astype(np.float32), 900, 3800) * (0.55 + 0.45 * np.sin(2 * np.pi * 21 * t + 3 * np.sin(2 * np.pi * 2 * t)))
    x += 0.25 * np.sin(2 * np.pi * (1900 - 380 * t) * t) * (0.5 + 0.5 * np.sin(2 * np.pi * 7 * t))
    return x * np.sin(np.pi * t / t[-1]) ** 0.6


def _sfx_whoosh(rng):
    t = np.arange(int(0.65 * SR)) / SR
    return fft_band(rng.standard_normal(len(t)).astype(np.float32), 180, 2400) * np.sin(np.pi * t / t[-1]) ** 2


def _sfx_thud(rng):
    t = np.arange(int(0.6 * SR)) / SR
    return np.sin(2 * np.pi * (72 - 30 * t) * t) * np.exp(-t * 9) + fft_band(rng.standard_normal(len(t)).astype(np.float32), 60, 700) * np.exp(-t * 28) * 0.6


SFX = {"taps": _sfx_taps, "scrape": _sfx_scrape, "whoosh": _sfx_whoosh, "thud": _sfx_thud}


def cmd_music(sd, args):
    need_numpy("music")
    st, _ = load(sd)
    plan = jload(bdir(sd, "plan.json"))
    m = st.get("music", {})
    rng = np.random.default_rng(m.get("seed", 7))
    total = plan["total"]; n = int(total * SR); t = np.arange(n) / SR
    root = 440 * 2 ** ((NOTES[m.get("key", "D")] - 9) / 12 - 3)          # octave 2
    L, R = np.zeros(n, np.float32), np.zeros(n, np.float32)
    # drone: root + fifth, a few harmonics, slowly breathing
    for mul, amp in ((1, 1.0), (1.5, 0.45), (2, 0.3)):
        for det, side in ((-0.12, 0), (0.12, 1)):
            ph = rng.uniform(0, 6.28)
            w = sum(np.sin(2 * np.pi * root * mul * h * t + ph + det * t) / h ** 1.6 for h in (1, 2, 3, 4))
            (L if side == 0 else R)[:] += (amp * w * (0.75 + 0.25 * np.sin(2 * np.pi * t / 9.0 + ph))).astype(np.float32)
    # pad: i - VI - iv - V in minor, 8 s each, soft sines an octave up
    prog = [(0, 3, 7), (-4, 0, 3), (5, 8, 12), (7, 11, 14)]
    seg = 8.0
    for k in range(int(total // seg) + 1):
        env = np.clip(np.minimum((t - k * seg + 1.5) / 3.0, (k * seg + seg + 1.5 - t) / 3.0), 0, 1) ** 2
        for semi in prog[k % 4]:
            f = root * 2 * 2 ** (semi / 12)
            L += (0.16 * env * np.sin(2 * np.pi * f * 0.998 * t)).astype(np.float32)
            R += (0.16 * env * np.sin(2 * np.pi * f * 1.002 * t + 1.0)).astype(np.float32)
    # eerie high tone with vibrato, fading in and out
    hi_env = np.clip(np.sin(2 * np.pi * t / 23.0 - 1.2), 0, 1) ** 3
    hi = 0.05 * hi_env * np.sin(2 * np.pi * root * 8 * t + 4 * np.sin(2 * np.pi * 5.2 * t) / 5.2)
    L += hi.astype(np.float32); R += (hi * 0.8).astype(np.float32)
    bed = fft_band(L, 40, 1800), fft_band(R, 40, 1800)
    # heartbeat pulse in the second half, rising
    ls = plan["line_starts"]
    p0 = ls[min(len(ls) - 1, m.get("pulse_from_line", len(ls) // 2) - 1)]
    pulse = np.zeros(n, np.float32)
    bpm, tt = 66.0, p0
    while tt < plan["voice_end"]:
        for off, a in ((0, 1.0), (0.24, 0.6)):
            i0 = int((tt + off) * SR); k = np.arange(min(int(0.35 * SR), n - i0)) / SR
            if i0 < n:
                pulse[i0:i0 + len(k)] += a * (np.sin(2 * np.pi * (78 - 30 * k) * k) + 0.4 * np.sin(2 * np.pi * (156 - 60 * k) * k)) * np.exp(-k * 14)
        tt += 60 / bpm; bpm = min(84, bpm + 0.35)
    ramp = np.clip((t - p0) / max(1.0, plan["voice_end"] - p0), 0, 1)
    pulse *= 0.55 + 0.45 * ramp
    # low hits on the turns
    hits = np.zeros(n, np.float32)
    for li in m.get("hits", []):
        if 1 <= li <= len(ls):
            i0 = int(max(0, ls[li - 1] - 0.03) * SR); k = np.arange(min(int(2.6 * SR), n - i0)) / SR
            boom = (np.sin(2 * np.pi * (42 + 60 * np.exp(-k * 5)) * k) + 0.5 * np.sin(2 * np.pi * (84 + 120 * np.exp(-k * 5)) * k)) * np.exp(-k * 1.9)
            noise = fft_band(rng.standard_normal(len(k)).astype(np.float32), 80, 1400) * np.exp(-k * 6) * 0.6
            hits[i0:i0 + len(k)] += (boom + noise).astype(np.float32)
    # sound effects on words ("sfx": [{"word": "taps,", "type": "taps"}, ...]): their own stem, mixed in mix_audio
    sfx = np.zeros(n, np.float32)
    words = jload(bdir(sd, "timing.json"))["words"]
    for fx in m.get("sfx", []):
        w = next((w for w in words if norm(w["w"]) == norm(fx["word"])), None)
        if not w or fx.get("type") not in SFX:
            print("sfx skipped: %s (no such word in the script, or type not one of %s)" % (fx, ", ".join(SFX)))
            continue
        snd = SFX[fx["type"]](rng); i0 = int(max(0, w["s"] + fx.get("offset", 0)) * SR)
        sfx[i0:i0 + len(snd)] += snd[:max(0, n - i0)]
    write_wav(bdir(sd, "sfx.wav"), sfx * 0.5 / max(np.abs(sfx).max(), 1e-6), SR)
    # a breath at the end, after the last word
    breath = np.zeros(n, np.float32)
    be = plan["voice_end"] + 0.25
    for k, (dur, lo, hi_f, a) in enumerate(((0.9, 500, 2600, 0.9), (1.05, 300, 1800, 0.75))):
        i0 = int((be + k * 0.95) * SR); ln = min(int(dur * SR), n - i0)
        if ln > 0:
            kk = np.arange(ln) / ln
            breath[i0:i0 + ln] += a * fft_band(rng.standard_normal(ln).astype(np.float32), lo, hi_f) * np.sin(np.pi * kk) ** 2
    # mix, a little room, fade the bed out under the last line
    fade = np.clip((plan["voice_end"] + 0.1 - t) / 2.5, 0, 1) ** 1.5
    out = np.stack([bed[0] / max(np.abs(bed[0]).max(), 1e-6) * 0.5 * fade + pulse * 0.42,
                    bed[1] / max(np.abs(bed[1]).max(), 1e-6) * 0.5 * fade + pulse * 0.42], 1)
    ir_n = int(2.2 * SR); ir = rng.standard_normal((ir_n, 2)).astype(np.float32) * np.exp(-np.arange(ir_n) / SR * 3.2)[:, None]
    ir[:, 0] = fft_band(ir[:, 0], 0, 5000); ir[:, 1] = fft_band(ir[:, 1], 0, 5000)
    size = 1 << int(np.ceil(np.log2(n + ir_n)))
    wet = np.stack([np.fft.irfft(np.fft.rfft(out[:, c], size) * np.fft.rfft(ir[:, c], size), size)[:n] for c in (0, 1)], 1)
    wet *= np.abs(out).max() / max(np.abs(wet).max(), 1e-6)
    mix = out * 0.8 + wet * 0.35
    mix *= 0.5 / np.abs(mix).max()
    write_wav(bdir(sd, "music.wav"), mix, SR)
    # the hits get a tail of the same room; hits and breath are mixed against the voice on their own (mix_audio)
    hw = np.fft.irfft(np.fft.rfft(hits, size) * np.fft.rfft(ir[:, 0], size), size)[:n]
    hits = hits + 0.25 * hw * np.abs(hits).max() / max(np.abs(hw).max(), 1e-6)
    write_wav(bdir(sd, "hits.wav"), hits * 0.5 / max(np.abs(hits).max(), 1e-6), SR)
    if m.get("outro_breath"):                               # off by default: the reference has no outro
        write_wav(bdir(sd, "breath.wav"), breath * 0.5 / max(np.abs(breath).max(), 1e-6), SR)
    elif os.path.exists(bdir(sd, "breath.wav")):
        os.remove(bdir(sd, "breath.wav"))
    print("music bed %.1f s, %d hits%s" % (total, len(m.get("hits", [])), ", a breath at %.1f s" % be if m.get("outro_breath") else ""))


# ---------------- layer: the picture as a Subclip HyperFrames layer (added for Subclip) ----------------
# It replaces dark_story.py's render step (Pillow crops of the drawings, the goo drips, ffmpeg). The same cut plan is
# played in the layer: each cut shows its drawing at the planned framing and drift (rect_for below is the original's),
# and the grey goo drips are drawn as SVG from each cut's seed. Captions are not drawn: they are Subclip captions.
GSAP = "https://cdn.jsdelivr.net/npm/gsap@3.15.0/dist/gsap.min.js"

DRIVER = r"""
(function () {
  "use strict";
  const P = window.PLAN, T0 = %(t0).3f, DUR = %(dur).3f, ID = %(id)s, W = %(w)d, H = %(h)d;
  const art = document.getElementById("art"), drips = document.getElementById("drips"), parser = new DOMParser();
  const NS = "http://www.w3.org/2000/svg";
  const clamp = (x, a, b) => Math.max(a, Math.min(b, x));
  function rnd(seed) { let s = (seed >>> 0) || 1; return () => { s = (s + 0x6D2B79F5) >>> 0; let q = Math.imul(s ^ (s >>> 15), 1 | s);
    q = (q + Math.imul(q ^ (q >>> 7), 61 | q)) ^ q; return ((q ^ (q >>> 14)) >>> 0) / 4294967296; }; }
  function rectFor(iw, ih, aspect, zoom, c, keep) {             // dark_story.py's rect_for
    const bw = iw / ih > aspect ? ih * aspect : iw, bh = iw / ih > aspect ? ih : iw / aspect;
    const w = bw / zoom, h = bh / zoom;
    let x0 = c[0] * iw - w / 2, y0 = c[1] * ih - h / 2;
    if (keep) { const kx = keep[0] * iw, ky = keep[1] * ih;
      y0 = Math.max(Math.min(y0, ky - 0.14 * h), ky - 0.86 * h); x0 = Math.max(Math.min(x0, kx - 0.12 * w), kx - 0.88 * w); }
    x0 = Math.min(Math.max(x0, 0), iw - w); y0 = Math.min(Math.max(y0, 0), ih - h);
    return [x0, y0, w, h];
  }
  function dripsSvg(seed) {                                     // after dark_story.py's drips_tile, drawn as SVG
    const r = rnd(seed), u = (a, b) => a + (b - a) * r(), ri = (a, b) => a + Math.floor(r() * (b - a + 1));
    const base = u(0.008, 0.024) * H, ph = [u(0, 6.28), u(0, 6.28)], shapes = [], shine = [];
    const pts = ["0,-5"];
    for (let x = 0; x <= W + 8; x += 8) pts.push(x + "," + (base + 0.006 * H * (Math.sin(x / W * 9 + ph[0]) + 0.6 * Math.sin(x / W * 23 + ph[1]))).toFixed(1));
    pts.push(W + ",-5");
    shapes.push('<polygon points="' + pts.join(" ") + '"/>');
    for (let k = ri(2, 4); k > 0; k--) {                         // short stubs along the band
      const x = u(0, W), rr = u(0.018, 0.03) * W, ln = Math.max(base + u(0.012, 0.03) * H, 2.2 * rr);
      shapes.push('<circle cx="' + x.toFixed(1) + '" cy="' + (ln - rr).toFixed(1) + '" r="' + rr.toFixed(1) + '"/><rect x="' + (x - rr).toFixed(1) + '" y="0" width="' + (2 * rr).toFixed(1) + '" height="' + (ln - rr).toFixed(1) + '"/>');
    }
    const nd = ri(2, 4);
    for (let k = 0; k < nd; k++) {                               // the long drips, each with a bulb and a light streak
      const x = (k + u(0.15, 0.85)) / nd * W, dw = u(0.04, 0.07) * W, ln = u(0.045, 0.15) * H, neck = u(0.1, 0.3), wob = u(0, 6.28);
      const L = [], R = [], dx = [];
      for (let i = 0; i < 24; i++) { const y = ln * i / 23, hw = dw / 2 * (1 - neck * Math.sin(Math.PI * y / ln) + 0.08 * Math.sin(y / ln * 7 + wob));
        const o = 0.012 * W * Math.sin(y / ln * 3 + wob); dx.push(o); L.push((x + o - hw).toFixed(1) + "," + y.toFixed(1)); R.unshift((x + o + hw).toFixed(1) + "," + y.toFixed(1)); }
      const rr = dw * u(0.55, 0.68), bx = x + dx[23];
      shapes.push('<polygon points="' + L.concat(R).join(" ") + '"/><ellipse cx="' + bx.toFixed(1) + '" cy="' + (ln - 0.4 * rr).toFixed(1) + '" rx="' + rr.toFixed(1) + '" ry="' + rr.toFixed(1) + '"/>');
      shine.push('<line x1="' + (x - dw * 0.2 + dx[6]).toFixed(1) + '" y1="' + (ln * 0.22).toFixed(1) + '" x2="' + (x - dw * 0.2 + dx[16]).toFixed(1) + '" y2="' + (ln * 0.66).toFixed(1) + '"/>');
    }
    const grey = ri(78, 104), all = shapes.join("");
    return '<svg xmlns="' + NS + '"><g fill="#0c0c0c" stroke="#0c0c0c" stroke-width="7" stroke-linejoin="round">' + all + '</g>' +
      '<g fill="rgb(' + grey + "," + grey + "," + grey + ')">' + all + '</g>' +
      '<g stroke="rgb(' + (grey + 55) + "," + (grey + 55) + "," + (grey + 55) + ')" stroke-width="3" stroke-linecap="round">' + shine.join("") + "</g></svg>";
  }
  function put(target, svgText) {
    const doc = parser.parseFromString(svgText, "image/svg+xml");
    target.replaceChildren(...Array.from(doc.documentElement.childNodes, (n) => document.importNode(n, true)));
  }
  let shownShot = null, shownDrips = -1;
  function draw(time) {
    const t = Math.min(P.total, T0 + Math.max(0, time));
    let ci = 0;
    while (ci + 1 < P.cuts.length && P.cuts[ci + 1].t0 <= t) ci++;
    const c = P.cuts[ci];
    let u = clamp((t - c.t0) / Math.max(1e-3, c.t1 - c.t0), 0, 1);
    u = u * u * (3 - 2 * u) * 0.35 + u * 0.65;
    const z = c.z[0] + (c.z[1] - c.z[0]) * u, cc = [c.c0[0] + (c.c1[0] - c.c0[0]) * u, c.c0[1] + (c.c1[1] - c.c0[1]) * u];
    const sz = (P.sizes && P.sizes[c.shot]) || [1024, 1536];
    let el;
    if (P.images) {
      if (shownShot !== c.shot) for (const im of document.querySelectorAll("#root img.art")) im.style.opacity = im.dataset.shot === c.shot ? "1" : "0";
      el = document.querySelector('#root img.art[data-shot="' + c.shot + '"]');
    } else {
      if (shownShot !== c.shot) put(art, '<svg xmlns="' + NS + '">' + (typeof SCENES[c.shot] === "function" ? SCENES[c.shot]() : "") + "</svg>");
      el = art;
    }
    shownShot = c.shot;
    const rc = rectFor(sz[0], sz[1], W / H, z, cc, c.keep), k = W / rc[2];
    if (el) el.style.transform = "translate(" + (-rc[0] * k).toFixed(2) + "px," + (-rc[1] * k).toFixed(2) + "px) scale(" + k.toFixed(4) + ")";
    if (c.drips && shownDrips !== ci) put(drips, dripsSvg(c.seed));
    drips.style.opacity = c.drips ? "1" : "0";
    shownDrips = c.drips ? ci : -1;
  }
  const onSeek = (e) => draw(e.detail.time);
  window.addEventListener("hf-seek", onSeek);
  const clock = { time: 0 }, tl = gsap.timeline({ paused: true });
  tl.to(clock, { time: DUR, duration: DUR, ease: "none", onUpdate: () => draw(clock.time) });
  window.__timelines = window.__timelines || {};
  window.__timelines[ID] = tl;
  draw(0);
  window.addEventListener("pagehide", () => { window.removeEventListener("hf-seek", onSeek); tl.kill(); });
})();
"""

PAGE = """<!doctype html>
<html lang="en"><head><meta charset="utf-8"><title>%(id)s</title>
<script src="%(gsap)s"></script>
<style>
html, body { margin: 0; padding: 0; width: 100%%; height: 100%%; overflow: hidden; background: #000; }
#root { position: relative; width: %(w)dpx; height: %(h)dpx; overflow: hidden; background: #4d4d4d; }
#art, #root img.art { position: absolute; left: 0; top: 0; transform-origin: 0 0; display: block; }
#drips { position: absolute; left: 0; top: 0; pointer-events: none; }
</style></head>
<body>
<div id="root" data-composition-id="%(id)s" data-start="0" data-duration="%(dur).3f" data-width="%(w)d" data-height="%(h)d" data-fps="30">
%(art)s
<svg id="drips" xmlns="http://www.w3.org/2000/svg" width="%(w)d" height="%(dh)d" viewBox="0 0 %(w)d %(dh)d"></svg>
</div>
<script>window.PLAN = %(plan)s;</script>
%(scripts)s
<script>%(driver)s</script>
</body></html>
"""

CHECK_RAW = r"\b(?:parent|top|opener)\s*[.[]|\b(?:electron|require|process)\b"
CHECK_CODE = [(r"\.(innerHTML|outerHTML)\s*=(?!=)", "assignment to innerHTML/outerHTML"),
              (r"(?<![A-Za-z0-9_$])(token|secret|password|passwd|cookie|session_id|credentials?)(?![A-Za-z0-9_$])", "a credential-shaped name"),
              (r"\b(location|history|navigator|localStorage|sessionStorage|globalThis)\s*\.|\b(setTimeout|setInterval|requestAnimationFrame|eval|fetch)\s*\(|\b(Date\.now|performance\.now|Math\.random)\b", "a refused or non-deterministic API")]


def strip_comments(text):
    text = re.sub(r"/\*.*?\*/", lambda m: re.sub(r"[^\n]", " ", m.group(0)), text, flags=re.S)
    return re.sub(r"(^|[\s;{}(),])//[^\n]*", lambda m: m.group(1), text, flags=re.M)


def layer_checks(label, text):
    for m in re.finditer(CHECK_RAW, text, flags=re.I):
        print("CHECK %s line %d: %r, even in a comment, reads as host access to Subclip's validator; reword it" % (label, text.count("\n", 0, m.start()) + 1, m.group(0)))
    code = strip_comments(text)
    for pat, what in CHECK_CODE:
        for m in re.finditer(pat, code):
            print("CHECK %s line %d: %s (%r); Subclip's validator may refuse it" % (label, code.count("\n", 0, m.start()) + 1, what, m.group(0)))


def arg(args, name, default=None):
    return args[args.index(name) + 1] if name in args else default


def write_layer(sd, args, plan, name, t0, dur):
    st, shots = load(sd)
    w, h = [int(v) for v in arg(args, "--size", "1080x1920").lower().split("x")]
    used = sorted({c["shot"] for c in plan["cuts"] if c["t1"] > t0 and c["t0"] < t0 + dur})
    sizes, images = {}, None
    sp = bdir(sd, "img", "sizes.json")
    if os.path.exists(sp):
        sizes = jload(sp)
    if arg(args, "--images"):                               # route (b): project media URLs from list_editor_assets
        allimg = jload(arg(args, "--images"))
        miss = [s for s in used if s not in allimg]
        if miss:
            sys.exit("no image URL for: " + ", ".join(miss))
        bad = [s for s in used if not re.fullmatch(r"subclip-media://asset/[0-9a-fA-F-]{36}", str(allimg[s]))]
        if bad:
            print("WARN these are not subclip-media://asset/<id> URLs from list_editor_assets:", ", ".join(bad))
        images = {s: allimg[s] for s in used}
        art = "\n".join('<img class="art" data-shot="%s" src="%s" width="%d" height="%d" style="opacity:0" alt="">' % (
            s, images[s], (sizes.get(s) or [1024, 1536])[0], (sizes.get(s) or [1024, 1536])[1]) for s in used)
        scripts = ""
    else:                                                   # route (a): the creator's kit and this story's scenes
        art = '<svg id="art" xmlns="http://www.w3.org/2000/svg" width="1024" height="1536" viewBox="0 0 1024 1536"></svg>'
        kit, scenes = open(KIT, encoding="utf-8").read(), open(os.path.join(sd, "scenes.js"), encoding="utf-8").read()
        layer_checks("sketch.js", kit); layer_checks("scenes.js", scenes)
        missing = [s for s in used if not re.search(r"\b%s\s*:" % re.escape(s), scenes)]
        if missing:
            print("WARN not drawn in scenes.js yet:", ", ".join(missing))
        scripts = "<script>\n%s\n</script>\n<script>\n%s\n</script>" % (kit, scenes)
    lp = {"total": plan["total"], "cuts": [c for c in plan["cuts"] if c["t1"] > t0 and c["t0"] < t0 + dur], "sizes": sizes, "images": bool(images)}
    name = re.sub(r"[^a-z0-9-]+", "-", name.lower()).strip("-")
    html = PAGE % {"id": name, "gsap": GSAP, "w": w, "h": h, "dh": int(h * 0.24), "dur": dur, "art": art, "scripts": scripts,
                   "plan": json.dumps(lp, separators=(",", ":")), "driver": DRIVER % {"t0": t0, "dur": dur, "id": json.dumps(name), "w": w, "h": h}}
    out = bdir(sd, "layers", name + ".html")
    os.makedirs(os.path.dirname(out), exist_ok=True)
    open(out, "w", encoding="utf-8").write(html)
    print("wrote %s: %.2f to %.2f s, %d cuts of %d drawings, %dx%d, %d KB" % (out, t0, t0 + dur, len(lp["cuts"]), len(used), w, h, len(html.encode()) // 1024))
    print("on the Subclip timeline: startTime %.3f, duration %.3f, x 0, y 0, width 100, height 100 (a full-frame scene)" % (t0, dur))


def cmd_layer(sd, args):
    plan = jload(bdir(sd, "plan.json"))
    t0 = float(arg(args, "--from", 0)); t1 = min(float(arg(args, "--to", plan["total"])), plan["total"])
    if t1 - t0 < 0.5:
        sys.exit("the layer must cover at least 0.5 s")
    write_layer(sd, args, plan, arg(args, "--name") or "dark-story-%g-%g" % (t0, t1), t0, t1 - t0)


def cmd_board(sd, args):
    """Every drawing for one second, wide, to look at with a contact sheet before the voice is made."""
    st, shots = load(sd)
    cuts = []
    for k, s in enumerate(shots):
        f = s.get("focus") or [[0.5, 0.45]]
        c = [0.5 + (f[0][0] - 0.5) * 0.5, 0.5 + (f[0][1] - 0.5) * 0.5]
        cuts.append({"shot": s["id"], "t0": float(k), "t1": float(k + 1), "kind": "wide", "z": [1.0, 1.0], "c0": c, "c1": c,
                     "drips": False, "seed": k, "keep": None})
    write_layer(sd, args, {"total": float(len(shots)), "cuts": cuts}, arg(args, "--name") or "drawing-board", 0.0, float(len(shots)))


CMDS = {"new": "cmd_new", "check_script": "cmd_check_script", "prompts": "cmd_prompts", "prep": "cmd_prep", "timing": "cmd_timing",
        "plan": "cmd_plan", "music": "cmd_music", "layer": "cmd_layer", "board": "cmd_board"}


def main():
    if len(sys.argv) < 3 or sys.argv[1] not in CMDS:
        sys.exit(__doc__)
    globals()[CMDS[sys.argv[1]]](os.path.abspath(sys.argv[2]), sys.argv[3:])


if __name__ == "__main__":
    main()
