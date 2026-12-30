#!/bin/bash
# All final renders in order; resumable: finished scenes are skipped.
cd ~/shorts/longs
while pgrep -f "short36.py final" > /dev/null || pgrep -f "blender-headless.py" > /dev/null; do sleep 10; done
for p in mannequin collant internet ../direct direct; do ./file.sh ~/shorts/longs/$(echo $p | tr -d './' )$([ "$p" = ../direct ] && echo -hook)-queue.log $(realpath ~/shorts/longs/$p); done
