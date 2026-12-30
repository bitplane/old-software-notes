#!/bin/bash
# run.sh - in the box: boot afresh, then take.py (records about 4 minutes). SHOP = the workshop folder.
T=$(cd "$(dirname "$0")" && pwd); export W=${W:-${T%/*}} DN=${DN:-378}
bash $T/boot.sh; cd $T && timeout 500 python3 take.py
