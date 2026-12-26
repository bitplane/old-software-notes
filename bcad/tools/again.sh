#!/bin/bash
# again.sh NAME... - on the PC's machine, after a restart: opens each drawing, takes a picture, saves it as C:\R\NAME and compares
cd ~/tmp/bcad-learn; exec 8>busy.lock; flock -n 8 || { echo busy; exit 1; }; tools/pc wake
for n in "$@"; do N=${n^^}; timeout 100 python3 tools/bc.py "O:c:\\w\\$n.bdf" E s:again-$n "S:c:\\r\\$n" >/dev/null || echo "$n FAILED"
  echo "$N $(python3 tools/same.py c/W/$N.BDF c/R/$N.BDF 2>&1 | tail -3)"
done; tools/pc nap; echo done
