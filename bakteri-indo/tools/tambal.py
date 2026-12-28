"""Puts newly rendered frame ranges into a finished silent film, so that a small repair does not need a full render.
  RANGE=232-271 COMP=X node tools/render.mjs video out/t_232.mp4 4   (one file per range)
  python3 tools/tambal.py out/film4.mp4 out/film5.mp4 232-271=out/t_232.mp4 ..."""
import json, os, subprocess, sys
A, B, *R = sys.argv[1:]; R = sorted((int(r.split("=")[0].split("-")[0]), int(r.split("=")[0].split("-")[1]), r.split("=")[1]) for r in R)
n = lambda p: int(subprocess.check_output(["ffprobe", "-v", "error", "-select_streams", "v", "-count_packets", "-show_entries", "stream=nb_read_packets", "-of", "csv=p=0", p]).decode().strip().strip(","))
N = n(A); assert all(n(p) == b - a + 1 for a, b, p in R), "a range file has another number of frames"; assert all(x[1] < y[0] for x, y in zip(R, R[1:])), "ranges overlap"
I, F, seg, at = ["-i", A], [], [], 0
for k, (a, b, p) in enumerate(R):
    I += ["-i", p]
    if a > at: seg.append((0, at, a))
    seg.append((k + 1, 0, b - a + 1)); at = b + 1
if at < N: seg.append((0, at, N))
c0 = sum(1 for s in seg if s[0] == 0); F.append(f"[0:v]split={c0}" + "".join(f"[z{i}]" for i in range(c0))); z = 0; L = ""
for i, (s, a, b) in enumerate(seg):
    src = f"[z{z}]" if s == 0 else f"[{s}:v]"; z += s == 0; F.append(f"{src}trim=start_frame={a}:end_frame={b},setpts=PTS-STARTPTS[s{i}]"); L += f"[s{i}]"
F.append(f"{L}concat=n={len(seg)}:v=1[v]")
subprocess.check_call(["ffmpeg", "-y", "-v", "error", *I, "-filter_complex", ";".join(F), "-map", "[v]", "-r", "30", "-c:v", "libx264", "-preset", "fast", "-crf", "14", "-pix_fmt", "yuv420p", B]); assert n(B) == N, (n(B), N)
for e in ("probe", "wajah"):
    j = lambda p: p.replace(".mp4", f".{e}.json"); d = {x["f"]: x for x in json.load(open(j(A)))}
    for a, b, p in R:
        if os.path.exists(j(p)): d.update({x["f"]: x for x in json.load(open(j(p))) if a <= x["f"] <= b})
    json.dump([d[k] for k in sorted(d)], open(j(B), "w"))
print(f"{B}: {N} frames, {sum(b - a + 1 for a, b, _ in R)} new")
