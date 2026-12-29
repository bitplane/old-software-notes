#!/bin/bash
# tools/box bash d.sh CMD...   drive.py on display :149 (commands listed at its top); shots go to $W/run/shots
export CADP_DISPLAY=149
exec python3 -I "$(dirname "$(readlink -f "$0")")/drive.py" "$@"
