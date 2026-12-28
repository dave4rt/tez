#!/bin/bash
# lihat_cepat.sh NAME COLS a-b/n [a-b/n ...] : small pictures of FilmHelm on one sheet out/NAME.jpg (one browser)
n=$1; c=$2; shift 2; rm -rf out/$n; COMP=${COMP:-FilmHelm} SCALE=${SCALE:-0.25} node tools/cepat.mjs out/$n "$@" > out/$n.log 2>&1; grep -iE "error|exception" out/$n.log | head -5
python3 - $n $c <<'P'
import sys,glob; from PIL import Image, ImageDraw
n,c=sys.argv[1],int(sys.argv[2]); L=sorted(glob.glob(f"out/{n}/s_*.jpg")); I=[Image.open(f) for f in L]; w,h=I[0].size
S=Image.new("RGB",(w*c,h*((len(I)+c-1)//c)))
for i,(f,a) in enumerate(zip(L,I)): S.paste(a,(i%c*w,i//c*h)); ImageDraw.Draw(S).text((i%c*w+6,i//c*h+4),str(int(f[-8:-4])),fill="yellow",font_size=24,stroke_width=2,stroke_fill="black")
S.save(f"out/{n}.jpg",quality=85)
P
