#!/bin/bash
W=${W:-$HOME/work/zx-vu-3d}; D=${D:-156}
bash $W/scripts/d.sh k:F10 s:1 k:Return s:1
p=$(cat $W/fuse.pid)
if kill -0 $p 2>/dev/null; then echo "fuse still up, killing $p"; kill $p; sleep 1; fi
