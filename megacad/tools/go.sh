#!/bin/bash
# go.sh SCRIPT.py args - (in the box) lets the program go on, runs the script, freezes it again
cd ~/work/megacad/fine; export DISPLAY=:541; python3 -B -I ctl.py cont >/dev/null; timeout ${T:-500} python3 -B "$@"; r=$?; python3 -B -I ctl.py stop >/dev/null; exit $r
