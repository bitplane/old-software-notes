#!/bin/bash
# restart FS-UAE on :473 (run outside the box, from the workshop folder)
W=${1:?path of the work folder, outside the box}/amiga
tools/box timeout 30 bash $W/stop.sh; cp $W/defaults.orig $W/results/Draw.Defaults; tools/box timeout 60 bash $W/start.sh 473 >/dev/null
