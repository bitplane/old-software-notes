#!/bin/bash
# boot.sh: stop our own Hatari and start a fresh one, wait until the file selector is up
export WORK=~/work/arcade-atari N=331; cd $WORK
if [ -f hatari.pid ]; then [ -p hatari.fifo ] && timeout 3 bash -c 'echo "hatari-shortcut quit" > hatari.fifo'; sleep 3; kill $(cat hatari.pid) 2>/dev/null; sleep 1; fi
timeout 60 bash scripts/start.sh
for i in $(seq 100); do grep -q 'No GEMDOS dir' hatari.log && break; sleep .5; done
timeout 200 python3 -c "
import sys; sys.path.insert(0,'scripts')
import time
time.sleep(4)
from st import *
s=ST(); s.until(13); s.shot('boot'); print(s.v)"
