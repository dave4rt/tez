#!/bin/bash
# tools/finish.sh <silent.mp4> <out.mp4> <track.wav>...   mixes the tracks as they are, true peak held near -1 dB, then checks the file.
# Q=25 quality (lower = better and bigger): the file goes to a phone, so keep it at 10-25 MB. Q=copy keeps the full render.
set -e; V=$1; O=$2; J=${V%.mp4}.wajah.json
# no film leaves with a glitching face (WAJAH=lewat only when every flagged frame was looked at and is harmless)
if [ "${WAJAH:-}" != lewat ]; then python3 "$(dirname "$0")/wajah.py" "$V" "$J" || { echo "STOP: fix the face first (out/wajah_salah.jpg)"; exit 1; }; fi
 shift 2; I=(); F=""; n=1; for a in "$@"; do I+=(-i "$a"); F+="[$n:a]"; n=$((n+1)); done
C=(-c:v libx264 -preset medium -crf "${Q:-25}" -pix_fmt yuv420p); [ "${Q:-}" = copy ] && C=(-c:v copy)
ffmpeg -y -v error -i "$V" "${I[@]}" -filter_complex "${F}amix=inputs=$#:normalize=0:duration=longest,alimiter=limit=0.86:level=disabled:latency=1,apad[a]" -map 0:v -map "[a]" "${C[@]}" -movflags +faststart -c:a aac -b:a 192k -shortest "$O"
ffmpeg -v info -i "$O" -vf blackdetect=d=0.03,freezedetect=n=0.0005:d=0.4 -af ebur128=peak=true -f null - 2>&1 | grep -E "black_start|freeze_start|^ +(I|Peak):" | tail -8
ls -la "$O"
python3 "$(dirname "$0")/alur.py" kirim || echo "REMINDER: the order of work is not finished, do not send this as the final film (reference/RETENSI.md)"
