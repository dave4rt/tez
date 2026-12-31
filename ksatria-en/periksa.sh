#!/bin/bash
# periksa.sh <from> <to> [entry]: the checker, 4 lanes, no film render -> out/periksa/laporan.txt + sheets of hands
cd "$(dirname "$0")"; O=out/periksa; mkdir -p $O; rm -rf $O/rangka_*.jsonl $O/tangan
for L in 0 1 2 3; do node semi/periksa.mjs ${3:-film.ts} $O $1 $2 $L/4 > $O/log$L 2>&1 & done; wait; grep -h ERR $O/log? | head -5; python3 tools/periksa.py $O
