#!/bin/bash
# cek_semua.sh: the checker on every scene file of the film -> out/periksa/laporan_<n>.txt
cd "$(dirname "$0")"; i=0; for b in hook_a:0-171 pagi:171-489 kamar:489-660 siang:660-1062 serang:1062-1431 kamar:1431-1527 akhir:1527-1616 hook_a:1616-1626; do E=${b%%:*}; R=${b##*:}; ./periksa.sh ${R%-*} ${R#*-} $E.ts > /dev/null 2>&1; cp out/periksa/laporan.txt out/periksa/laporan_$i.txt; mkdir -p out/periksa/lbr$i; cp out/periksa/*.jpg out/periksa/lbr$i/ 2>/dev/null; echo "$b $(tail -1 out/periksa/laporan.txt)"; i=$((i+1)); done
