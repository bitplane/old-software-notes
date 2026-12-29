#!/bin/bash
# tools/box bash d.sh CMD...   drive.py (commands listed at its top); shots go to $W/run2/shots
exec python3 -I "$(dirname "$(readlink -f "$0")")/drive.py" "$@"
