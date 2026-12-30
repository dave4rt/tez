# python3 lihat.py NAME f1 f2 ... [EN]: stills -> one sheet out/NAME.jpg
import sys, os, subprocess
from PIL import Image, ImageDraw
from peta import inv
en = sys.argv[-1] == "EN"; F = [int(x) for x in sys.argv[2:] if x != "EN"]; G = [inv(f) for f in F] if en else F
d = "out/st_" + sys.argv[1]; os.makedirs(d, exist_ok=True)
r = subprocess.run(["node", "tools/render.mjs", "stills", ",".join(map(str, G))], env={**os.environ, "COMP": "TombolHijau", "OUT": d, "SCALE": "0.3"}, capture_output=True, text=True); [print(l[:300]) for l in (r.stdout + r.stderr).splitlines() if "rror" in l]
n = len(G); c = min(8, n); S = Image.new("RGB", (c * 250, -(-n // c) * 444))
for i, g in enumerate(G):
    p = f"{d}/s_{g}.png"
    if not os.path.exists(p): continue
    im = Image.open(p).convert("RGB").resize((250, 444)); ImageDraw.Draw(im).text((5, 5), f"{g} | en {F[i]}" if en else f"{g}", fill="yellow", stroke_width=2, stroke_fill="black"); S.paste(im, (i % c * 250, i // c * 444))
S.save(f"out/{sys.argv[1]}.jpg", quality=88)
