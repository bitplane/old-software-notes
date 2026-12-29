#!/usr/bin/env bash
# Rehearse and capture, or reopen, with an offline prefix, display and printer.
set -euo pipefail
export WORK=${1:?private work folder}
export DISP=${2:?assigned hidden display}
export DISPLAY=:$DISP
unset WAYLAND_DISPLAY WAYLAND_SOCKET
run="$WORK/production"
helpers="$WORK/tools"
app="$WORK/work/apron-wp/drive_c/WGWildThings"

cleanup() {
    "$helpers/stop.sh" all || true
    "$helpers/cups.sh" stop || true
}
trap cleanup EXIT
trap 'exit 130' INT TERM

launch() {
    RUNDIR="$app" "$helpers/run.sh" 'C:\WGWildThings\WildThings.exe'
    timeout 30 xdotool search --sync --onlyvisible --name 'Wild Things'
    sleep 1
}
reset() {
    "$helpers/stop.sh" || true
    sleep 2
    launch
}

"$helpers/xvfb.sh"
"$helpers/cups.sh" start
export CUPS_SERVER="$(cat "$WORK/work/cups-dir")/sock"
launch
if [[ ${3:-} = reopen ]]; then
    "$run/reopen.sh" "$run/take"
    exit
fi
"$helpers/ui.sh" shot welcome
"$run/rehearse.sh" | tee "$run/rehearse.log"
reset
"$helpers/ui.sh" shot capture-welcome
echo 'Rehearsal complete. Waiting for record.ready.'
for ((i=0; i<240; i++)); do
    [[ "$run/record.ready" -nt "$WORK/shots/capture-welcome.png" ]] && break
    sleep 1
done
[[ "$run/record.ready" -nt "$WORK/shots/capture-welcome.png" ]]
python3 "$run/capture.py" | tee "$run/take.log"
