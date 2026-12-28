# COMP=Train bash tools/probe.sh -> poses, framing, camera and loop of ALL frames in about 10 s, without drawing
set -e; cd "$(dirname "$0")/.."; node tools/render.mjs probe 2>&1 | grep -E "LINT|rror|PROBED" | grep -v "^\[Tab" | sort -u | cut -c1-900 || true; python3 tools/check.py out/dry.probe.json
