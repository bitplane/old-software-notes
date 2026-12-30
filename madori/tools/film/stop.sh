#!/bin/bash
# stop only the program sandbox this folder started (by the recorded pid)
W=${WORK:?set WORK to the work folder}
p=$(cat $W/wine.pid 2>/dev/null); [ -n "$p" ] && ps -o args= -p $p | grep -q oc-film-madori && kill $p; sleep 2
