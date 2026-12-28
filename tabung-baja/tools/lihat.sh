# tools/lihat.sh COMP frames out.jpg [cols] [height] : stills on one sheet
d=out/l_$1_$$; mkdir -p $d; OUT=$d SCALE=${S:-0.35} COMP=$1 node tools/render.mjs stills $2 2>&1 | grep -iE "error|\[browser\]" | grep -v deprecated | head -5; python3 tools/lembar.py $3 ${4:-8} ${5:-560} $(for f in ${2//,/ }; do echo $d/s_$f.png; done); rm -r $d
