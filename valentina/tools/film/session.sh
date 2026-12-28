#!/usr/bin/env bash
set -euo pipefail
if [[ $# -lt 4 || $# -gt 5 || ! "$4" =~ ^:139[0-9]$ ]]; then
    echo 'Usage: session.sh WORKSHOP WORK_FOLDER TAKE_FOLDER :ASSIGNED_DISPLAY [--repair]' >&2
    exit 2
fi
script_dir=$(dirname "$(realpath "$0")")
work=$(realpath "$2")
launcher="$1/programs/valentina/new/film/plan/tools/run-hidden"
export DISPLAY="$4"
export XAUTHORITY="$work/runtime/state/Xauthority-${DISPLAY#:}"
"$launcher" "$work" "$DISPLAY" &
launcher_pid=$!
cleanup() {
    kill "$launcher_pid" 2>/dev/null || true
    wait "$launcher_pid" 2>/dev/null || true
}
trap cleanup EXIT
trap 'exit 130' INT
trap 'exit 143' TERM
for attempt in {1..60}; do
    if wmctrl -l 2>/dev/null | grep -q 'untitled.val'; then break; fi
    kill -0 "$launcher_pid"
    sleep .2
done
take=$3
shift 4
python3 "$script_dir/record.py" "$take" "$@"
