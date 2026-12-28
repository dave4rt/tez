# bash tools/bagian.sh 0 190 438 ... -> renders the parts of the film that begin at these frames (all when none is named) into out/bag/, then joins them to out/$OUT.mp4 with their probe and face facts
cd "$(dirname "$0")/.."; mkdir -p out/bag; ALL=(0 190 438 711 921 1113 1305 1460 1653 1821 2034 2202); END=2289; W=("$@"); [ $# = 0 ] && W=("${ALL[@]}")
for i in "${!ALL[@]}"; do a=${ALL[$i]}; b=${ALL[$((i+1))]:-$END}; for w in "${W[@]}"; do [ "$w" = "$a" ] && { COMP=Film RANGE=$a-$((b-1)) node tools/render.mjs video out/bag/$a.mp4 4 > out/bag/$a.log 2>&1 || echo "FAILED $a"; echo "done $a $(date +%T)"; }; done; done
: > out/bag/list.txt; for a in "${ALL[@]}"; do echo "file '$a.mp4'" >> out/bag/list.txt; done
ffmpeg -v error -y -f concat -safe 0 -i out/bag/list.txt -c copy out/${OUT:-film}.mp4
python3 - "${ALL[@]}" <<'P'
import sys, json, os
for k in ("probe", "wajah"):
    o = {}
    for a in sys.argv[1:]:
        p = f"out/bag/{a}.{k}.json"
        if os.path.exists(p):
            for x in json.load(open(p)): o[x["f"]] = x
    json.dump([o[f] for f in sorted(o)], open(f"out/{os.environ.get('OUT', 'film')}.{k}.json", "w")); print(k, len(o))
P
