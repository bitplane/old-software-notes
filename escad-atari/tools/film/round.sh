#!/bin/bash
# round.sh TAG LASTLINE : a fresh start from the snapshot after line 06c, then perform 06d..LASTLINE in one recording
W=$(cd "$(dirname "$0")/.." && pwd); cd $W
rm -f recording takes/take.avi c/ESCAD/ESCAD.MOD/KEY.MOD c/ESCAD/ESCAD.APT/KEY.APT
timeout 90 ~/oldcad-data/tools/box bash $W/tools/session.sh start $W/run/after-06c.sav
sleep 8; timeout 100 tools/go home w:1
LIMIT=2000 T=800 timeout 850 tools/run perform.py --shots --tag $1 --from 06d --to $2 > run/$1.log 2>&1
echo "perform $?"; cat run/$1.log
