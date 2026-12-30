#!/bin/bash
# loop.sh CUE...  on the host: records the cues one by one in the running Atari (first one from its memory state), retrying a lost recording from the state
W=~/work/cad-professional-atari; cd ~/oldcad-data
restart(){ tools/box bash $W/tools/stop.sh; tools/box env STATE=$1 timeout 55 bash $W/tools/start.sh; }
fresh=1
for c in "$@"; do
  for t in 1 2 3; do
    if [ $fresh = 1 ]; then restart $c; a="= $c"; else a="$c"; fi
    if tools/box timeout 600 python3 -u $W/tools/perform.py $a; then fresh=0; break; fi
    echo "retry $c"; fresh=1
    [ -f $W/run/$c.sav ] || { echo "no state for $c"; exit 1; }
  done
  [ $fresh = 0 ] || { echo "gave up at $c"; exit 1; }
done
echo ALLDONE
