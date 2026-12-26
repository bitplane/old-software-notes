#!/bin/bash
set -euo pipefail
cd "$(dirname "$(readlink -f "$0")")/.."
: "${OLDCAD_DATA:?Set OLDCAD_DATA to the workshop folder}"
source "$OLDCAD_DATA/shared/tools/hidden-display.sh"
export BCAD_DISPLAY=${BCAD_DISPLAY:-742}
export DISPLAY=:$BCAD_DISPLAY
nice -n 10 tools/emulator.sh serve &
server=$!
cleanup() {
    if kill -0 "$server" 2>/dev/null; then
        tools/emulator.sh request-stop
        for _ in {1..32}; do kill -0 "$server" 2>/dev/null || break; sleep .25; done
        if kill -0 "$server" 2>/dev/null; then kill -TERM "$server"; fi
    fi
    wait "$server" || true
}
trap cleanup EXIT
for _ in {1..75}; do
    kill -0 "$server" 2>/dev/null || exit 1
    if xdpyinfo >/dev/null 2>&1 && xdotool search --onlyvisible --name 'DOS|dosbox' >/dev/null 2>&1; then break; fi
    sleep .2
done
hidden_ready "$BCAD_DISPLAY"
nice -n 10 python3 tools/ready.py
nice -n 10 "$@"
