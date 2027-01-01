#!/bin/bash
# run.sh PROGRAM.EXE [ARGS]  (a Windows path) in a 1024x768 Wine desktop on our display, sandboxed, no network.
# EDB_DIR = folder to start in.
source "$(dirname "$(readlink -f "$0")")/env.sh"
"$H/xstart.sh" || exit 1
dir=${EDB_DIR:-$WINEPREFIX/drive_c}
DESK=${EDB_DESK:-1}
setsid "$SHOP/tools/sandbox" --display "$D" "$W" -- bash -c 'cd "$1" || exit 1; shift; if [ "$0" = 1 ]; then wine explorer /desktop=edb,1024x768 "$@"; else wine "$@"; fi; wineserver -w' "$DESK" "$dir" "$@" >"$W/logs/wine.log" 2>&1 &
echo $! > "$W/logs/sandbox.pid"; echo "started, sandbox pid $(cat "$W/logs/sandbox.pid")"
