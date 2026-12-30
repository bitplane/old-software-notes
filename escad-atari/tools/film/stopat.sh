#!/bin/bash
# stopat.sh TIME : ends the running take at the first new line after TIME, then saves a memory snapshot
W=$(cd "$(dirname "$0")/.." && pwd); while [ $(date +%s) -lt $(date -d "$1" +%s) ]; do sleep 1; done
n=$(wc -l < $W/run/A.log); while [ $(wc -l < $W/run/A.log) = $n ] && [ $(date +%s) -lt $(date -d "$2" +%s) ]; do sleep .1; done
p=$(pgrep -f "^python3 $W/tools/perform.py"); echo "ending perform $p at $(tail -1 $W/run/A.log)"; kill $p; sleep 1
rm -f $W/recording
~/oldcad-data/tools/box bash -c "echo hatari-shortcut recanim > $W/hatari.fifo; sleep 3; echo hatari-shortcut savemem > $W/hatari.fifo; sleep 8"
find $W/home -name '*.sav' -ls; tail -4 $W/hatari.log; ls -la $W/takes
