#!/bin/bash
export CADP_DISPLAY=323
exec python3 -I "$(dirname "$(readlink -f "$0")")/drive.py" "$@"
