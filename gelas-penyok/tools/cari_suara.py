#!/usr/bin/env python3
"""Real recordings for the effects track: search, download, look, let a model listen. Only CC0 (public domain: free, also in monetised videos).
Source: FSD50K, 51,000 Freesound clips checked by people, 19,900 of them CC0. The first call downloads the list (27 MB) into ~/.cache/fsd50k.
  python3 tools/cari_suara.py cari "bucket" "water|pour" [-x "music|synth"] [-n 20]   every pattern must fit title or tags (English, regular expressions)
  python3 tools/cari_suara.py ambil 418417 199453            download into sfx/ and write the source into sfx/SUMBER.txt; refuses clips that are not CC0
  python3 tools/cari_suara.py lihat out/suara.jpg 418417 270383:3:5      spectrum + waveform of clips or parts (id:from:to), to find the exact second
  python3 tools/cari_suara.py nilai 117302 333350            how fit for ASMR: silence (want over 40 dB), fine detail 5-14 kHz (want over -15), clipping (want 0)
  python3 tools/cari_suara.py dengar 418417 270383:3:5 out/sfx.wav:0:1   what a sound model (AudioSet, 90 MB) hears in it, in per cent"""
import json, os, re, subprocess, sys
import numpy as np
from concurrent.futures import ThreadPoolExecutor
C = os.path.expanduser("~/.cache/fsd50k"); H = "https://huggingface.co/"; B = H + "datasets/Fhrozen/FSD50k/resolve/main/"; M = H + "Xenova/ast-finetuned-audioset-10-10-0.4593/resolve/main/"; DIR = "sfx"
def get(u, p, t=90):
    if os.path.exists(p) and os.path.getsize(p) > 2000: return True
    os.makedirs(os.path.dirname(p) or ".", exist_ok=True); r = subprocess.run(["curl", "-sL", "--fail", "-m", str(t), "-o", p + ".part", u]).returncode
    if r == 0: os.replace(p + ".part", p)
    return r == 0
def clips():
    D = {}
    for s in ("dev", "eval"):
        if not get(f"{B}metadata/{s}_clips_info_FSD50K.json", f"{C}/{s}.json"): sys.exit("the list could not be downloaded: huggingface.co must be reachable")
        D.update({k: (s, v) for k, v in json.load(open(f"{C}/{s}.json")).items()})
    return D
cc0 = lambda v: "publicdomain/zero" in v["license"]
def find(k): return next((p for e in ("wav", "ogg", "flac", "mp3") if os.path.exists(p := f"{DIR}/{k}.{e}")), None)
def part(a, sr):
    k, *t = a.split(":"); p = k if "." in k else find(k)
    if not p: sys.exit(f"{k} is not in {DIR}/: ambil {k}")
    x = np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", p, "-ac", "1", "-ar", str(sr), "-f", "f32le", "-"], capture_output=True, check=True).stdout, "<f4").astype(float); t0 = float(t[0]) if t else 0.; return x[int(t0 * sr):int(float(t[1]) * sr) if len(t) > 1 else None], t0
def cari(a):
    no = a[a.index("-x") + 1] if "-x" in a else ""; n = int(a[a.index("-n") + 1]) if "-n" in a else 20; need = [w for i, w in enumerate(a) if not w.startswith("-") and (i == 0 or a[i - 1] not in ("-x", "-n"))]; o = []
    for k, (s, v) in clips().items():
        t = v["title"].lower(); w = t + " " + " ".join(v["tags"]).lower()
        if cc0(v) and all(re.search(r, w) for r in need) and not (no and re.search(no, w)): o.append((-sum(bool(re.search(r, t)) for r in need), k, v["title"][:56], " ".join(re.sub("<[^>]*>", "", v["description"]).split())[:110]))
    print(len(o), "CC0 clips"); [print(*x[1:], sep=" | ") for x in sorted(o)[:n]]
def ambil(ids):
    D = clips(); bad = [k for k in ids if k not in D or not cc0(D[k][1])]; ids = [k for k in ids if k not in bad]; os.makedirs(DIR, exist_ok=True)
    with ThreadPoolExecutor(6) as p: ok = list(p.map(lambda k: bool(find(k)) or get(f"{B}clips/{D[k][0]}/{k}.wav", f"{DIR}/{k}.wav"), ids))
    f = f"{DIR}/SUMBER.txt"; old = open(f).read() if os.path.exists(f) else "Real recordings from freesound.org, all CC0 1.0 (public domain)\n"
    open(f, "w").write(old + "".join(f"{k} | {D[k][1]['title'].strip()} | {D[k][1]['uploader']} | CC0 | https://freesound.org/s/{k}/\n" for k, g in zip(ids, ok) if g and f"\n{k} |" not in old)); print("have:", [k for k, g in zip(ids, ok) if g], "| not CC0 or unknown, not taken:", bad, "| failed:", [k for k, g in zip(ids, ok) if not g])
