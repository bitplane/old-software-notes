#!/bin/bash
# speak every line of script.py into voice/ID.wav (only what changed)
W=~/work/input-cad-c64; mkdir -p $W/voice; cd $W/scripts
python3 - <<'P' | xargs -0 -n2 -P4 bash -c '~/oldcad-data/shared/voice/speak ~/work/input-cad-c64/voice/$0.wav "$1" | cut -c1-20 | sed "s/^/$0 /"; printf %s "$1" > ~/work/input-cad-c64/voice/$0.txt'
import os,script
V='../voice/'
for i,t in [script.INTRO]+[(i,t) for c in script.C for i,t,a in c[2]]:
    if 1:
        if not (os.path.exists(V+i+'.wav') and os.path.exists(V+i+'.txt') and open(V+i+'.txt').read()==t): print(i,t,sep='\0',end='\0')
P
