# tools/l.sh Comp out.jpg cols height ranges : sheet
c=$1; o=$2; n=$3; h=$4; shift 4; d=out/q_$c; rm -rf $d; COMP=$c node tools/cepat.mjs $d "$@" 2>&1 | grep -iv "browser tab\|    at \|^$\|target" | head -5 | cut -c1-400; python3 tools/lembar.py $o $n $h $(ls $d/*.jpg)