def lihat(a):
    from PIL import Image, ImageDraw
    out, *a = a; W, N, sr = 460, 1024, 44100; I = Image.new("RGB", (W * 4, 200 * ((len(a) + 3) // 4)), "#111"); d = ImageDraw.Draw(I); ys = np.searchsorted(np.fft.rfftfreq(N, 1 / sr), np.geomspace(60, 18000, 130)).clip(0, N // 2)
    for i, k in enumerate(a):
        x, t0 = part(k, sr); L = len(x) / sr; X, Y = i % 4 * W, i // 4 * 200; x = np.pad(x, (0, N)); g = np.stack([x[int(c):int(c) + N] for c in np.linspace(0, len(x) - N, W)]); S = 20 * np.log10(np.abs(np.fft.rfft(g * np.hanning(N)))[:, ys].T[::-1] / 256 + 1e-7); q = ((S + 100) / 80).clip(0, 1)
        I.paste(Image.fromarray((np.stack([q ** .8, q ** 2, (1 - q) * q * 1.6], -1) * 255).astype("u1")), (X, Y + 16)); d.text((X + 3, Y + 2), f"{k}  {L:.1f} s  peak {20 * np.log10(np.abs(x).max() + 1e-9):.0f} dB", fill="white"); st = next(s for s in (.1, .2, .5, 1, 2, 5, 10) if L / s < 11 or s == 10)
        for c, w in enumerate(np.array_split(np.abs(x[:int(L * sr)]), W)): v = 24 * w.max() if len(w) else 0; d.line((X + c, Y + 173 - v, X + c, Y + 173 + v), fill="#6cf")
        for s in np.arange(0, L, st): d.line((X + s / L * W, Y + 144, X + s / L * W, Y + 150), fill="yellow"); d.text((X + s / L * W + 2, Y + 134), f"{s + t0:g}", fill="yellow")
    I.save(out, quality=88); print(out)
def dengar(a):
    import onnxruntime as ort
    if not (get(M + "config.json", f"{C}/ast.json") and get(M + "onnx/model_quantized.onnx", f"{C}/ast.onnx", 170)): sys.exit("the model could not be downloaded")
    L = json.load(open(f"{C}/ast.json"))["id2label"]; S = ort.InferenceSession(f"{C}/ast.onnx"); sr = 16000; mel = lambda f: 1127 * np.log(1 + f / 700); m = np.linspace(mel(20), mel(8000), 130); fm = mel(np.arange(257) * sr / 512); F = np.maximum(0, np.minimum((fm[None] - m[:-2, None]) / (m[1:-1] - m[:-2])[:, None], (m[2:, None] - fm[None]) / (m[2:] - m[1:-1])[:, None]))
    for k in a:
        x, _ = part(k, sr); x = np.pad(x, (0, max(0, 1200 - len(x)))); x = x / (np.abs(x).max() + 1e-9) * .5; g = np.stack([x[i:i + 400] for i in range(0, len(x) - 400, 160)][:1024]); g = g - g.mean(1, keepdims=True); g = np.concatenate([g[:, :1] * .03, g[:, 1:] - .97 * g[:, :-1]], 1) * np.hanning(400)
        E = np.log(np.maximum(np.abs(np.fft.rfft(g, 512)) ** 2 @ F.T, 1.19e-7)); E = (np.pad(E, ((0, 1024 - len(E)), (0, 0))) + 4.2677393) / 9.1379948; p = 1 / (1 + np.exp(-S.run(None, {S.get_inputs()[0].name: E[None].astype("f4")})[0][0])); print(f"{k:24}", ", ".join(f"{L[str(i)]} {p[i] * 100:.0f}" for i in np.argsort(-p)[:4]), flush=True)
def nilai(a):
    for k in a:
        sr = 48000; x, _ = part(k, sr); h = 960; n = max(1, len(x) // h); g = x[:n * h].reshape(n, h); e = 20 * np.log10(np.sqrt((g ** 2).mean(1)) + 1e-7); top, low = np.percentile(e, 97), np.percentile(e, 8); s = (np.abs(np.fft.rfft(g[e >= top - 12] * np.hanning(h))) ** 2).mean(0); f = np.fft.rfftfreq(h, 1 / sr); band = lambda u, v: 10 * np.log10(s[(f >= u) & (f < v)].sum() + 1e-14)
        q, d, c = top - low, band(5000, 14000) - band(150, 5000), (np.abs(x) > .985).mean() * 100; print(f"{k:22} silence {q:4.0f} dB  detail {d:+4.0f} dB  clipped {c:.1f} %  ", "good" if q > 40 and d > -15 and c < .05 else "noisy or no quiet moment" if q <= 40 else "dull" if d <= -15 else "clipped")
if __name__ == "__main__":
    c = {"cari": cari, "ambil": ambil, "lihat": lihat, "nilai": nilai, "dengar": dengar}
    if len(sys.argv) < 3 or sys.argv[1] not in c: sys.exit(__doc__)
    c[sys.argv[1]](sys.argv[2:])
