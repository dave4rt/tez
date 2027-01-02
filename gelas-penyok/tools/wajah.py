# python3 tools/wajah.py out/silent.mp4 [facts.wajah.json]   -> does a face glitch? Holds every face still (eyes and mouth always on the same pixels) and compares it with the frame before.
# Finds: patches of shadow or colour that jump over the skin, skin that changes colour with the expression, expressions and blinks that are too short, a face that pops. Exit 1 on errors.
# Pictures: out/wajah_salah.jpg = every fault, before | after | difference;  out/wajah_semua_N.jpg = all faces held still. LOOK at them.
import json, os, re, subprocess, sys, numpy as np
from PIL import Image, ImageDraw, ImageFont
from scipy import ndimage as nd
W, H, EY, EX = 96, 104, 34, (36, 60)   # the held face: eyes on row 34, columns 36 and 60; 1 pixel = 2.6 mm
yy, xx = np.mgrid[0:H, 0:W].astype(float); SKIN = (np.abs(xx - 48) < 23) & (yy > 30) & (yy < 68) & (((xx - 48) / 24) ** 2 + ((yy - 42) / 29) ** 2 < 1); FT = ImageFont.load_default(15)
MOUTH = (np.abs(xx - 48) < 17) & (np.abs(yy - 59) < 14); EYES = (np.abs(yy - 33) < 9) & (np.abs(xx - 48) < 24); CHEEK = SKIN & ~MOUTH & ~EYES; RIM = (np.abs(xx - 48) < 20) & (((yy > 3) & (yy < 19)) | ((yy > 82) & (yy < 98)))   # beanie or hair, and collar: they stand in the same light as the skin
def parts(n): m = re.match(r"([\w>:.]*?)(?:\+(\w+))?(?:~([\d.]+))?\|?$", n.replace("blink", "flat~1") if n == "blink" else n); return m.group(1), m.group(2) or "", float(m.group(3) or 0)
def hold(im, p):   # affine: eyes and mouth of the picture onto fixed places
    h, w = im.shape[:2]; src = np.array([[q[0] * w, q[1] * h, 1] for q in p]); dst = np.array([[EX[0], EY], [EX[1], EY], [48, EY + 24.4]]); M = np.linalg.solve(np.c_[dst, np.ones(3)], src[:, :2]); X = xx[..., None] * M[0] + yy[..., None] * M[1] + M[2]
    return np.stack([nd.map_coordinates(im[..., c], [X[..., 1] - .5, X[..., 0] - .5], order=1, mode="nearest") for c in range(3)], -1), (X[..., 0] < 3) | (X[..., 1] < 3) | (X[..., 0] > w - 4) | (X[..., 1] > h - 4)
def around(G):   # what is not skin and touches the rim of the face: air, collar, beanie
    s = G.sum(-1, keepdims=True) + 9; c = G / s; m = np.median(c[(np.abs(xx - 48) < 10) & (np.abs(yy - 46) < 5)], 0); lab, n = nd.label((np.abs(c - m).sum(-1) > .075) | ~SKIN); return nd.binary_dilation(lab == lab[0, 0], iterations=3)
def covered(c): g = np.array([int(q) for q in c]).reshape(10, 9).astype(float); g = nd.maximum_filter(g, 3); X = (xx - 48) * .00258; Y = -(yy - EY) * .00258; return nd.map_coordinates(g, [(.03 - Y) / .016, (X + .064) / .016], order=0, mode="nearest") > .5
def tone(o, G, cov):   # how much the skin changed its colour since `o` beyond what the light did to beanie and collar (log per channel), and how sure that is
    s = CHEEK & ~cov & ~o[2]; R = np.log((G + 8) / (o[1] + 8))
    if s.sum() < 80: return None
    k = np.median(R[RIM], 0); return np.median(R[s], 0) - k, np.median(np.abs(R[RIM] - k))
