"""The order of work of every film (user's rule, 27 Dec 2026). The tools ask here before they start (first of all the words: out/narasi/keputusan.md, the user's answer to the narrator's feedback, first line pakai | ganti | tanpa vo): no hook and no film is built, tested or sent while the director has not had his say.
  python3 tools/alur.py                      where are we, what comes next
  python3 tools/alur.py lembar draft.mp4     the whole draft as large sheets (6 pictures a second) for the director's check -> out/uji/cek_1.jpg ...
  python3 tools/alur.py hook-bangun | film-bangun | film-uji draft.mp4 | kirim      one gate: ends with STOP and code 1 when it is shut (render.mjs, retensi.py and finish.sh call these)
Files:  papan_hook.md (storyboards of all hooks)   papan.json (whole film)   out/uji/sutradara_STAGE.md (the director; stages hook, papan, gabungan (his orders of draft 1 + the viewers' reasons, the one revision), uji (hooks); first line YA or ULANG, orders numbered "1. ...")
        out/uji/sutradara_bukti.md  the director on the small render of the revision, one line per order: "1 | beres | 13.5-14.6 s: what is seen" (or sebagian, belum)   out/uji/putusan_revisi.json  draft against revision (retensi.py hitung)
        out/uji/jawaban_STAGE.md  your answer to every order:  "1 | ya | what was changed"  or  "2 | tidak | the user's rule that forbids it"
ALUR=lewat skips a gate: only for tests of the tools and the old examples, never for a film of the user.
"""
import glob, json, os, re, sys
OUT = "out/uji"; t = lambda p: os.path.getmtime(p) if os.path.exists(p) else 0
def putusan(stage):   # (YA / ULANG / None, numbers of the orders)
    p = f"{OUT}/sutradara_{stage}.md"
    if not os.path.exists(p): return None, []
    L = [re.sub(r"[*#`>]", "", l).strip() for l in open(p) if l.strip()]; w = (L[0].split() or [""])[0].upper().strip(".:,") if L else ""
    return (w if w in ("YA", "ULANG") else None), sorted({int(m.group(1)) for l in L[1:] if (m := re.match(r"(\d+)\s*[.|)]\s", l))})
def dijawab(stage, v, orders):   # None, or which orders of the director are still without an answer
    s = f"{OUT}/sutradara_{stage}.md"; j = f"{OUT}/jawaban_{stage}.md"; done = {}
    if v != "ULANG": return
    if os.path.exists(j) and t(j) >= t(s): done = {int(m.group(1)): (m.group(2).lower(), m.group(3).strip()) for l in open(j) if (m := re.match(r"\s*\|?\s*(\d+)\s*\|\s*(ya|tidak)\s*\|\s*([^|]*)", l, re.I))}
    if not orders: return f"{s} says ULANG without numbered orders: ask the director again"
    if (open_ := [n for n in orders if n not in done]): return f"orders {', '.join(map(str, open_))} of the director are not answered in {j}"
    if (weak := [n for n, (a, why) in done.items() if len(why.split()) < 3]): return f"{j}: say what was changed, or which rule of the user forbids it (order {', '.join(map(str, weak))})"
def dinilai(stage, src, what):   # storyboard stages: a yes, or every order answered; and nothing changed after that
    v, orders = putusan(stage); s = f"{OUT}/sutradara_{stage}.md"; j = f"{OUT}/jawaban_{stage}.md"
    if not os.path.exists(src): return f"{src} is missing: write {what} first"
    if not v: return f"the director has not judged {what} yet: agent sutradara, stage {stage}"
    if (why := dijawab(stage, v, orders)): return why
    if t(src) > max(t(s), t(j) if v == "ULANG" else 0) + 1: return f"{src} was changed after the director judged it: stage {stage} again" + (f" (or, when the change IS his order, finish {j} last)" if v == "ULANG" else "")
