"""python3 tools/voice.py <recording> [id|en] [rest in ms, default 20]  -> public/voice.wav (words without a gap between them, peak at 0 dBFS) + public/words.json
User's rule, 1 Jan 2027: "pemotongan jeda antar kata (silent) harus sangat rapat gada celah". The old version let 80-95 ms stand at every pause and he heard it at once; then he heard 0 ms: "ternyata jeda 0 kurang natural, coba 10". Then 20 ms with every word end whole and nothing cut inside a word: "yang lain sudah pas". So 20, never less.
How: every quiet stretch is measured against his own voice (not a fixed level). Between two words only `rest` ms stay, breath goes too. Inside a word nothing is cut, the fading end of a word stays too: cutting those made it sound sped up.
Joins are faded (no click). Then everything is checked again: the longest gap left, and whether all words are still there. Ends with code 1 when a word was lost or a gap is left."""
import difflib, json, os, re, subprocess, sys, wave, numpy as np
src = sys.argv[1]; lang = sys.argv[2] if len(sys.argv) > 2 else None; REST = float(sys.argv[3]) / 1000 if len(sys.argv) > 3 else .02
P = os.path.dirname(os.path.dirname(os.path.abspath(__file__))) + "/public/"; SR = 48000; H = SR // 400   # 2.5 ms
LANTAI, MAKS = 26, .045   # quiet = so many dB under the loud part of the voice; longest gap allowed anywhere
def load(p, sr): return np.frombuffer(subprocess.check_output(["ffmpeg", "-v", "error", "-i", p, "-f", "f32le", "-ac", "1", "-ar", str(sr), "-"]), np.float32).copy()
def tingkat(x): e = np.convolve(x ** 2, np.ones(4 * H) / (4 * H), "same")[::H]; return 10 * np.log10(e + 1e-12)
def runs(m):
    d = np.flatnonzero(np.diff(np.r_[0, m.astype(int), 0])); return [(a, b) for a, b in zip(d[::2], d[1::2])]
_m = None
def dengar(p):
    global _m, lang
    if _m is None: from faster_whisper import WhisperModel; _m = WhisperModel("small", device="cpu", compute_type="int8")
    s, i = _m.transcribe(load(p, 16000), language=lang, word_timestamps=True, beam_size=5); W = [{"w": x.word.strip(), "s": round(float(x.start), 2), "e": round(float(x.end), 2)} for q in s for x in q.words]; lang = lang or i.language; return W
def celah(x, W):
    """quiet stretches in seconds: (from, to, between two words?)"""
    L = tingkat(x); atas = np.percentile(L[L > L.max() - 45], 85); q = L < atas - LANTAI; t = H / SR
    # breath: an island between two quiet stretches, under 0.45 s, clearly softer than speech and without a voice in it (the energy lies high)
    R = runs(q)
    for (a, b), (c, d) in zip(R, R[1:]):
        if .04 < (c - b) * t < .45 and (b - a) * t > .03 and (d - c) * t > .03 and L[b:c].max() < atas - 9:
            s = np.abs(np.fft.rfft(x[b * H:c * H] * np.hanning((c - b) * H))) ** 2; f = np.fft.rfftfreq((c - b) * H, 1 / SR)
            if s[(f > 90) & (f < 500)].sum() < .35 * s[(f > 90) & (f < 9000)].sum() and not any(w["s"] + .03 < (b + c) / 2 * t < w["e"] - .03 for w in W): q[b:c] = True
    B = [0.] + [(p["e"] + n["s"]) / 2 for p, n in zip(W, W[1:])] + [len(x) / SR]; E = [(p["e"] - .12, n["s"] + .12) for p, n in zip(W, W[1:])]
    return [(a * t, b * t, a < 3 or b > len(q) - 3 or any(u <= (b * t) and v >= (a * t) for u, v in E)) for a, b in runs(q) if (b - a) * t > .006]
def desis(x, W):
    """end of a clause: a long s, sh or f ("hairs.", 130 ms) with a small hole before it is heard as a pause although it is no silence (user, 1 Jan 2027). The hole goes to 10 ms, the hiss to 75 ms; only behind a comma or full stop"""
    L = tingkat(x); atas = np.percentile(L[L > L.max() - 45], 85); t = H / SR; n = 4 * H; f = np.fft.rfftfreq(n, 1 / SR); w = np.hanning(n); hi = np.zeros(len(L), bool); o = []
    for i in range(2, len(L) - 3):
        c = x[i * H - 2 * H:i * H + 2 * H]
        if len(c) == n and L[i] > atas - 20: S = np.abs(np.fft.rfft(c * w)) ** 2; hi[i] = S[f > 2500].sum() > .8 * S.sum()
    for a, b in runs(hi):
        if (b - a) * t < .09 or b > len(L) - 24 or not any(re.search(r"[,.;:!?]$", p["w"]) and p["e"] - .1 < (a + b) / 2 * t < q["s"] + .03 for p, q in zip(W, W[1:])): continue
        k = a
        while k > 0 and (L[k - 1] < atas - 17 or a - k < 4) and (a - k) * t < .12: k -= 1
        if (a - k) * t > .03: o += [(k * t, a * t, .01), (a * t, b * t, .075)]   # without the hole the long s is fine, he left those as they were
    return o
