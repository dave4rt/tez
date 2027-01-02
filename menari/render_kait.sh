# all three hooks in HD, one after the other
for p in "1 KaitAyunan" "2 KaitGerobak" "3 KaitKasur"; do set -- $p; COMP=$2 node tools/render.mjs video out/h$1_diam.mp4 4 2>&1 | tail -2; done; echo SELESAI
