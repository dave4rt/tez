#!/bin/bash
# gabung.sh <folder with f_0000.png ...> <film.mp4>: joins pictures and out/mix.wav, never made smaller afterwards
cd "$(dirname "$0")"; ffmpeg -y -v error -framerate 30 -i $1/f_%04d.png -vf "scale=out_color_matrix=bt709:out_range=tv,format=yuv420p" -c:v libx264 -preset slow -crf 20 -colorspace bt709 -color_primaries bt709 -color_trc bt709 -color_range tv out/bisu.mp4
ffmpeg -y -v error -i out/bisu.mp4 -i out/mix.wav -c:v copy -c:a aac -b:a 320k -movflags +faststart $2; ffprobe -v error -count_frames -show_entries stream=codec_type,width,height,nb_read_frames,duration -of csv $2
ffmpeg -hide_banner -i $2 -vf "blackdetect=d=0.05,freezedetect=n=-60dB:d=0.3" -an -f null - 2>&1 | grep -E "black_|freeze_" || echo "no black or frozen picture"
