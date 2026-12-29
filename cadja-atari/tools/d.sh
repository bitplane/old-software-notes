#!/bin/bash
# tools/box bash d.sh CMD...   runs drive.py (commands at its top); screenshots go to $CADJA_WORK/run/shots
exec python3 -I "$(dirname "$(readlink -f "$0")")/drive.py" "$@"
