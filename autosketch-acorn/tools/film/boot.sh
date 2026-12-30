#!/bin/bash
# boot.sh - in the box: stop my emulator, boot afresh, start AutoSketch in HostFS.$.Yard. SHOP = the workshop folder.
T=$(cd "$(dirname "$0")" && pwd); export W=${W:-${T%/*}} DN=383 TOP=20
bash $T/stop.sh; bash $T/start.sh; sleep 28
python3 $T/acorn.py k:F12 w:2 't:Obey HostFS::HostFS.$.GO' w:1 k:Return w:9 s:boot
echo "320 240" >$W/pos.txt
