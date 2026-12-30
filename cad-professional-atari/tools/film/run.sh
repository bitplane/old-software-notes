#!/bin/bash
# run.sh boot|CUE...   on the host: (starts afresh and) works the cues in the box, then a sheet of their last pictures
W=~/work/cad-professional-atari; cd ~/oldcad-data
if [ "$1" = boot ]; then shift; tools/box bash $W/tools/stop.sh; timeout 60 tools/box timeout 55 bash $W/tools/start.sh; fi
if [ "$1" = = ]; then tools/box bash $W/tools/stop.sh; tools/box env STATE=$2 timeout 55 bash $W/tools/start.sh; fi
tools/box timeout ${T:-900} python3 -u $W/tools/perform.py "$@"
[ "$1" = = ] && shift; bash $W/tools/sheet.sh "$@" 2>&1 | tail -3; echo done