def narasi():   # his rule of 28 Dec 2026: feedback on the words before anything starts, then he decides
    p = "out/narasi/keputusan.md"; w = (re.findall(r"[a-z]+", open(p).read().lower()) if os.path.exists(p) else []) or [""]
    if w[0] == "pakai" or w[:2] == ["tanpa", "vo"]: return
    if w[0] == "ganti": return "the user wants to change the narration: wait for the new recording, voice.py, agent narator, stage masukan, then his answer into " + p
    return f"the words are not decided: agent narator (stage masukan, or stage tulis for a script of ours), send it to the user, write the answer into {p} (first line: pakai, ganti or tanpa vo; no answer for 30 minutes = pakai, his rule of 1 Jan 2027)"
# ONE round (user's rule, 29 Dec 2026, replaces the two rounds below): draft 1 -> the ten viewers -> the director reads their reasons, looks at the sheets himself and writes ONE list (sutradara_gabungan.md) -> one revision -> the film goes to the user. The draft itself is sent to the user too.
# before that: the draft had two rounds (user's rule, 28 Dec 2026): draft 1 = the director alone; draft 2 = the director (sutradara_cek2.md) and the ten viewers AT THE SAME TIME; then the director joins his orders and the viewers' reasons in ONE list (sutradara_gabungan.md), one revision, and the film goes to the user
def cek(film=None):
    v, orders = putusan("cek"); s = f"{OUT}/sutradara_cek.md"
    if not v: return "the director has not looked for errors in draft 1: alur.py lembar draft.mp4, then agent sutradara, stage cek"
    if (why := dijawab("cek", v, orders)): return why + " (then draft 2)"
    if film and os.path.exists(film):
        if v == "YA" and t(film) > t(s) + 1 and not putusan("cek2")[0]: return f"{film} is newer than the director's yes: stage cek again"
        if v == "ULANG" and t(film) < t(s): return f"{film} is older than the director's orders: render draft 2 first"
def hasil():   # the director, nobody else, turns the viewers' reasons into orders and joins them with his own (user's rule, 28 Dec 2026)
    p = f"{OUT}/putusan_film.json"; s = f"{OUT}/sutradara_gabungan.md"; v, orders = putusan("gabungan")
    if not os.path.exists(p): return "the draft has not been before the ten viewers yet: retensi.py film ..."
    if not v or t(s) < t(p): return f"the director has not weighed the viewers' reasons: alur.py lembar draft.mp4, then agent sutradara, stage gabungan, reads {OUT}/hasil_film.txt and writes ONE list of his own orders and theirs -> {s}"
    if (why := dijawab("gabungan", v, orders)): return why
    return v == "ULANG" and bukti(orders) or None
# user's rule, 1 Jan 2027: nothing of the director's list may be missed, and the revision must move the retention clearly. His list was answered "ya" ten times in the whisker film, he found only 3 of them really done in the picture, and the numbers did not move
def poin(path):   # the points "- ..." under every numbered order: an order with five points has five things to prove (order 2 of the whisker film was "ya", three of its points were missing)
    n, c = 0, {}
    for l in open(path):
        if re.match(r"##", l) and c: n = 0   # lists behind the orders do not count
        if (m := re.match(r"(\d+)\s*[.|)]\s", l)): n = int(m.group(1)); c[n] = 0
        elif n and re.match(r"\s+[-*]\s", l): c[n] += 1
    return [f"{k}.{i}" for k, v in c.items() for i in range(1, v + 1)] + [str(k) for k, v in c.items() if not v]
