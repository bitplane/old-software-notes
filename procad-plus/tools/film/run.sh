#!/bin/bash
# run.sh [REHEARSE=1] - in the box: boot afresh, then take.py
T=$(cd "$(dirname "$0")" && pwd); export W=${W:-${T%/*}} DN=370
for a in "$@"; do export "$a"; done
bash $T/boot.sh >/dev/null; cd $T && timeout 900 python3 take.py
