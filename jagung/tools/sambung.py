"""New parts into a finished render, bit for bit (no second encoding). Every part starts on a key frame of the old film and ends right before one.
python3 tools/sambung.py old_silent.mp4 new_silent.mp4 out/p517-758.mp4 out/p1509-1718.mp4   (parts made with RANGE=517-758)"""
import json, os, re, subprocess, sys
old, new, *parts = sys.argv[1:]; run = lambda *a: subprocess.run(["ffmpeg", "-v", "error", "-y", *a], check=True)
n = lambda p: int(subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v", "-count_packets", "-show_entries", "stream=nb_read_packets", "-of", "csv=p=0", p], capture_output=True, text=True).stdout.strip().strip(","))
N = n(old); R = sorted((*map(int, re.findall(r"p(\d+)-(\d+)\.mp4$", p)[0]), p) for p in parts); L = []; at = 0
def potong(a, b):
    q = f"out/_lama{a}.mp4"; run("-ss", f"{max(0, a / 30 + (.001 if a else 0)):.4f}", "-i", old, "-frames:v", str(b - a), "-c", "copy", "-avoid_negative_ts", "make_zero", q); got = n(q); assert got == b - a, (a, b, got); L.append(q)
for a, b, p in R:
    if a > at: potong(at, a)
    assert n(p) == b - a + 1, (p, n(p)); L.append(p); at = b + 1
if at < N: potong(at, N)
S = []
for i, p in enumerate(L): q = f"out/_s{i}.ts"; run("-i", p, "-c", "copy", "-bsf:v", "h264_mp4toannexb", "-f", "mpegts", q); S.append(q)   # keeps the display times (raw .h264 loses them: frames swap places)
with open("out/_daftar.txt", "w") as f:
    for q, p in zip(S, L): f.write(f"file '{os.path.abspath(q)}'\nduration {n(p) / 30:.6f}\n")
run("-f", "concat", "-safe", "0", "-i", "out/_daftar.txt", "-c", "copy", "-video_track_timescale", "15360", "-movflags", "+faststart", new); assert n(new) == N, (n(new), N)
for e in ("wajah", "probe"):
    g = lambda p: json.load(open(p.replace(".mp4", f".{e}.json"))); A = {q["f"]: q for q in g(old)}
    for a, b, p in R: [A.pop(f, None) for f in range(a, b + 1)]; A.update({q["f"]: q for q in g(p) if a <= q["f"] <= b})
    json.dump([A[f] for f in sorted(A)], open(new.replace(".mp4", f".{e}.json"), "w"))
[os.remove(q) for q in S + ["out/_daftar.txt"] + [p for p in L if "_lama" in p]]; print("joined", N, "frames")
