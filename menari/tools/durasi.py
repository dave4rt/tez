"""How long does a narration last? For the agent narator (reference/NARASI.md). Needs nothing but Python, works outside a project too.
  python3 tools/durasi.py naskah.txt [target seconds] [id|en]        a script nobody has spoken yet: estimate in the user's own pace
  python3 tools/durasi.py public/words.json [target seconds] [id|en]    a recording after tools/voice.py: the real seconds
  python3 tools/durasi.py - 45 < naskah.txt                          from the pipe
Prints every sentence with its seconds, the total, how many words must go or may come for the target, the end of the hook, the clauses of long sentences, school-book words,
and what breaks the user's rules (28 Dec 2026): colons, too many full stops, a short statement behind the hook, short sentences, long clauses.
Pace: measured on the user's own recordings after voice.py (dead air cut): 4 Indonesian films (548 words, 183 s), 2 English ones (252 words, 73 s). Each film predicted from the others: off by 0-9 %, English 3-6 %. Say "plus minus 10 %".
"""
import json, re, sys
STIFF = r"(?i)\b(merupakan|berfungsi|memerangkap|terdapat|yaitu|dalam waktu|keadaan menjadi|adalah dengan|therefore|furthermore|functions as|in order to)\b"
A=["nol","satu","dua","tiga","empat","lima","enam","tujuh","delapan","sembilan","sepuluh","sebelas"]
def idn(n):
    if n<12: return A[n]
    if n<20: return A[n-10]+" belas"
    for d,w,s in ((10**9,"miliar",0),(10**6,"juta",0),(1000,"ribu","seribu"),(100,"ratus","seratus"),(10,"puluh",0)):
        if n>=d: q,r=divmod(n,d); return (s if s and q==1 else idn(q)+" "+w)+(" "+idn(r) if r else "")
