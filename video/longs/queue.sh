#!/bin/bash
# Renders in priority order, resumable. A project joins the queue once it holds a file named "pret".
cd ~/shorts/longs
while :; do n=
  for p in ${LISTE:-visio sandwich banane}; do [ -f $p/pret ] && [ ! -f $p/fini ] && { n=$p; break; }; done
  [ -z "$n" ] && { sleep 20; continue; }
  ./file.sh ~/shorts/longs/$n-queue.log ~/shorts/longs/$n; touch $n/fini
done
