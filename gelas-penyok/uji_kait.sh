# bash uji_kait.sh Comp folder frames : stills + sheet
rm -f out/$2/s_*.png; OUT=out/$2 SCALE=${S:-0.34} COMP=$1 node tools/render.mjs stills $3 2>&1 | grep -E "rror|browser" | head -5; python3 lembar.py out/$2 out/$2.jpg ${N:-6}
