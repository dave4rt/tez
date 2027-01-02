"""Retention lab: storyboard check, three hooks and the whole film before ten viewers, the real numbers after publishing. When and why: reference/RETENSI.md
  python3 tools/retensi.py papan [papan.json] [words.json]                   checks the storyboard next to the spoken words -> out/uji/papan.txt ("papan baru" writes an empty one)
  python3 tools/retensi.py hook A=a.mp4 B=folder_with_stills C=c.mp4         first 3 seconds of three hooks, mixed with the user's films with real numbers -> tasks of ten viewers; goal 75 % stayed (TARGET), only then the full film is built
  python3 tools/retensi.py film X=draft.mp4:words.json [Y=...]               the whole film against the user's film with real numbers -> tasks of ten viewers
  python3 tools/retensi.py setel                                             tests the viewers themselves: only films with real numbers, is the simulation close to YouTube?
  python3 tools/retensi.py ujung [words.json]                                where the hook ends: the first full stop of the narration (user's rule), never a second
  python3 tools/retensi.py film LAMA=draft.mp4 BARU=revisi.mp4               the small render of the revision against the draft, same ten viewers; hitung then says whether the effect is clear (putusan_revisi.json)
  python3 tools/retensi.py hitung                                            counts the ten answers, says LULUS or ULANG -> out/uji/hasil_hook.txt / hasil_film.txt
  python3 tools/retensi.py ukur film.mp4 [words.json]                        dull seconds, looks, hard cuts. Also for any short with good numbers, to learn its rhythm
  python3 tools/retensi.py kamera film.mp4                                   how the lens moves: flights and rests, next to six strong shorts (needs opencv-python-headless)
  python3 tools/retensi.py sketsa spec.json                                  drafts of another order of pictures from a film that exists -> out/uji/NAME.mp4 + .json
  python3 tools/retensi.py naskah "..."                                      ONLY for a script the user asked Claude to write
  python3 tools/retensi.py catat NAME seconds stayed% watched% views likes   real numbers from YouTube Studio -> data/angka.csv, target check
"""
import csv, glob, json, os, re, subprocess, sys, numpy as np
from collections import Counter, defaultdict
from PIL import Image, ImageDraw, ImageFont
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from loud import rd, SR
OUT = "out/uji"; WPS = 2.95; TARGET = 75; GOAL = (85, 115)   # words per second of the user's voice without dead air; the user's own best numbers: stayed %, watched %
FONT = next((p for p in ("/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf", "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf") if os.path.exists(p)), None)
font = lambda n: ImageFont.truetype(FONT, n) if FONT else ImageFont.load_default()
def frames(p, w, h, fps=None, flags="area"):
    vf = (f"fps={fps}," if fps else "") + f"scale={w}:{h}:flags={flags},format=rgb24"
    r = subprocess.run(["ffmpeg", "-v", "error", "-i", p, "-vf", vf, "-f", "rawvideo", "-"], capture_output=True, check=True).stdout
    return np.frombuffer(r, np.uint8).reshape(-1, h, w, 3)
def phrases(W, n=3):   # as in kit.ts
    out, c = [], []
    for i, q in enumerate(W):
        c.append(q)
        if len(c) >= n or re.search(r"[.,!?:]$", q["w"]) or i + 1 == len(W) or W[i + 1]["s"] - q["e"] > .25: out.append([c[0]["s"], c[-1]["e"], re.sub(r"[.,!?:]+$", "", " ".join(x["w"] for x in c)).lower()]); c = []
    for a, b in zip(out, out[1:]): a[1] = b[0]
    return out
def spread(text):   # word times of a script nobody has spoken yet
    w = text.split(); n = np.array([len(x) + 2 + 2 * bool(re.search(r"[.,!?:]$", x)) for x in w], float); t = np.r_[0, np.cumsum(n)] / n.sum() * len(w) / WPS
    return [{"w": x, "s": round(float(a), 2), "e": round(float(b), 2)} for x, a, b in zip(w, t, t[1:])]
def naskah(text):   # a script the user asked for: seconds in his own pace, what is too long (tools/durasi.py)
    import io; from durasi import hitung as lama; old, sys.stdin = sys.stdin, io.StringIO(text); lama("-"); sys.stdin = old
