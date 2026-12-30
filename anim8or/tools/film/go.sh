#!/bin/bash
# go.sh ARGS: one call of take.py (or $S) in the box. SHOP is the workshop, J the work folder holding these scripts.
: "${SHOP:?} ${J:?}"
cd "$SHOP"; timeout ${T:-118} tools/box timeout $((${T:-118}-5)) python3 -u ${S:-$J/take.py} "$@" </dev/null
