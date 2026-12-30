#!/bin/bash
# planche.sh VIDEO OUT.jpg STEP COLS : contact sheet, one frame every STEP
ffmpeg -v error -y -i "$1" -vf "select='not(mod(n\,$3))',scale=180:-2,tile=$4x4" -fps_mode passthrough "${2%.jpg}-%d.jpg"
