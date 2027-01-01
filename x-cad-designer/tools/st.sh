#!/bin/bash
# st.sh NAME STEP... : continue FS-UAE, drive it (display 514), picture to shots/NAME.png, pause it
W=$(cd "$(dirname "$0")" && pwd); N=$1; shift
tree(){ echo "$1"; for c in $(ps -o pid= --ppid "$1"); do tree "$c"; done; }
P=$(tree "$(cat "$W/fsuae.pid")")
kill -CONT $P 2>/dev/null
timeout ${T:-170} python3 -I "$W/drive.py" 514 "$@" "shot:$N"
kill -STOP $P 2>/dev/null
