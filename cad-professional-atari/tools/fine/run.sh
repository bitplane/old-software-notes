#!/bin/bash
# tools/box timeout N bash run.sh SCRIPT.py : resume our Hatari, run, pause it
W=~/work/cad-professional-atari-data; G=$(cat $W/run/hatari.pid)
kill -CONT -- -$G || { echo "hatari gone"; exit 1; }
cd $W/d2; CADP_DISPLAY=419 timeout ${T:-170} python3 -I -c "import sys,runpy; sys.path.insert(0,sys.argv[1]); runpy.run_path(sys.argv[2])" $W/d2 "$1"; r=$?
kill -STOP -- -$G; echo rc=$r
