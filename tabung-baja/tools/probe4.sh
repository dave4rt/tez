# COMP=Film N=2289 bash tools/probe4.sh -> probe.sh in four parts at once
cd "$(dirname "$0")/.."; q=$(( (N + 3) / 4 )); rm -f out/dry*.probe.json
for i in 0 1 2 3; do a=$((i*q)); b=$((a+q)); [ $b -gt $N ] && b=$N; DRY=$a-$b node tools/render.mjs probe 2>&1 | grep -E "rror|PROBED" | sort -u | cut -c1-300 & done; wait
python3 - <<'P'
import json, glob; o = []
for p in glob.glob("out/dry[0-9]*.probe.json"): o += json.load(open(p))
json.dump(sorted(o, key=lambda x: x["f"]), open("out/dry.probe.json", "w")); o = []
for p in glob.glob("out/dry[0-9]*.wajah.json"): o += json.load(open(p))
o and json.dump(sorted(o, key=lambda x: x["f"]), open("out/dry.wajah.json", "w"))
P
python3 tools/check.py out/dry.probe.json
