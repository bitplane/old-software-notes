#!/bin/bash
# go.sh N... - does the steps N on EMU_HOST. FILM=1 films them
cd ~/tmp/rad-cad-film; rsync -q -e 'ssh -o ClearAllForwardings=yes' recorder.py EMU_HOST:tmp/rad-cad-film/
for i in $*; do { echo "os.environ['FILM']='${FILM:-0}'"; cat steps/head.txt steps/$i.txt; } > work/x$i.txt; T=300 SPEED=1 COLS=2 ./p < work/x$i.txt; cp work/v.png work/v$i.png; done
