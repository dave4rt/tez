#!/bin/bash
# sebar.sh <folder under out> <step> [scale] [samples] [part ...]: every <step>th frame of the WHOLE film, each range with its own scene file. finished pictures are skipped
cd "$(dirname "$0")"; D=out/$1; mkdir -p $D; ST=$2; SC=${3:-0.33334}; N=${4:-3}; shift 4 2>/dev/null; B=("$@"); [ ${#B[@]} -eq 0 ] && B=(hook_a:0-171 pagi:171-489 kamar:489-660 siang:660-1062 serang:1062-1431 kamar:1431-1527 akhir:1527-1616 hook_a:1616-1626)
for b in "${B[@]}"; do E=${b%%:*}; R=${b##*:}; F=$(python3 -c "a,b=map(int,'$R'.split('-'));print(','.join(str(i) for i in range(a,b) if i%$ST==0 or i in(a,b-1)))"); for L in 0 1 2 3; do node semi/jalan.mjs $E.ts $SC $N $D/f_ $F $L/4 > $D/log_${E}_$L 2>&1 & done; wait; grep -h ERR $D/log_${E}_? | head -3; done; ls $D/f_*.png | wc -l
