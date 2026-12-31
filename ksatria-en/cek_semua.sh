#!/bin/bash
# cek_semua.sh: the checker on every scene file of the film -> out/periksa/laporan_<n>.txt
cd "$(dirname "$0")"; i=0; for b in hook_a:0-163 pagi:163-467 kamar:467-640 siang:640-985 serang:985-1360 kamar:1360-1450 akhir:1450-1535 hook_a:1535-1540; do E=${b%%:*}; R=${b##*:}; ./periksa.sh ${R%-*} ${R#*-} $E.ts > /dev/null 2>&1; cp out/periksa/laporan.txt out/periksa/laporan_$i.txt; mkdir -p out/periksa/lbr$i; cp out/periksa/*.jpg out/periksa/lbr$i/ 2>/dev/null; echo "$b $(tail -1 out/periksa/laporan.txt)"; i=$((i+1)); done