def ukur(p, words=None):
    x = frames(p, 36, 64, 10).astype(float); n = len(x); L = x.reshape(n, -1); q = (x // 32).astype(int); k = q[..., 0] * 64 + q[..., 1] * 8 + q[..., 2]
    H = np.stack([np.bincount(a.ravel(), minlength=512) for a in k]) / k[0].size; same = lambda i, j: 1 - .5 * np.abs(H[i] - H[j]).sum()   # share of equal colours
    step = np.array([np.abs(L[i] - L[max(i - 5, 0)]).mean() for i in range(n)]); print(f"{os.path.basename(p)}: {n/10:.1f} s" + ("  over 25 s: every second must earn its place" if n > 250 else "  under 18 s: little watch time" if n < 180 else ""))
    dull = [i for i in range(10, n) if step[i] < 24 and same(i, i - 10) > .55]; runs = []
    for i in dull:
        if runs and i - runs[-1][1] <= 3: runs[-1][1] = i
        else: runs.append([i, i])
    print("  dull (little changes, same view):", ", ".join(f"{(a-5)/10:.1f}-{b/10:.1f} s" for a, b in runs if b - a >= 2) or "none")
    cuts = [i for i in range(2, n) if np.abs(L[i] - L[i - 1]).mean() > 38 and same(i, i - 1) < .5]; cuts = [i for k, i in enumerate(cuts) if not k or i - cuts[k - 1] > 2]; print(f"  hard changes of picture: {len(cuts)}, one every {n / 10 / (len(cuts) + 1):.1f} s")
    keep = []; stay = []
    for i in range(0, n, 5):   # the place: colours close to one seen before
        s = [max(same(i, j) for j in g) for g in keep]
        if s and max(s) > .52: g = int(np.argmax(s)); keep[g].append(i)
        else: keep.append([i]); g = len(keep) - 1
        stay.append(g)
    c = Counter(stay); print(f"  looks: {len(keep)} different ones, the most frequent fills {100*c.most_common(1)[0][1]/len(stay):.0f} % of the film (goal under 40 %), first new look at {next((i*.5 for i, g in enumerate(stay) if g), 0):.1f} s")
    if words: W = json.load(open(words)); print(f"  voice: {len(W)} words, {len(W)/(n/10):.2f} per s, first sentence ends at {next((w['e'] for w in W if re.search(r'[.!?]$', w['w'])), W[-1]['e']):.1f} s: " + " ".join(w["w"] for w in W[:next((i for i, w in enumerate(W) if re.search(r'[.!?]$', w['w'])), 0) + 1]))
def quiet(v, t, w=.09):   # the quietest 8 ms near t: a cut nobody hears
    a = max(int((t - w) * SR), 0); e = np.convolve(v[a:int((t + w) * SR)] ** 2, np.ones(384) / 384, "valid"); return a + int(e.argmin()) + 192
def sketsa(spec):
    s = json.load(open(spec)); os.makedirs(OUT, exist_ok=True); pic = frames(s["video"], 540, 960, flags="neighbor"); W0 = json.load(open(s["words"])); v = rd(s["voice"]); fx = rd(s["sfx"], ch=2) if s.get("sfx") else None; f46 = font(23)
    for name, d in s["drafts"].items():
        idx = np.concatenate([np.linspace(a, b, c, endpoint=False).astype(int) if c else np.arange(a, b) for a, b, c in [(*q, None)[:3] for q in d["picture"]]]); track = None
        if d.get("cut"):   # [[first word, last word], ...] of the recording
            W, parts, at = [], [], 0
            for a, b in d["cut"]:
                i = quiet(v, W0[a]["s"] - .02) if a else 0; j = quiet(v, W0[b + 1]["s"] - .02) if b + 1 < len(W0) else len(v); p = v[i:j].copy(); p[:96] *= np.linspace(0, 1, 96); p[-96:] *= np.linspace(1, 0, 96)
                W += [{"w": w["w"], "s": round(max(w["s"] - i / SR, 0) + at / SR, 2), "e": round(min(w["e"], j / SR) - i / SR + at / SR, 2)} for w in W0[a:b + 1]]; parts.append(p); at += len(p)
            for k, w in d.get("write", {}).items(): W[int(k)]["w"] = w
            track = np.concatenate(parts); T = len(track) / SR
        else: W = spread(d["text"]); T = W[-1]["e"]
        N = round(T * 30); print(f"{name}: {T:.2f} s, {len(W)} words, voice {N} frames, picture {len(idx)} frames" + ("" if abs(N - len(idx)) < 3 else "  <- give the picture the same length")); idx = np.r_[idx, np.repeat(idx[-1:], max(N - len(idx), 0))][:N]
        json.dump(W, open(f"{OUT}/{name}.json", "w"), ensure_ascii=False); cap = phrases(W); snd = []
        if track is not None:
            o = np.repeat(track[:, None], 2, 1)[:N * 1600]
            if fx is not None: g = np.r_[0, np.where(np.diff(idx) != 1)[0] + 1, N]; m = np.concatenate([np.pad(fx[idx[a] * 1600:(idx[a] + b - a) * 1600], ((0, max(0, (b - a) * 1600 - max(0, len(fx) - idx[a] * 1600))), (0, 0)))[:(b - a) * 1600] for a, b in zip(g, g[1:])]); o = np.pad(o, ((0, len(m) - len(o)), (0, 0))) * .8 + m * float(s.get("sfx_gain", .5)); o /= max(1, np.abs(o).max())
            open(f"{OUT}/{name}.f32", "wb").write(o.astype("<f4").tobytes()); snd = ["-f", "f32le", "-ar", str(SR), "-ac", "2", "-i", f"{OUT}/{name}.f32", "-c:a", "aac", "-b:a", "192k", "-shortest"]
        ff = subprocess.Popen(["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", "540x960", "-r", "30", "-i", "-", *snd, "-vf", "scale=1080:1920:flags=neighbor", "-c:v", "libx264", "-crf", "20", "-preset", "veryfast", "-pix_fmt", "yuv420p", f"{OUT}/{name}.mp4"], stdin=subprocess.PIPE)
        for n, i in enumerate(idx):
            im = Image.fromarray(pic[min(i, len(pic) - 1)]); t = n / 30; c = next((q[2] for q in cap if q[0] <= t < q[1]), None)
            if c: ImageDraw.Draw(im).text((270, 656), c, font=f46, fill="#fff22e", stroke_width=2, stroke_fill="#000", anchor="mm")
            ff.stdin.write(im.tobytes())
        ff.stdin.close(); ff.wait()
VIEWERS = ["22, on the bus, scrolls fast, sound OFF, reads only big things", "16, gamer, bored after two seconds, loves chaos and jokes", "34, has two cats, sound on", "45, watches in bed, tired, swipes everything that sounds like school", "28, prefers real footage of animals and finds animation a little cheap", "19, student, likes odd facts, but has seen a hundred fact videos and hates slow openings", "31, mother with a child next to her on the sofa", "52, small screen, bad eyes, needs to see at once what is going on", "25, sceptic: swipes as soon as something sounds exaggerated or made up", "38, lunch break, sound low, stays only when he wants to know how it ends"]
WHO = """You are ONE real person holding a phone, not an assistant and not a critic: {who}. You scroll YouTube Shorts in {feed}. A better clip is always one thumb away and you owe nobody politeness.
Read ONLY the files named here, nothing else. Working folder: {cwd}
"""
HOOK = """You are ONE real person holding a phone, not an assistant and not a critic: {who}. You know people like you well, because you are one of them.
Read ONLY the files named here, nothing else. Working folder: {cwd}
You get the first three seconds of {n} clips in this order: {order}. They come on DIFFERENT days: judge each as if you had never seen the others, also when two look alike. You speak the language of every clip fluently, the language is never a reason to leave.
Do not judge how good a clip is. Say what HAPPENS with 100 people like you who meet it by chance in the YouTube Shorts feed. Nobody asked for their opinion and nobody watches them. This is how the feed works:
- The clip starts by itself. Many thumbs are already on the way to the next one and go from habit, before anybody has understood anything. It takes a strong picture to stop them, also with a good clip.
- Who is held by the first picture stays only if he understands at once what is going on and wants to know what comes next.
Read together (parallel calls in ONE message) for every clip NAME_h.jpg (the second stands above each frame) and NAME.txt (what the voice says): {files}. Imagine it running at full speed. With sound off you only have the captions.
Then write {out} with exactly this JSON and answer with one word, "done":
{{"viewer": {i}, "best": "the name that holds most of them", "clips": {{"NAME": {{"what": "who does what, in at most 8 words, or: cannot tell", "swiped": how many of the 100 are gone within the first 3 seconds, "why_go": "only what makes these people go, short, name the thing on the screen", "why_stay": "only what holds the others and what they want to see next, short", "odd": "a person, animal or thing that does not belong in that place and makes you think 'what is that doing here?' (a rubber duck in a bathtub belongs there), or null"}}}}}}
The clips differ: let your numbers differ where the clips do, also by a lot. Write why_go, why_stay and odd in plain, simple {lang}."""
MARKS = [.25, .5, .75, 1, 1.5, 2, 3]   # parts of the film at which the crowd is counted; over 1 = it runs again
FILM = """You are ONE real person holding a phone, not an assistant and not a critic: {who}. You know people like you well, because you are one of them.
Read ONLY the files named here, nothing else. Working folder: {cwd}
You get {n} clips in this order: {order}. They come on DIFFERENT days: judge each as if you had never seen the others. You speak the language of every clip fluently, the language is never a reason to leave.
Do not judge how good a clip is. Say what HAPPENS with 100 people like you who meet it by chance in the YouTube Shorts feed. Nobody asked for their opinion and nobody watches them. This is how the feed works:
- The clip starts by itself. Many thumbs are already on the way to the next one and go from habit, before anybody has understood anything. It takes a strong picture to stop them, also with a good clip.
- Who is still there after 3 seconds watches lazily. Going on watching is the easy way, leaving needs a push: boredom that lasts, something annoying, a feeling of 'I know the rest'.
- At the end the clip starts again at once, without a pause and without a sign. Some notice it only seconds later, some want to see a part again or read the comments while it runs, some let it run two or three times. Others go at the last word.
1. Read together (parallel calls in ONE message) every NAME_1.jpg: {files}. Only the first second. Count the thumbs that go.
2. Then read together every NAME_2.jpg (1-3 s), NAME_3.jpg (the rest) and NAME.txt (the spoken words with their seconds). With sound off you only have the captions. Imagine it running at full speed: half a second in a sheet is half a second in life, a picture that looks the same in four frames is two seconds.
Then write {out} with exactly this JSON and answer with one word, "done":
{{"viewer": {i}, "first_rank": [names, the best first second first], "rank": [names, the clip with the longest watch time first], "clips": {{"NAME": {{"swiped": how many of the 100 are gone within the first 3 seconds, "why_early": "only what makes these people GO, not what holds the others, short", "left": [now take 100 people who DID stay longer than 3 seconds; how many of them are still watching at: 25 % of the film, 50 %, 75 %, the last word, the middle of the second run, the end of the second run, the end of the third run], "why_late": "why people go before the end, short, name the thing on the screen or in the voice, no seconds", "why_again": "what makes some of them let it run into the second round, and why they go then, short", "understood_at": second in which you knew what it is about, "dull": [[from, to, "why"]], "odd": [[second, "a person, animal or thing that does not belong there: nothing said or shown up to then explains how it got in. Things that belong to the place (a rubber duck in a bathtub, a cup in a kitchen) do not count"]]}}}}}}
"left" has 7 numbers that never rise. "dull" and "odd" may be empty lists. The clips differ: let your numbers differ where the clips do. Write every reason in plain, simple {lang}."""
LETTERS = ["K7", "M2", "R5", "T9", "B4", "W3", "H8", "D6", "Z1", "V0"]; KEY = f"{OUT}/kunci.json"
def pics(p, w, h):   # a film, or a folder with stills in the order of time
    if not os.path.isdir(p): return frames(p, w, h), None
    f = sorted(glob.glob(p + "/*.png") + glob.glob(p + "/*.jpg"), key=lambda q: [int(x) for x in re.findall(r"\d+", os.path.basename(q))] or [0]); return np.stack([np.asarray(Image.open(q).convert("RGB").resize((w, h), Image.LANCZOS)) for q in f]), np.linspace(0, 1.95, len(f))
def sheet(path, x, ts, wide, cols, at=None):
    hh = wide * 16 // 9; im = Image.new("RGB", (cols * (wide + 6), -(-len(ts) // cols) * (hh + 28)), "#222"); d = ImageDraw.Draw(im)
    for i, t in enumerate(ts): px, py = i % cols * (wide + 6), i // cols * (hh + 28); im.paste(Image.fromarray(x[i if at is not None else min(int(t * 30), len(x) - 1)]).resize((wide, hh), Image.LANCZOS), (px, py + 24)); d.text((px + 4, py + 3), f"{t:.2f} s", font=font(17), fill="#fff")
    im.save(path, quality=86)
def undang(mode, args):   # neutral names, the user's own films in between, one task per viewer
    if args:   # first the director, then the viewers (tools/alur.py)
        from alur import gerbang
        if mode == "hook": gerbang("hook-bangun")
        else: [gerbang("film-uji", a.split("=", 1)[1].rsplit(":", 1)[0] if ":" in a else a.split("=", 1)[1]) for a in args]
    os.makedirs(OUT, exist_ok=True); old = glob.glob(f"{OUT}/jawab_*.json")
    if old: d = f"{OUT}/lama_{int(max(map(os.path.getmtime, old)))}"; os.makedirs(d, exist_ok=True); [os.replace(p, f"{d}/{os.path.basename(p)}") for p in old]
    new = [a.split("=", 1) for a in args]; own = [os.path.splitext(os.path.basename(p))[0] for p in sorted(glob.glob("patokan/*.mp4"))]; real = {r["film"]: r for r in csv.DictReader(open("data/angka.csv"))} if os.path.exists("data/angka.csv") else {}
    own = [k for k in own if k in real and k not in dict(new)][-3:]; mode = "hook" if mode == "hook" else "film"   # films with real numbers are the scale, three at most
    clips = {k: (*(v.rsplit(":", 1) if ":" in v else (v, "public/words.json")),) for k, v in new} | {k: (f"patokan/{k}.mp4", f"patokan/{k}.json") for k in own}
    L = list(np.random.default_rng().permutation(LETTERS))[:len(clips)]; key = dict(zip(L, clips)); json.dump({"mode": mode, "names": key, "new": [k for k, _ in new], "real": {k: [real[k]["stayed"], real[k]["watched"]] for k in own if k in real}, "seconds": {}}, open(KEY, "w"), indent=1)
    for n, k in key.items():
        v, w = clips[k]; x, at = pics(v, 270, 480)
        if mode == "hook": sheet(f"{OUT}/{n}_h.jpg", x, at if at is not None else [0, .15, .3, .5, .75, 1, 1.3, 1.6, 1.95, 2.3, 2.6, 2.95], 240, 6, at); open(f"{OUT}/{n}.txt", "w").write("\n".join(f"{a:5.1f}  {c}" for a, b, c in phrases(json.load(open(w)), 3) if a < 3) + "\n"); continue
        T = len(x) / 30; J = json.load(open(KEY)); J["seconds"][k] = T; json.dump(J, open(KEY, "w"), indent=1); sheet(f"{OUT}/{n}_1.jpg", x, [0, .15, .3, .5, .75, .97], 250, 6); sheet(f"{OUT}/{n}_2.jpg", x, np.arange(1, 3, .25), 220, 8); sheet(f"{OUT}/{n}_3.jpg", x, np.arange(3, T - .05, .5), 150, 13)
        open(f"{OUT}/{n}.txt", "w").write(f"length {T:.1f} s, then it starts again without a pause\n" + "\n".join(f"{a:5.1f}  {c}" for a, b, c in phrases(json.load(open(w)), 6)) + "\n")
    for i, who in enumerate(VIEWERS, 1):
        o = [str(q) for q in np.random.default_rng(i * 7 + len(key)).permutation(sorted(key))]; open(f"{OUT}/tugas_{i}.txt", "w").write((HOOK if mode == "hook" else FILM).format(who=who, lang=os.environ.get("LAPOR", "Indonesian"), n=len(o), order=", ".join(o), files=", ".join(f"{OUT}/{q}_{'h' if mode == 'hook' else 1}.jpg" for q in o) + (", " + ", ".join(f"{OUT}/{q}.txt" for q in o) if mode == "hook" else ""), cwd=os.getcwd(), i=i, out=f"{OUT}/jawab_{i}.json"))
    print(f"{mode}: {len(new)} new + {len(own)} of the user's own films ({', '.join(own) or 'NONE: put one into patokan/'}). Now start ten viewers at once, each with: Read the file {os.getcwd()}/{OUT}/tugas_N.txt and do exactly what it says.")
X0 = .14   # 3 s of a 21 s film: here everybody who stayed is still there
def area(c): return X0 + float(np.sum((np.r_[1, c][:-1] + c) / 2 * np.diff([X0] + MARKS)))   # average share watched, runs after the first counted like YouTube does, only people who stayed
def power(c, goal):   # bend the curve (c ** g) until its area is the real one
    lo, hi = .02, 20.
    for _ in range(60): g = (lo * hi) ** .5; lo, hi = (g, hi) if area(np.maximum(c, 1e-4) ** g) > goal else (lo, g)
    return g
LOG = "data/uji.csv"
def buku(mode, rows):   # every test is kept, so that each improvement can be shown as old against new data
    os.makedirs("data", exist_ok=True); rid = str(int(os.path.getmtime(KEY))); old = [r for r in csv.DictReader(open(LOG)) if r["round"] != rid] if os.path.exists(LOG) else []; F = ["round", "mode", "name", "alone", "stayed", "watched", "seconds"]
    new = [dict(zip(F, [rid, mode, k, *[f"{v:.1f}" if v is not None else "" for v in r]])) for k, r in rows.items()]
    with open(LOG, "w", newline="") as f: w = csv.DictWriter(f, F); w.writeheader(); w.writerows(old + new)
    M = [r for r in old + new if r["mode"] == mode]; ids = list(dict.fromkeys(r["round"] for r in M)); T = [f"\nOLD AND NEW DATA ({mode}), show this to the user after every improvement:"]; best = None
    for n, q in enumerate(ids, 1):
        for r in sorted([r for r in M if r["round"] == q], key=lambda r: -float(r["stayed"])): T.append(f"   test {n}{' NEW' if q == rid else ''} | {r['name']} | stayed {float(r['stayed']):.0f} %" + (f" ({float(r['stayed']) - best:+.0f} to the best before)" if best is not None else "") + (f" | watched {float(r['watched']):.0f} % | {r['seconds']} s" if r["watched"] else ""))
        best = max([best or 0] + [float(r["stayed"]) for r in M if r["round"] == q])
    return T
def hitung():
    K = json.load(open(KEY)); nm = K["names"]; A = []
    for p in sorted(glob.glob(f"{OUT}/jawab_*.json"), key=lambda q: int(re.findall(r"\d+", q)[-1])):
        try: a = json.load(open(p)); assert set(a["clips"]) == set(nm); A.append(a)
        except Exception as e: print(f"  {p} not usable: {type(e).__name__} {e}")
    N = len(A); out = [f"{N} viewers."]; say = out.append; bad = {}; bosan = {}; inv = {v: k for k, v in nm.items()}; kept = {}; tag = lambda k: k + (f" (own film, real: {K['real'][k][0]} % stayed, {K['real'][k][1]} % watched)" if k in K["real"] else "" if k in K["new"] else " (own film)")
    if N < 8: say(f"WARNING only {N} of 10 answers")
    ref = next(iter(K["real"]), None); q = lambda s: str(s).strip().rstrip(".").lower() not in ("", "none", "null", "no", "nothing")
    if K["mode"] == "hook":
        lg = lambda p: np.log(p / (1 - p)); raw = {k: float(np.clip(1 - np.mean([a["clips"][inv[k]]["swiped"] for a in A]) / 100, .02, .98)) for k in inv}; fit = {k: lg(float(v[0]) / 100) - lg(raw[k]) for k, v in K["real"].items()}
        est = lambda k: float(1 / (1 + np.exp(-lg(raw[k]) - np.mean([v for q_, v in fit.items() if q_ != k] or [0]))))   # set to the user's films with real numbers, never to the film itself
        for k in K["real"]: say(f"TEST {k}: real {float(K['real'][k][0]):.0f} % stayed | viewers alone {100*raw[k]:.0f} % | set to the other films {100*est(k):.0f} %")
        if len(fit) > 1: say(f"HOW FAR OFF, tested on {len(fit)} films with real numbers: up to {max(abs(100 * est(k) - float(v[0])) for k, v in K['real'].items()):.0f} points stayed. Say this next to every estimate.")
        for k in sorted(K["new"] or inv, key=est, reverse=True):
            C = sorted([(a["viewer"], a["clips"][inv[k]]) for a in A], key=lambda c: -c[1]["swiped"]); m = int(round((1 - est(k)) * N)); odd = [(i, c["odd"]) for i, c in C if q(c.get("odd"))]; blind = sum("cannot tell" in c["what"].lower() for _, c in C); row = {i: (f"{.6 + 2.2 * (x + .5) / m:.1f} s", c["why_go"]) if x < m else ("stays", c["why_stay"]) for x, (i, c) in enumerate(C)}
            say(f"\n{tag(k)}: best for {sum(a['best'] == inv[k] for a in A)} | of 100 people swiped, per viewer: {', '.join(str(c['swiped']) for _, c in sorted(C, key=lambda c: c[0]))}")
            for i in sorted(row): say(f"   Penonton {i:2d} | {row[i][0]} | {row[i][1]}")
            say(f"   CONCLUSION (set to {', '.join(q_ for q_ in fit if q_ != k) or 'nothing'}): stayed {100*est(k):.0f} % (viewers alone {100*raw[k]:.0f} %), goal {TARGET} % | cannot tell what happens: {blind} | without a reason: " + ("; ".join(f"[{i}] {y}" for i, y in odd) or "nothing"))
            if k in K["new"]: kept[k] = (100 * raw[k], 100 * est(k), None, None); bad[k] = ([f"stayed {100*est(k):.0f} %, goal {TARGET} %"] if est(k) < TARGET / 100 else []) + ([f"{blind} cannot tell what happens"] if blind > .1 * N else []) + ([f"{len(odd)} ask what something is doing there"] if len(odd) > .3 * N else [])
    else:
        fit = {}; raw = {}; lg = lambda p: np.log(p / (1 - p))
        for k in inv:   # what the crowd says, before it is set to the real numbers
            c = [a["clips"][inv[k]] for a in A]; raw[k] = (np.clip(1 - np.mean([x["swiped"] for x in c]) / 100, .02, .98), np.minimum.accumulate(np.mean([(list(x["left"]) + [0] * 7)[:7] for x in c], 0) / 100))
        for k in K["real"]: r = [float(q) / 100 for q in K["real"][k]]; fit[k] = (lg(r[0]) - lg(raw[k][0]), power(raw[k][1], r[1]))
        def est(k, skip=None):   # set to the user's films with real numbers (never to the film itself): shift of the swipes, bend of the watch curve
            F = [v for q, v in fit.items() if q != skip]
            if not F: return raw[k][0], raw[k][1]
            return 1 / (1 + np.exp(-lg(raw[k][0]) - np.mean([f[0] for f in F]))), raw[k][1] ** np.exp(np.mean([np.log(f[1]) for f in F]))
        miss = []
        for k in K["real"]:
            r = [float(q) for q in K["real"][k]]; st, cu = est(k, k); miss.append((100 * st - r[0], 100 * area(cu) - r[1])); say(f"\nTEST {k}: real {r[0]:.0f} % stayed, {r[1]:.0f} % watched | viewers alone {100*raw[k][0]:.0f} % and {100*area(raw[k][1]):.0f} % | " + (f"set to the other films {100*st:.0f} % and {100*area(cu):.0f} %  -> off by {miss[-1][0]:+.0f} and {miss[-1][1]:+.0f} points" if len(fit) > 1 else "no second film to test with"))
        for k in K["new"] or inv:   # own films only in the self-test, otherwise their TEST line above is enough
            n = inv[k]; C = [(a["viewer"], a["clips"][n]) for a in A]; D = Counter(t for _, c in C for t in {t for d in c.get("dull") or [] for t in range(int(d[0]), int(np.ceil(d[1])))}); O = [(i, *o) for i, c in C for o in c.get("odd") or [] if q(o[-1])]; und = [c["understood_at"] for _, c in C if c.get("understood_at") is not None]
            st, cu = est(k, k); T = K["seconds"][k]; w = area(cu)
            say(f"\n{tag(k)}: longest watch time for {sum(a['rank'][0] == n for a in A)}, best first second for {sum(a['first_rank'][0] == n for a in A)} | knew what it is about at {np.median(und) if und else 0:.1f} s")
            late = sorted(C, key=lambda c: -c[1]["swiped"]); m = int(round((1 - st) * N)); early, late = late[:m], sorted(late[m:], key=lambda c: area(np.array((list(c[1]["left"]) + [0] * 7)[:7]) / 100)); row = {}
            for x, (i, c) in enumerate(early): row[i] = (.6 + 2.2 * (x + .5) / m, c["why_early"])
            grid = np.linspace(X0, 3, 2000); S = np.interp(grid, [X0] + MARKS, np.r_[1, cu])
            for x, (i, c) in enumerate(late): p = 1 - (x + .5) / len(late); z = 3 if S[-1] > p else grid[int(np.argmax(S <= p))]; row[i] = (T * z, c["why_late"] if z < 1 else c.get("why_again") or c["why_late"])
            for i in sorted(row): t, y = row[i]; say(f"   Penonton {i:2d} | {t:5.1f} s" + (f" (run {int(t // T) + 1})" if t > T else "") + f" | {y}")
            say(f"   CONCLUSION{' (set to ' + ', '.join(q for q in fit if q != k) + ')' if any(q != k for q in fit) else ' (NOT set to any real film)'}: stayed {100*st:.0f} % | watched {100*w:.0f} % | average {w*T:.1f} s of {T:.1f} s | at the last word {100*cu[3]:.0f} % of those who stayed")
            say("   dull seconds (votes): " + (", ".join(f"{t}: {v}" for t, v in sorted(D.items()) if v >= .3 * N) or "none")); say("   without a reason: " + ("; ".join(f"[{i}] {t} s {y}" for i, t, y in O) or "nothing"))
            if k in K["new"]:
                kept[k] = (100 * raw[k][0], 100 * st, 100 * w, w * T); bosan[k] = {t: v for t, v in D.items()}; dull = [t for t, v in sorted(D.items()) if v >= .5 * N]; oo = len({o[0] for o in O}); r = {q: [float(y) for y in v] for q, v in K["real"].items()}
                bad[k] = ([f"watched {100*w:.0f} %, under 100 %"] if 100 * w < 100 else []) + ([f"dull for at least half of them: second {', '.join(map(str, dull))}"] if dull else []) + ([f"{oo} saw something without a reason"] if oo > .3 * N else [])
        if miss: e = np.abs(miss).max(0); say(f"\nHOW FAR OFF, tested on {len(miss)} films with real numbers: up to {e[0]:.0f} points stayed, {e[1]:.0f} points watched. Say this next to every estimate.")
    if kept: out += buku(K["mode"], kept)
    if N < 8: bad = {k: b + [f"only {N} viewers answered, 8 are needed"] for k, b in bad.items()}
    say(""); [say(f"{k}: " + ("LULUS" if not b else "ULANG: " + "; ".join(b))) for k, b in bad.items()]; K["new"] and say("Next: the best hook goes on when it has 75 % or more; under that the director weighs the reasons (agent sutradara, stage uji)." if K["mode"] == "hook" else "Next: LULUS = give it to the user. ULANG or LULUS: the director weighs the reasons and joins them with his own orders (agent sutradara, stage gabungan -> sutradara_gabungan.md); one revision; after the last test of the final film another one only when the user says yes. The stayed number for the user is the one of the HOOK test.")
    if K["mode"] == "film" and {"LAMA", "BARU"} <= set(kept):   # draft against revision, seen by the same ten viewers (user, 1 Jan 2027: the revision must move the retention clearly)
        (_, s0, w0, d0), (_, s1, w1, d1) = kept["LAMA"], kept["BARU"]; a, b = ({t for t, v in bosan[q].items() if v >= .5 * N} for q in ("LAMA", "BARU")); p = f"{OUT}/putusan_revisi.json"; f = f"{OUT}/putusan_film.json"; draf = os.path.getmtime(f) if os.path.exists(f) else 0; L = json.load(open(p)) if os.path.exists(p) else {}; n = L["putaran"] + 1 if L.get("draf") == draf else 1
        kurang = ([f"watched {w0:.0f} -> {w1:.0f} %, seconds {d0:.1f} -> {d1:.1f}: wanted +5 points or +1.2 s"] if w1 < w0 + 5 and d1 < d0 + 1.2 else []) + ([f"dull seconds still there: {', '.join(map(str, sorted(b)))} (were {len(a)}, at most {len(a) // 3} may be left)"] if len(b) > len(a) // 3 else []) + ([f"stayed fell {s0:.0f} -> {s1:.0f} %"] if s1 < s0 - 3 else [])
        json.dump({"putaran": n, "draf": draf, "nyata": not kurang, "kurang": kurang, "lama": kept["LAMA"][1:], "baru": kept["BARU"][1:]}, open(p, "w"), indent=1); say(f"\nDRAFT AGAINST REVISION (round {n}): stayed {s0:.0f} -> {s1:.0f} % | watched {w0:.0f} -> {w1:.0f} % | {d0:.1f} -> {d1:.1f} s | dull seconds {len(a)} -> {len(b)}\n   " + ("CLEAR EFFECT: render HD" if not kurang else "NO CLEAR EFFECT: " + "; ".join(kurang))); open(f"{OUT}/hasil_revisi.txt", "w").write("\n".join(out) + "\n"); print("\n".join(out)); return
    open(f"{OUT}/hasil_{K['mode']}.txt", "w").write("\n".join(out) + "\n"); json.dump({"mode": K["mode"], "viewers": N, "lulus": {k: not b for k, b in bad.items()}, "faults": bad}, open(f"{OUT}/putusan_{K['mode']}.json", "w"), indent=1); print("\n".join(out))
def kamera(p):   # how the lens moves: flights and rests, next to the numbers of six strong shorts
    try: import cv2
    except ImportError: print("needs OpenCV once:  pip install opencv-python-headless"); return
    x = frames(p, 270, 480, 30); G = [cv2.cvtColor(np.ascontiguousarray(a), cv2.COLOR_RGB2GRAY) for a in x]; v = np.zeros(len(G)); zs = []
    for i in range(1, len(G)):
        q = cv2.goodFeaturesToTrack(G[i-1], 300, .01, 7); d = np.abs(x[i].astype(int) - x[i-1]).mean(); s = None
        if q is not None and len(q) > 12:
            n, st, _ = cv2.calcOpticalFlowPyrLK(G[i-1], G[i], q, None, winSize=(21, 21), maxLevel=4); k = st.ravel() == 1
            if k.sum() > 10: M, inl = cv2.estimateAffinePartial2D(q[k], n[k], ransacReprojThreshold=1.2); s = (M, inl.mean()) if M is not None else None
        if s: M, sure = s; z = abs(np.log(np.clip(np.hypot(M[0, 0], M[1, 0]), .3, 3))) * 30; c = M @ np.array([135, 240, 1]); v[i] = z + np.hypot((c[0]-135)/270, (c[1]-240)/480) * 30; zs.append((i, z))
        if (not s or sure < .4) and d > 14: v[i] = max(v[i], 9)
    w = np.convolve(v, np.ones(5) / 5, "same"); g = []
    for i in np.where(w >= 2)[0]:
        if g and i - g[-1][1] <= 5: g[-1][1] = i
        else: g.append([i, i])
    g = [q for q in g if q[1] - q[0] >= 2]; fl = [b - a + 1 for a, b in g] or [0]; rest = [(b - a) / 30 for a, b in zip([0] + [q[1] for q in g], [q[0] for q in g] + [len(G)])]
    print(f"{os.path.basename(p)}: {len(g)} fast stretches, median {np.median(fl):.0f} frames, over 20 frames {100*np.mean(np.array(fl) > 20):.0f} %, rests median {np.median(rest):.2f} s, longest {max(rest):.1f} s, slow drift {100*np.median([z for i, z in zs if w[i] < .6] or [0]):.0f} % closer per second")
    print("  six strong shorts:  median 14 frames, over 20 frames 28 %, rests 1.0 s (story films 0.5-0.95 s, demonstrations 2-6 s), drift 3-12 %. A long fast stretch = the camera swims and nobody knows where to look (a subject that fills the picture and moves counts too)")
    print("  " + "  ".join(f"{a/30:.1f}-{b/30:.1f}" + ("!" if b - a > 25 else "") for a, b in g))
def titik(W):   # number of the word that carries the first full stop, or None
    return next((i for i, w in enumerate(W) if re.search(r"[.!?][\"'\u201d\u2019)]*$", w["w"]) and not re.match(r"(?i)(dr|mr|mrs|ms|prof|st|vs|no|jl)\.$", w["w"])), None)
def ujung(words="public/words.json"):
    W = json.load(open(words)); i = titik(W)
    if i is None: print("no full stop in the words: read the script, put the stop behind the right word in words.json"); return
    print(f"the hook ends with '{W[i]['w']}' (second {W[i]['e']:.2f}, frame {round(W[i]['e']*30)}): " + " ".join(w["w"] for w in W[:i+1])); print("Is this really the first full stop of the script? Up to there: at least 4 actions, at most 1 joke, at most 1 change of clip, dynamic cinematic camera, a shake, a close-up")
def papan(p="papan.json", words="public/words.json"):
    W = json.load(open(words)); T = W[-1]["e"]; ph = phrases(W, 6)
    if p == "baru":
        json.dump({"film": "", "question": "what does the first picture make the viewer want to know?", "answer_at": 0, "lens": [[0, "what fills the picture"], [1.0, "the next thing the words name"]], "cast": {"him": {"from": 0, "by": "start: why is he there?"}, "NAME": {"from": 0, "by": "word: the spoken word that brings it in, or  event: second of the action that brings it in"}}, "shots": [{"from": a, "to": b, "look": "place, light, distance", "cast": ["him"], "because": "what in the shot before (or which word) makes this happen", "new": [[a, "who does what to what"]], "_words": c} for a, b, c in ph]}, open("papan.json", "w"), indent=1, ensure_ascii=False); print("papan.json written: join lines to shots, fill it in, then: retensi.py papan"); return
    B = json.load(open(p)); S = B["shots"]; bad = []; ev = sorted((float(t), x, i) for i, s in enumerate(S) for t, x in s["new"]); C = B["cast"]; say = lambda t: next((c for a, b, c in ph if a <= t + .05 < b), ""); lines = [f"{B['film']}  {T:.1f} s | question: {B['question']} | answered at {B['answer_at']} s", ""]
    for i, s in enumerate(S):
        lines.append(f"[{i+1}] {s['from']:.1f}-{s['to']:.1f} s  LOOK {s['look']}  WITH {', '.join(s['cast'])}  BECAUSE {s['because']}"); lines += [f"     {t:5.1f}  {x}   << {say(t)} >>" for t, x in s["new"]]
        if len(s["because"].split()) < 3: bad.append(f"shot {i+1}: no reason given (because)")
        if i and abs(s["from"] - S[i-1]["to"]) > .05: bad.append(f"shot {i+1}: gap or overlap with shot {i}")
        for c in s["cast"]:
            if c not in C: bad.append(f"shot {i+1}: '{c}' is not in the cast list, so nobody says why it is there")
            elif C[c]["from"] > s["to"]: bad.append(f"shot {i+1}: '{c}' is in the picture, but comes only at {C[c]['from']} s")
    if S[0]["from"] > .05 or S[-1]["to"] < T - .1: bad.append("the shots do not cover the whole narration")
    lines += ["", "WHO IS THERE, SINCE WHEN, AND WHY"]
    for c, d in C.items():
        how, _, why = d["by"].partition(":"); why = why.strip(); lines.append(f"  {c}: from {d['from']} s, {d['by']}"); f = float(d["from"])
        if how == "word":
            t = [w["s"] for w in W if re.sub(r"\W", "", w["w"]).lower() == re.sub(r"\W", "", why).lower()]
            if not t: bad.append(f"'{c}': the word '{why}' is not in the narration")
            elif f < t[0] - .5: bad.append(f"'{c}' is there at {f} s, but '{why}' is spoken at {t[0]} s: too early, nobody knows why it is there")
        elif how == "event":
            t = float(re.findall(r"[\d.]+", why)[0])
            if not any(abs(t - e[0]) < .06 for e in ev) or f < t - .05: bad.append(f"'{c}': no event at {t} s that brings it in")
        elif how != "start" or len(why.split()) < 3 or f > .05: bad.append(f"'{c}': say why it is there (start: / word: / event:)")
    if not ev or ev[0][0] > .1: bad.append("nothing happens in frame 0")
    k = titik(W)   # the user's rules for the hook: it ends at the first full stop
    if k is None: bad.append("the narration has no full stop, so nobody knows where the hook ends: put it into words.json as in the script")
    else:
        E = W[k]["e"]; n = sum(e[0] < E for e in ev); c = sum(.05 < s["from"] < E - .3 and not s.get("link") for s in S); lines += ["", f"HOOK up to the first full stop ('{W[k]['w']}', {E:.1f} s): {n} actions, {c} changes of clip; after it the epic transition, then the body: {sum(s['from'] >= E - .3 and not s.get('link') for s in S)} cuts in {T-E:.0f} s"]
        if n < 4: bad.append(f"hook: {n} actions up to the first full stop at {E:.1f} s (at least 4)")
        ort = lambda s: re.split(r"[,:(]", s["look"])[0].strip().lower()   # the place = "look" up to the first comma
        for a, b in zip(S, S[1:]):   # user's rule, 28 Dec 2026: same place and same subject = move the camera
            if not b.get("link") and b["from"] >= E - .3 and ort(a) == ort(b) and len(str(b.get("cut", "")).split()) < 4: bad.append(f"cut at {b['from']} s inside the same place ('{ort(b)}'): glide there (\"link\": true), or say in \"cut\" why no camera move can do it")
        if c > 1: bad.append(f"hook: {c} changes of clip up to {E:.1f} s (at most 1; \"link\": true for a shot that the same take flies into)")
    if not any(.7 <= e[0] <= 1.6 for e in ev): bad.append("no second blow between 0.7 and 1.6 s")
    for a, b in zip(ev, ev[1:] + [(T, "", 0)]):
        lim = 1.05 if a[0] < 5 else 2.05
        if b[0] - a[0] > lim: bad.append(f"{a[0]:.1f}-{b[0]:.1f} s: {b[0]-a[0]:.1f} s without anything new (at most {lim-.05:.0f} s here)")
    for t, x, i in ev:
        if re.match(r"(?i)^(\S+\s){0,3}(stands?|looks?|waits?|sits?|stares?|watches|is|berdiri|melihat|menatap|menunggu|diam|duduk|adalah|zoom|camera|kamera)\b", x): bad.append(f"{t:.1f} s: '{x}' is not an event, nobody does anything to anything")
    tot = defaultdict(float); [tot.__setitem__(s["look"], tot[s["look"]] + s["to"] - s["from"]) for s in S]; k = max(tot, key=tot.get); lines += ["", "LOOKS"] + [f"  {v:4.1f} s = {100*v/T:.0f} %  {q}" for q, v in tot.items()]
    if tot[k] > .4 * T: bad.append(f"look '{k}' fills {100*tot[k]/T:.0f} % (at most 40 %)")
    if len(tot) < T / 4.5: bad.append(f"only {len(tot)} looks for {T:.0f} s (at least {int(np.ceil(T/4.5))})")
    run = 0
    for a, b in zip([None] + S, S):
        run = (run if a and a["look"] == b["look"] else 0) + b["to"] - b["from"]
        if run > 5.1: bad.append(f"the same look for {run:.1f} s until {b['to']:.1f} s (at most 5 s)"); run = 0
    Z = [(float(a), x) for a, x in B.get("lens", [])]; lines += ["", "THE LENS GOES TO"] + [f"  {a:5.1f}  {x}   << {say(a)} >>" for a, x in Z]
    if not Z: bad.append('no "lens" list: [[second, "what fills the picture"], ...], one line for every flight of the camera (reference/HOOK.md)')
    else:
        if sum(a < 3 for a, _ in Z) < 3 and not B.get("held"): bad.append(f"the lens shows only {sum(a < 3 for a, _ in Z)} things in the first 3 s (3 to 5; or \"held\": which danger stays open all the time)")
        for (a, x), (b, _) in zip(Z, Z[1:] + [(T, "")]):
            if b - a > 3.1: bad.append(f"{a:.1f}-{b:.1f} s: the lens stays {b-a:.1f} s on '{x}' (at most 3 s)")
            if b - a < .75: bad.append(f"{a:.1f} s: '{x}' is left after {b-a:.1f} s, it cannot be read (flight 0.4 s and at least 0.4 s of rest)")
    if B["answer_at"] < .8 * T: bad.append(f"the question is answered at {B['answer_at']} s: too early, keep it for the last fifth")
    if not S[-1].get("into_0"): bad.append("last shot has no \"into_0\": how does the last action become frame 0?")
    lines += ["", f"{len(bad)} FAULTS" if bad else "0 faults. Now the director (agent sutradara, stage papan), BEFORE anything is built"] + ["  " + b for b in bad]; os.makedirs(OUT, exist_ok=True); open(f"{OUT}/papan.txt", "w").write("\n".join(lines) + "\n"); print("\n".join(lines))
def catat(name, sec, stay, watch, views=0, likes=0):
    os.makedirs("data", exist_ok=True); p = "data/angka.csv"; new = not os.path.exists(p)
    with open(p, "a", newline="") as f: w = csv.writer(f); new and w.writerow(["film", "seconds", "stayed", "watched", "views", "likes"]); w.writerow([name, sec, stay, watch, views, likes])
    ws = lambda r: float(r["seconds"]) * float(r["watched"]) / 100
    for r in csv.DictReader(open(p)): print(f"{r['film']:28s} {r['seconds']:>5s} s  stayed {r['stayed']} % ({float(r['stayed'])-GOAL[0]:+.0f})  watched {r['watched']} % ({float(r['watched'])-GOAL[1]:+.0f})  = {ws(r):.1f} s per viewer, {ws(r)*float(r['stayed'])/100:.1f} s each time it is shown  views {r['views']}  likes {r['likes']}")
    print(f"goal: {GOAL[0]} % stayed, {GOAL[1]} % watched, and the seconds per viewer must not fall (a shorter film with a better percentage can lose watch time). Stayed too low = first second and first sentence. Watched too low = length, dull seconds, late answer, no loop sentence")
if __name__ == "__main__":
    a = sys.argv[1:]; {"papan": lambda: papan(*a[1:]), "hook": lambda: undang("hook", a[1:]), "film": lambda: undang("film", a[1:]), "setel": lambda: undang("setel", []), "ujung": lambda: ujung(*a[1:]), "hitung": hitung, "naskah": lambda: naskah(" ".join(a[1:])), "ukur": lambda: ukur(*a[1:]), "kamera": lambda: kamera(a[1]), "sketsa": lambda: sketsa(a[1]), "catat": lambda: catat(*a[1:])}.get(a[0] if a else "", lambda: print(__doc__))()
