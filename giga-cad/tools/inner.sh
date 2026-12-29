#!/bin/bash
# inner.sh WORKDIR x64sc-args... - runs INSIDE tools/sandbox: a small proxy to VICE's remote monitor, then x64sc.
W=$1; shift
python3 -I "$W/scripts/monproxy.py" "$W" >"$W/monproxy.log" 2>&1 &
exec x64sc "$@"
