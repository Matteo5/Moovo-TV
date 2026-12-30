#!/bin/bash
# joindre.sh HOOK.mp4 LONG.mp4 OUT.mp4 : hook then story, one H.264 file at 30 fps, -14 LUFS
set -e; for f in "$1" "$2"; do [ -s "$f" ] || { echo "missing $f"; exit 1; }; done
ffmpeg -v error -y -i "$1" -i "$2" -filter_complex "[0:v]fps=30,format=yuv420p,setsar=1[a];[1:v]fps=30,format=yuv420p,setsar=1[b];[0:a]aresample=48000[x];[1:a]aresample=48000[y];[a][x][b][y]concat=n=2:v=1:a=1[v][s];[s]loudnorm=I=-14:TP=-1.5:LRA=11,aresample=48000[t]" -map "[v]" -map "[t]" -c:v libx264 -preset veryfast -crf 18 -maxrate 16M -bufsize 32M -c:a aac -b:a 192k -movflags +faststart "$3"
ffprobe -v error -show_entries format=duration,size -show_entries stream=codec_name,width,height,r_frame_rate -of default=nw=1 "$3"
