"""The order of work of every film (user's rule, 27 Dec 2026). The tools ask here before they start (first of all the words: out/narasi/keputusan.md, the user's answer to the narrator's feedback, first line pakai | ganti | tanpa vo): no hook and no film is built, tested or sent while the director has not had his say.
  python3 tools/alur.py                      where are we, what comes next
  python3 tools/alur.py lembar draft.mp4     the whole draft as large sheets (6 pictures a second) for the director's check -> out/uji/cek_1.jpg ...
  python3 tools/alur.py hook-bangun | film-bangun | film-uji draft.mp4 | kirim      one gate: ends with STOP and code 1 when it is shut (render.mjs, retensi.py and finish.sh call these)
Files:  papan_hook.md (storyboards of all hooks)   papan.json (whole film)   out/uji/sutradara_STAGE.md (the director; stages hook, papan, cek (draft 1), cek2 (draft 2), uji (hooks); first line YA or ULANG, orders numbered "1. ...")
        out/uji/jawaban_STAGE.md  your answer to every order:  "1 | ya | what was changed"  or  "2 | tidak | the user's rule that forbids it"
ALUR=lewat skips a gate: only for tests of the tools and the old examples, never for a film of the user.
"""
import glob, json, os, re, sys
OUT = "out/uji"; t = lambda p: os.path.getmtime(p) if os.path.exists(p) else 0
def putusan(stage):   # (YA / ULANG / None, numbers of the orders)
    p = f"{OUT}/sutradara_{stage}.md"
    if not os.path.exists(p): return None, []
    L = [re.sub(r"[*#`>]", "", l).strip() for l in open(p) if l.strip()]; w = (L[0].split() or [""])[0].upper().strip(".:,") if L else ""
    return (w if w in ("YA", "ULANG") else None), sorted({int(m.group(1)) for l in L[1:] if (m := re.match(r"(\d)\s*[.|)]\s", l))})
def dijawab(stage, v, orders):   # None, or which orders of the director are still without an answer
    s = f"{OUT}/sutradara_{stage}.md"; j = f"{OUT}/jawaban_{stage}.md"; done = {}
    if v != "ULANG": return
    if os.path.exists(j) and t(j) >= t(s): done = {int(m.group(1)): (m.group(2).lower(), m.group(3).strip()) for l in open(j) if (m := re.match(r"\s*\|?\s*(\d)\s*\|\s*(ya|tidak)\s*\|\s*([^|]*)", l, re.I))}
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
    return f"the words are not decided: agent narator (stage masukan, or stage tulis for a script of ours), send it to the user, write the answer into {p} (first line: pakai, ganti or tanpa vo)"
# the draft has TWO rounds, never more (user's rule, 28 Dec 2026): draft 1 = the director alone; draft 2 = the director (sutradara_cek2.md) and the ten viewers AT THE SAME TIME; then one joint revision and the film goes to the user
def cek(film=None):
    v, orders = putusan("cek"); s = f"{OUT}/sutradara_cek.md"
    if not v: return "the director has not looked for errors in draft 1: alur.py lembar draft.mp4, then agent sutradara, stage cek"
    if (why := dijawab("cek", v, orders)): return why + " (then draft 2)"
    if film and os.path.exists(film):
        if v == "YA" and t(film) > t(s) + 1 and not putusan("cek2")[0]: return f"{film} is newer than the director's yes: stage cek again"
        if v == "ULANG" and t(film) < t(s): return f"{film} is older than the director's orders: render draft 2 first"
def hasil():
    p = f"{OUT}/putusan_film.json"; j = f"{OUT}/jawaban_cek2.md"; ulang = putusan("cek")[0] == "ULANG"; v, orders = putusan("cek2")
    if not os.path.exists(p): return "draft 2 has not been before the ten viewers: retensi.py film ..., together with agent sutradara, stage cek, second round"
    if ulang and not v: return "the second look of the director is missing: agent sutradara, stage cek, second round -> out/uji/sutradara_cek2.md"
    if (why := dijawab("cek2", v, orders)): return why
    if not any(json.load(open(p))["lulus"].values()) and (t(j) < t(p) or not re.search(r"^\s*\|?\s*penonton\s*\|\s*(ya|tidak)\s*\|\s*\S+ \S+ \S+", open(j).read(), re.I | re.M)): return f"the viewers' result is under the mark: put their shared reasons into the joint revision and write the line 'penonton | ya | what was changed' into {j}. No third round after it"
G = {"hook-bangun": lambda *a: narasi() or dinilai("hook", "papan_hook.md", "the storyboards of all hooks"), "film-bangun": lambda *a: dinilai("papan", "papan.json", "the full storyboard"),
     "film-uji": lambda *a: G["film-bangun"]() or cek(*a[:1]), "kirim": lambda *a: G["film-uji"](*a) or hasil()}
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
    print(f"{len(range(0, len(x), 18))} sheets {OUT}/cek_N.jpg, 6 pictures a second. Draft 1: agent sutradara, stage cek. Draft 2: sutradara (cek2) and the ten viewers in the same message")
if __name__ == "__main__":
    a = sys.argv[1:]
    if a and a[0] == "lembar": lembar(a[1])
    elif a and a[0] in G: gerbang(*a); print(f"ok: {a[0]}")
    elif a: print(__doc__); sys.exit(2)
    else:
        shut = False
        for n, k in enumerate(("hook-bangun", "film-bangun", "film-uji", "kirim")): why = G[k](); print(f"{'SHUT' if why else 'open'}  {k:12s} {why or ''}" if not shut else f"...   {k}"); shut = shut or bool(why)
