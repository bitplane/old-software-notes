#!/bin/bash
# tools/box bash restart.sh : stop my DOSBox-X (by its recorded pid) and start a fresh one
W=$FILM_WORK
last=$(awk '$1=="sandbox"{p=$2} END{print p}' $W/pids)
if [ -n "$last" ] && tr '\0' ' ' < /proc/$last/cmdline 2>/dev/null | grep -q oc-film-keycad; then kill "$last"; sleep 2; fi
rm -f $W/hd/KEYCAD/DIAL.KCF $W/hd/KEYCAD/KEYCAD.CFG
bash $W/start.sh
