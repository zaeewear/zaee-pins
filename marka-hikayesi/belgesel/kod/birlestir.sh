#!/bin/bash
# birlestir.sh W|V cikti
cd /tmp/claude-0/s/221426258431/scratchpad/b1; m=$1
for i in $(seq 0 96); do f=p$m/$(printf %03d $i).mp4; [ -f $f ] || { echo EKSIK $f; exit 1; }; echo "file '$f'"; done > l$m.txt
ffmpeg -v error -y -f concat -safe 0 -i l$m.txt -i karisik.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 320k -ar 48000 -movflags +faststart -metadata title="ZAEE" $2
ffprobe -v error -show_entries stream=codec_type,width,height,nb_frames,duration -of csv=p=0 $2; ls -la $2
