# python3 besar.py NAME g1 g2 ...: large stills side by side (Indonesian frames)
import sys, os, subprocess
from PIL import Image, ImageDraw
G = [int(x) for x in sys.argv[2:]]; d = "out/bs_" + sys.argv[1]; os.makedirs(d, exist_ok=True)
subprocess.run(["node", "tools/render.mjs", "stills", ",".join(map(str, G))], env={**os.environ, "COMP": "TombolHijau", "OUT": d, "SCALE": "0.5"}, capture_output=True)
c = min(5, len(G)); S = Image.new("RGB", (c * 400, -(-len(G) // c) * 711))
for i, g in enumerate(G):
    im = Image.open(f"{d}/s_{g}.png").convert("RGB").resize((400, 711)); ImageDraw.Draw(im).text((5, 5), str(g), fill="yellow", stroke_width=2, stroke_fill="black"); S.paste(im, (i % c * 400, i // c * 711))
S.save(f"out/{sys.argv[1]}.jpg", quality=88)
