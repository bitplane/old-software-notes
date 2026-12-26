#!/bin/bash
set -euo pipefail
cd "$(dirname "$(readlink -f "$0")")/.."
export ISO_DISPLAY=${ISO_DISPLAY:-751}
export DISPLAY=:$ISO_DISPLAY
export ISO_CAPTURE_DISPLAY=$DISPLAY
RUN=${ISO_RUN:-work}
. "${ISO_REPO:-$PWD/../oldcad-data}/shared/tools/hidden-display.sh"
x= wm= wine=
stop() {
    for pid in "$wine" "$wm" "$x"; do
        if [[ -n $pid ]] && kill -0 "$pid" 2>/dev/null; then kill -TERM "$pid"; fi
    done
}
trap stop EXIT
trap 'exit 143' TERM INT
echo "$$" > "$RUN/supervisor.pid"
scripts/session.sh display >"$RUN/display.log" 2>&1 &
x=$!
hidden_ready "$ISO_DISPLAY"
kill -0 "$x"
scripts/session.sh wm >"$RUN/wm.log" 2>&1 &
wm=$!
for i in $(seq 50); do
    kill -0 "$wm"
    if xprop -root _NET_SUPPORTING_WM_CHECK | grep -q 'window id'; then break; fi
    sleep .1
done
scripts/session.sh wine >"$RUN/wine.log" 2>&1 &
wine=$!
for i in $(seq 90); do
    kill -0 "$x"
    kill -0 "$wm"
    kill -0 "$wine"
    if xdotool search --onlyvisible --name ' - Isoptikon$' >/dev/null; then break; fi
    sleep .20
done
xdotool search --onlyvisible --name ' - Isoptikon$' >/dev/null
case "${1:-}" in
    rehearse) timeout 485 nice -n 10 python3 -I scripts/play.py Rehearsal >work/rehearsal.tsv ;;
    record) timeout 490 nice -n 10 python3 -I scripts/record.py ;;
    emf|bmp|import-emf|import-bmp|reopen|candidates) timeout 120 nice -n 10 python3 -I scripts/exports.py "$1" ;;
    *) timeout 540 tail --pid="$wine" -f /dev/null ;;
esac
