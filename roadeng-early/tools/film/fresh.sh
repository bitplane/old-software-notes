#!/bin/bash
# run in the box: stop the emulator and put a clean Windows disk back (the old one is kept aside under its time)
W=~/work/roadeng-early
bash $W/tools/stop.sh
mv "$W/C" "$W/aside/C.$(date +%H%M%S)"
cp -r "$W/C.pristine" "$W/C"
