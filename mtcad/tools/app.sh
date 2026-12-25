#!/bin/bash
# app.sh - starts MTcad in a Wine desktop window on the hidden display
. ~/tmp/mtcad-learn/tools/env.sh; hidden_ready 481 || exit 1
export -f box; export D CWD=/box/$PF/drive_c/mtcw32 WD WA PF
setsid bash -c 'box /opt/wine-stable/bin/wine "$@"' _ explorer /desktop=mt,1024x740 'c:\mtcw32\mtcw32.exe' "$@" </dev/null >wine.log 2>&1 &
echo $! > app.pid; sleep ${W:-9}
