#!/bin/bash
# run.sh - in the box: boot afresh, then take.py
T=$(cd "$(dirname "$0")" && pwd); export W=${W:-${T%/*}} DN=383 TOP=20
bash $T/boot.sh >/dev/null; cd $T && timeout 520 python3 take.py