E1="zero one two three four five six seven eight nine ten eleven twelve thirteen fourteen fifteen sixteen seventeen eighteen nineteen".split(); E2="x x twenty thirty forty fifty sixty seventy eighty ninety".split()
def en(n):
    if n<20: return E1[n]
    if n<100: return E2[n//10]+(" "+E1[n%10] if n%10 else "")
    for d,w in ((10**9,"billion"),(10**6,"million"),(1000,"thousand"),(100,"hundred")):
        if n>=d: q,r=divmod(n,d); return en(q)+" "+w+(" "+en(r) if r else "")
def suku(tok,lang):
    t=tok.lower(); x=""
    m=re.search(r"\d[\d.,]*",t)
    if m:
        d=m.group(0).rstrip(".,"); th="." if lang=="id" else ","
        p=re.split(r"[.,]",d); whole=int("".join(p)) if all(len(q)==3 for q in p[1:]) else None
        f=idn if lang=="id" else en
        x=f(whole) if whole is not None else f(int(p[0]))+(" koma " if lang=="id" else " point ")+" ".join(f(int(c)) for c in "".join(p[1:]))
        t=t.replace(m.group(0)," "+x+" ").replace("$"," dolar " if lang=="id" else " dollars ").replace("%"," persen " if lang=="id" else " percent ")
    n=0
    for w in re.findall(r"[a-z']+",t):
        w=w.replace("'","")
        if lang=="id":
            k=len(re.findall(r"[aeiou]",w)); k-=len(re.findall(r"(?:ai|au|oi)$",w)); k=max(1,k)
        else:
            k=len(re.findall(r"[aeiouy]+",w)); k-= bool(re.search(r"[^aeiouyl]e$|[^aeiouytd]ed$|[^aeiouycsxzgh]es$",w)) and k>1; k=max(1,k)
        n+=k
    return n

RAPAT = .945   # the cut of 1 Jan 2027 (20 ms between words): his recordings are 5-6 % shorter than with the old voice.py, measured on 2
def lama(words, lang):   # seconds of one sentence, spoken by him
    s = sum(suku(w, lang) for w in words); k = sum(w[-1] in ",;:" for w in words)
    return RAPAT * (.128 * s + .203 * k + .014 if lang == "id" else .104 * s + .113 * len(words) + .316)
def bahasa(text): return "en" if len(re.findall(r"(?i)\b(the|you|and|is|of|to|a)\b", text)) > len(re.findall(r"(?i)\b(yang|di|dan|ini|itu|kamu|dia|ke)\b", text)) else "id"
def kalimat(W, key=lambda w: w):
    out, c = [], []
    for w in W:
        c.append(w)
        if re.search(r"[.!?][\"'”’)]*$", key(w)): out.append(c); c = []
    return out + ([c] if c else [])
def anak(c, key=lambda w: w):   # clauses of one sentence
    out, d = [], []
    for w in c:
        d.append(w)
        if key(w)[-1] in ",;:": out.append(d); d = []
    return out + ([d] if d else [])
def hitung(src, target=None, lang=None):
    raw = sys.stdin.read() if src == "-" else open(src, encoding="utf-8").read(); real = src.endswith(".json"); rows = []
    if real:
        W = json.loads(raw); lang = lang or bahasa(" ".join(w["w"] for w in W)); S = kalimat(W, lambda w: w["w"]); K = [[(d[0]["s"], d[-1]["e"], [w["w"] for w in d]) for d in anak(c, lambda w: w["w"])] for c in S]
        for c in S: rows.append((c[0]["s"], c[-1]["e"], [w["w"] for w in c]))
    else:
        W = [w for w in raw.split() if re.search(r"\w", w)]; lang = lang or bahasa(raw); t = 0; K = []
        for c in kalimat(W):
            d = lama(c, lang); rows.append((t, t + d, c)); P = anak(c); L = [lama(p, lang) for p in P]; u = t; K.append([])
            for p, l in zip(P, L): v = u + l * d / sum(L); K[-1].append((u, v, p)); u = v
            t += d
    if not rows: sys.exit("no words found")
    n = sum(len(c) for *_, c in rows); T = rows[-1][1]; pace = n / T; print(f"{'REAL seconds' if real else 'ESTIMATE in his pace, plus minus 10 %'}, language {lang}")
    for i, k in enumerate(K, 1):
        print(f"  sentence {i}")
        for a, b, c in k: print(f"  {a:5.1f}-{b:5.1f} s  {100 * a / T:3.0f} %  {len(c):2d} words  {' '.join(c)}")
    print(f"TOTAL {T:.1f} s" + ("" if real else f" (between {.9 * T:.0f} and {1.1 * T:.0f} s)") + f", {n} words, {len(rows)} sentences, {pace:.2f} words per second")
    print(f"HOOK (first full stop) ends at {rows[0][1]:.1f} s, {len(rows[0][2])} words | LAST CLAUSE begins at {100 * K[-1][-1][0] / T:.0f} % of the film")
    if target:
        x = round((T - target) * pace); print(f"TARGET {target:g} s: " + ("fits (within 5 %)" if abs(T - target) <= .05 * target else f"{T - target:.1f} s too long, about {x} words must go" if x > 0 else f"{target - T:.1f} s too short, room for about {-x} words (a new turn, never filler)"))
    if any(w[-1] in ":;" for *_, c in rows for w in c): print("  LOOK colon or semicolon: write a comma and a connector")
    if len(rows) > 5: print(f"  LOOK {len(rows)} full stops: aim for 2 (after the hook, at the end; fakta unik style 4-5), join the rest with commas and connectors")
    for i, (a, b, c) in enumerate(rows, 1):
        if i > 1 and len(c) < 10: print(f"  LOOK sentence {i}: only {len(c)} words" + (", a short statement right behind the hook" if i == 2 else "") + ", it sounds like the end of the video: " + " ".join(c))
    for k in K:
        for a, b, c in k:
            if len(c) > 20: print(f"  LOOK clause of {len(c)} words, too long for a child of class 6: " + " ".join(c))
    if (q := re.findall(STIFF, " ".join(w for *_, c in rows for w in c))): print("  LOOK school-book words: " + ", ".join(dict.fromkeys(w.lower() for w in q)))
    return T
if __name__ == "__main__":
    a = sys.argv[1:]
    if not a or a[0] in ("-h", "--help"): print(__doc__); sys.exit(0)
    hitung(a[0], next((float(x) for x in a[1:] if re.fullmatch(r"\d+(\.\d+)?", x)), None), next((x for x in a[1:] if x in ("id", "en")), None))
