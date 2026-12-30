#!/bin/bash
# after a take: restart the program, open the saved drawing, picture it, export every format
W=${W:-~/work/solvespace-2}; export DISPLAY=:318
X() { bash $W/tools/x.sh "$@"; }
bash $W/tools/stop.sh; sleep 3
timeout 200 bash $W/tools/start.sh > $W/start.log 2>&1 || exit 1
X "m 500 400" "k ctrl+o" "w 2" 't C:\Shop\axleblock.slvs' "k Return" "w 4" "m 700 600" "s reopened-front"
X "d 500 300 400 350 2" "m 700 600" "w 3" "s reopened-turned"
ex() { X "m 15 35" "c 15 35" "w 1" "c 40 $1" "w 2" "t C:\\Shop\\$2" "k Return" "w 3" "s ex-$2" "k Escape"; }
ex 148 axleblock.png
ex 198 axleblock-wire.dxf
ex 198 axleblock-wire.step
ex 216 axleblock.stl
ex 216 axleblock.obj
ex 232 axleblock-surfaces.step
X "k f" "w 2"
X "c 81 35" "c 134 135" "w 3" "m 700 600" "s front2"
ex 164 axleblock-front.dxf
ex 164 axleblock-front.pdf
ex 164 axleblock-front.svg
ls -l $W/wineprefix/drive_c/Shop
bash $W/tools/stop.sh
