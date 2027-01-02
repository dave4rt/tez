#!/bin/bash
# "suit:afro01" = that outfit with a bare head and that hair (short01-04, afro01, bob01, bob02, long01, ponytail01, braid01) -> man_suit_afro01.glb
# "istri:long01:w" = the same on a woman's body -> man_istri_long01_w.glb
# builds public/man_<outfit>.glb for the names given (default: all). Needs tools/get_assets.sh once. ASSETS=dir overrides the asset folder
cd "$(dirname "$0")/.."; mkdir -p out; L="${*:-sweater police doctor suit worker shirt denim jacket}"
one() { IFS=: read -r k h w <<< "$1"; n=$k${h:+_$h}${w:+_w}; OUTFIT=$k HAIR=$h BODY=$w blender -b --python tools/build_man.py > out/build_$n.log 2>&1; echo "$n: $(grep -cE "^PART" out/build_$n.log) parts, $(stat -c %s public/man_$n.glb 2>/dev/null) bytes"; grep -E "Error|NECKLINE|LIPS" out/build_$n.log; }
export -f one; printf '%s\n' $L | xargs -P 3 -I{} bash -c 'one {}'
