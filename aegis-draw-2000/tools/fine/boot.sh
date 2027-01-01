# boot.sh FOLDER: (re)start the emulator and set the grid off and data snap off. Run from the workshop folder, outside the box.
J=${1:?work folder oc-data-aegis-draw-2000, as the host sees it}
tools/box python3 -B tools/pause -r "$(basename "$J")" >/dev/null 2>&1
tools/box timeout 30 bash $J/amiga/stop.sh
tools/box timeout 60 env BOOT=12 bash $J/amiga/start.sh 474 >/dev/null
tools/box timeout 60 python3 -B -I $J/scripts/init.py