def check(video, facts):
    F = {q["f"]: q["faces"] for q in json.load(open(facts))}; pr = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries", "stream=width,height", "-of", "csv=p=0", video], capture_output=True, text=True).stdout.strip().split(",")[:2]; w, h = map(int, pr); O = os.path.dirname(video) or "."
    ff = subprocess.Popen(["ffmpeg", "-v", "error", "-i", video, "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], stdout=subprocess.PIPE); last = {}; bad = {}; notes = []; strip = []; seen = 0; past4 = {}; hist = {}; f = -1
    while True:
        b = ff.stdout.read(w * h * 3); f += 1
        if len(b) < w * h * 3: break
        im = None
        for q in F.get(f, []):
            if q["size"] < 26: continue   # smaller than about 60 pixels wide: nobody sees it
            if im is None: im = np.frombuffer(b, np.uint8).reshape(h, w, 3)
            P = np.array(q["p"]); x0, x1 = max(0, int(P[:, 0].min() * w - q["size"] * 2 * w / 1080)), int(P[:, 0].max() * w + q["size"] * 2 * w / 1080); y0, y1 = max(0, int(P[:, 1].min() * h - q["size"] * 2 * w / 1080)), int(P[:, 1].max() * h + q["size"] * 2 * w / 1080); cut = im[y0:y1, x0:x1].astype(np.float32); k = max(1, int(q["size"] * w / 1080 / 26))
            if min(cut.shape[:2]) < 8: continue
            if k > 1: cut = nd.uniform_filter(cut, (k, k, 0))
            pp = [[(a[0] * w - x0) / cut.shape[1], (a[1] * h - y0) / cut.shape[0]] for a in q["p"]]; A, out = hold(cut, pp); G = nd.gaussian_filter(A, (1.3, 1.3, 0)); cov = covered(q["cov"]) | nd.binary_dilation(out, iterations=3) | around(G); seen += 1; i = q["i"]; hist.setdefault(i, []).append((f, q["face"], q["size"]))
            if f % 3 == 0 and q["size"] > 40: strip.append((f, i, A.astype(np.uint8)))
            z = last.get(i); last[i] = (f, q, G, cov, A)
            if not z or z[0] != f - 1: past4[i] = [(q, G, cov)]; continue
            jump = (np.abs(np.array(z[1]["p"]) - P) * [1080, 1920]).max() / q["size"]; a, c = parts(z[1]["face"]), parts(q["face"])
            if jump > .5 or max(q["size"], z[1]["size"]) / min(q["size"], z[1]["size"]) > 1.07 or abs(q["facing"] - z[1]["facing"]) > .06: past4[i] = [(q, G, cov)]; continue   # cut or fast flight: nobody can see it
            past4[i] = (past4[i] + [(q, G, cov)])[-5:]; o = past4[i][0]; ch = {n[0]['face'] for n in past4[i]}; tn = tone(o, G, cov) if o[0].get('paint') == q.get('paint') else None
            if tn:
                d = tn[0]; hue = np.abs(d - d.mean()).max(); os.environ.get("RINCI") and print(f"  tone {f} {len(ch)} {np.abs(d).max():.3f} {hue:.3f} {tn[1]:.3f}")
                if tn[1] < .06 and (hue > .05 and tn[1] < .04 or len(ch) > 1 and np.abs(d).max() > (.11 if q.get('paint') else .07)):   # soot on the cheeks moves with the expression
                    bad.setdefault('tone', []).append((f, i, 0, float(np.abs(d).max() * 130), f"{o[0]['face'].strip('|') or 'flat'} -> {q['face'].strip('|') or 'flat'}", z[4], A, np.zeros((H, W))))
            ok = SKIN & ~cov & ~z[3]
            if a[1] != c[1]: ok &= ~MOUTH
            if a[2] != c[2]: ok &= ~EYES
            if a[0] != c[0]: ok &= CHEEK
            if ok.sum() < 250: continue
            best = None
            for dy in (-1, 0, 1):      # the grid of the low-poly look moves the face by a pixel: that is no fault
                for dx in (-1, 0, 1):
                    B = np.roll(z[2], (dy, dx), (0, 1)); e = np.abs(B - G).mean(-1)[ok].mean()
                    if best is None or e < best[0]: best = (e, B)
            B = best[1]; r = (G.mean(-1) + 4) / (B.mean(-1) + 4); X = np.c_[np.ones(ok.sum()), (xx[ok] - 48) / 24, (yy[ok] - 44) / 24]; wgt = np.ones(len(X))
            for _ in range(4): co = np.linalg.lstsq(X * wgt[:, None], r[ok] * wgt, rcond=None)[0]; e = np.abs(r[ok] - X @ co); wgt = 1 / (1 + (e / .02) ** 2)   # light that changes softly over the whole face (fire, clouds) is allowed
            gain = co[0] + co[1] * (xx - 48) / 24 + co[2] * (yy - 44) / 24; g1, b1 = G.mean(-1), B.mean(-1) * gain; past = lambda u, v: np.maximum(u - nd.maximum_filter(v, 3), nd.minimum_filter(v, 3) - u).clip(0)   # an edge that moves by one pixel is no fault, a patch where there was none is one
            m = np.maximum(past(g1, b1), past(b1, g1)) * ok; hot = (m > (7 if a[0] == c[0] else 14) * (1.5 if q.get("paint") else 1)) & (abs(co[0] - 1) + abs(co[1]) + abs(co[2]) < .2); lab, n = nd.label(hot)   # soot and scratches have more edges; no fault while the light itself sweeps over him
            big = max((int((lab == j).sum()) for j in range(1, n + 1)), default=0);
            if big >= 11:
                j = max(range(1, n + 1), key=lambda j: (lab == j).sum()); cy, cx = nd.center_of_mass(lab == j); os.environ.get("RINCI") and print(f"  frame {f}: {big} pixels, peak {m.max():.0f}, paint {q.get('paint')}"); where = ("forehead" if cy < 24 else "eyes" if cy < 42 else "nose and cheeks" if cy < 52 else "mouth and chin") + (" (left in the picture)" if cx < 40 else " (right in the picture)" if cx > 56 else ""); bad.setdefault("patch", []).append((f, i, big, float(m.max()), where, z[4], A, m))
    E, Wn = [], []
    def runs(v): o = []; [o[-1].__setitem__(1, x) if o and x - o[-1][1] <= 2 else o.append([x, x]) for x in sorted(set(v))]; return ", ".join(str(a) if a == b else f"{a}-{b}" for a, b in o)
    v = bad.get("patch", [])
    if v: (E if len(v) >= 2 and any(sum(0 <= z[0] - q[0] < 30 for z in v) >= 2 for q in v) else Wn).append(f"FACE GLITCH: patches jump over the skin in {len(v)} frames ({', '.join(sorted({q[4] for q in v}))}): frame {runs([q[0] for q in v])}")
    v = bad.get("tone", [])
    if v: E.append(f"FACE CHANGES COLOUR while beanie and collar do not: frame {runs([q[0] for q in v])}; worst " + "; ".join(f"frame {q[0]} {q[4]} ({q[3]:.0f} levels)" for q in sorted(v, key=lambda q: -q[3])[:4]))
    for i, h_ in hist.items():
        run = []; bl = []
        for f_, n, s in h_:
            a = parts(n)
            if run and run[-1][0] == a[0] and f_ - run[-1][2] <= 1: run[-1][2] = f_
            else: run.append([a[0], f_, f_])
            if a[2] >= .9: (bl[-1].__setitem__(1, f_) if bl and f_ - bl[-1][1] <= 1 else bl.append([f_, f_]))
        s = [q[1] for p, q, n in zip(run, run[1:], run[2:]) if q[2] - q[1] < 7 and ">" not in q[0] and q[1] - p[2] <= 1 and n[1] - q[2] <= 1]; s and Wn.append(f"expression shorter than 8 frames, looks like a glitch: frame {runs(s)}")
        for p, q in zip(bl, bl[1:]): q[0] - p[1] < 18 and Wn.append(f"blinks twice within {q[0] - p[1]} frames: frame {q[0]}")
        for q in bl: q[1] - q[0] > 9 and Wn.append(f"eyes shut for {q[1] - q[0] + 1} frames: frame {q[0]}")
    for g in os.listdir(O):
        if re.match(r"wajah_(salah|semua_\d+)\.jpg$", g): os.remove(f"{O}/{g}")
    allb = sorted(bad.get("patch", []) + bad.get("tone", []), key=lambda q: -q[2] - q[3])[:24]
    if allb:
        S = Image.new("RGB", (4 * 480, -(-len(allb) // 4) * 188), "#222"); d = ImageDraw.Draw(S)
        for n, q in enumerate(sorted(allb, key=lambda q: q[0])):
            x, y = n % 4 * 480, n // 4 * 188; heat = np.stack([np.clip(q[7] * 8, 0, 255)] * 3, -1).astype(np.uint8)
            for k, a in enumerate((q[5], q[6], heat)): S.paste(Image.fromarray(np.clip(a, 0, 255).astype(np.uint8)).resize((156, 169), Image.NEAREST), (x + k * 158, y + 18))
            d.text((x + 3, y), f"frame {q[0]-1} | {q[0]} | difference: {q[4]}"[:62], fill="#fd0", font=FT)
        S.save(f"{O}/wajah_salah.jpg", quality=90)
    for k in range(0, len(strip), 160):
        S = Image.new("RGB", (20 * 96, 8 * 118)); d = ImageDraw.Draw(S)
        for n, (g, i, a) in enumerate(strip[k:k+160]): S.paste(Image.fromarray(a), (n % 20 * 96, n // 20 * 118 + 14)); d.text((n % 20 * 96 + 2, n // 20 * 118 - 2), str(g), fill="#fd0", font=FT)
        S.save(f"{O}/wajah_semua_{k//160+1}.jpg", quality=88)
    return E, Wn, seen
if __name__ == "__main__":
    V = sys.argv[1]; J = sys.argv[2] if len(sys.argv) > 2 else V.replace(".mp4", ".wajah.json")
    if not os.path.exists(J): print(f"ERROR   no face facts {J}: render with tools/render.mjs (Stage writes them), or: node tools/render.mjs probe, then give out/dry.wajah.json"); sys.exit(1)
    E, Wn, n = check(V, J); [print("ERROR  ", e) for e in E]; [print("warning", e) for e in Wn]; print(f"FACE CHECK: {n} faces looked at, {len(E)} errors, {len(Wn)} warnings" + (". Look at out/wajah_salah.jpg" if E or Wn else "") + ". All faces held still: wajah_semua_*.jpg"); sys.exit(bool(E))