JAGA = set()   # words that were damaged in the first go: inside them the short closure of k, t, p stays (35 ms), before and behind them nothing stays
def dalam(a, b, W): return any(W[k]["s"] + .03 < (a + b) / 2 < W[k]["e"] - .03 for k in JAGA if k < len(W))
def rapat(x, W, daftar=celah):
    keep = []; pos = 0.; dur = len(x) / SR
    for a, b, antar in daftar(x, W):
        n = b - a
        if dalam(a, b, W): antar = False
        sisa = antar if type(antar) is float else REST if antar else n
        if n <= sisa + .002: continue
        if a <= .004: u, v = 0., b - .006                       # start of the film: the first word at once
        elif b >= dur - .004: u, v = min(a + .05, b), dur       # the end: the last letter dies away
        else: u, v = a + sisa * .65, b - sisa * .35
        if v > u: keep.append((pos, u)); pos = v
    keep.append((pos, dur)); F = int(.005 * SR); out = np.zeros(0, np.float32)
    for a, b in keep:
        p = x[int(a * SR):int(b * SR)].copy()
        if len(p) < 2 * F: continue
        if len(out) >= F: r = np.linspace(0, 1, F, dtype=np.float32); out[-F:] = out[-F:] * np.sqrt(1 - r) + p[:F] * np.sqrt(r); p = p[F:]
        out = np.r_[out, p]
    T = [(a, b, d) for (a, b), d in zip(keep, np.r_[0, np.cumsum([b - a - .005 for a, b in keep])[:-1]])]; m = lambda t: next((d + max(t - a, 0) for a, b, d in T if t <= b), len(out) / SR)
    return out, [{**w, "s": m(w["s"]), "e": m(w["e"])} for w in W]   # the words move along with the cut
def tulis(x):
    x = x / np.abs(x).max(); w = wave.open(P + "voice.wav", "wb"); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((x * 32767).astype("<i2").tobytes()); w.close(); return x
raw = load(src, SR); awal = len(raw) / SR; g = 20 * np.log10(1 / np.abs(raw).max()); x = tulis(raw); W0 = W = dengar(P + "voice.wav")
n = lambda W: [re.sub(r"[^\w]", "", w["w"].lower()) for w in W]; raw = x
for go in range(3):
    x, W = raw, W0
    for d in (celah, celah, desis): y, W = rapat(x, W, d); x = tulis(y)
    V = W; W = dengar(P + "voice.wav"); a, b = n(W0), n(W); op = [q for q in difflib.SequenceMatcher(None, a, b, autojunk=False).get_opcodes() if q[0] != "equal"]; beda = [(a[i:j], b[k:l]) for _, i, j, k, l in op]
    rusak = {q for _, i, j, k, l in op if "".join(a[i:j]) != "".join(b[k:l]) for q in range(i, j)} - JAGA
    if not rusak: break
    JAGA |= rusak
json.dump(W, open(P + "words.json", "w"), ensure_ascii=False)
kata = sorted(((e - s) * 1000, s) for s, e, antar in celah(x, W) if antar and not dalam(s, e, V) and s > .01 and e < len(x) / SR - .01)[::-1]; sisa = sorted(((e - s) * 1000, s) for s, e, _ in celah(x, W) if s > .01 and e < len(x) / SR - .01)[::-1]
print(f"{awal:.2f} s -> {len(x)/SR:.2f} s, gain {g:+.1f} dB, language {lang} | {len(W)} words, {len(W)/(len(x)/SR):.2f} words a second"); print(" ".join(f"{q['w']}@{q['s']}" for q in W))
print(f"BETWEEN WORDS: {len(kata)} gaps, longest {kata[0][0] if kata else 0:.0f} ms, all together {sum(q[0] for q in kata):.0f} ms"); print(f"SILENCE left (also inside words): longest {sisa[0][0] if sisa else 0:.0f} ms (at {sisa[0][1] if sisa else 0:.2f} s), all together {sum(q[0] for q in sisa):.0f} ms"); print("WORDS:", "all there" if not beda else "heard differently after the cut, listen to these / compare with the script: " + "; ".join(f"{' '.join(i) or '-'} -> {' '.join(j) or '-'}" for i, j in beda))
if kata and kata[0][0] > MAKS * 1000 + 15: print("STOP: a gap is left"); sys.exit(1)
if any(len("".join(i)) - len("".join(j)) > 3 for i, j in beda): print("STOP: a word may be lost, look at that second"); sys.exit(1)
