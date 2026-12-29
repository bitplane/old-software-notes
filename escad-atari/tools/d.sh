#!/bin/bash
# tools/box bash d.sh CMD...   drive.py on display :133 (commands listed at its top); shots go to $W/run/shots
exec python3 -I "$(dirname "$(readlink -f "$0")")/drive.py" "$@"
