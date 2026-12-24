#!/bin/bash
# app.sh - starts CAD Vantage on the hidden display. MODE=desk: in a Wine desktop window; MODE=wm: plain windows with openbox
. ~/tmp/cad-vantage-learn/tools/env.sh; hidden_ready 241 || exit 1
if [ "${MODE:=desk}" = wm ]; then a=(); [ -f wm.pid ] && kill -0 $(cat wm.pid) 2>/dev/null || { nice setsid openbox --sm-disable </dev/null >wm.log 2>&1 & echo $! > wm.pid; sleep 1; }
elif [ $MODE = bare ]; then a=(); else a=(explorer /desktop=cadv,1024x768); fi
export -f box; export D CWD=/box/pfx9/drive_c/d
setsid bash -c 'box /opt/wine-stable/bin/wine "$@"' _ "${a[@]}" 'c:\cadv\cadv.exe' </dev/null >wine.log 2>&1 &
echo $! > app.pid; sleep ${W:-9}
