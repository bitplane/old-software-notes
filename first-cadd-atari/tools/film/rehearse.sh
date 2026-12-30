#!/bin/bash
# fresh session, then:  rehearse.sh [--take | --test]   (inside tools/box)
T=$(dirname "$(readlink -f "$0")"); W=${FC_WORK:-~/work/first-cadd-atari}
bash $T/stop.sh >/dev/null 2>&1; rm -f $W/run/hatari.pid $W/c/FCADD/PORCH.DWG $W/c/FCADD/PORCH.TXT $W/c/FCADD/SPLAT.CMP $W/c/FCADD/PORCH.BAK
bash $T/start.sh
timeout 300 python3 -I $T/startup.py
case "$1" in
  --take) timeout 1500 python3 -I $T/perform.py 2 1;;
  --redo) timeout 900 python3 -I $T/perform.py --rehearse 2 23; timeout 900 python3 -I $T/perform.py 24 1;;
  --test) timeout 900 python3 -I $T/test.py;;
  *) timeout 1500 python3 -I $T/perform.py --rehearse 2 1;;
esac
