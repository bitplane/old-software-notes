#!/bin/bash
# tools/box bash .../record-all.sh [CUE..CUE ...]   fresh start of Athena II, then films the cues (default: all, the opening last). About 12 minutes.
T=$(dirname "$(readlink -f "$0")"); W=${WORK:-~/work/athena-ii}
timeout 60 python3 $T/rig.py stop; rm -f $W/c/TROUT.AII
timeout 90 python3 $T/rig.py start; sleep 60      # the title screen has to be up before 02a
timeout 60 python3 $T/rig.py m:440,220 s:splash
[ $# -gt 0 ] || set -- 02a..13b 01a..01c
timeout 1800 python3 $T/film.py record "$@"
