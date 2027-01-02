# python3 tools/cek60.py out/x.mp4 [RANGE start, frames at 60]   -> the checks for a film at 60 pictures per second. The scene facts count in 30 per second (f = n / 2) and every limit in wajah.py and check.py was measured at 30, so the film is
# split into its even and its odd pictures (out/x_g.mp4, out/x_j.mp4, 30 per second each, with their own facts) and each half is checked. The even half is also the film for retensi.py. Exit 1 on errors.
import json, os, subprocess, sys
from concurrent.futures import ThreadPoolExecutor
V = sys.argv[1]; n0 = int(sys.argv[2]) if len(sys.argv) > 2 else 0; B = V[:-4]; only = os.environ.get("HANYA")   # HANYA=wajah: only the faces (short clips)
def half(k):
    o = f"{B}_{'gj'[k]}"; subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", V, "-vf", f"select='eq(mod(n,2),{k})',setpts=N/30/TB", "-r", "30", "-c:v", "libx264", "-preset", "veryfast", "-crf", "12", "-pix_fmt", "yuv420p", "-an", o + ".mp4"], check=True)
    for t in ("wajah", "probe"):
        if not os.path.exists(f"{B}.{t}.json"): continue
        J = []
        for q in json.load(open(f"{B}.{t}.json")):
            n = round(q["f"] * 2) - n0
            if n >= 0 and n % 2 == k: q["f"] = n // 2; J.append(q)
        json.dump(J, open(f"{o}.{t}.json", "w"))
    return o + ".mp4"
def run(a): r = subprocess.run(a, capture_output=True, text=True); return r.returncode, r.stdout + r.stderr[-600:]
with ThreadPoolExecutor(3) as ex: G = list(ex.map(half, (0, 1)))
bad = 0
for v, name in zip(G, ("even", "odd")): c, t = run(["python3", "tools/wajah.py", v]); bad |= c; print(f"-- faces, {name} pictures\n{t.strip()}"); [os.replace(f"out/{p}.jpg", f"{B}_{p}_{name}.jpg") for p in ("wajah_salah", "wajah_semua_1") if os.path.exists(f"out/{p}.jpg")]
if only != "wajah": c, t = run(["python3", "tools/check.py", G[0]]); bad |= c; print("-- check, even pictures\n" + t.strip())
sys.exit(1 if bad else 0)
