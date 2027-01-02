# COMP=Train bash tools/probe.sh -> poses, framing, camera and loop of ALL frames, without drawing. BAGI=4 (default) parts at the same time
set -e; cd "$(dirname "$0")/.."; N=${N:-$(cat out/panjang_$COMP 2>/dev/null || echo 0)}; B=${BAGI:-4}; rm -f out/dry*.json
if [ "$N" = 0 ]; then node tools/render.mjs probe 2>&1 | grep -E "LINT|rror|PROBED" | grep -v "^\[Tab" | sort -u | cut -c1-900 || true
else for i in $(seq 0 $((B-1))); do BAGIAN=$((N*i/B))-$((N*(i+1)/B)) node tools/render.mjs probe > out/dry_$i.log 2>&1 & done; wait; cat out/dry_?.log | grep -E "LINT|rror|PROBED" | grep -v "^\[Tab" | sort -u | cut -c1-900 || true
python3 - <<'P'
import glob, json
for k in ("probe", "wajah"):
    r = {}
    for p in glob.glob(f"out/dry_*.{k}.json"):
        for q in json.load(open(p)): r[q["f"]] = q
    if r: json.dump([r[f] for f in sorted(r)], open(f"out/dry.{k}.json", "w"))
P
fi; python3 tools/check.py out/dry.probe.json
