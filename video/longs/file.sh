#!/bin/bash
# file.sh LOG PROJECT... : final renders one after the other, resumable
P=$HOME/.2-5d-skill/venv/bin/python; L=$1; shift
for p in "$@"; do echo "== $p $(date +%H:%M)" >> $L; $P ~/shorts/commun/short36.py final $p --lanes 3 >> $L 2>&1 || echo "FAILED $p" >> $L; done; tail -4 $L
