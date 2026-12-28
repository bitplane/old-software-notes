#!/usr/bin/env bash
# Start a private guest, record the tutorial, then record the opening from its saved plan.
set -euo pipefail
here=$(cd -- "$(dirname -- "$0")" && pwd)
plan=${1:?Usage: bash take.sh PLAN_DIR PRIVATE_TAKE_DIR :ASSIGNED_DISPLAY [DOS_C_DRIVE]}
take=${2:?Give a new take directory}
display=${3:?Give your assigned hidden display}
if [[ $# -eq 4 ]]; then
    bash "$plan/prepare.sh" "$take" "$4"
else
    bash "$plan/prepare.sh" "$take"
fi

export DISPLAY="$display"
bash "$plan/start.sh" "$take" "$DISPLAY" &
launcher=$!
cleanup() {
    kill "$launcher" 2>/dev/null || true
    wait "$launcher" 2>/dev/null || true
}
trap cleanup EXIT
trap 'exit 130' INT TERM
for _ in {1..70}; do
    if xdotool search --onlyvisible --class dosbox-x >/dev/null 2>&1; then break; fi
    kill -0 "$launcher"
    sleep .15
done
sleep 5
python3 "$here/record.py" "$take/shots" film
