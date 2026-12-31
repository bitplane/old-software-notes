#!/bin/bash
# record.sh : (inside the box) both takes, one after the other, the machine started again between them
cd ~/work/architecte-atari || exit 1
: "${SHOP:?set SHOP to the workshop folder}"; export SHOP
bash scripts/stop.sh; cp disk.st a.st
AVI=take-A.avi bash scripts/start.sh && timeout 700 python3 scripts/film.py -r A; echo "A exit $?"
bash scripts/stop.sh; cp st/ISOLOIR.des st/ISOLOIR.elm out/
AVI=take-B.avi bash scripts/start.sh keep && timeout 200 python3 scripts/film.py -r B; echo "B exit $?"
bash scripts/stop.sh all
