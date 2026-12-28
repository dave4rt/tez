# three animals for the lab: real CC0 photo -> face (planar, seen from the front), blink, fur tile.  python3 tools/ternak.py
# eyes, r = pixels in the photo; ppm = pixels per metre on the head; mid = photo point that lies on head (0, 0); rx, ry = half size of the picture on the head in m; edge = where the photo gives way to the plain coat (share of the ellipse); W = pixels of the face picture
import numpy as np
from PIL import Image, ImageFilter, ImageDraw
A = {"babi": dict(eyes=[(333, 266), (550, 274)], r=(17, 17), mid=(441, 270), ppm=2155, rx=.105, ry=.125, cy=-.045, ell=(.082, .105), fur=(330, 170, 520, 235), W=128, coat=(226, 200, 184), con=.7),
     "kelinci": dict(eyes=[(423, 519), (595, 531)], r=(17, 27), mid=(509, 525), ppm=2372, rx=.085, ry=.10, cy=-.022, ell=(.062, .083), fur=(640, 470, 770, 620), W=128, coat=(226, 212, 200), con=1.6),
     "tikus": dict(eyes=[(440, 414), (573, 420)], r=(18, 22), mid=(506, 417), ppm=4750, rx=.042, ry=.045, cy=-.005, ell=(.026, .031), fur=(455, 285, 560, 350), W=128, coat=(104, 88, 86), con=.8)}
rng = np.random.default_rng(3)
def coarse(a, W, H): im = Image.fromarray(a.clip(0, 255).astype("uint8")); q = np.asarray(im.resize((W, H), Image.BOX), float); m = np.asarray(im.resize((W, H), Image.BOX).filter(ImageFilter.BoxBlur(1)), float); return Image.fromarray((q + .5 * (q - m)).clip(0, 255).astype("uint8"))
rows = []
for n, a in A.items():
    im = Image.open(f"foto/{n}.jpg").convert("RGB"); I = np.asarray(im, float); H, W = I.shape[:2]; Y, X = np.mgrid[0:H, 0:W].astype(float)
    samp = lambda J, x, y: J[np.clip(y.round().astype(int), 0, H - 1), np.clip(x.round().astype(int), 0, W - 1)]
    # fur: a piece of the animal, light evened out, seamless by mirror
    f = np.asarray(im.crop(a["fur"]).resize((128, 128), Image.LANCZOS), float); lo = np.asarray(Image.fromarray(f.astype("uint8")).filter(ImageFilter.GaussianBlur(28)), float); f = f - lo; k = np.concatenate([np.concatenate([f, f[:, ::-1]], 1), np.concatenate([f, f[:, ::-1]], 1)[::-1]], 0)
    e = np.array(a["eyes"], float); rx, ry = a["r"]; bl = I.copy()
    for q in e:                                             # blink: the skin above the eye comes down, one dark curved line
        d = ((X - q[0]) / (rx * 1.3)) ** 2 + ((Y - q[1]) / (ry * 1.35)) ** 2; m = np.clip((1.05 - d) * 3, 0, 1)[..., None]; bl = bl * (1 - m) + samp(I, X, q[1] - ry * 2.0 + (Y - q[1]) * .4) * m
        ln = np.abs(Y - (q[1] + ry * .3 - ry * .5 * ((X - q[0]) / rx) ** 2)); m = (np.clip(1.4 - ln / (ry * .13), 0, 1) * (np.abs(X - q[0]) < rx * 1.02))[..., None] * .85; bl = bl * (1 - m) + np.array([40, 30, 26]) * m
    h = round(a["W"] * 4 * a["ry"] / a["rx"]); v, u = np.mgrid[0:h, 0:a["W"] * 4].astype(float); hx = (u / u.shape[1] * 2 - 1) * a["rx"]; hy = a["cy"] + (1 - v / h * 2) * a["ry"]; ang = np.arctan2(e[1][1] - e[0][1], e[1][0] - e[0][0]); dx, dy = hx * a["ppm"], -hy * a["ppm"]; px = a["mid"][0] + dx * np.cos(ang) - dy * np.sin(ang); py = a["mid"][1] + dx * np.sin(ang) + dy * np.cos(ang)
    D = np.hypot(hx / a["ell"][0], (hy - a["cy"]) / a["ell"][1]); base = samp(I, px, py); ring = (D > .8) & (D < .98); coat = np.array(a["coat"], float); k = k * a["con"]
    tile = lambda s: k[(v * s).astype(int) % 256, (u * s).astype(int) % 256]
    m = np.clip((D - .74) / .3, 0, 1)[..., None]; m = m * m * (3 - 2 * m)
    for t, J in (("", I), ("_blink", bl)): coarse(samp(J, px, py) * (1 - m) + (coat + tile(.6)) * m, a["W"], round(a["W"] * a["ry"] / a["rx"])).save(f"public/{n}{t}.png")
    coarse(coat + k, 128, 128).save(f"public/{n}_fur.png"); print(n, "coat", coat.round()); rows.append([Image.open(f"public/{n}{t}.png").convert("RGB").resize((400, round(400 * (a["ry"] / a["rx"] if t != "_fur" else 1)))) for t in ("", "_blink", "_fur")])
S = Image.new("RGB", (1200, 1500))
for j, r in enumerate(rows): [S.paste(p, (i * 400, j * 500)) for i, p in enumerate(r)]
S.save("out/ternak.png")
