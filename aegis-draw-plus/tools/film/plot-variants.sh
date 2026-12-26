#!/usr/bin/env bash
# Export one representative of each additional plot command dialect.
set -euo pipefail
here=$(cd "$(dirname "$0")" && pwd -P)
cd "${1:?Supply the private finished-drawing session}"
display=${2:?Supply the assigned display number}
[[ "$display" =~ ^87[0-9]$ ]]
export DISPLAY=:"$display" XAUTHORITY="$PWD/run/Xauthority-$display"
source tools/cad-ui.sh
tools/session.sh "$display" &
session_pid=$!
cleanup() {
    if kill -0 "$session_pid" 2>/dev/null; then
        printf 'stop\n' > run/control
        wait "$session_pid" || true
    fi
}
trap cleanup EXIT
trap 'exit 130' INT TERM
printf 'Waiting for Workbench on %s\n' "$DISPLAY"
sleep 33
./replay.sh boot
menu 90 100 84 207 84
sleep 1.6
input 295,187,1
sleep .75
input 191,212,1
sleep .75
input 600,159,1 $(printf 'BackSpace %.0s' {1..18}) Return
sleep 1.45
input 550,335,1 @TOOLRACK 326,378,1
sleep 18
for kind in epson pixy dmp; do
    printf 'Exporting %s\n' "$kind"
    "$here/exports.sh" "$kind"
    sleep 5
done
