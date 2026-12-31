#!/bin/bash
# hd.sh <name> <from-to>: the ONE full HD render (1080x1920, 14 samples, about 9 s a frame). Shut until the small version was checked, tested and revised (tools/alur.py hd). Stops at the 2 h limit of a background task: start the same line again, finished pictures are skipped
cd "$(dirname "$0")"; python3 tools/alur.py hd || exit 1; D=out/$1; mkdir -p $D; cp semi/*.ts semi/*.json $D/
for L in 0 1 2 3; do node semi/jalan.mjs ${ENTRY:-film.ts} 1 ${N:-14} $D/f_ $2 $L/4 > $D/log$L 2>&1 & done; wait; echo "$(ls $D/f_*.png | wc -l) pictures, SELESAI"
