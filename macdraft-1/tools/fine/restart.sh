#!/bin/bash
# stops only this folder's emulator (by its recorded id), takes a fresh copy of the boot disk, starts again and opens MacDraft
W=~/work/macdraft-1; cd $W/scripts
P=$(cat ../emu/b2.pid); if grep -q oc-data-macdraft-1 /proc/$P/cmdline 2>/dev/null; then kill $P; sleep 2; fi
cp ../dl/System753.dsk ../emu/boot.dsk
bash start.sh 35; python3 launch.py
