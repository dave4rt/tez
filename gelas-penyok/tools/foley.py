# Real recordings placed on the frames of a film. No synthesis. Ring buffer: tails run on over the loop.
#   from foley import Foley
#   F = Foley(681)                                   # frames of the film, 30 fps
#   F.play("320330", 114, hit=2.5, a=2.28, b=4.6, db=-9)   # the moment 2.5 s of the clip lies on frame 114; a..b = part that is used
#   F.save("out/sfx.wav")
# Clips: sfx/<id>.wav or .ogg, found with tools/cari_suara.py (CC0 only). db = loudest 40 ms of the part, in dBFS RMS, so clips recorded loud or soft become comparable.
import os, subprocess, sys, numpy as np, wave
SR = 48000
class Foley:
    def __init__(s, frames, folder="sfx", near=.7): s.near = near; s.n = int(frames / 30 * SR); s.o = np.zeros((s.n, 2)); s.send = np.zeros((s.n, 2)); s.ir = None; s.dir = folder; s.c = {}; s.log = []
    def clip(s, k):
        if k not in s.c:
            p = next((q for e in ("wav", "ogg", "flac", "mp3") if os.path.exists(q := f"{s.dir}/{k}.{e}")), None)
            if not p: sys.exit(f"missing {k}: python3 tools/cari_suara.py ambil {k}")
            s.c[k] = np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", p, "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"], capture_output=True, check=True).stdout, "<f4").astype(float)
        return s.c[k]
    def play(s, k, f, hit=None, a=0., b=None, db=-18., fin=.004, fout=.08, hp=30, lp=0, pan=0., rate=1., room=None, shelf=0., tremble=None, near=None, wide=.3):
        """hit = second in the clip that belongs on frame f (default: a). pan = -1..1 or (from, to). rate 1.2 = smaller, higher thing. room = dB into the echo of space(), None = its default, -99 = dry.
        shelf = dB more (or less) above 500 Hz: a phone speaker plays nothing under about 400 Hz. tremble = (times per second, depth 0..1): a voice that shivers.
        near = 0..1, how close to the ear: hiss out, quiet details up, warm body, fine air. wide = 0..1, size of the source: 0 a tap or a voice, .3 a thing, .6 water all around"""
        x = s.clean(k) if (s.near if near is None else near) > 0 else s.clip(k); near = s.near if near is None else near; hit = a if hit is None else hit; x = x[int(a * SR):int((b or len(x) / SR) * SR)].copy()
        if rate != 1: x = np.interp(np.arange(0, len(x) - 1, rate), np.arange(len(x)), x)
        L = len(x); q = np.fft.rfftfreq(L, 1 / SR); H = 1 / np.sqrt(1 + (hp / np.maximum(q, 1e-3)) ** 6)
        if lp: H = H / np.sqrt(1 + (q / lp) ** 4)
        if shelf: H = H * 10 ** (shelf / 20 * (q ** 4 / (q ** 4 + 500. ** 4)))
        x = np.fft.irfft(np.fft.rfft(x) * H, L)
        if near: x = np.fft.irfft(np.fft.rfft(x) * 10 ** (near / 20 * (4.5 * q ** 2 / (q ** 2 + 6500. ** 2) + 2.5 / (1 + (q / 190.) ** 4) - 2.5 * np.exp(-(np.log2(np.maximum(q, 1) / 420) / .7) ** 2))), L)   # air, body, less box
        if near and not tremble:   # what is quiet in the clip comes up, the loud part stays: the detail that ASMR lives on; and what is 34 dB below the loudest moment goes further down, so that there is silence between the sounds
            h = int(.012 * SR); e = np.sqrt(np.convolve(x ** 2, np.hanning(h) / np.hanning(h).sum(), "same")) + 1e-9; d = 20 * np.log10(e / e.max()); up = np.clip(-d * .26, 0, 5) * np.clip((d + 32) / 12, 0, 1) + np.clip((d + 34) * .8, -18, 0); x = x * 10 ** (near * up / 20)
        if tremble: v = np.arange(L) / SR; x = x * (1 - tremble[1] * (.5 + .5 * np.sin(2 * np.pi * tremble[0] * v + 1.3 * np.sin(5 * v))))
        w = int(.04 * SR); e = np.sqrt(np.convolve(x ** 2, np.ones(w) / w, "same")).max(); x *= 10 ** (db / 20) / max(e, 1e-9)
        i, j = min(L, max(1, int(fin * SR))), min(L, max(1, int(fout * SR))); x[:i] *= np.sin(np.linspace(0, np.pi / 2, i)) ** 2; x[-j:] *= np.cos(np.linspace(0, np.pi / 2, j)) ** 2
        t = f / 30 - (hit - a) / rate; ix = (int(round(t * SR)) + np.arange(L)) % s.n; st = s.ears(x, pan, wide)
        for c in (0, 1): np.add.at(s.o[:, c], ix, st[:, c])
        g = 10 ** (((s.wet if room is None else room)) / 20) if s.ir is not None else 0
        if g > 1e-4:
            for c in (0, 1): np.add.at(s.send[:, c], ix, st[:, c] * g)
        s.log.append((t * 30, k, L / SR, db))
    def space(s, left, right, wet=-12., hp=180, length=.6):
        """the echo of a REAL room, taken from two recorded hand claps there: puts clips from many places into one room"""
        s.wet = wet; s.ir = np.zeros((s.n, 2))
        for c, k in enumerate((left, right)):
            x = s.clip(k); i = int(np.abs(x).argmax()); x = x[i:i + int(length * SR)].copy(); L = len(x); q = np.fft.rfftfreq(L, 1 / SR); x = np.fft.irfft(np.fft.rfft(x) / np.sqrt(1 + (hp / np.maximum(q, 1e-3)) ** 4), L); x *= np.linspace(1, 0, L); s.ir[:L, c] = x / np.sqrt((x ** 2).sum())
    def bed(s, k, f0, f1, a, b, db=-46., fade=.4, hp=60):
        """quiet real room tone from f0 to f1 (frames), so that nothing sounds cut out; the part a..b is repeated with cross-fades"""
        d = (f1 - f0) / 30; p = b - a - 1.; t = 0.; assert p >= .5 or d <= b - a, f"bed {k}: the part must be at least 1.5 s long (it is {b - a:.1f} s), otherwise this never ends"
        while t < d - .05: e = min(d, t + p + 1.); s.play(k, f0 + t * 30, a=a, b=a + e - t, db=db, fin=1. if t else fade, fout=1. if e < d else fade, hp=hp, room=-99); t += p
    def clean(s, k):
        """the clip without its own hiss: what is there in the quietest moments is taken out (only when the clip has quiet moments, otherwise the sound itself would suffer)"""
        if (k, 1) in s.c: return s.c[k, 1]
        x = s.clip(k); N, h = 1024, 256; w = np.hanning(N + 1)[:N]; y = np.pad(x, (N, N + h)); X = np.fft.rfft(np.lib.stride_tricks.sliding_window_view(y, N)[::h] * w); A = np.abs(X); e = 20 * np.log10(np.sqrt((A ** 2).mean(1)) + 1e-7); live = e > -75
        if live.sum() < 40 or np.percentile(e[live], 97) - np.percentile(e[live], 8) < 24: s.c[k, 1] = x; return x
        n = np.percentile(A[live], 12, axis=0); n = np.convolve(n, np.ones(5) / 5, "same"); G = np.clip(1 - (1.9 * n / np.maximum(A, 1e-9)) ** 1.5, .2, 1); b = np.pad(G, ((2, 2), (2, 2)), "edge"); G = sum(b[i:i + G.shape[0], j:j + G.shape[1]] for i in range(5) for j in range(5)) / 25
        Y = np.fft.irfft(X * G, N) * w; z = np.zeros(len(y)); u = np.zeros(len(y))
        for i in range(len(Y)): z[i * h:i * h + N] += Y[i]; u[i * h:i * h + N] += w ** 2
        s.c[k, 1] = (z / np.maximum(u, .3))[N:N + len(x)]; return s.c[k, 1]
    def ears(s, x, pan, wide):
        """two ears instead of a volume knob: low tones arrive later at the far ear, high tones are shaded by the head. On a phone (both channels together) nothing gets lost"""
        L = len(x); n = L + 960; X = np.fft.rfft(x, n); q = np.fft.rfftfreq(n, 1 / SR); p0, p1 = pan if isinstance(pan, tuple) else (pan, pan); lo = 1 / (1 + (q / 750.) ** 4)
        def side(p):
            far = 10 ** (-abs(p) * (2 + 9 * q ** 2 / (q ** 2 + 1800. ** 2)) / 20) * np.exp(-2j * np.pi * q * .00062 * np.sin(abs(p) * np.pi / 2) * lo); near = 10 ** (abs(p) * 2 / 20); a, b = np.fft.irfft(X * near, n)[:L], np.fft.irfft(X * far, n)[:L]; return np.stack([b, a] if p > 0 else [a, b], 1)
        o = side(p0) if p0 == p1 else side(p0) * np.linspace(1, 0, L)[:, None] + side(p1) * np.linspace(0, 1, L)[:, None]
        if wide: r = np.random.default_rng(5); v = r.normal(size=720) * np.exp(-np.arange(720) / 170); V = np.fft.rfft(v / np.sqrt((v ** 2).sum()), n) / np.sqrt(1 + (450 / np.maximum(q, 1)) ** 4); d = np.fft.irfft(X * V, n)[:L] * wide; o = o + np.stack([d, -d], 1)
        return o
    def onsets(s, k, a=0., b=None, least=.12):
        """seconds of the separate drops/hits in a clip"""
        x = s.clip(k)[int(a * SR):int((b or 1e9) * SR) if b else None]; h = int(.005 * SR); e = np.array([np.abs(x[i:i + h]).max() for i in range(0, len(x) - h, h)]); o = []
        for i in range(4, len(e) - 1):
            if e[i] > 5 * np.median(e[max(0, i - 24):i + 24]) and e[i] >= e[max(0, i - 6):i + 7].max() and (not o or i - o[-1][0] > least / .005): o.append((i, e[i]))
        return [(round(a + i * .005, 3), round(20 * np.log10(v + 1e-9), 1)) for i, v in o]
    def phone(s, voice, rows):
        """what is left on a phone speaker: rows = (name, from, to) in frames; effect minus voice above 500 Hz. Wanted: -4 to -12 for things that must be heard. Run it after mix.py"""
        a, b = [np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", p, "-af", "highpass=f=500:p=2,highpass=f=500:p=2", "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"], capture_output=True, check=True).stdout, "<f4") for p in ("out/sfx_in_mix.wav", voice)]; d = lambda x, i, j: 20 * np.log10(np.sqrt((x[int(i / 30 * SR):int(j / 30 * SR)] ** 2).mean()) + 1e-9)
        for n, i, j in rows: g = d(a, i, j) - d(b, i, j); print(f"{n:18} {i:4}-{j:<4} {g:+6.1f} dB", "  too weak on a phone" if g < -14 else "  covers the voice" if g > -1 else "")
    def save(s, p):
        m = s.o + (np.stack([np.fft.irfft(np.fft.rfft(s.send[:, c]) * np.fft.rfft(s.ir[:, c]), s.n) for c in (0, 1)], 1) if s.ir is not None else 0); pk = abs(m).max(); m = m * min(1, .97 / pk); W = wave.open(p, "wb"); W.setnchannels(2); W.setsampwidth(2); W.setframerate(SR); W.writeframes((m * 32767).astype("<i2").tobytes()); W.close()
        print(f"{len(s.log)} recordings placed, peak {20 * np.log10(pk):.1f} dB, step at the loop {abs(m[0] - m[-1]).max():.3f}")
