#!/bin/bash
# Inside the box: a fresh CAD with an empty drawing, then one take.
set -eu
W=~/work/power-cadd
if [ -f $W/run/dosbox.pid ]; then read -r p <$W/run/dosbox.pid; if grep -qa oc-film-power-cadd /proc/$p/cmdline 2>/dev/null; then kill $p; sleep 3; fi; fi
rm -f $W/c/CAD650/DRAWINGS/HGWHEEL.DWG $W/c/CAD650/DRAWINGS/HGWHEEL.BAK
timeout 60 $W/tools/start.sh 'cd \CAD650' 'procad dwgini'
sleep 9
timeout 1900 python3 -B $W/tools/film.py
ls -l $W/c/CAD650/DRAWINGS/HGWHEEL.DWG