def bukti(orders):   # the revision as a SMALL render: first the director proves every order in the picture, then the ten viewers see draft and revision side by side
    j = f"{OUT}/jawaban_gabungan.md"; s = f"{OUT}/sutradara_bukti.md"; p = f"{OUT}/putusan_revisi.json"; v, _ = putusan("bukti")
    if not v or t(s) < max(t(j), t(f"{OUT}/sutradara_gabungan.md")): return f"the director has not proved the revision yet: SMALL render (SCALE=0.5), alur.py lembar revisi.mp4, agent sutradara, stage bukti -> {s}"
    tidak = {int(m.group(1)) for l in open(j) if (m := re.match(r"\s*\|?\s*(\d+)\s*\|\s*tidak", l, re.I))}; R = {m.group(1): m.group(2).lower() for l in open(s) if (m := re.match(r"\s*\|?\s*(\d+(?:\.\d+)?)\s*\|\s*(beres|sebagian|belum)", l, re.I))}
    if (kurang := [n for n in poin(f"{OUT}/sutradara_gabungan.md") if int(n.split(".")[0]) not in tidak and R.get(n) != "beres"] + [n for n, r in R.items() if r != "beres" and int(n.split(".")[0]) not in orders]): return f"points {', '.join(kurang)} are not proved as done in the picture ({s}): finish them in the small render, write the seconds into {j}, stage bukti again"
    if (baru := [q for q in glob.glob("src/**/*.ts*", recursive=True) + glob.glob("public/words.json") if t(q) > t(s)]): return f"{', '.join(sorted(baru)[:4])} changed after the director proved the revision: small render and stage bukti again, HD shows only what was proved"
    if t(p) < t(s): return "the revision has not been tested against the draft: retensi.py film LAMA=draft.mp4 BARU=revisi.mp4, ten viewers, hitung"
    q = json.load(open(p))
    if not q["nyata"] and q["putaran"] < 3: return f"the revision does not move the retention clearly ({'; '.join(q['kurang'])}): the director says what has to change more in those seconds (stage gabungan, same list, stronger picture), small render, bukti, test again. Round {q['putaran']} of 3"
    if not q["nyata"]: print(f"OPEN, BUT TELL THE USER PLAINLY: after {q['putaran']} rounds the revision still does not move the retention clearly ({'; '.join(q['kurang'])})")
G = {"hook-bangun": lambda *a: narasi() or dinilai("hook", "papan_hook.md", "the storyboards of all hooks"), "film-bangun": lambda *a: dinilai("papan", "papan.json", "the full storyboard"),
     "film-uji": lambda *a: G["film-bangun"](), "kirim": lambda *a: G["film-uji"](*a) or hasil()}
def gerbang(name, *a, stop=True):
    why = None if os.environ.get("ALUR") == "lewat" else G[name](*a)
    if why and stop: print(f"STOP ({name}): {why}"); sys.exit(1)
    return why
def lembar(p):
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from retensi import frames, font; from PIL import Image, ImageDraw
    x = frames(p, 270, 480, 6); os.makedirs(OUT, exist_ok=True); [os.remove(q) for q in glob.glob(f"{OUT}/cek_*.jpg")]; f = font(26)
    for k in range(0, len(x), 18):
        im = Image.new("RGB", (6 * 274, 3 * 484)); d = ImageDraw.Draw(im)
        for i, a in enumerate(x[k:k + 18]): X, Y = i % 6 * 274, i // 6 * 484; im.paste(Image.fromarray(a), (X, Y)); d.text((X + 6, Y + 4), f"{(k + i) / 6:.2f}", font=f, fill="yellow", stroke_width=3, stroke_fill="black")
        im.save(f"{OUT}/cek_{k // 18 + 1}.jpg", quality=88)
    print(f"{len(range(0, len(x), 18))} sheets {OUT}/cek_N.jpg, 6 pictures a second. First the ten viewers (retensi.py film), then agent sutradara, stage gabungan")
if __name__ == "__main__":
    a = sys.argv[1:]
    if a and a[0] == "lembar": lembar(a[1])
    elif a and a[0] in G: gerbang(*a); print(f"ok: {a[0]}")
    elif a: print(__doc__); sys.exit(2)
    else:
        shut = False
        for n, k in enumerate(("hook-bangun", "film-bangun", "film-uji", "kirim")): why = G[k](); print(f"{'SHUT' if why else 'open'}  {k:12s} {why or ''}" if not shut else f"...   {k}"); shut = shut or bool(why)
